"""Read-only local analysis helpers: known-function recognition and a
hardware/API dependency inventory, built on dtk's decoded assembly.

Nothing here edits symbols, splits, configure.py or sources. Outputs are
JSON evidence files plus compact summaries. dtk's Gekko/Broadway decoder is
the instruction and relocation authority: a symbolic operand in dtk output
marks a relocated field (real REL relocations, or dtk-inferred references in
the DOL, recorded as such). Only those fields are masked in fingerprints;
registers, other immediates and local branch displacements are kept.
"""
from __future__ import annotations

import hashlib
import json
import re
from dataclasses import dataclass, field, asdict
from pathlib import Path
from typing import Iterable

TOOL_VERSION = "analysis-3"

INSN_RE = re.compile(
    r"^/\* ([0-9A-F]{8}) ([0-9A-F]{8})  ((?:[0-9A-F]{2} ){4})\*/\t(\S+)\s*(.*)$"
)
FN_RE = re.compile(r"^\.fn (\S+), (\w+)")
ENDFN_RE = re.compile(r"^\.endfn (\S+)")
# Section directives as dtk writes them.
SECTION_RE = re.compile(r'^(?:\.section\s+(\.[\w$.]+)(?:,\s*"([a-z]*)")?|(\.text|\.init|\.rodata|\.data|\.bss|\.sdata|\.sdata2|\.sbss|\.sbss2))\b')
EXEC_SECTIONS = {".text", ".init"}
RELOC_SUFFIX_RE = re.compile(r"([A-Za-z_.$?@][\w.$?@<>,:\-]*?)@(ha|h|l|sda21|sda2|sdarel)\b")
LOCAL_LABEL_RE = re.compile(r"^\.L_\w+$")
UNNAMED_RE = re.compile(r"^(fn_|lbl_|gap_|jumptable_|@|\.L_)")

# Mask of the instruction field a relocation of each kind rewrites.
MASKS = {
    "rel24": 0x03FFFFFC,   # I-form branch target (b/bl to a symbol)
    "rel14": 0x0000FFFC,   # B-form conditional branch to a symbol
    "ha": 0x0000FFFF, "h": 0x0000FFFF, "l": 0x0000FFFF,
    "sda21": 0x001FFFFF,   # 16-bit offset plus base register chosen by the linker
    "sda2": 0x001FFFFF, "sdarel": 0x0000FFFF,
}


class AnalysisError(Exception):
    pass


@dataclass
class Reloc:
    index: int        # instruction index within the function
    kind: str
    target: str


@dataclass
class Function:
    name: str
    scope: str
    module: str
    section: str
    address: int      # DOL virtual address, or REL section offset
    unit: str         # asm file stem (unit path when split)
    words: list = field(default_factory=list)
    mnemonics: list = field(default_factory=list)
    operands: list = field(default_factory=list)
    relocs: list = field(default_factory=list)

    @property
    def location(self) -> str:
        if self.module == "main":
            return f"main.dol:{self.address:08X}"
        return f"{self.module}.rel:{self.section}+0x{self.address:X}"

    def fingerprint(self) -> str:
        """Exact relocation-aware fingerprint: masked words + relocation kinds."""
        masked = list(self.words)
        for r in self.relocs:
            masked[r.index] &= ~MASKS[r.kind] & 0xFFFFFFFF
        h = hashlib.sha256()
        for w in masked:
            h.update(w.to_bytes(4, "big"))
        h.update(b"|")
        h.update(";".join(f"{r.index}:{r.kind}" for r in self.relocs).encode())
        return h.hexdigest()[:32]


def _classify_reloc(mnemonic: str, operands: str):
    """Return (kind, target) for an operand dtk wrote symbolically, else None."""
    m = RELOC_SUFFIX_RE.search(operands)
    if m:
        return m.group(2), m.group(1)
    if mnemonic.startswith("b") and operands:
        # Branch-to-LR/CTR forms have no target operand; a .L_ label is a
        # local displacement and stays in the fingerprint.
        target = operands.split(",")[-1].strip()
        if (not LOCAL_LABEL_RE.match(target) and re.match(r"^[A-Za-z_@$]", target)
                and not re.match(r"^cr\d$", target)):
            return ("rel24" if mnemonic in ("b", "bl", "ba", "bla") else "rel14"), target
    return None


