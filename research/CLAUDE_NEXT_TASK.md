# Claude next task — revised strategy, 2026-10-06

Paste the following prompt into Claude. Paths are local; generated target
evidence stays private. Code changes are a next task, not work completed by
this documentation update.

```text
Continue Brawl RSBE01_01 using the revised local-analysis strategy.

Root: C:\Users\balla\Documents\Brawl Decompile
Source checkout: brawl, branch rsbe01_01-support.
Last inspected main: e7def40; recheck live state instead of assuming this hash.
Link's eight commits are already integrated. Five status TUs are source-linked;
SlashEnd and MK HitWait remain parked. Do not replay completed work.

1. Receiver check and skill loading
Read research/PROJECT_STATE.md, research/STRATEGY_UPDATE_2026-10-06.md,
research/codex_parallel/LINK_STATUS.md and research/brawltool/README.md.
Load the installed agent-handoff, wii-decompile, wii-dol-rel-analyze,
wii-cpp-layout-recover and wii-codewarrior-match skills from your runtime.
For analysis automation read wii-dol-rel-analyze/references/local-inventories.md.
Run the actual handoff.py status from research. Respect another agent's live
lease. Claim claude before changes; inspect Git/active processes and preserve
unrelated edits. Use main only while you own its lease.
From research, run brawltool-cli.bat --repo ../brawl build --clean and check;
both must pass127/127 before source/config changes. Last recorded game build
was October3, not a fresh October6 build.

2. One bounded local tooling pass (90 minutes maximum)
Implement minimal READ-ONLY helpers, reusing existing parsers/DTK assembly:
A) Known SDK/runtime/NW4R recognition:20–30 verified seed functions; explicit
repo/revision; relocation-aware exact fingerprints where the parser supports
them; keep registers/nonrelocated immediates/local CFG distinctions; proposals
with provenance, caller/RTTI evidence, separate name/behavior confidence and
ambiguity. No automatic symbols/config edits. Cache by input/config/tool hashes.
B) Hardware/API inventory: initially main.dol, ft_link, ft_fox, ft_wolf;
paired-single/psq, GQR, cache/barriers, OS/GX/audio/input/DWC calls, and evidenced
MMIO/arena consumers. Record DOL address or REL module/section/offset; never
invent runtime bases. Suspicious constants remain unresolved. Use valid
Gekko/Broadway decoding, not generic-PPC misdecodes or data-as-code.
Detailed indexes/target evidence: research/evidence/nonmatching/recognition/
and hardware/. Sanitized hardware summary: codex_parallel/HARDWARE_DEPENDENCIES.md.
Recognition summary: codex_parallel/RECOGNITION_STATUS.md.
Add CLI entrypoints only if the helpers work. Do not invent command names in
docs before implementing them. Use existing local dependencies where practical.
Tests: changed relocation vs changed instruction, ambiguous tiny routines,
data-section false positives, unresolved REL/MMIO addresses, parser failures
and cache invalidation. Private smoke checks on known functions and Link's
paired-single helper. Report coverage honestly; no-hits can be valid.
At the cap, checkpoint partial limitations and return to matching work.

3. ONE next fighter TU: Fox or Wolf
Check current local claims and open upstream PRs before selecting work.
Rank the smallest unsourced status-class candidates in ft_fox and ft_wolf
against fresh config by text size, complete section ownership and unresolved
callees. Pick the smallest clean unclaimed TU and log the exact text/data/
rodata/bss/ctors ranges BEFORE source. The reflector vtable shape previously
broke mk_status_splits.py: manually derive/review it, don't force invalid ranges.
Mirror splits/symbol scaffolding in RSBE01_02, keep units NonMatching and verify
127/127 before writing source. Treat data/RTTI ownership as part of the TU.
Use existing fighter templates and docs: cflags_fighter -O2,s, reference
dynamic_cast, Vec2f::copy, MWCC operand evaluation and weak RTTI ordering.
Reuse/extend shared headers. Unproved module-local/Sora helpers stay extern C.
Use the new reports to support naming; fingerprint hits do not establish a
signature or replace caller/RTTI evidence.

4. Matching gates and bounded effort
Compiler/linker settings come from configure.py and actual per-object commands.
Current fighter pin GC/3.0a5.2, REL -sdata 0/-sdata2 0; no generic flag recipe
or broad sweeps. Shared-header changes require a clean source-cache rebuild.
Loop: errors/diff/variants with exact function names, then review full REL.
Promote only on full-REL byte identity (functions, owned data/BSS/relocations),
MatchingFor+verified_objects, fresh127/127, independent check and postprobe.
Document matching constructs with UB/lifetime/aliasing review and commit that
TU locally. If a register/scheduling near-miss stalls, keep NonMatching, save
best source/diff and park it after bounded effort. Permuter only for an
understood mismatch,30-minute cap, full reproducible private record.
No pushes, game-file edits, target-asm commits or external scratch uploads.
No port/heap/network rewrite during this matching task.

5. Pickup record
Append handoff checkpoints after tool milestones, before long runs, each TU
outcome and immediately if credits run low. Update PROJECT_STATE and
codex_parallel/NEXT_FIGHTER_STATUS.md with candidates/ranges, per-TU outcome,
commit IDs, last fresh checks, evidence, running processes and exact next step.
Keep skill mappings on the board; release the lease at handoff.
Report tooling results, proposed names, function-only matches and source-linked
TUs separately. If tool prerequisites prevent safe output, record the limitation
and continue the selected TU using existing evidence rather than invent results.
```
