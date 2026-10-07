# Handoff board — Brawl RSBE01_01
<!-- handoff v1. LIVE STATE ONLY: rewrite in place, keep under ~60 lines.
     History goes in HANDOFF_LOG.md. Machine fields above the first ## are managed by handoff.py. -->

owner: none
task: -
lease_until: -
repo: ../brawl
verify: cd ../brawl; ../.venv/Scripts/python.exe configure.py --version RSBE01_01; Remove-Item -LiteralPath build/RSBE01_01/ok -ErrorAction SilentlyContinue; ../.venv/Scripts/ninja.exe
verified: 3c7e4ab · OK: 127/127 with mo_fighter/ft_donkey/ft_donkey_status_uniq_process_special_lw_loop promoted · 2026-10-07T02:27-03:00
head: 9ae8a81 (rsbe01_01-support) clean
updated: 2026-10-07T02:54-03:00 · claude

resources: -

## Now
- Main rsbe01_01-support clean at 9ae8a81; everything committed locally, nothing pushed.
- Today: Claude batch 14 SOURCE-LINKED (Wario 3, Donkey 8, G&W 3) + 2 parked; Codex batch 6 SOURCE-LINKED (R.O.B. 2, Jigglypuff 1, Yoshi 3) integrated and re-verified (build --clean 127/127, independent check, 9 full-REL probes).
- Removed all integrated Codex worktrees (brawl-codex8..14) and codex/* branches; remaining branches: main, port/upstream-prs, rsbe01_01-support. New Codex work needs a fresh worktree.
- No running processes; no active leases.

## Next
- Tomorrow: choose fighters per agent; see board Next.

## Traps
- Fighter units owning shared weak RTTI: emission = reverse class-declaration order; include per-class ft_kinetic_energy_*.h headers in the needed order (see special_s). Name shared RTTI labels (__RTTI__...) so emitted copies dedupe.
- Since c472821 Stage::getZoneLightSetIndex takes Vec3f* (include/st/stage.h); sora_melee symbol renamed. Branches built before that must be rebuilt after cherry-pick.
- One TU including data, full source REL probe then MatchingFor/allowlist and fresh 127/127.
- Never push/upload; originals unchanged; target asm only evidence/nonmatching.
- No flag sweeps; bounded permuter for understood near-misses only.
- New shadowing headers: clear build/RSBE01_01/src (depfiles miss new files) and rebuild all before trusting 127/127.
- Every grMadein stage body builds a {0xFF,0},{0xFF,1} static pair before class info: reuse stMadeinStaticPair in include/st/st_madein_static_pair.h.
- MWCC: zero-initialised statics go to .bss unless #pragma explicit_zero_data; local aggregate templates go to .rodata; file-scope statics keep copy-before-store order.
- Dxgarden B90 is an unreachable epilogue label in B08; 4 bytes of rodata padding come from linker.
- Use probe_source_rel.py to compile before source probing; no stale object acceptance.
- Variants -f is exact: missing names fail, source bytes restore. WholeREL remains acceptance.
- Preserve all journal history; report source-linked separately from function-only wins.
- dtk keeps outputs of old split layouts in build/<module>/asm even after build --clean: duplicate decodes of one address. brawltool.analysis dedupes (newest file wins); don't trust raw grep counts there.
- Check the result of handoff.py claim before running git commands in the same step (a refused claim once let a cherry-pick start; aborted).
- Calibrate module vtable slots by compiling candidate calls; header line order is not vtable order (soModelModuleImpl).
- One __sinit per TU: a status class registered by the fighter's main __sinit is part of the main TU, not a status TU (Fox/Wolf).

## Pointers
- BrawlTool: research/brawltool/README.md (use `brawltool-cli.bat build|check|diff|probe|promote|integrate|cleanup`).
- Status page research/status/brawl_status.html; regenerate with claude_tools/mk_status_page.py after each promotion/integration.
- PROJECT_STATE.md, codex_parallel/LINK_STATUS.md, FIGHTERS_STATUS.md, MK_FINALS_STATUS.md; latest journal.
- evidence/nonmatching/heal/, dxgarden/, dxyorster/ (private evidence).
- ../brawl/docs/RSBE01_01.md (matching/UB/lifetime details); config/RSBE01_01/verified_objects.txt.
- STRATEGY_UPDATE_2026-10-06.md and CLAUDE_NEXT_TASK.md; skill_updates/2026-10-06/validation.json records documentation checks, not a game build.

## Skills
- Matching workflow -> wii-decompile | used: gates/ownership | source: installed local Wii bundle | Claude: C:/Users/balla/.claude/skills/wii-decompile/SKILL.md | Codex: C:/Users/balla/.codex/skills/wii-decompile/SKILL.md
- Callee/platform analysis -> wii-dol-rel-analyze | used: references/local-inventories.md drove analysis.py design (exact reloc-aware fingerprints, no runtime bases, decode-failure != absence) | source: installed local Wii bundle | Claude: C:/Users/balla/.claude/skills/wii-dol-rel-analyze/SKILL.md | Codex: C:/Users/balla/.codex/skills/wii-dol-rel-analyze/SKILL.md
- RTTI/signatures/TU structure -> wii-cpp-layout-recover | used: evidence table + calibration compiles (Zelda/MK finals); __sinit-ownership reasoning for Fox/Wolf | source: installed local Wii bundle | Claude: C:/Users/balla/.claude/skills/wii-cpp-layout-recover/SKILL.md | Codex: C:/Users/balla/.codex/skills/wii-cpp-layout-recover/SKILL.md
- Compilation/diffs -> wii-codewarrior-match | used: exact-symbol diff + full-REL gates | source: installed local Wii bundle | Claude: C:/Users/balla/.claude/skills/wii-codewarrior-match/SKILL.md | Codex: C:/Users/balla/.codex/skills/wii-codewarrior-match/SKILL.md
