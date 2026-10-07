# Brawl strategy update — 2026-10-06

This is the current supplement to IMPLEMENTATION_SPEC.md and the port
roadmap. It incorporates the reviewed Gemini proposal. Its useful extension
is local analysis automation; it does not restart extraction/toolchain setup
or replace the established matching gates. The tools specified below are
**planned for Claude's next task**, not existing BrawlTool capabilities.

## Baseline and corrected assumptions

- Source checkout: brawl, upstream doldecomp/brawl, RSBE01_01. Live Git and
  handoff inspection on October6 found main rsbe01_01-support clean e7def40.
  Last full build verification remains October3:127/127 plus independent
  originals comparison, all five accepted Link probes and Rest Area regression.
  This documentation update did not run a new game build.
- Continue one TU including owned data, BSS, ctor entries and relocations.
  Full-REL byte identity precedes MatchingFor/verified_objects promotion;
  fresh127/127, independent check and post-promotion probe follow it.
- The configured linker/game compiler pin is GC/3.0a5.2; fighter status code
  uses cflags_fighter (-O2,s). RELs disable small data with `-sdata 0` and
  `-sdata2 0`. Other object/library
  settings come from actual compile commands; no generic flag replacement.
- Catalog all126 RELs, not only sora_*. Fighter/stage modules use ft_*/st_*.
  Vtables and RTTI can occupy .data as well as .rodata. Preserve correct
  revision and DOL/REL address distinctions; RAM capacity alone does not
  establish section placement or a fighter limit.
- Havok/hkMemory and proposed sqAdventure class names are unverified claims
  from the supplied plan. Target calls/RTTI or an authoritative reference must
  establish any middleware/subsystem name before it enters declarations.
- ABI analysis includes integer/FP returns, hidden aggregate parameters and
  this adjustments; a generic register list is not a complete ABI description.
- Original PowerPC fallback objects do not become native/WebAssembly code.
  Keep a reference matching product and a separately tested host product.

## Track A — local known-function recognition

Goal: reduce repeated agent work naming SDK/runtime/NW4R callees and recovering
their interfaces. Reuse existing parsers/DTK-decoded assembly and current
CALLEE_NAMING.md/private inventories. Start with20–30 verified named functions
and the next candidate's modules. Public reference source must be pinned;
do not fetch additional game images.

Implement a small read-only helper in research/brawltool or its tools folder,
with explicit --repo/--version/--output. Recognition should emit JSON/CSV
suggestions and a concise human summary; it must not change symbols/config.
An optional proposed patch is a separate artifact requiring reviewed evidence.
Reusing an existing helper is preferable to adding an independent ELF/REL parser.

Minimum record: input/revision and module identity; function section/bounds;
known reference name and provenance; relocation-aware fingerprint kind;
proposed name/signature; behavior/name confidence; supporting callers, data,
RTTI/slots and conflicts. Return types and exact source spellings remain unknown
when context cannot prove them. Tiny duplicate functions yield ambiguous results.

Fingerprint only decoded executable instructions. Normalize only relocation
fields reported by a trusted parser; retain relocation metadata separately.
Preserve registers, other immediates and local CFG/branch destinations. Exact
fingerprints find candidates; approximate CFG matches are lower-confidence
hints. Neither establishes equivalence or warrants automatic symbol renaming.

Cache keys include binary SHA256, symbol/split metadata, parser/index version,
reference provenance and relevant compiler settings. Produce compact counts and
top candidates for the agent instead of pasting whole disassembly into context.
Store raw instruction indexes/dumps and game-derived detailed records only in
research/evidence/nonmatching/recognition/. No external scratch uploads.

## Track B — hardware and API dependency inventory

Goal: turn our existing port-risk list into concrete function locations and
dependency edges without changing matching code. Initial scan: main.dol,
ft_link, ft_fox and ft_wolf, using existing decoded assembly. Report what was
actually covered and what could not be decoded/resolved; do not imply all126
RELs were scanned. Expand later when useful.

| Category | Evidence required | Future use |
|---|---|---|
| Paired-single arithmetic / psq access | Valid executable instruction and function ownership | Console math/quantization semantics |
| GQR access | Confirmed special-register decoding | Quantization state dependency |
| Cache/barrier operations | Confirmed instruction or named API call | Host synchronization/cache interface |
| MMIO | Verified hardware range plus address/data-flow evidence | Hardware backend replacement |
| MEM1/MEM2 heaps/arenas | Arena/allocator provenance and actual consumers | Host allocation/lifetime interface |
| OS/GX/audio/input/DWC APIs | Resolved import/direct call or corroborated dispatch | Platform interface dependency |