def parse_asm(path: Path, module: str) -> list[Function]:
    """Parse one dtk .s file. Instructions are taken only from executable
    sections inside .fn blocks; data sections are never read as code."""
    try:
        text = path.read_text(encoding="utf-8", errors="strict")
    except (OSError, UnicodeDecodeError) as exc:
        raise AnalysisError(f"cannot read {path}: {exc}") from exc
    section = None
    flags = ""
    cur: Function | None = None
    out: list[Function] = []
    for raw in text.splitlines():
        line = raw.strip("\n")
        sm = SECTION_RE.match(line)
        if sm:
            section = sm.group(1) or sm.group(3)
            flags = sm.group(2) or ""
            continue
        fm = FN_RE.match(line)
        if fm:
            cur = Function(fm.group(1), fm.group(2), module, section or "?", -1, path.stem)
            continue
        if ENDFN_RE.match(line):
            if cur is not None and cur.words:
                out.append(cur)
            cur = None
            continue
        if cur is None:
            continue
        executable = section in EXEC_SECTIONS or "x" in flags
        if not executable:
            continue
        im = INSN_RE.match(line)
        if not im:
            continue
        addr = int(im.group(1), 16)
        word = int(im.group(3).replace(" ", ""), 16)
        mnem, ops = im.group(4), im.group(5).strip()
        if cur.address < 0:
            cur.address = addr
        idx = len(cur.words)
        cur.words.append(word)
        cur.mnemonics.append(mnem)
        cur.operands.append(ops)
        rel = _classify_reloc(mnem, ops)
        if rel:
            cur.relocs.append(Reloc(idx, rel[0], rel[1]))
    return out


def module_asm_files(repo: Path, version: str, module: str) -> list[Path]:
    base = repo / "build" / version / ("asm" if module == "main" else f"{module}/asm")
    if not base.is_dir():
        raise AnalysisError(f"no decoded assembly for {module} at {base}; run the build first")
    files = sorted(base.rglob("*.s"))
    if not files:
        raise AnalysisError(f"decoded assembly directory {base} is empty")
    return files


STALE: dict = {}


def load_module(repo: Path, version: str, module: str) -> list[Function]:
    """dtk leaves outputs of earlier split layouts in the asm directory, so one
    address can be decoded twice (old auto_* name and current unit name).
    Keep the decode from the most recently written file and count the rest.
    Newest-wins is a freshness heuristic, not proof that the kept file
    belongs to the current split configuration."""
    best: dict = {}
    stale = 0
    for f in module_asm_files(repo, version, module):
        mtime = f.stat().st_mtime
        for fn in parse_asm(f, module):
            key = (fn.section, fn.address)
            prev = best.get(key)
            if prev is None:
                best[key] = (mtime, fn)
            else:
                stale += 1
                if mtime > prev[0]:
                    best[key] = (mtime, fn)
    STALE[module] = stale
    return [fn for _, fn in sorted(best.values(), key=lambda v: (v[1].section, v[1].address))]


def input_hash(repo: Path, version: str, modules: Iterable[str], extra: Iterable[Path] = ()) -> str:
    """Cache key over decoded inputs, symbol/split metadata and tool version."""
    h = hashlib.sha256(TOOL_VERSION.encode())
    for module in sorted(modules):
        for f in module_asm_files(repo, version, module):
            h.update(str(f.relative_to(repo)).encode())
            h.update(f.read_bytes())
        cfg = repo / "config" / version / ("" if module == "main" else f"rels/{module}")
        for name in ("symbols.txt", "splits.txt"):
            p = cfg / name
            if p.is_file():
                h.update(p.read_bytes())
    for p in extra:
        if Path(p).is_file():
            h.update(Path(p).read_bytes())
    return h.hexdigest()


# ---------------------------------------------------------------- recognition

def verified_units(repo: Path, version: str) -> set[str]:
    p = repo / "config" / version / "verified_objects.txt"
    units = set()
    for line in p.read_text(encoding="utf-8").splitlines():
        line = line.strip()
        if line and not line.startswith("#"):
            units.add(Path(line).with_suffix("").name)
    return units


def build_seeds(repo: Path, version: str, modules: Iterable[str], head: str) -> list[dict]:
    """Seed index: named functions inside source-linked (verified) units.
    Provenance is the unit and the checkout HEAD it was verified at."""
    verified = verified_units(repo, version)
    seeds = []
    for module in modules:
        for fn in load_module(repo, version, module):
            if fn.unit not in verified or UNNAMED_RE.match(fn.name):
                continue
            seeds.append({
                "name": fn.name, "location": fn.location, "unit": fn.unit,
                "fingerprint": fn.fingerprint(), "size": len(fn.words) * 4,
                "named_relocs": sorted({r.target for r in fn.relocs if not UNNAMED_RE.match(r.target)}),
                "provenance": f"source-linked unit {fn.unit} ({version}) at {head}",
            })
    return seeds


TINY_INSNS = 4


