"""Synthetic tests for analysis.py. Fixtures are hand-written dtk-style
assembly; they contain no target-derived instructions or data."""
import json
import tempfile
import unittest
from pathlib import Path

from brawltool import analysis as A


def insn(addr, word, text):
    b = word.to_bytes(4, "big")
    hexs = " ".join(f"{x:02X}" for x in b) + " "
    return f"/* {addr:08X} {addr:08X}  {hexs}*/\t{text}"


def fn(name, body, section=".text"):
    return "\n".join([section, f".fn {name}, global", *body, f".endfn {name}", ""])


def parse(text, module="ft_test"):
    with tempfile.TemporaryDirectory() as d:
        p = Path(d) / "unit.s"
        p.write_text(text, encoding="utf-8")
        return A.parse_asm(p, module)


# A small helper: lis/addi of a symbol, a call, a local branch, a return.
def helper(name, sym="lbl_1_data_10", callee="getThing__Fv", reg=3, imm=5, local_disp=0x8):
    return fn(name, [
        insn(0x100, 0x3C600000 | (reg << 21), f"lis r{reg}, {sym}@ha"),
        insn(0x104, 0x38630000, f"addi r3, r3, {sym}@l"),
        insn(0x108, 0x48000001, f"bl {callee}"),
        insn(0x10C, 0x38800000 | imm, f"li r4, 0x{imm:x}"),
        insn(0x110, 0x40820000 | local_disp, "bne .L_00000118"),
        insn(0x114, 0x60000000, "nop"),
        insn(0x118, 0x4E800020, "blr"),
    ])


class Fingerprints(unittest.TestCase):
    def fp(self, text):
        (f,) = parse(text)
        return f.fingerprint()

    def test_relocation_field_change_keeps_identity(self):
        a = helper("fn_1_100", sym="lbl_1_data_10")
        # Same code linked against another module's label: only relocated
        # fields differ (simulate different resolved bytes in those fields).
        b = a.replace("3C 60 00 00", "3C 60 80 12").replace("38 63 00 00", "38 63 12 34").replace("48 00 00 01", "48 12 34 01")
        self.assertEqual(self.fp(a), self.fp(b))

    def test_register_change_breaks_identity(self):
        self.assertNotEqual(self.fp(helper("f", reg=3)), self.fp(helper("f", reg=4)))

    def test_immediate_change_breaks_identity(self):
        self.assertNotEqual(self.fp(helper("f", imm=5)), self.fp(helper("f", imm=6)))

    def test_local_branch_change_breaks_identity(self):
        self.assertNotEqual(self.fp(helper("f", local_disp=0x8)), self.fp(helper("f", local_disp=0xC)))

    def test_relocations_recorded_separately(self):
        (f,) = parse(helper("f", callee="OSReport"))
        self.assertEqual([(r.kind, r.target) for r in f.relocs],
                         [("ha", "lbl_1_data_10"), ("l", "lbl_1_data_10"), ("rel24", "OSReport")])


class Recognition(unittest.TestCase):
    def seed(self, f):
        return {"name": "known__Fv", "location": "x", "unit": "u", "fingerprint": f.fingerprint(),
                "size": len(f.words) * 4, "named_relocs": sorted({r.target for r in f.relocs if not A.UNNAMED_RE.match(r.target)}),
                "provenance": "synthetic"}

    def test_unique_match_proposed(self):
        (s,) = parse(helper("known__Fv"))
        (t,) = parse(helper("fn_2_200", sym="lbl_2_data_40"))
        (p,) = A.recognize([self.seed(s)], [t])
        self.assertEqual(p["proposed_name"], "known__Fv")
        self.assertFalse(p["ambiguous"])
        self.assertEqual(p["signature"], "unknown")

    def test_tiny_duplicates_stay_ambiguous(self):
        tiny = fn("known__Fv", [insn(0, 0x4E800020, "blr")])
        (s,) = parse(tiny)
        (t,) = parse(tiny.replace("known__Fv", "fn_2_0"))
        (p,) = A.recognize([self.seed(s)], [t])
        self.assertTrue(p["ambiguous"])
        self.assertEqual(p["confidence_name"], "low")

    def test_two_seed_names_tie(self):
        (s,) = parse(helper("known__Fv"))
        other = dict(self.seed(s), name="other__Fv")
        (t,) = parse(helper("fn_2_200"))
        (p,) = A.recognize([self.seed(s), other], [t])
        self.assertIsNone(p["proposed_name"])
        self.assertEqual(p["candidates"], ["known__Fv", "other__Fv"])

    def test_named_callee_conflict_flagged(self):
        (s,) = parse(helper("known__Fv", callee="getThing__Fv"))
        (t,) = parse(helper("fn_2_200", callee="getOther__Fv"))
        (p,) = A.recognize([self.seed(s)], [t])
        self.assertTrue(p["conflicts"])
        self.assertTrue(p["ambiguous"])

    def test_named_targets_not_renamed(self):
        (s,) = parse(helper("known__Fv"))
        (t,) = parse(helper("alreadyNamed__Fv"))
        self.assertEqual(A.recognize([self.seed(s)], [t]), [])