Each record: revision; DOL address or REL module/section/offset; function;
category; evidence location; direct access versus API wrapper; confidence;
unresolved/false-positive notes; suggested host interface. For RELs, runtime
address remains unknown unless section bases are known. A high-valued immediate
or suggestive function name alone is insufficient hardware evidence. Possible
MMIO/arena candidates can remain unresolved rather than gaining invented proof.

Use Gekko/Broadway decoding. Generic objdump can misread paired-single bytes;
never scan data/string/jump-table sections as instructions. Do not infer that
a dependency is absent from a failed/unsupported decoder's empty output.
Detailed evidence stays under research/evidence/nonmatching/hardware/;
write only a reviewed summary to research/codex_parallel/HARDWARE_DEPENDENCIES.md.

This track scopes later port experiments. It does not replace paired-single
math, resize heaps, alter linker placement or implement browser netplay now.
Before a later math replacement, compare rounding/quantization/exceptional
values against the reference and assess replay/network determinism.

## Bounded implementation and validation

Claude's first tooling pass is capped at90 minutes. Implement the smallest
useful read-only version, using existing standard-library/local dependencies.
If relocation masks/address-flow parsing is unavailable, report that coverage
as unsupported and retain exact unnormalized hashes/API evidence rather than
silently approximating identity. Add BrawlTool subcommands only after the
helpers work; inspect current CLI help, do not document nonexistent commands.

Meaningful synthetic tests cover:

1. Allowed relocation-field changes versus changed register/immediate/local
   branch instructions; preserve relocation semantics and report ambiguities.
2. Tiny duplicate functions do not receive unique identities automatically.
3. Hardware-looking words in .data are not counted as executable operations.
4. REL locations do not fabricate runtime bases; unresolved MMIO stays uncertain.
5. Wrong revision, missing inputs/decoder errors and stale cache keys cannot
   produce a false match or a misleading successful empty report.

Run small private real-input smoke checks against known named functions and
Link's known paired-single helper. Record input hashes, coverage and results.
Default outputs go under private evidence. Generic schemas, synthetic fixtures
and source-only helper code contain no target disassembly/binary payloads.

At the time cap, save a usable result or a precise limitation and return to
one TU. A successful no-candidate report is valid; there is no fabricated
minimum hit count. Avoid turning automation into a prerequisite for progress.

## Next matching work

Receiver checks current handoff/claims and reruns baseline build/check. Compare
Fox and Wolf status-class candidates using current RTTI, function/data ownership,
text size and unresolved callees. Their reflector vtable shapes previously
failed the split generator; manually review those boundaries, do not bypass
WARNs or force overlapping splits. Pick the smallest clean unclaimed TU and
log exact section ranges before writing code. Mirror valid scaffolding in rev2,
but assert source matching only for RSBE01_01.

Use the recognition/dependency reports as contextual evidence, then the proven
fighter recipe and per-TU gates. Existing small matching fighter status sources
are templates. Keep unnamed module/Sora helpers extern C until evidence proves
a name. If a TU stalls on register/scheduling-only differences, park it
NonMatching with the best source/diff after a bounded effort. No flag sweeps;
an understood permuter run needs a30-minute cap and full local reproduction.

Link's accepted five TUs and the combined Final classes are already integrated;
do not repeat them. SlashEnd and MK HitWait remain parked. They get another
attempt only when there is a new specific hypothesis, not merely because new
index tooling exists. See CLAUDE_NEXT_TASK.md for the executable handoff.

## Reporting and ownership

Use agent-handoff for status, claim, checkpoints and release; preserve append-only
journal history. Update PROJECT_STATE and the per-fighter status file after
milestones. Distinguish proposed identifications, function diagnostics,
source-linked TUs and full binary verification. Record tool coverage/time
separately from source progress. Local commits only; no pushes/original edits.

Updated skill guidance is installed identically for Codex and Claude in
wii-decompile, wii-dol-rel-analyze, wii-cpp-layout-recover and
wii-codewarrior-match. Automation guidance is proposed strategy; the existing
matching/ownership protocols remain exercised workflows.