def recognize(seeds: list[dict], targets: list[Function]) -> list[dict]:
    """Propose names for unnamed target functions whose exact fingerprint
    equals a seed's. Tiny routines and multi-name ties stay ambiguous."""
    by_fp: dict[str, list[dict]] = {}
    for s in seeds:
        by_fp.setdefault(s["fingerprint"], []).append(s)
    out = []
    for fn in targets:
        if not UNNAMED_RE.match(fn.name):
            continue
        hits = by_fp.get(fn.fingerprint())
        if not hits:
            continue
        names = sorted({h["name"] for h in hits})
        named = sorted({r.target for r in fn.relocs if not UNNAMED_RE.match(r.target)})
        seed_named = set(hits[0]["named_relocs"])
        conflicts = []
        if named and set(named) != seed_named:
            conflicts.append(f"named relocation targets differ: target {named} vs seed {sorted(seed_named)}")
        tiny = len(fn.words) <= TINY_INSNS
        ambiguous = tiny or len(names) > 1 or bool(conflicts)
        out.append({
            "target": fn.location, "target_symbol": fn.name, "size": len(fn.words) * 4,
            "fingerprint_kind": "exact-relocation-aware",
            "proposed_name": names[0] if len(names) == 1 else None,
            "candidates": names,
            "ambiguous": ambiguous,
            "ambiguity": ("tiny routine" if tiny else "") + ("; multiple names" if len(names) > 1 else ""),
            "confidence_behavior": "high" if not tiny and not conflicts else "low",
            # Instruction identity says nothing about the original spelling or
            # signature; keep name confidence below behavior confidence.
            "confidence_name": "medium" if not ambiguous else "low",
            "evidence": [h["provenance"] + f" [{h['location']}]" for h in hits[:3]],
            "conflicts": conflicts,
            "signature": "unknown",
        })
    return out


# ------------------------------------------------------------------- hardware

PS_PREFIXES = ("ps_", "psq_")
CACHE_OPS = {"dcbf", "dcbst", "dcbi", "dcbz", "dcbz_l", "dcbt", "dcbtst", "icbi", "sync", "isync", "eieio"}
API_PREFIXES = [
    ("OS", "OS"), ("__OS", "OS"), ("GX", "GX"), ("__GX", "GX"), ("VI", "VI"),
    ("AX", "audio"), ("AI", "audio"), ("DSP", "audio"), ("AR", "audio"),
    ("PAD", "input"), ("WPAD", "input"), ("KPAD", "input"), ("WUD", "input"),
    ("DWC", "DWC"), ("DVD", "DVD"), ("NAND", "NAND"), ("SC", "SC"), ("EXI", "EXI"), ("SI", "SI"),
]
ARENA_APIS = re.compile(r"^OS(Get|Set)MEM[12]Arena(Lo|Hi)$|^OS(Get|Set)Arena(Lo|Hi)$|^OSAllocFromMEM[12]ArenaLo$")
# Broadway hardware register blocks (upper half of the effective address).
MMIO_HI = {0xCC00, 0xCC01, 0xCC02, 0xCC03, 0xCC04, 0xCC05, 0xCC06, 0xCC08, 0xCD00, 0xCD80, 0xCD00}
LOADSTORE = re.compile(r"^(l|st)(b|h|w|fs|fd|ha|hz|wz|bz)\w*$")


def _api_category(target: str):
    if ARENA_APIS.match(target):
        return "arena"
    for prefix, cat in API_PREFIXES:
        if target.startswith(prefix) and len(target) > len(prefix) and (target[len(prefix)].isupper() or target[len(prefix)] == "_"):
            return cat
    return None