class Hardware(unittest.TestCase):
    def test_hardware_words_in_data_are_not_code(self):
        data = "\n".join([".data", ".fn bogus, global",
                          insn(0, 0x7C0004AC, "sync"), insn(4, 0x1000000C, "psq_lx f0, r0, r0, 0, qr0"),
                          ".endfn bogus", ""])
        self.assertEqual(parse(data), [])

    def test_paired_single_gqr_cache(self):
        t = fn("f", [insn(0, 0xE0030000, "psq_l f0, 0x0(r3), 0, qr0"),
                     insn(4, 0x7C70E3A6, "mtspr GQR0, r3"),
                     insn(8, 0x7C0004AC, "sync"), insn(12, 0x4E800020, "blr")])
        cats = sorted(r["category"] for r in A.hardware_inventory(parse(t), "RSBE01_01"))
        self.assertEqual(cats, ["GQR", "cache/barrier", "paired-single"])

    def test_mmio_needs_base_use(self):
        used = fn("f", [insn(0, 0x3C80CC01, "lis r4, 0xcc01"), insn(4, 0x80640000, "lwz r3, 0x0(r4)"), insn(8, 0x4E800020, "blr")])
        unused = fn("g", [insn(0, 0x3C80CC01, "lis r4, 0xcc01"), insn(4, 0x4E800020, "blr")])
        (u,) = A.hardware_inventory(parse(used), "RSBE01_01")
        (n,) = A.hardware_inventory(parse(unused), "RSBE01_01")
        self.assertEqual((u["access"], n["access"]), ("candidate", "unresolved"))

    def test_rel_location_is_section_relative(self):
        (f,) = parse(fn("f", [insn(0x40, 0x4E800020, "blr")]), module="ft_test")
        self.assertEqual(f.location, "ft_test.rel:.text+0x40")

    def test_api_calls(self):
        t = fn("f", [insn(0, 0x48000001, "bl OSGetMEM1ArenaLo"), insn(4, 0x48000001, "bl GXSetViewport"),
                     insn(8, 0x48000001, "bl OSCreateHeap__Fv_notapi"), insn(12, 0x4E800020, "blr")])
        got = sorted((r["category"], r["detail"]) for r in A.hardware_inventory(parse(t), "RSBE01_01"))
        self.assertIn(("arena", "OSGetMEM1ArenaLo"), got)
        self.assertIn(("GX", "GXSetViewport"), got)


class StaleDecodes(unittest.TestCase):
    def test_newest_decode_wins(self):
        import os, time
        with tempfile.TemporaryDirectory() as d:
            asm = Path(d) / "build/RSBE01_01/ft_x/asm"
            asm.mkdir(parents=True)
            old, new = asm / "auto_old.s", asm / "unit.s"
            old.write_text(helper("fn_9_100"))
            new.write_text(helper("realName__Fv"))
            t = time.time()
            os.utime(old, (t - 100, t - 100))
            funcs = A.load_module(Path(d), "RSBE01_01", "ft_x")
            self.assertEqual([f.name for f in funcs], ["realName__Fv"])
            self.assertEqual(A.STALE["ft_x"], 1)


class Inputs(unittest.TestCase):
    def test_missing_inputs_error_not_empty(self):
        with tempfile.TemporaryDirectory() as d:
            with self.assertRaises(A.AnalysisError):
                A.load_module(Path(d), "RSBE01_01", "ft_fox")

    def test_wrong_revision_errors(self):
        with tempfile.TemporaryDirectory() as d:
            (Path(d) / "build/RSBE01_01/asm").mkdir(parents=True)
            (Path(d) / "build/RSBE01_01/asm/a.s").write_text(fn("f", [insn(0, 0x4E800020, "blr")]))
            with self.assertRaises(A.AnalysisError):
                A.load_module(Path(d), "RSBE01_02", "main")

    def test_unreadable_input_errors(self):
        with tempfile.TemporaryDirectory() as d:
            p = Path(d) / "bad.s"
            p.write_bytes(b"\xff\xfe\x00bad")
            with self.assertRaises(A.AnalysisError):
                A.parse_asm(p, "main")

    def test_cache_invalidated_by_input_change(self):
        with tempfile.TemporaryDirectory() as d:
            repo = Path(d)
            asm = repo / "build/RSBE01_01/asm"
            asm.mkdir(parents=True)
            (repo / "config/RSBE01_01").mkdir(parents=True)
            (repo / "config/RSBE01_01/verified_objects.txt").write_text("unit.c\n")
            (asm / "unit.s").write_text(helper("known__Fv"))
            out = repo / "out"
            s1 = A.run(repo, "RSBE01_01", ["main"], ["main"], ["main"], out, "h")
            s2 = A.run(repo, "RSBE01_01", ["main"], ["main"], ["main"], out, "h")
            self.assertEqual(s1["key"], s2["key"])
            (asm / "unit.s").write_text(helper("known__Fv", imm=7))
            s3 = A.run(repo, "RSBE01_01", ["main"], ["main"], ["main"], out, "h")
            self.assertNotEqual(s1["key"], s3["key"])
            self.assertEqual(s3["seeds"], 1)


if __name__ == "__main__":
    unittest.main()
