"""Apply the reviewed documentation-only strategy update to both Wii skill installs."""
from pathlib import Path
import difflib
import json
import hashlib

ROOT = Path(__file__).resolve().parents[3]
BACKUP = ROOT / "research/skill_updates/2026-10-06/before"
CHANGES = {}


def change(runtime, name, relative, anchor, insertion):
    path = Path("C:/Users/balla") / ("." + runtime) / "skills" / name / relative
    original, old = CHANGES.get(path, (None, None))
    if old is None:
        original = old = path.read_text(encoding="utf-8")
    if old.count(anchor) != 1:
        raise RuntimeError(f"Expected unique anchor: {path}: {anchor!r}")
    new = old.replace(anchor, insertion + anchor, 1)
    CHANGES[path] = (original, new)


def add(runtime, name, relative, contents):
    path = Path("C:/Users/balla") / ("." + runtime) / "skills" / name / relative
    if path.exists():
        raise RuntimeError(f"New reference already exists: {path}")
    CHANGES[path] = ("", contents)


inventory = """# Local recognition and hardware dependency inventories

Use this workflow when repeated SDK/callee identification or port scoping is
costing time. It produces evidence-backed suggestions, not automatic symbol
patches or source promotion. Reuse the project's parsers and decoded assembly;
do not build a second unvalidated DOL/REL decoder merely to index it.

## Known-function recognition

Seed a small local index from named, verified target implementations and
public SDK/runtime/NW4R source with recorded provenance. Record input revision,
module/section identity, function bounds, symbol, reference revision, actual
compiler command when available, and evidence source. Compiler/ABI and library
version context matter; a different game's implementation is a hypothesis.

Use a relocation-aware exact instruction fingerprint as a candidate filter.
Preserve registers, nonrelocated immediates, local branch destinations and
control flow. Only normalize fields identified by a trusted relocation parser;
retain relocation type, location, addend and resolved target separately.
Never strip every number or branch operand. A CFG/approximate fingerprint is
a lower-confidence hint, not identity. Tiny empty methods and repeated wrappers
are ambiguous even when their instruction bytes agree.

Corroborate proposals with callers, referenced data/strings, RTTI/vtable slots,
ABI and field accesses. Record behavioral confidence separately from original
name/signature confidence. Return types are not recoverable from a mangled
name alone. Report ties and insufficient context rather than choosing a name.
Emit a proposed symbols patch separately; applying it follows the project's
ownership rules and subsequent compile/full-module gates.

Suggested recognition record:

| Field | Purpose |
|---|---|
| target_id | Revision plus DOL address, or REL module/section/offset |
| reference_id | Source URL/path and pinned revision/object hash |
| fingerprint_kind | Exact relocation-aware or approximate candidate filter |
| proposed_name/signature | Explicitly unknown where evidence is incomplete |
| confidence_behavior/name | Distinguish behavior from source spelling |
| evidence/conflicts | Caller, data, RTTI/slot and ABI checks; competing matches |

Cache against input binary, symbols/splits, parser version, index provenance
and relevant compiler settings. Return compact summaries to the agent; keep
the full machine evidence locally. Start with the active module and a small
known-function seed, and expand only if the index demonstrably saves work.

## Hardware dependency inventory

Scan decoded executable sections for paired-single arithmetic and psq loads/
stores; GQR accesses; cache/barrier operations; verified MMIO accesses; and
arena/heap consumers with evidenced MEM1/MEM2 assumptions. Record direct OS,
GX, audio, controller and DWC calls as API dependencies. Distinguish direct
hardware access, arithmetic-semantics dependence and replaceable API calls.

Each hit needs target_id, function, operation/API category, evidence location,
confidence, possible false-positive explanation and proposed host interface.
REL locations remain section-relative; a runtime address is unknown until
actual section bases are established. A high-valued literal is not proof of
MMIO or a memory-region assumption. Generic PowerPC decoders may misdecode
paired-single instructions; use confirmed Gekko/Broadway decoding and report
unsupported input explicitly. Strings/data/jump tables are not executable
instructions. Empty output is not evidence of absence if decoding failed.

The inventory scopes a later port; it does not change matching code, heap
sizes, linker placement or compiler flags. Before replacing paired-single
math, test rounding, quantization and exceptional values against a reference;
scalar/vector expressions need not reproduce the console's arithmetic.

## Small tool acceptance checks

Use synthetic fixtures to distinguish relocation-field changes from changed
registers/immediates/local branches, to retain ambiguous repeated matches,
and to reject hardware-looking data or unresolved address claims. Check a few
real known functions and hardware operations privately. Record coverage and
unsupported cases. Failures must not be reported as zero findings or matches.

Raw assembly, proprietary strings/data dumps, objects and derived instruction
indexes stay in the project's private evidence directory, outside shareable
source/skill packages. Generic code, schemas and synthetic fixtures may be
shared after review. Inventory schemas and hashes are not a reason to upload
the indexed game material to decomp.me or another service.
"""