def hardware_inventory(funcs: list[Function], version: str) -> list[dict]:
    recs = []

    def rec(fn, category, kind, detail, confidence, note=""):
        recs.append({"revision": version, "target": fn.location, "function": fn.name,
                     "category": category, "access": kind, "detail": detail,
                     "confidence": confidence, "notes": note})

    for fn in funcs:
        ps = [m for m in fn.mnemonics if m.startswith(PS_PREFIXES)]
        if ps:
            psq = sum(1 for m in ps if m.startswith("psq_"))
            rec(fn, "paired-single", "direct", f"{len(ps)} ops ({psq} psq load/store)", "high")
        for m, o in zip(fn.mnemonics, fn.operands):
            if m in ("mtspr", "mfspr") and "GQR" in o:
                rec(fn, "GQR", "direct", f"{m} {o}", "high")
        cache = sorted({m for m in fn.mnemonics if m in CACHE_OPS})
        if cache:
            rec(fn, "cache/barrier", "direct", ",".join(cache), "high")
        # MMIO: lis rX, 0xCCxx whose register is then used as a load/store base.
        for i, (m, o) in enumerate(zip(fn.mnemonics, fn.operands)):
            mm = re.match(r"^(r\d+), (0x[0-9a-fA-F]+)$", o) if m == "lis" else None
            if not mm or int(mm.group(2), 16) not in MMIO_HI:
                continue
            reg = mm.group(1)
            used = any(LOADSTORE.match(m2) and re.search(rf"\({reg}\)$", o2)
                       for m2, o2 in zip(fn.mnemonics[i + 1:i + 12], fn.operands[i + 1:i + 12]))
            if used:
                rec(fn, "MMIO", "candidate", f"base {mm.group(2)} appears as a load/store base", "low",
                    "heuristic: no register-lifetime, control-flow or effective-address check")
            else:
                rec(fn, "MMIO", "unresolved", f"lis {mm.group(2)} without nearby load/store use", "low",
                    "possible constant, not proven hardware access")
        for r in fn.relocs:
            if r.kind in ("rel24", "rel14"):
                cat = _api_category(r.target)
                if cat:
                    rec(fn, cat if cat != "arena" else "arena", "api-call", r.target, "high")
    return recs


# ------------------------------------------------------------------- driver

def run(repo: Path, version: str, seed_modules: list[str], target_modules: list[str],
        hw_modules: list[str], out_dir: Path, head: str, use_cache: bool = True) -> dict:
    out_dir.mkdir(parents=True, exist_ok=True)
    all_modules = sorted(set(seed_modules) | set(target_modules) | set(hw_modules))
    key = input_hash(repo, version, all_modules, [repo / "config" / version / "verified_objects.txt"])
    cache = out_dir / "cache.json"
    if use_cache and cache.is_file():
        cached = json.loads(cache.read_text(encoding="utf-8"))
        if cached.get("key") == key and cached.get("args") == [seed_modules, target_modules, hw_modules]:
            return cached["summary"]
    seeds = build_seeds(repo, version, seed_modules, head)
    proposals, hardware, coverage = [], [], {}
    for module in sorted(set(target_modules) | set(hw_modules)):
        funcs = load_module(repo, version, module)
        coverage[module] = {"functions": len(funcs), "instructions": sum(len(f.words) for f in funcs),
                            "stale_duplicate_decodes_ignored": STALE.get(module, 0)}
        if module in target_modules:
            proposals.extend(recognize(seeds, funcs))
        if module in hw_modules:
            hardware.extend(hardware_inventory(funcs, version))
    (out_dir / "recognition.json").write_text(json.dumps({"seeds": len(seeds), "proposals": proposals}, indent=1), encoding="utf-8")
    (out_dir / "seeds.json").write_text(json.dumps(seeds, indent=1), encoding="utf-8")
    (out_dir / "hardware.json").write_text(json.dumps(hardware, indent=1), encoding="utf-8")
    summary = {
        "key": key, "version": version, "head": head, "coverage": coverage, "seeds": len(seeds),
        "proposals": len(proposals), "unambiguous": sum(1 for p in proposals if not p["ambiguous"]),
        "hardware": _count(hardware),
    }
    cache.write_text(json.dumps({"key": key, "args": [seed_modules, target_modules, hw_modules], "summary": summary}), encoding="utf-8")
    return summary


def _count(recs):
    out: dict = {}
    for r in recs:
        k = f"{r['target'].split(':')[0]}|{r['category']}|{r['access']}"
        out[k] = out.get(k, 0) + 1
    return out


def main(argv=None) -> int:
    import argparse
    import subprocess
    ap = argparse.ArgumentParser(description=__doc__.splitlines()[0])
    ap.add_argument("--repo", required=True, type=Path)
    ap.add_argument("--version", required=True)
    ap.add_argument("--output", required=True, type=Path)
    ap.add_argument("--seed-modules", nargs="+", required=True)
    ap.add_argument("--targets", nargs="*", default=[])
    ap.add_argument("--hardware", nargs="*", default=[])
    ap.add_argument("--no-cache", action="store_true")
    a = ap.parse_args(argv)
    head = subprocess.run(["git", "-C", str(a.repo), "rev-parse", "--short", "HEAD"],
                          capture_output=True, text=True).stdout.strip() or "unknown"
    try:
        s = run(a.repo, a.version, a.seed_modules, a.targets, a.hardware, a.output, head, not a.no_cache)
    except AnalysisError as exc:
        print(f"ERROR: {exc}")
        return 2
    print(json.dumps({k: v for k, v in s.items() if k != "key"}, indent=1))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