for runtime in ("codex", "claude"):
    change(runtime, "wii-decompile", "SKILL.md", "## 5. Reconstruct and verify incrementally", """## Reuse local analysis before reconstructing

When repeated library/callee identification is expensive, seed a small local
recognition index from verified SDK/runtime/NW4R implementations, strings,
RTTI and caller evidence. Relocation-aware fingerprints propose candidates;
they do not prove names, signatures or source boundaries. Keep raw indexes
private and require contextual checks before a proposed symbol rename.

For port scoping, inventory actual paired-single/GQR, cache/MMIO and OS/GX/
audio/input/network dependencies while analyzing the active module. Separate
confirmed accesses from suspicious constants and memory-region guesses.
Keep this bounded so identification tooling helps the next TU. Continue
matching work without waiting for a complete whole-game platform inventory.

""")
    change(runtime, "wii-decompile", "references/m2af-workbench.md", "## Resume efficiently", """## Established configuration and bounded analysis

Observed local Brawl Rev1 configuration on 2026-10-06: the linker and game
units use GC/3.0a5.2; cflags_fighter uses -O2,s and cflags_rel disables small
data with -sdata 0/-sdata2 0. This is a dated project-specific observation,
not a universal Wii flag recipe. Read configure.py and the actual per-object
compiler command, including library overrides, before use. Keep the verified
settings; do not substitute generic compiler/ABI flags or run broad sweeps.

Inventory all actual modules, including ft_*, st_* and sora_*; vtables/RTTI
can live in .data as well as .rodata. Identify a middleware dependency from
target metadata/calls or authoritative source before treating it as present;
do not infer Havok/hkMemory from a different game's plan. ABI evidence includes
floating returns, hidden aggregate arguments and this adjustments, not just
integer argument registers.

Use existing parsers to produce a small private known-library suggestion
index and hardware/API dependency report for the next candidate. Explicit
checkout routing, confidence/provenance, and reproducible cache keys prevent
stale results. These analysis helpers are optional acceleration; their presence
in a plan does not mean the corresponding CLI command already exists.

BrawlTool variants -f expects an exact target or paired candidate name. Confirm
the name exists and the baseline was compiled; a missing name must not produce
a zero-difference score. Preserve exact original source bytes on restoration.
Function diagnostics remain subordinate to full-REL and 127/127 gates.

""")
    change(runtime, "wii-dol-rel-analyze", "SKILL.md", "## Brawl Rev 1 integration", """## Reusable analysis inventories

For automated known-library suggestions or a platform-dependency map, read
[local inventories](references/local-inventories.md). Start with verified
function seeds and the active modules; preserve revision/address/relocation
provenance, ambiguity and unsupported decoding. Keep raw indexes private.
The reports support naming and port scoping, not automatic symbol mutation,
compiler changes or a source-matching claim.

""")
    add(runtime, "wii-dol-rel-analyze", "references/local-inventories.md", inventory)
    change(runtime, "wii-cpp-layout-recover", "SKILL.md", "## Emit minimal usable declarations", """## Use recognition as corroborating evidence

Search actual relocation-backed data sections, including .data and .rodata,
for vtables/RTTI instead of assuming a fixed section. SDK/NW4R symbols, debug
strings and local fingerprints can suggest classes and callees; corroborate
them with this adjustments, base lists, call slots and field accesses. Identical
tiny methods do not uniquely identify a class. Keep behavior, original spelling
and exact signature confidence separate; a return type is not encoded in every
mangling. Emit proposed renames without silently applying them, and leave
unproven module-local names and middleware identities unresolved.

""")
    change(runtime, "wii-codewarrior-match", "SKILL.md", "## Diagnose before editing", """Read each object's actual compiler command before importing a generic Wii
flag recipe. Library/compiler overrides and REL small-data settings can differ
from DOL settings. Recognition fingerprints and SDK similarities suggest
implementations; verify the actual code/data/relocations through the existing
matching gates. Exact bytes alone do not prove original source spelling.

""")
    change(runtime, "wii-codewarrior-match", "SKILL.md", "## Promote through the existing gates", """When scoring one function, require that the requested target or paired
candidate symbol was found. Missing functions, failed compiles or unsupported
decoding must fail explicitly rather than score zero differences. Restore the
original source bytes, including line endings, after temporary edits. Keep
hardware-dependency inventory changes separate from changes to matching code.

""")

# Validate every edit anchor before writing either runtime.
manifest = []
patch = []
for path, (old, new) in CHANGES.items():
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(new, encoding="utf-8", newline="\n")
    patch.extend(difflib.unified_diff(old.splitlines(True), new.splitlines(True),
                 fromfile=str(path) + ".before", tofile=str(path)))
    manifest.append({"file": str(path), "sha256": hashlib.sha256(path.read_bytes()).hexdigest()})
out = ROOT / "research/skill_updates/2026-10-06"
(out / "skill_changes.patch").write_text("".join(patch), encoding="utf-8")
(out / "changed_manifest.json").write_text(json.dumps(manifest, indent=2) + "\n", encoding="utf-8")
print(f"Updated {len(CHANGES)} Markdown files across both runtime copies.")
