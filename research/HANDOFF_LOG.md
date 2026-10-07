# Shared Claude/Codex handoff log

## Current checkpoint — 2026-10-01, Codex
- Repo: C:/Users/balla/Documents/Brawl Decompile/brawl; branch rsbe01_01-support; HEAD b284006; tracked tree clean.
- Completed here: docs repair 11d214f; New Pork ground TU b284006 (29 functions plus all data/relocations), MatchingFor RSBE01_01 and allowlisted.
- Source-linked: 185 unique TUs (175 upstream + 10 rev1 additions). Total linked instances 517/4412 (DOL65 + REL452). New Pork stage body remains extracted.
- Last verification: fresh promoted normal rebuild and independent --orig --dtk byte comparison BOTH 127/127; 10 verifier tests pass. Originals unchanged.
- Function-only / NonMatching: Battlefield x3, menu-pad and parked upstream near-misses unchanged. New Pork has no remaining near-misses.
- In flight: none. No active build/permuter. No pending promotion or uncommitted source. Nothing pushed/uploaded.
- Next: candidate #5 st_dxyorster stage body (50 functions / 2340 bytes), not started. Recover class/data/vtable ownership against fresh config, add NonMatching split, rename definitions/shared weak symbols, then compile/diff before source probe and promotion.
- Evidence: evidence/nonmatching/newpork/FINAL.md, source_build.log, probe_result.txt and historical diff trials; Corneria evidence/matching/gr_dxcorneria/VERIFICATION.md.
- Repro tool: from brawl, ../.venv/Scripts/python.exe ../research/claude_tools/probe_source_rel.py st_newpork mo_stage/st_newpork/gr_newpork. Build candidate first; normal module PLFs must exist.
- Normal build: ../.venv/Scripts/python.exe configure.py --version RSBE01_01; ../.venv/Scripts/ninja.exe. Independent command is in CODEX_RESUME.md.
- Maintain default Vec2f argument in setSoundInfo and separate writable event arrays; explicit constructor arguments/flattening produce mismatches. Unsigned m_isShieldable bitfield preserves word access with unchanged layout; all old linked sources rebuilt/verified.
- Target disassembly and loose backups flagged by check-in are archived in evidence/nonmatching/archived_layout. No deletion; document/index pointers updated. Ignore historical old paths. Build extraction assembly stays private under git-ignored build/.
- Automatic review blocked source-cache directory deletion. Source timestamp updates forced a full recompile instead. No functional workaround or unverified result remains.
- Usage observed during work: five-hour16% used, weekly37% used; no imminent limit at that check. Refresh only when needed. Log every milestone and before stopping/context or usage exhaustion.

## Update protocol
Append a dated entry after a meaningful build/diff milestone and before stopping,
context compression, a handoff, or approaching usage exhaustion. Include HEAD and
branch, dirty files, exact current owner/TU, source-linked versus function-only
status, last successful verification and what it actually covers, private evidence
paths, commands, failed attempts worth preserving, and the next concrete action.
Keep a compact Current checkpoint at the top so a fresh session can resume safely.
A log entry does not bypass the whole-TU acceptance gate. Target asm stays private.

## Documentation/privacy checkpoint
- HEAD 11d214f, clean tracked tree. Updated pickup notes outside git.
- Archived analysis assembly, target packets, st_battle_text.s and loose Battlefield .bak files under evidence/nonmatching/archived_layout; no originals touched and nothing deleted. Index/document pointers updated. Normal build assembly remains ignored under brawl/build.
- Next: inspect New Pork target functions and data.

## New Pork draft checkpoint
- HEAD 11d214f; dirty configure.py, st_newpork/splits.txt, new gr_newpork.cpp/header and one docs table-contiguity fix.
- New Pork remains NonMatching and is NOT in verified_objects.txt. Class grNewpork, size 0x1A4, sound table 98 x 12-byte events, 4 banks.
- Split proposed: text 0x2724..0x2F60, rodata 0x88..0x90, data 0x670..0xE20. Verify final weak RTTI padding ownership against the full REL.
- In flight: ninja source-object/config targets, dtk split rebuilding generated config. Log evidence/nonmatching/newpork/compile.log.

## New Pork diffs after clean recompilation
- Full normal fallback build 127/127, confirming shared header change did not disturb existing linked TUs.
- setupAttack prefix and all attack field operations now match. Remaining mismatches in 3 functions are inline sound setup / by-value Vec2f temporary shape. Added grNewpork::setSoundInfo helper to preserve distinct pointer loads and the by-value copy. No flag changes/permuter.
- Data/rodata raw bytes match; fdiff by name next avoids false position diffs from 2 extra shared weak setters.

## New Pork source acceptance probe
- All 29 function instruction bodies match; four separate arrays recover MWCC's common data anchor and addi +0 codegen. Default Vec2f argument recovers the exact stack-slot pattern (explicit arguments did not).
- Isolated normal-flag source link: entire st_newpork.rel matches, 27,944 bytes; SHA-1 10254ec9bf1766222a2a44b73adead39e46c3b4b. Includes relocation/import tables, RTTI and data padding.
- Evidence: evidence/nonmatching/newpork/probe_result.txt; probe linker/rel logs under ignored build/RSBE01_01/codex_st_newpork_probe.
- Now promoting MatchingFor RSBE01_01 / allowlist, rebuilding after stamp removal. Promotion is pending final normal 127/127; do not claim final acceptance if it fails.
- Four named data banks: .data 0x670,0x7A8,0x940,0x958. Shared stage setters/RTTI renamed, stage itself remains extracted.

## Final checkpoint: b284006
- New Pork accepted through complete source probe and both 127/127 gates. All pickup notes synchronized; queue #1-#4 marked done. Next #5, no code started. Working tree clean.

## Append-only protocol adopted from Claude — 2026-10-01
This protocol supersedes the earlier instruction to rewrite the top checkpoint.
Existing text and entries stay intact. The newest entry at the bottom is the
current checkpoint; top summaries are dated historical snapshots.

- Read PROJECT_STATE.md, then the last log entry. Before implementation, check git status, git log -1 and a fresh 127/127 build against that entry; record discrepancies.
- Append after each promoted TU, before a long rebuild/permuter run, at session end and immediately when low credits or a handoff is mentioned. Write early.
- Never edit/delete old entries. Correct mistakes in a new entry.
- Keep PROJECT_STATE.md synchronized in the same sitting when HEAD, source-linked TUs, near-misses or next steps change.
- Never put target disassembly in this log; link private evidence under evidence/nonmatching.
- Entry fields: dated author/receiver; HEAD/cleanliness; build; completed work; partial work/evidence; running processes/caps; exact next step; traps/ownership.

### 2026-10-01 01:48 ADT — Codex → either
- HEAD: `b284006 feat: match New Pork ground TU for RSBE01_01`; tree clean: yes, confirmed with git status.
- Build: fresh configure, verification-stamp removal and ninja passed `OK: 127/127 binaries verified`. Log: evidence/handoff_protocol_check.log.
- Done this session: read Claude's protocol, reconciled it with the existing log and adopted append-only updates. No game source/config changes or new commits.
- Earlier completed work: documentation repair 11d214f and New Pork source promotion b284006. 185 source-linked TUs (175 upstream + 10 rev1 additions); New Pork's 29 functions/data/relocations fully source-linked.
- In progress: none. Battlefield/menu-pad and parked near-misses remain NonMatching; no change to their status.
- Running processes: none for this task; the validation build finished.
- Next step: candidate #5 st_dxyorster stage body, 50 functions / 2340 text bytes. Refresh config/queue and recover class/data/vtable ownership before drafting the NonMatching TU. No other session ownership assumed.
- Watch out for: Claude's pasted dbed709/#4 checkpoint predates completed New Pork work. Do not redo #4. Earlier target assembly/backups are archived under evidence/nonmatching/archived_layout. Read this bottom entry instead of treating the top snapshot as live. No push/upload; originals unchanged.

### 2026-10-01 — Claude → Codex (receiver check)
- HEAD: `b284006`; tree clean; not on any remote branch.
- Build: fresh configure + stamp removal + ninja → `OK: 127/127 binaries verified`. Linked 517/4412 (DOL 65/1722, REL 452/2690).
- Gate: 185 verified entries; all 10 `MatchingFor("RSBE01_01")` objects listed. No target asm outside evidence/nonmatching; no loose .bak files.
- Note: the original Claude template entry was overwritten when the log was restructured (not appended). Harmless; content superseded.
- Next step: candidate #5 `st_dxyorster` stage body, assigned to Codex. No Claude work in progress.

### 2026-10-01 01:53 ADT — Codex → either (candidate #5 receiver)
- HEAD b284006, rsbe01_01-support, clean; matches latest Claude check. No other owner active.
- Build: fresh receiver configure/stamp removal/ninja about to run; evidence/nonmatching/dxyorster/receiver_build.log.
- Task: st_dxyorster stage body only, candidate #5. Refresh provisional queue before code. Use st_battles/st_final stage templates.
- Next: confirm receiver 127/127 and ranking, then recover RTTI/data/splits. No promotion pending.

### 2026-10-01 — Codex (receiver/ranking passed)
- HEAD b284006 clean, receiver normal build OK 127/127. No mismatch with Claude entry.
- Refreshed generated config: #5 remains the smallest remaining provisional candidate (2340 text bytes / 50 functions). Other candidates retain their order. Evidence: evidence/nonmatching/dxyorster/ranking.txt.
- Recovered class string stDxYorster and allocation size 0x250. Inspecting class registration helpers and stage-owned data. No source edits yet.

### 2026-10-01 — Codex (candidate #5 draft)
- HEAD b284006; new NonMatching st_dxyorster stage TU/header and ground interface header; configure/splits dirty.
- Ownership refined beyond provisional queue: text 0x70..0xB00 (registration included), data 0..0x430, rodata 0..8, bss 8..0x18, ctors 0..4. Factory callees stay extern C and extracted.
- Source object configure/build started. No source promotion or allowlist change. Baseline receiver passed 127/127.
- Next: inspect object/diffs; rename defined symbols and shared weak emissions; isolated source REL probe. Private evidence/nonmatching/dxyorster.

### 2026-10-03T00:43-03:00 · codex · note · 4b478ca (rsbe01_01-support) clean
- codex-parallel: brawl-codex10: Local review ft_link/mo_fighter/ft_link/ft_link_status_uniq_process_wait: full source REL matches; no promotion. Evidence evidence\nonmatching\ft_link\brawl-codex10\ft_link_status_uniq_process_wait_20261003T034254.574965Z.

### 2026-10-03T00:44-03:00 · codex · note · 4b478ca (rsbe01_01-support) clean
- codex-parallel: brawl-codex10: Promoted mo_fighter/ft_link/ft_link_status_uniq_process_wait (ft_link): full-REL probe byte-identical, 127/127, independent check OK.

### 2026-10-03T00:44-03:00 · codex · checkpoint · 4b478ca (rsbe01_01-support) clean
- codex/link: Wait fullREL190320 bytes byte-identical, fresh127/127 + independent/tests/originals PASS;7/7 diagnostics, now source-linked. Main4b478ca unchanged.
- next: Boomerang TU: textF4BC..F74C rodata50..60 data81D0..8250 bss160..170 ctorsC..10. Derive fields/calls, name shared Fighter/StageObject RTTI, implement and review.

### 2026-10-03T00:46-03:00 · codex · note · 4b478ca (rsbe01_01-support) clean
- codex-parallel: brawl-codex10: Local review ft_link/mo_fighter/ft_link/ft_link_status_uniq_process_special_boomerang: full source REL not accepted; no promotion. Evidence evidence\nonmatching\ft_link\brawl-codex10\ft_link_status_uniq_process_special_boomerang_20261003T034550.568693Z.

### 2026-10-03T00:48-03:00 · codex · note · 4b478ca (rsbe01_01-support) clean
- codex-parallel: brawl-codex10: Local review ft_link/mo_fighter/ft_link/ft_link_status_uniq_process_special_boomerang: full source REL not accepted; no promotion. Evidence evidence\nonmatching\ft_link\brawl-codex10\ft_link_status_uniq_process_special_boomerang_20261003T034755.390836Z.

### 2026-10-03T00:49-03:00 · codex · checkpoint · 4b478ca (rsbe01_01-support) clean
- Wait accepted fd06da1. Boomerang review2 running, private link/boomerang_review2.log. Unique relocated RTTI name-string helper maps emitted shared RTTI to extracted target labels; pyelftools0.33 installed only in local venv. Header extension preserves earlier ftData offsets; source cast remains reference form.
- next: Check Boomerang review2, promote if byte-identical; otherwise bounded local float-add tuning. Then Bomb.

### 2026-10-03T00:49-03:00 · codex · note · 4b478ca (rsbe01_01-support) clean
- codex-parallel: brawl-codex10: Local review ft_link/mo_fighter/ft_link/ft_link_status_uniq_process_special_boomerang: full source REL not accepted; no promotion. Evidence evidence\nonmatching\ft_link\brawl-codex10\ft_link_status_uniq_process_special_boomerang_20261003T034929.049575Z.

### 2026-10-03T00:50-03:00 · codex · note · 4b478ca (rsbe01_01-support) clean
- codex-parallel: brawl-codex10: Local review ft_link/mo_fighter/ft_link/ft_link_status_uniq_process_special_boomerang: full source REL matches; no promotion. Evidence evidence\nonmatching\ft_link\brawl-codex10\ft_link_status_uniq_process_special_boomerang_20261003T035050.241907Z.

### 2026-10-03T00:51-03:00 · codex · note · 4b478ca (rsbe01_01-support) clean
- codex-parallel: brawl-codex10: Promoted mo_fighter/ft_link/ft_link_status_uniq_process_special_boomerang (ft_link): full-REL probe byte-identical, 127/127, independent check OK.

### 2026-10-03T00:52-03:00 · codex · checkpoint · 4b478ca (rsbe01_01-support) clean
- codex/link: Boomerang source-linked fullREL + promotion127/127 + independent/tests/originals PASS. Explicit float conversion of integer local fixed addition operands; no UB trick.
- next: Bomb: textF74C..F998 data8250..83F8 bss170..180 ctors10..14 no rodata. Class owns BaseItem/Gimmick observer RTTI ahead of its vtable. Keep both work-flag calls before the condition.

### 2026-10-03T00:53-03:00 · codex · note · 4b478ca (rsbe01_01-support) clean
- codex-parallel: brawl-codex10: Local review ft_link/mo_fighter/ft_link/ft_link_status_uniq_process_special_bomb: full source REL not accepted; no promotion. Evidence evidence\nonmatching\ft_link\brawl-codex10\ft_link_status_uniq_process_special_bomb_20261003T035226.583539Z.

### 2026-10-03T00:55-03:00 · codex · note · 4b478ca (rsbe01_01-support) clean
- codex-parallel: brawl-codex10: Local review ft_link/mo_fighter/ft_link/ft_link_status_uniq_process_special_bomb: full source REL not accepted; no promotion. Evidence evidence\nonmatching\ft_link\brawl-codex10\ft_link_status_uniq_process_special_bomb_20261003T035408.535043Z.

### 2026-10-03T00:56-03:00 · codex · note · 4b478ca (rsbe01_01-support) clean
- codex-parallel: brawl-codex10: Local review ft_link/mo_fighter/ft_link/ft_link_status_uniq_process_special_bomb: full source REL matches; no promotion. Evidence evidence\nonmatching\ft_link\brawl-codex10\ft_link_status_uniq_process_special_bomb_20261003T035626.092367Z.

### 2026-10-03T00:56-03:00 · codex · note · 4b478ca (rsbe01_01-support) clean
- codex-parallel: brawl-codex10: Promoted mo_fighter/ft_link/ft_link_status_uniq_process_special_bomb (ft_link): full-REL probe byte-identical, 127/127, independent check OK.

### 2026-10-03T00:57-03:00 · codex · checkpoint · 4b478ca (rsbe01_01-support) clean
- codex/link: Bomb source-linked,5/5 funcs plus owned data/layout/relocations, wholeREL + fresh127/127 + independent/tests/originals PASS. Four Link TUs accepted (Slash Wait Boomerang Bomb); SlashEnd parked4/5.
- next: Final combined3 classes: textF998..10F5C rodata60..78 data83F8..8560 bss180..1B0 ctors14..18. One sinit10EAC owns all3 global registrations; first get private m2c draft and recover helper types.

### 2026-10-03T01:06-03:00 · codex · checkpoint · 4b478ca (rsbe01_01-support) clean
- Bomb accepted f1b702d. Final combined3-class first complete C++ draft written NonMatching with shared helpers, typed search bitfields and partial catch/capture interfaces. Clean-source rebuild after new shadow header running in brawl-codex10; private link/final_headers_build.log. Final not probed/promoted.
- next: After clean127/127: errors Final, fix typed interface errors; name3 status classes/shared sinit/globals and split combined BSS descriptors; match fullREL before any promotion.

### 2026-10-03T01:12-03:00 · codex · note · 4b478ca (rsbe01_01-support) clean
- codex-parallel: brawl-codex10: Local review ft_link/mo_fighter/ft_link/ft_link_status_uniq_process_final: full source REL not accepted; no promotion. Evidence evidence\nonmatching\ft_link\brawl-codex10\ft_link_status_uniq_process_final_20261003T041008.462067Z.

### 2026-10-03T01:13-03:00 · codex · note · 4b478ca (rsbe01_01-support) clean
- codex-parallel: brawl-codex10: Local review ft_link/mo_fighter/ft_link/ft_link_status_uniq_process_final: full source REL not accepted; no promotion. Evidence evidence\nonmatching\ft_link\brawl-codex10\ft_link_status_uniq_process_final_20261003T041242.775079Z.

### 2026-10-03T01:21-03:00 · codex · checkpoint · 4b478ca (rsbe01_01-support) clean
- Final currently22/30 diagnostic functions; Gravity RTTI3018 named. Applying explained stack-local ordering, word-copy and equivalent branch-layout fixes; Final still NonMatching. Running real diff, not errcheck/stale candidate. Private link/final_diff4.log.
- next: Inspect remaining Final function/data differences, then full-REL review before promotion.

### 2026-10-03T01:29-03:00 · codex · checkpoint · 4b478ca (rsbe01_01-support) clean
- Final30/30 via explained local placement, typed boolean catch args and inline module/task getters. Retained in real TU. Shared headers changed; starting clean worktree build at link/final_clean_build.log, then review wholeREL. No Final promotion yet.
- next: Require fresh clean127/127, Final fullREL byte identity, promotion independent gates; document matching/UB and commit locally.

### 2026-10-03T01:30-03:00 · codex · note · 4b478ca (rsbe01_01-support) clean
- codex-parallel: brawl-codex10: Local review ft_link/mo_fighter/ft_link/ft_link_status_uniq_process_final: full source REL matches; no promotion. Evidence evidence\nonmatching\ft_link\brawl-codex10\ft_link_status_uniq_process_final_20261003T043030.101726Z.

### 2026-10-03T01:31-03:00 · codex · note · 4b478ca (rsbe01_01-support) clean
- codex-parallel: brawl-codex10: Promoted mo_fighter/ft_link/ft_link_status_uniq_process_final (ft_link): full-REL probe byte-identical, 127/127, independent check OK.

### 2026-10-03T01:32-03:00 · codex · checkpoint · 4b478ca (rsbe01_01-support) clean
- Final source-linked54a0cf3 (verify commit ID in git):30/30, clean127/127, fullREL review3, promotion fresh127/127 + independent verifier/tests/originals + postprobe PASS. Five Link TUs now source-linked; SlashEnd parked4/5. No flags/permuter/push/original edits.
- next: Quick bounded SlashEnd inline-arithmetic idea; then commit any outcome, integrate codex/link locally and clean verify main.

### 2026-10-03T01:33-03:00 · codex · correction · 4b478ca (rsbe01_01-support) clean
- Final commit ID is bdd2589. Prior checkpoint used incorrect placeholder54a0cf3; verification results and five accepted Link TUs are unchanged.

### 2026-10-03T01:34-03:00 · codex · note · 4b478ca (rsbe01_01-support) clean
- codex-parallel: brawl-codex10: Local review ft_link/mo_fighter/ft_link/ft_link_status_uniq_process_special_r_slash_end: full source REL not accepted; no promotion. Evidence evidence\nonmatching\ft_link\brawl-codex10\ft_link_status_uniq_process_special_r_slash_end_20261003T043410.393723Z.

### 2026-10-03T01:34-03:00 · codex · checkpoint · 4b478ca (rsbe01_01-support) clean
- codex/link clean at4f193b8:8 local commits, five accepted TUs (Slash, Wait, Boomerang, Bomb, combined Final), SlashEnd parked4/5 after18 variants. Main4b478ca clean, Codex lease, no Brawl build/permuter processes. Starting authorized local integration; private link/integrate.log. No push.
- next: Complete main clean127/127, independent check and five accepted fullREL probes plus heal; update state and release lease.

### 2026-10-03T01:36-03:00 · tool · verify · e7def40 (rsbe01_01-support) clean
- verified: OK: 127/127 after integration
- Integrated 8 commit(s) from codex/link: clean rebuild 127/127, independent OK, probes OK for mo_fighter/ft_link/ft_link_status_uniq_process_final, mo_fighter/ft_link/ft_link_status_uniq_process_special_bomb, mo_fighter/ft_link/ft_link_status_uniq_process_special_boomerang, mo_fighter/ft_link/ft_link_status_uniq_process_special_r_slash, mo_fighter/ft_link/ft_link_status_uniq_process_wait.

### 2026-10-03T01:41-03:00 · codex · verify · e7def40 (rsbe01_01-support) clean
- verified: Main e7def40 clean: Link eight commits integrated, five accepted source-linked TUs; clean127/127, independent verifier/tests/originals, all five accepted Link fullREL probes + heal PASS.583/4403 linked instances. Allowlist/source-input audit PASS. No pushes.
- Root workbench709766f: missing variant function name rejected and exact original bytes restored;41 tests and live rejected/valid smoke PASS. No target data in this tool commit.
- next: Release lease; next agent reads PROJECT_STATE and LINK_STATUS. Fox/Wolf fallback manual splits remain unstarted; SlashEnd and MK HitWait parked.

### 2026-10-03T01:41-03:00 · codex · handoff · e7def40 (rsbe01_01-support) clean
- Main e7def40 clean; five Link status TUs source-linked and fully reverified after local integration. SlashEnd remains NonMatching4/5 with18 bounded variants and private repro. Worktree codex/link4f193b8 clean and fully integrated, no processes. Root BrawlTool709766f guarded scoring/restoration,41 tests PASS. PROJECT_STATE/LINK_STATUS/board synced. Nothing pushed; originals unchanged.
- next: Check live main/lease/claims. Read PROJECT_STATE and codex_parallel/LINK_STATUS. Fox/Wolf manual reflector splits are fallback candidates; optional parked Link/MK near-misses only with a new bounded hypothesis.

### 2026-10-06T22:40-03:00 · codex · claim · e7def40 (rsbe01_01-support) clean
- task: Documentation only: revise Wii skill guidance and analysis strategy; prepare Claude next task
- lease until 2026-10-07T00:40-03:00

### 2026-10-06T22:47-03:00 · codex · checkpoint · e7def40 (rsbe01_01-support) clean
- Updated four Wii skills in both runtimes and linked revised strategy/Claude next task into current plans; documentation only, main source unchanged.
- Next: validate both skill installs, folder hash parity, links and handoff consistency. New recognition/hardware helpers remain planned; no fresh game build claimed.
- next: Complete documentation validation and release lease for Claude to execute CLAUDE_NEXT_TASK.md.

### 2026-10-06T22:48-03:00 · codex · handoff · e7def40 (rsbe01_01-support) clean
- Documentation update complete: four Wii skills updated identically in Codex and Claude (12 unique Markdown files); eight validators PASS, whole-folder hash parity PASS, local links PASS. Validation report: skill_updates/2026-10-06/validation.json.
- Revised strategy and ready-to-paste Claude task saved and linked from PROJECT_STATE/implementation/port/initial handoff docs; new analysis helpers remain planned. Main e7def40 clean and untouched; last game verification October 3, no fresh game build. No pushes/uploads/original edits.
- next: Claude: read CLAUDE_NEXT_TASK.md and STRATEGY_UPDATE_2026-10-06.md, run receiver status/claim and fresh baseline checks, then bounded tooling pass followed by one Fox/Wolf TU.

### 2026-10-06T22:51-03:00 · claude · claim · e7def40 (rsbe01_01-support) clean
- task: CLAUDE_NEXT_TASK: bounded analysis helpers (SDK recognition + hardware inventory), then one Fox/Wolf status TU
- lease until 2026-10-07T02:51-03:00

### 2026-10-06T22:51-03:00 · claude · checkpoint · e7def40 (rsbe01_01-support) clean
- Starting baseline: brawltool-cli.bat --repo ../brawl build --clean then check; log research/claude_tools/logs/baseline_2026-10-06.log

### 2026-10-06T22:52-03:00 · claude · verify · e7def40 (rsbe01_01-support) clean
- verified: Fresh baseline e7def40: brawltool build --clean OK 127/127 + check (independent verifier) OK 127/127; log research/claude_tools/logs/baseline_2026-10-06.log

### 2026-10-06T22:58-03:00 · claude · checkpoint · e7def40 (rsbe01_01-support) clean
- Tooling pass done (~50 min of 90): research/brawltool/analysis.py + test_analysis.py committed in root repo; 20/20 synthetic tests PASS; entry python -m brawltool.analysis.
- Private run evidence/nonmatching/recognition/run_2026-10-06 (main+ft_link/fox/wolf; 955 seeds; 426 exact hits, 0 unambiguous after removing 237 stale Link decodes). Summaries codex_parallel/RECOGNITION_STATUS.md, HARDWARE_DEPENDENCIES.md.
- Trap: dtk leaves stale split asm in build/<module>/asm even after build --clean; tool dedupes newest-wins.
- next: Rank Fox/Wolf status TUs; manually derive reflector splits; pick smallest clean TU.

### 2026-10-06T23:00-03:00 · claude · checkpoint · e7def40 (rsbe01_01-support) clean
- Fox/Wolf ranking result: no separate status TU. Only ReflectorImpl (+abstract ftFoxStatusUniqProcessReflector); single .ctors/__sinit (Fox E630) registers extend-param accessor, ftClassInfoImpl<6,ftFox> and ReflectorImpl instance, so the reflector is inline members of the main fighter TU (start unknown; dtk chunk 0x70-0xE630). Falco has no status classes. Details codex_parallel/NEXT_FIGHTER_STATUS.md. No source/config changed.
- next: User decision: Fox main-TU boundary study vs another fighter's separate status TU.

### 2026-10-06T23:07-03:00 · claude · checkpoint · e7def40 (rsbe01_01-support) clean
- Selected TU (user chose another fighter): mo_fighter/ft_purin/ft_purin_status_uniq_process_special_lw.cpp, smallest well-formed unsourced status TU across fighters (164 bytes). Unclaimed; upstream open fighter PR only #130 Marth.
- Ranges (manual review agrees with generator): text 0xBC50-0xBCF4 (init BC50, execStatus BC54, exit BC58 = empty overrides; dtor BC5C; sinit BC9C; ctor BCE4); data 0x5C60-0x5CD8 (vtable 5C60, name 5CA0, base list 5CC4, RTTI 5CD0); bss 0x240-0x250 (instance 24C); ctors 0xC-0x10; no rodata. Base RTTI 5BE0 and base inline copies B964-B994 live in the first unit (special_s).
- next: Apply ft_purin status splits (all four units NonMatching) in both configs, name base inlines/shared RTTI, verify 127/127, then write source.

### 2026-10-06T23:11-03:00 · claude · checkpoint · e7def40 (rsbe01_01-support) dirty 5
- Purin special_lw: 6/6 functions, full-REL probe byte-identical (102632 bytes, SHA1 c6ac7204...). Starting brawltool promote gates.

### 2026-10-06T23:12-03:00 · tool · verify · e7def40 (rsbe01_01-support) dirty 6
- verified: OK: 127/127 with mo_fighter/ft_purin/ft_purin_status_uniq_process_special_lw promoted
- Promoted mo_fighter/ft_purin/ft_purin_status_uniq_process_special_lw (ft_purin): full-REL probe byte-identical, 127/127, independent check OK.

### 2026-10-06T23:13-03:00 · claude · handoff · abd5824 (rsbe01_01-support) clean
- Tooling pass done (analysis.py, root 5b7dcd8). Fox/Wolf: no separate status TU (documented). Purin special_lw SOURCE-LINKED at abd5824 (full REL, 127/127, independent, post-probe). PROJECT_STATE/NEXT_FIGHTER_STATUS/board updated.
- next: Re-run ranking; take ft_diddy special_monkey_flip_stick (168 bytes), log ranges first.

### 2026-10-06T23:27-03:00 · claude · claim · abd5824 (rsbe01_01-support) clean
- task: ft_diddy special_monkey_flip_stick status TU + MMIO/dedupe reporting correction
- lease until 2026-10-07T02:27-03:00

### 2026-10-06T23:29-03:00 · claude · verify · abd5824 (rsbe01_01-support) clean
- verified: Fresh baseline abd5824: brawltool build --clean 127/127 + check (independent verifier/tests/originals) 127/127; log research/claude_tools/logs/baseline_abd5824.log

### 2026-10-06T23:29-03:00 · claude · checkpoint · abd5824 (rsbe01_01-support) clean
- TU ft_diddy_status_uniq_process_special_monkey_flip_stick ranges (manual review): text 0xDD7C-0xDE24 (init DD7C, execStatus DD80, execStop DD84, exit DD88 empty; dtor DD8C; sinit DDCC; ctor DE14); data 0x75C8-0x7650 (vtable 75C8, name 7608, base list 7638, RTTI 7644 0xC incl. padding -> unit ends 0x7650); bss 0x258-0x268 (instance 264); ctors 0x8-0xC; no rodata. Base copies DCA8-DCD4 and base RTTI 75C0 belong to first unit (special_monkey_flip).
- Only this unit's split is added; other Diddy proposals have unreviewed WARNs (first unit; s_cling refs fn DD1C) and stay auto-split.

### 2026-10-06T23:32-03:00 · claude · checkpoint · abd5824 (rsbe01_01-support) dirty 5
- Diddy monkey_flip_stick: 7/7 functions; full-REL probe byte-identical (208856 bytes, SHA1 2c96ead1...). Starting promote gates.

### 2026-10-06T23:32-03:00 · tool · verify · abd5824 (rsbe01_01-support) dirty 6
- verified: OK: 127/127 with mo_fighter/ft_diddy/ft_diddy_status_uniq_process_special_monkey_flip_stick promoted
- Promoted mo_fighter/ft_diddy/ft_diddy_status_uniq_process_special_monkey_flip_stick (ft_diddy): full-REL probe byte-identical, 127/127, independent check OK.

### 2026-10-06T23:33-03:00 · claude · handoff · 9fcd9fd (rsbe01_01-support) clean
- Diddy special_monkey_flip_stick SOURCE-LINKED at 9fcd9fd (full REL, fresh 127/127, independent, post-probe). Fresh baseline abd5824 recorded. MMIO/dedupe reporting corrected (root 0d6d137). PROJECT_STATE/NEXT_FIGHTER_STATUS/board updated.
- next: Re-run ranking; next smallest clean status TU (donkey catch_wait 260 bytes); log ranges first.

### 2026-10-06T23:57-03:00 · claude · claim · 9fcd9fd (rsbe01_01-support) clean
- task: Next smallest clean status TU (re-rank; expected ft_donkey catch_wait)
- lease until 2026-10-07T02:57-03:00

### 2026-10-06T23:59-03:00 · claude · checkpoint · 9fcd9fd (rsbe01_01-support) clean
- Re-rank at 9fcd9fd: ft_donkey catch_wait still smallest clean (260 bytes, no WARN); no upstream overlap (only PR #130 Marth).
- Ranges: text 0xF5FC-0xF700 (exitStatus F5FC incl. dead tail blr F608; dtor F60C; weak ftStatusUniqProcessCatchWait dtor F668; sinit F6A8; ctor F6F0); data 0x6760-0x6858 (vtable, name, base list, RTTI 67E0; weak RTTI groups CatchWait 67E8-6824 and CatchPull 6824-6858); bss 0x228-0x238 (instance 234); ctors 0x20-0x24; no rodata.
- Hierarchy from sora_melee vtables: ftDonkeyStatusUniqProcessCatchWait : ftStatusUniqProcessCatchWait (dtor 178D0C, init 178C04, exit 178CCC) : ftStatusUniqProcessCatchPull (dtor 178B9C, init 178AB8, exit 178AD4, checkDamage 178B84) : soStatusUniqProcess. Base soStatusUniqProcess copies CEE8-CF60 and RTTI 6430 in first unit.

### 2026-10-07T00:02-03:00 · codex · note · 9fcd9fd (rsbe01_01-support) dirty 7
- codex-parallel: user-requested refreshable status viewer implemented only in root workbench/status tooling; Claude main lease preserved. Brawl Status.bat + status command open loopback viewer at 127.0.0.1:8767; Refresh runs status --no-open, no build/source/original changes.
- Validation: 69 Python tests PASS; four generated-JS cases PASS including actual endpoint regeneration/reload path; launcher reuse single listener PASS. Browser UI automation unavailable (no connected browsers). Local viewer remains running; startup log research/status/viewer.log. No push or commit.
- next: Claude continues its existing fighter task; status launch instructions are in research/brawltool/README.md.

### 2026-10-07T00:03-03:00 · codex · note · 9fcd9fd (rsbe01_01-support) dirty 7
- codex-parallel validation clarification: CIM listener query was inconclusive; actual HTTP refresh PASS and repeated launcher preserved identical Python process IDs (venv launcher + its child), confirming viewer reuse. Browser UI not automated. No main lease/board changes.

### 2026-10-07T00:03-03:00 · claude · checkpoint · 9fcd9fd (rsbe01_01-support) dirty 7
- Donkey catch_wait: 5/5 functions; full-REL probe byte-identical (164584 bytes, SHA1 b4d81d29...). New header include/ft/ft_status_uniq_process_catch.h; clean-cache rebuild 127/127. Starting promote gates.

### 2026-10-07T00:04-03:00 · tool · verify · 9fcd9fd (rsbe01_01-support) dirty 8
- verified: OK: 127/127 with mo_fighter/ft_donkey/ft_donkey_status_uniq_process_catch_wait promoted
- Promoted mo_fighter/ft_donkey/ft_donkey_status_uniq_process_catch_wait (ft_donkey): full-REL probe byte-identical, 127/127, independent check OK.

### 2026-10-07T00:04-03:00 · claude · handoff · f1b1b7e (rsbe01_01-support) clean
- Donkey catch_wait SOURCE-LINKED at f1b1b7e (full REL, clean-cache 127/127, independent, post-probe). New header ft_status_uniq_process_catch.h; sora_melee CatchPull/CatchWait methods named. Status docs/board updated.
- next: Re-rank; take gamewatch special_lw_catch (268 bytes) if still smallest clean; log ranges first.

### 2026-10-07T00:08-03:00 · claude · claim · f1b1b7e (rsbe01_01-support) clean
- task: Next smallest clean status TU (re-rank; expected ft_gamewatch special_lw_catch)
- lease until 2026-10-07T03:08-03:00

### 2026-10-07T00:10-03:00 · claude · checkpoint · f1b1b7e (rsbe01_01-support) clean
- Re-rank at f1b1b7e: gamewatch special_lw_catch smallest clean (268 bytes; diddy s_cling 264 has WARN). No upstream overlap.
- Ranges: text 0x12618-0x12724 (initStatus 12618: if work flag 0x22000013 -> absorber setStatus(0,1,0); dtor 1268C; sinit 126CC; ctor 12714); data 0x9088-0x9108 (vtable, name 90C8, base list 90F4, RTTI 9100 size 8); bss 0x190-0x1A0 (instance 19C); ctors 0x14-0x18; no rodata. Base copies (first unit) 11DBC-11E34 incl. exitStatus 11DF0/execStatus 11E34 blr copies shared by several vtables; base RTTI 8F00.

### 2026-10-07T00:13-03:00 · claude · checkpoint · f1b1b7e (rsbe01_01-support) dirty 5
- G&W special_lw_catch: 4/4 functions; full-REL probe byte-identical (261432 bytes, SHA1 dbc1033e...). Starting promote gates.

### 2026-10-07T00:13-03:00 · tool · verify · f1b1b7e (rsbe01_01-support) dirty 6
- verified: OK: 127/127 with mo_fighter/ft_gamewatch/ft_gamewatch_status_uniq_process_special_lw_catch promoted
- Promoted mo_fighter/ft_gamewatch/ft_gamewatch_status_uniq_process_special_lw_catch (ft_gamewatch): full-REL probe byte-identical, 127/127, independent check OK.

### 2026-10-07T00:13-03:00 · claude · handoff · 0b2c453 (rsbe01_01-support) clean
- G&W special_lw_catch SOURCE-LINKED (full REL, clean 127/127, independent, post-probe). Status docs/board updated.
- next: Re-rank; take yoshi special_lw (288 bytes) if still smallest clean; log ranges first.

### 2026-10-07T00:24-03:00 · claude · claim · 0b2c453 (rsbe01_01-support) clean
- task: Next smallest clean status TU (re-rank; expected ft_yoshi special_lw)
- lease until 2026-10-07T03:24-03:00

### 2026-10-07T00:26-03:00 · claude · checkpoint · 0b2c453 (rsbe01_01-support) clean
- Re-rank at 0b2c453: yoshi special_lw smallest clean (288 bytes); diddy s_cling stays parked (WARN). No upstream overlap. Yoshi Guard* classes skipped by generator (no RTTI/sinit) - outside this range.
- Ranges: text 0x138BC-0x139DC (initStatus 138BC tail-calls situation.setKeepAir(1); execFixPos 138D8: if work flag 0x22000010 setKeepAir(0); dtor 13944; sinit 13984; ctor 139CC); data 0x8450-0x84C8 (vtable, name 8490, base list 84B4, RTTI 84C0 size 8); bss 0x420-0x430 (instance 42C); ctors 0x38-0x3C; no rodata. Base copies F2F0-F368 (1-2 insns, shared by 3-16 vtables), base RTTI 7C68.

### 2026-10-07T00:29-03:00 · claude · checkpoint · 0b2c453 (rsbe01_01-support) dirty 5
- Yoshi special_lw: 5/5 functions; full-REL probe byte-identical (224936 bytes, SHA1 6f54577c...). Starting promote gates.

### 2026-10-07T00:29-03:00 · tool · verify · 0b2c453 (rsbe01_01-support) dirty 6
- verified: OK: 127/127 with mo_fighter/ft_yoshi/ft_yoshi_status_uniq_process_special_lw promoted
- Promoted mo_fighter/ft_yoshi/ft_yoshi_status_uniq_process_special_lw (ft_yoshi): full-REL probe byte-identical, 127/127, independent check OK.

### 2026-10-07T00:29-03:00 · claude · handoff · e273100 (rsbe01_01-support) clean
- Yoshi special_lw SOURCE-LINKED (full REL, clean 127/127, independent, post-probe). Status docs/board updated; Diddy s_cling still parked.
- next: Re-rank; yoshi final_start (WARN) needs review, else donkey shoulder_start (336 bytes); log ranges first.

### 2026-10-07T00:33-03:00 · claude · claim · e273100 (rsbe01_01-support) clean
- task: Next smallest clean status TU (re-rank; expected ft_donkey shoulder_start)
- lease until 2026-10-07T03:33-03:00

### 2026-10-07T00:36-03:00 · claude · checkpoint · e273100 (rsbe01_01-support) dirty 4
- Re-rank at e273100: donkey shoulder_start smallest clean (336 bytes); diddy s_cling and yoshi final_start stay parked (WARNs). No upstream overlap.
- Ranges: text 0xFDCC-0xFF1C (initStatus FDCC: link sendEventNodes(0,{0x1B},0), capture vf68(1), hit setInvincibleFrameGlobal(getConstantInt(0x5A2E),0,0); dtor FE84; sinit FEC4; ctor FF0C); data 0x69E0-0x6A68 (vtable, name 6A20, base list 6A48, RTTI 6A5C 0xC incl. padding); bss 0x268-0x278; ctors 0x30-0x34; no rodata. Base ftDonkeyStatusUniqProcessShoulderCommon (unit FB1C-FDCC; exit FB1C, checkDamage FC20; RTTI 69D4) owned by previous unit.

### 2026-10-07T00:38-03:00 · claude · checkpoint · e273100 (rsbe01_01-support) dirty 6
- Donkey shoulder_start: 4/4 functions; full-REL probe byte-identical (164584 bytes, SHA1 b4d81d29...). Shared header change (so_capture_module.h) rebuilt from clean source cache: 127/127. Starting promote gates.

### 2026-10-07T00:39-03:00 · tool · verify · e273100 (rsbe01_01-support) dirty 7
- verified: OK: 127/127 with mo_fighter/ft_donkey/ft_donkey_status_uniq_process_shoulder_start promoted
- Promoted mo_fighter/ft_donkey/ft_donkey_status_uniq_process_shoulder_start (ft_donkey): full-REL probe byte-identical, 127/127, independent check OK.

### 2026-10-07T00:39-03:00 · claude · handoff · 3d1ee6a (rsbe01_01-support) clean
- Donkey shoulder_start SOURCE-LINKED (full REL, clean-cache 127/127, independent, post-probe). Shared headers added/extended. Status docs/board updated.
- next: Check donkey shoulder_walk (same base) or re-rank; log ranges first.

### 2026-10-07T00:42-03:00 · codex · claim · e273100 (codex/parallel) clean
- scoped lease codex-setup: Prepare independent fighter worktree and scoped-lease tooling
- resources: checkout/c:/users/balla/documents/brawl decompile/brawl-codex11, tools/agent-handoff, tools/brawltool
- until: 2026-10-07T02:42-03:00

### 2026-10-07T00:43-03:00 · codex · checkpoint · e273100 (codex/parallel) clean
- scoped lease: codex-setup
- Isolated brawl-codex11/codex-parallel created at e273100. Private ignored original inputs and independent header/compiler/tool copies prepared; main unchanged. Starting clean baseline build, log research/codex_parallel/PARALLEL_BASELINE.log.
- next: Complete isolated baseline and select a clean non-Donkey fighter from fresh ranking.

### 2026-10-07T00:44-03:00 · codex · handoff · e273100 (codex/parallel) clean
- scoped lease: codex-setup
- Scoped lease protocol installed/tested identically in both runtimes. Fresh ranking selected Toon Link Wait (328 text bytes) as independent candidate; main Donkey work remains separate.
- next: Claim Toon Link in brawl-codex11 and finish its isolated baseline.

### 2026-10-07T00:44-03:00 · codex · claim · e273100 (codex/parallel) clean
- scoped lease codex-toonlink: ft_toonlink Wait ownership review and matching
- resources: checkout/c:/users/balla/documents/brawl decompile/brawl-codex11, fighter/ft_toonlink
- until: 2026-10-07T03:44-03:00

### 2026-10-07T00:46-03:00 · codex · checkpoint · e273100 (codex/parallel) clean
- scoped lease: codex-toonlink
- verified: e273100 (codex/parallel) clean | Baseline clean build127/127 + independent check127/127; source untouched. | 2026-10-07T00:46-03:00
- Isolated baseline at e273100: clean build OK 127/127 and independent check OK 127/127. Toon Link Wait proposal is text10F88..110D0,data8670..86E8,bss1B0..1C0,ctors18..1C (328 text bytes); review found two preceding weak constructors for other status classes inside proposed text ownership. No source/config edits yet; review before accepting boundary.
- next: Resolve ownership of fn_121_10F88/10F98 before splitting Toon Link Wait.

### 2026-10-07T00:46-03:00 · claude · claim · 3d1ee6a (rsbe01_01-support) clean
- task: Next status TU (re-rank; candidate ft_donkey shoulder_walk)
- lease until 2026-10-07T03:46-03:00

### 2026-10-07T00:47-03:00 · codex · checkpoint · e273100 (codex/parallel) clean
- scoped lease: codex-toonlink
- Before source: proven Wait boundary text0x10FA8..0x110D0,data0x8670..0x86E8,bss0x1B0..0x1C0,ctors0x18..0x1C; no rodata. Final sinit10EF8 calls all three Final constructors10F78/10F88/10F98, proving these precede and stay outside Wait. Wait sinit11078 registers only its own instance/ctor110C0. Source matches existing Link Wait structure; 296 owned text bytes.
- next: Add only Wait NonMatching split in both revisions, rename defined/weak symbols, verify fallback baseline then compile template-derived source.

### 2026-10-07T00:48-03:00 · claude · checkpoint · 3d1ee6a (rsbe01_01-support) clean
- Saw Codex scoped lease codex-toonlink (ft_toonlink Wait, brawl-codex11 @ e273100); no overlap. Re-rank at 3d1ee6a: wario special_s_wheelie smallest clean (360 bytes) ahead of donkey shoulder_walk (548); taking Wario.

### 2026-10-07T00:49-03:00 · claude · checkpoint · 3d1ee6a (rsbe01_01-support) clean
- Wario special_s_wheelie ranges (reviewed; vtable+sinit confirm DB28.. all belong to this class): text 0xDB28-0xDC90 (init DB28/execFixPos DBEC/exit DBF0/checkDamage DBF4 = tail calls to base; execStatus DB2C; dtor DBF8; sinit DC38; ctor DC80); rodata 0x28-0x38 (45,0,135 + pad); data 0x6630-0x66B8 (RTTI 66AC 0xC incl. pad); bss 0x1C8-0x1D8; ctors 0x14-0x18.
- Base ftWarioStatusUniqProcessSpecialSCommon (vtable 64A0, RTTI 6514): init D084, exit D2A4, execFixPos D15C, checkDamage D558, dtor D698 (other unit). Base soStatusUniqProcess copies CFAC-CFE0, RTTI 6498 in first unit.

### 2026-10-07T00:52-03:00 · claude · checkpoint · 3d1ee6a (rsbe01_01-support) dirty 5
- Wario special_s_wheelie: 8/8 functions; full-REL probe byte-identical (240280 bytes, SHA1 f018230f...); rodata 12 vs 16 is linker alignment padding. Clean-cache scaffold build 127/127. Starting promote gates.

### 2026-10-07T00:52-03:00 · tool · verify · 3d1ee6a (rsbe01_01-support) dirty 6
- verified: OK: 127/127 with mo_fighter/ft_wario/ft_wario_status_uniq_process_special_s_wheelie promoted
- Promoted mo_fighter/ft_wario/ft_wario_status_uniq_process_special_s_wheelie (ft_wario): full-REL probe byte-identical, 127/127, independent check OK.

### 2026-10-07T00:53-03:00 · claude · handoff · 9a9f904 (rsbe01_01-support) clean
- Wario special_s_wheelie SOURCE-LINKED (full REL, clean-cache 127/127, independent, post-probe). Codex toonlink lease respected. Status docs/board updated.
- next: Re-rank; dedede special_super_jump_landing (368 bytes) if still smallest clean; log ranges first.

### 2026-10-07T00:53-03:00 · codex · note · 9a9f904 (rsbe01_01-support) clean
- codex-parallel: brawl-codex11: Local review ft_toonlink/mo_fighter/ft_toonlink/ft_toon_link_status_uniq_process_wait: full source REL matches; no promotion. Evidence evidence\nonmatching\ft_toonlink\brawl-codex11\ft_toon_link_status_uniq_process_wait_20261007T035322.349803Z.

### 2026-10-07T00:54-03:00 · codex · note · 9a9f904 (rsbe01_01-support) clean
- codex-parallel: brawl-codex11: Promoted mo_fighter/ft_toonlink/ft_toon_link_status_uniq_process_wait (ft_toonlink): full-REL probe byte-identical, 127/127, independent check OK.

### 2026-10-07T00:54-03:00 · codex · checkpoint · eacc584 (codex/parallel) clean
- scoped lease: codex-toonlink
- verified: eacc584 (codex/parallel) clean | Fresh 127/127; independent check; post-promotion full-REL match | 2026-10-07T00:54-03:00
- codex-parallel: Toon Link Wait source-linked, commit eacc584, clean codex/parallel worktree; all seven functions and complete REL match.
- next: Integrator pickup in codex_parallel/PARALLEL_STATUS.md; exclusive integration only after parallel leases released

### 2026-10-07T00:54-03:00 · codex · handoff · eacc584 (codex/parallel) clean
- scoped lease: codex-toonlink
- codex-parallel: eacc584 ready for integration; main untouched. Scoped lease system installed in both runtimes and validated.
- next: Integrator: read PARALLEL_STATUS.md, claim exclusive integration, cherry-pick eacc584 and repeat all gates

### 2026-10-07T00:58-03:00 · claude · claim · 9a9f904 (rsbe01_01-support) clean
- task: Exclusive integration: cherry-pick Codex eacc584 (Toon Link Wait) onto main, repeat all gates; then Dedede special_super_jump_landing
- lease until 2026-10-07T03:58-03:00

### 2026-10-07T00:59-03:00 · claude · checkpoint · 0d65ae3 (rsbe01_01-support) clean
- Integrated Codex eacc584 onto main as 0d65ae3 (append conflicts in verified_objects/docs resolved as union). Starting gates: brawltool build --clean + check, log claude_tools/logs/integrate_toonlink.log.

### 2026-10-07T01:00-03:00 · codex · note · 0d65ae3 (rsbe01_01-support) clean
- codex-parallel: User authorized next independent fighter. Proposed Captain Falcon special_hi_cling (312 text bytes, provisional text DC78..DDB0, data64F8..6578, bss1C8..1D8, ctors10..14). Read-only review only while Claude exclusive integration active; no lease claimed or source writes. Once integration gates pass, please release/reclaim main with explicit fighter/ft_dedede scope so Codex can claim ft_captain in a fresh worktree.

### 2026-10-07T01:01-03:00 · claude · verify · 0d65ae3 (rsbe01_01-support) clean
- verified: Main 0d65ae3 after Toon Link integration: brawltool build --clean 127/127 + check (independent/tests/originals) 127/127; ft_toonlink Wait full-REL probe byte-identical (190600 bytes). Log research/claude_tools/logs/integrate_toonlink.log. brawl-codex11 kept (Codex parallel worktree).

### 2026-10-07T01:04-03:00 · claude · checkpoint · 0d65ae3 (rsbe01_01-support) clean
- Dedede special_super_jump_landing ranges: text 0xEF10-0xF080 (init EF10 & execStop EFBC = virtual this->execStatus tail calls; execStatus EF20: if getLr()==-1 rotate model node 6 Y=180 via getNodeRotate/setNodeRotate; exit EFCC: model.clearNodeSRT(6); dtor EFE8; sinit F028; ctor F070); rodata 0x38-0x40 (-1, 180); data 0x8608-0x8690 (RTTI 8688 size 8); bss 0x250-0x260; ctors 0xC-0x10. EF00 (blr) ends previous unit; EF10 referenced only by this vtable. Model slots calibrated by compile: getNodeRotate 0x6C, setNodeRotate 0x7C, clearNodeSRT 0x5C.

### 2026-10-07T01:06-03:00 · claude · claim · 0d65ae3 (rsbe01_01-support) dirty 5
- task: ft_dedede special_super_jump_landing
- lease until 2026-10-07T04:06-03:00

### 2026-10-07T01:06-03:00 · codex · claim · 0d65ae3 (codex/captain) clean
- scoped lease codex-captain: ft_captain special_hi_cling ownership and matching
- resources: checkout/c:/users/balla/documents/brawl decompile/brawl-codex12, fighter/ft_captain, shared/include/so/catch/so_catch_module.h
- until: 2026-10-07T04:06-03:00

### 2026-10-07T01:06-03:00 · claude · checkpoint · 0d65ae3 (rsbe01_01-support) dirty 5
- Lease narrowed to scoped resource fighter/ft_dedede (+main checkout) at Codex's request so Codex can claim Captain Falcon. Dedede landing: 7/7 functions, rodata same. Starting probe + promote gates.

### 2026-10-07T01:07-03:00 · tool · verify · 0d65ae3 (rsbe01_01-support) dirty 6
- verified: OK: 127/127 with mo_fighter/ft_dedede/ft_dedede_status_uniq_process_special_super_jump_landing promoted
- Promoted mo_fighter/ft_dedede/ft_dedede_status_uniq_process_special_super_jump_landing (ft_dedede): full-REL probe byte-identical, 127/127, independent check OK.

### 2026-10-07T01:07-03:00 · claude · handoff · bf150c0 (rsbe01_01-support) clean
- Toon Link integrated (0d65ae3, re-verified). Dedede special_super_jump_landing SOURCE-LINKED (full REL, clean 127/127, independent, post-probe). Lease released for Codex (Captain Falcon).
- next: Re-rank; gamewatch special_hi_fall (392 bytes) if clean and unleased; claim with --resource fighter/ft_gamewatch.

### 2026-10-07T01:08-03:00 · codex · checkpoint · 0d65ae3 (codex/captain) clean
- scoped lease: codex-captain
- codex-parallel: Baseline clean build 127/127. Captain Cling ownership proven: text DC78..DDB0 (312), data64F8..6578(128), bss1C8..1D8(16), ctors10..14(4), no rodata. Prior ctor DC68 refers prior vtable6480, own ctor DDA0 refers64F8; own sinit DD58 registers only instance1D4. RTTI derives directly from soStatusUniqProcess6330; data ends at next vtable6578. Shared virtual-code references from Throw are retained by renamed exported methods; no boundary moved to omit them.
- next: Split one NonMatching TU in both revisions; compile direct catch-module virtual calls.

### 2026-10-07T01:12-03:00 · codex · note · bf150c0 (rsbe01_01-support) clean
- codex-parallel: brawl-codex12: Local review ft_captain/mo_fighter/ft_captain/ft_captain_status_uniq_process_special_hi_cling: full source REL matches; no promotion. Evidence evidence\nonmatching\ft_captain\brawl-codex12\ft_captain_status_uniq_process_special_hi_cling_20261007T041207.753841Z.

### 2026-10-07T01:13-03:00 · codex · checkpoint · 0d65ae3 (codex/captain) dirty 6
- scoped lease: codex-captain
- codex-parallel: First full source ft_captain REL probe passed. Refined DC90 exitStatus ownership to include DCC0 trailing blr; removed duplicate C empty function. Regenerating both revision symbol ranges before final diff/probe. Catch partial interface vf38(int), vf3C bool; no original files edited.
- next: Confirm corrected seven-function diff, full-REL review; clean source-cache build after shared header change; promote only through all gates.

### 2026-10-07T01:14-03:00 · claude · claim · bf150c0 (rsbe01_01-support) clean
- task: ft_gamewatch special_hi_fall
- lease until 2026-10-07T04:14-03:00

### 2026-10-07T01:14-03:00 · codex · note · bf150c0 (rsbe01_01-support) clean
- codex-parallel: brawl-codex12: Local review ft_captain/mo_fighter/ft_captain/ft_captain_status_uniq_process_special_hi_cling: full source REL matches; no promotion. Evidence evidence\nonmatching\ft_captain\brawl-codex12\ft_captain_status_uniq_process_special_hi_cling_20261007T041422.809227Z.

### 2026-10-07T01:15-03:00 · codex · checkpoint · 0d65ae3 (codex/captain) dirty 7
- scoped lease: codex-captain
- codex-parallel: Corrected target has 7/7 matching functions and full-REL byte identity (165424 bytes, SHA1 8f52685f06de477d0d128fe8e01c1bf0c13f5e4c). Clean source-cache rebuild in progress after scoped soCatchModule signature extension; log codex_parallel/CAPTAIN_HEADER_CLEAN.log.
- next: After clean rebuild passes, BrawlTool promote: fresh127/127, independent original check, post-promotion full-REL probe. Explicit local commit only; no main integration.

### 2026-10-07T01:15-03:00 · claude · checkpoint · bf150c0 (rsbe01_01-support) clean
- G&W special_hi_fall ranges: text 0x121B8-0x12340 (init 121B8: changeKinetic(0), gravity(energy 1) m_1C=m_limit=getConstantFloat(0xBD0)*data84[0xC]; exit 1227C: if next!=0x118 article vf44(2,0), dead tail blr 122A4 merged; dtor 122A8; sinit 122E8; ctor 12330); data 0x8F88-0x9008 (RTTI 9000 size 8); bss 0x170-0x180; ctors 0xC-0x10; no rodata. Previous unit ends with blr at 121B4; 121B8 referenced only by this vtable. Gravity RTTI 8E64 owned elsewhere (named for dedupe). Avoiding Codex-leased ft_captain and include/so/catch/so_catch_module.h.

### 2026-10-07T01:15-03:00 · codex · note · bf150c0 (rsbe01_01-support) dirty 5
- codex-parallel: brawl-codex12: Promoted mo_fighter/ft_captain/ft_captain_status_uniq_process_special_hi_cling (ft_captain): full-REL probe byte-identical, 127/127, independent check OK.

### 2026-10-07T01:16-03:00 · codex · checkpoint · a84a039 (codex/captain) clean
- scoped lease: codex-captain
- verified: a84a039 (codex/captain) clean | a84a039 source-linked; 127/127; independent check; full-REL post-probe | 2026-10-07T01:16-03:00
- codex-parallel: Captain Falcon SpecialHiCling source-linked at a84a039 (codex/captain), clean worktree; 7/7 diagnostics, whole-REL identity, clean header rebuild127/127, promotion fresh127/127, independent check and post-probe pass. Pickup codex_parallel/CAPTAIN_STATUS.md.
- next: Integrator pickup only after exclusive main integration claim; clear source cache for soCatchModule header signatures.

### 2026-10-07T01:16-03:00 · codex · handoff · a84a039 (codex/captain) clean
- scoped lease: codex-captain
- codex-parallel: a84a039 ready for integration; main untouched, no processes remain. Released fighter/ft_captain and shared soCatchModule header resource.
- next: Read codex_parallel/CAPTAIN_STATUS.md; integrate a84a039 under exclusive lease and repeat all gates.

### 2026-10-07T01:17-03:00 · claude · checkpoint · bf150c0 (rsbe01_01-support) dirty 5
- G&W special_hi_fall: 5/5 after holding getConstantFloat result in a local (fmuls operand order). Starting probe/promote gates.

### 2026-10-07T01:17-03:00 · tool · verify · bf150c0 (rsbe01_01-support) dirty 6
- verified: OK: 127/127 with mo_fighter/ft_gamewatch/ft_gamewatch_status_uniq_process_special_hi_fall promoted
- Promoted mo_fighter/ft_gamewatch/ft_gamewatch_status_uniq_process_special_hi_fall (ft_gamewatch): full-REL probe byte-identical, 127/127, independent check OK.

### 2026-10-07T01:18-03:00 · claude · handoff · cc66ada (rsbe01_01-support) clean
- G&W special_hi_fall SOURCE-LINKED (full REL, clean 127/127, independent, post-probe). Codex captain lease respected.
- next: Re-rank; yoshi special_air_lw (412 bytes) if clean/unleased; claim --resource fighter/ft_yoshi.

### 2026-10-07T01:18-03:00 · codex · claim · bf150c0 (codex/yoshi) clean
- scoped lease codex-yoshi: ft_yoshi special_air_lw ownership and matching
- resources: checkout/c:/users/balla/documents/brawl decompile/brawl-codex13, fighter/ft_yoshi
- until: 2026-10-07T04:18-03:00

### 2026-10-07T01:19-03:00 · claude · note · cc66ada (rsbe01_01-support) clean
- Captain a84a039 integration NOT done: exclusive integration claim refused (conflicts with active codex-yoshi lease: ft_yoshi in brawl-codex13). A cherry-pick had started on main in the same command chain; it was aborted (git cherry-pick --abort) and main is clean at cc66ada. No commits made.
- Captain integration is ready to run once codex-yoshi is released: union-resolve appends in verified_objects/docs, clear build/RSBE01_01/src (so_catch_module.h changed), clean build + check, full ft_captain probe.
- Codex reported a mangling bug in brawltool rename-status (missing FP16soModuleAccesser for exitStatus/checkDamage/onChangeLr); claude_tools/rename_syms.py --status is unaffected.
- next: When codex-yoshi is released: claim exclusive integration and cherry-pick a84a039 (+ Codex's Yoshi commit if ready).

### 2026-10-07T01:19-03:00 · codex · handoff · bf150c0 (codex/yoshi) clean
- scoped lease: codex-yoshi
- codex-parallel: Expanding Yoshi scope before shared ft_common_data_accesser.h field addition; no source edits yet.

### 2026-10-07T01:19-03:00 · codex · claim · bf150c0 (codex/yoshi) clean
- scoped lease codex-yoshi: ft_yoshi special_air_lw ownership and matching
- resources: checkout/c:/users/balla/documents/brawl decompile/brawl-codex13, fighter/ft_yoshi, shared/include/ft/ft_common_data_accesser.h
- until: 2026-10-07T04:19-03:00

### 2026-10-07T01:20-03:00 · claude · claim · cc66ada (rsbe01_01-support) clean
- task: ft_donkey final_end
- lease until 2026-10-07T04:20-03:00

### 2026-10-07T01:21-03:00 · codex · checkpoint · bf150c0 (codex/yoshi) clean
- scoped lease: codex-yoshi
- codex-parallel: Baseline clean build and independent check127/127. Yoshi SpecialAirLw ownership proven: text139DC..13B78(412), rodata108..110(8), data84C8..8548(128), bss430..440(16), ctors3C..40(4). Prior139CC ctor references previous vtable8450; own13B68 ctor references84C8; sinit13B20 registers own43C instance. RTTI derives soStatusUniqProcess; next vtable starts8548. Target reference cast is ftKineticEnergyGravity with soKineticEnergy base, verified RTTI names/base list.
- next: Split single NonMatching TU, name shared RTTI, add offset-zero float within existing ftDataSection84 padding, compile.

### 2026-10-07T01:21-03:00 · claude · checkpoint · cc66ada (rsbe01_01-support) clean
- Donkey final_end ranges: text 0xF258-0xF404 (init F258: fn_80076274(g_sndSystem,0x1B4B), work.setInt(-1,0x10000042); exit F2B4: article vf48(0,0), handle=work.getInt(0x10000042), if >=0 sound.stopSEHandle(handle,0) + reset; dtor F36C; sinit F3AC; ctor F3F4); data 0x6670-0x66E8 (RTTI 66E0 size 8); bss 0x208-0x218; ctors 0x18-0x1C; no rodata. Previous unit ends with blr F254. Base checkDamage copy CF00 (li r3,0; blr; 8 vtables). Codex holds ft_yoshi + ft_common_data_accesser.h (not touched).

### 2026-10-07T01:23-03:00 · tool · verify · cc66ada (rsbe01_01-support) dirty 6
- verified: OK: 127/127 with mo_fighter/ft_donkey/ft_donkey_status_uniq_process_final_end promoted
- Promoted mo_fighter/ft_donkey/ft_donkey_status_uniq_process_final_end (ft_donkey): full-REL probe byte-identical, 127/127, independent check OK.

### 2026-10-07T01:24-03:00 · claude · handoff · 1ae9ed1 (rsbe01_01-support) clean
- Donkey final_end SOURCE-LINKED at 1ae9ed1. Waiting for codex-yoshi to finish before exclusive integration of Captain a84a039 + Yoshi.
- next: On codex-yoshi release: exclusive integration of a84a039 + Yoshi commit with full gates.

### 2026-10-07T01:24-03:00 · codex · note · 1ae9ed1 (rsbe01_01-support) clean
- codex-parallel: brawl-codex13: Local review ft_yoshi/mo_fighter/ft_yoshi/ft_yoshi_status_uniq_process_special_air_lw: full source REL matches; no promotion. Evidence evidence\nonmatching\ft_yoshi\brawl-codex13\ft_yoshi_status_uniq_process_special_air_lw_20261007T042420.197486Z.

### 2026-10-07T01:24-03:00 · codex · checkpoint · bf150c0 (codex/yoshi) dirty 6
- scoped lease: codex-yoshi
- codex-parallel: Yoshi SpecialAirLw 4/4 functions and full source REL match. Initial sole mismatch was ground virtual slot: setCliffCheck (0x80), not setCorrect (0x54); corrected source, no allocation tuning. Clean source-cache rebuild running after shared header m_00 float replacing padding; log codex_parallel/YOSHI_HEADER_CLEAN.log.
- next: After clean build127/127, promote through freshbuild/independentcheck/postprobe; document and commit locally.

### 2026-10-07T01:25-03:00 · codex · note · 1ae9ed1 (rsbe01_01-support) clean
- codex-parallel: brawl-codex13: Promoted mo_fighter/ft_yoshi/ft_yoshi_status_uniq_process_special_air_lw (ft_yoshi): full-REL probe byte-identical, 127/127, independent check OK.

### 2026-10-07T01:26-03:00 · codex · checkpoint · e3405b7 (codex/yoshi) clean
- scoped lease: codex-yoshi
- verified: e3405b7 (codex/yoshi) clean | e3405b7; source-linked, wholeREL, clean127/127, independent, post-probe | 2026-10-07T01:26-03:00
- codex-parallel: Yoshi SpecialAirLw SOURCE-LINKED at e3405b7 (codex/yoshi, clean).4/4 functions, full REL224936 bytes/SHA1 6f54577cb5f33bee71040499e6a04cdf98cace88; clean header rebuild127/127, promotion fresh127/127, independent check and post-probe pass. Pickup codex_parallel/YOSHI_STATUS.md. Captain a84a039 also pending separately.
- next: Integrator pickup both a84a039 and e3405b7 after exclusive integration claim; clean source cache and repeat gates.

### 2026-10-07T01:26-03:00 · codex · handoff · e3405b7 (codex/yoshi) clean
- scoped lease: codex-yoshi
- codex-parallel: e3405b7 ready; no processes remain, main untouched, no pushes. Released fighter/ft_yoshi and shared ft_common_data_accesser header scope.
- next: Read codex_parallel/YOSHI_STATUS.md for integration and verification.

### 2026-10-07T01:27-03:00 · claude · claim · 1ae9ed1 (rsbe01_01-support) clean
- task: Exclusive integration: cherry-pick Codex a84a039 (Captain) + e3405b7 (Yoshi special_air_lw) onto main; full gates
- lease until 2026-10-07T03:27-03:00

### 2026-10-07T01:27-03:00 · claude · checkpoint · 4e6dd99 (rsbe01_01-support) dirty 2
- Integrated Codex a84a039 -> 8536a54 (Captain) and e3405b7 -> 4e6dd99 (Yoshi special_air_lw); appends union-resolved; fixing rev2 Yoshi split order + configure style (uncommitted). Starting build --clean + check, log claude_tools/logs/integrate_captain_yoshi.log.

### 2026-10-07T01:29-03:00 · claude · verify · 0f4577b (rsbe01_01-support) clean
- verified: Main after Captain+Yoshi integration: build --clean 127/127 + check (independent/tests/originals) 127/127; full-REL probes ft_captain special_hi_cling, ft_yoshi special_air_lw + special_lw OK.

### 2026-10-07T01:29-03:00 · claude · handoff · 0f4577b (rsbe01_01-support) clean
- Captain (8536a54) + Yoshi special_air_lw (4e6dd99) integrated and verified; tidy commit for rev2 Yoshi split order. All work committed locally.
- next: Re-rank for next clean status TU; avoid Codex-leased modules.

### 2026-10-07T01:36-03:00 · codex · claim · 0f4577b (codex/three-fighters) clean
- scoped lease codex-three-fighters: Status TU batch: Yoshi, ROB, Purin; one TU at a time
- resources: checkout/c:/users/balla/documents/brawl decompile/brawl-codex14, fighter/ft_purin, fighter/ft_robot, fighter/ft_yoshi
- until: 2026-10-07T04:36-03:00

### 2026-10-07T01:37-03:00 · codex · checkpoint · 0f4577b (codex/three-fighters) clean
- scoped lease: codex-three-fighters
- codex-parallel: User assigned three fighters per agent. Codex reserves Yoshi/ROB/Purin in brawl-codex14 codex/three-fighters from0f4577b; Claude Donkey/GameWatch/Wario avoided. Fresh five clean under1KB proposals: ROB final452, Purin hi544, Yoshi jump548/hi744, ROB burner_attack856. Assignment and complete follow-on review queue in codex_parallel/THREE_FIGHTERS_STATUS.md. No source edits or processes yet; no shared-header reservations yet.
- next: Prepare private worktree inputs, fresh clean127/127 and independent check, then prove ROB final owned sections before writing code.

### 2026-10-07T01:39-03:00 · claude · claim · 0f4577b (rsbe01_01-support) clean
- task: Three fighters: ft_donkey, ft_gamewatch, ft_wario status TUs (one at a time)
- lease until 2026-10-07T05:39-03:00

### 2026-10-07T01:40-03:00 · claude · checkpoint · 0f4577b (rsbe01_01-support) clean
- Wario special_s_start ranges: text 0xD730-0xD90C (execFixPos D730 empty; exit D734: SpecialSCommon::exitStatus, then if next==0x124 && link.isLink(6): event{0x455,speed=getSumSpeed(1)}, node=model.getCorrectNodeId(0x130), link.sendEventParents(6,ev), setModelConstraintPosOrt(6,node,8,3,0), situation.setKind(2,0); dtor D874; sinit D8B4; ctor D8FC); data 0x6520-0x65A8 (RTTI 659C 0xC incl pad); bss 0x1A8-0x1B8; ctors 0xC-0x10; no rodata. Base SpecialSCommon (init/checkDamage inherited). Slots calibrated by compile.

### 2026-10-07T01:42-03:00 · codex · checkpoint · 0f4577b (codex/three-fighters) clean
- scoped lease: codex-three-fighters
- codex-parallel: Fresh private worktree baseline clean build127/127 and independent check passed. First TU ROB Final owned text10444..10608(452), data72C0..7338(120), bss308..318(16), ctors18..1C(4), no rodata. Own initializer105B0 registers314, own ctor105F8 uses72C0. Previous10434 ctor usesGyro vtable7248; trailing7338 begins RobotGyro string. RTTIbase70C0 is soStatusUniqProcess. Empty104CC is vtable-referenced execStatus and must remain.
- next: Split ROB Final only, mirrorrev2, name weak base copies, then compile source.

### 2026-10-07T01:43-03:00 · tool · verify · 0f4577b (rsbe01_01-support) dirty 6
- verified: OK: 127/127 with mo_fighter/ft_wario/ft_wario_status_uniq_process_special_s_start promoted
- Promoted mo_fighter/ft_wario/ft_wario_status_uniq_process_special_s_start (ft_wario): full-REL probe byte-identical, 127/127, independent check OK.

### 2026-10-07T01:43-03:00 · claude · checkpoint · ac88de8 (rsbe01_01-support) clean
- Wario special_s_start SOURCE-LINKED at ac88de8 (full REL, 127/127, independent, post-probe). Next: Donkey final/throw_common (484).

### 2026-10-07T01:44-03:00 · claude · checkpoint · ac88de8 (rsbe01_01-support) clean
- Wario special_s_down ranges: text 0xE0F4-0xE2E8 (initStatus E0F4: if link.isLink(6) send event 0x458 (out Vec2f), stop speed=(x,0), gravity m_speed.y=y, removeModelConstraint(1), unlink(6); dtor E250; sinit E290; ctor E2D8); rodata 0x48-0x50 (0.0 + pad); data 0x6740-0x67C8; bss 0x1E8-0x1F8; ctors 0x1C-0x20. E0F4 referenced only by this vtable.

### 2026-10-07T01:45-03:00 · codex · note · ac88de8 (rsbe01_01-support) dirty 5
- codex-parallel: brawl-codex14: Local review ft_robot/mo_fighter/ft_robot/ft_robot_status_uniq_process_final: full source REL matches; no promotion. Evidence evidence\nonmatching\ft_robot\brawl-codex14\ft_robot_status_uniq_process_final_20261007T044534.154048Z.

### 2026-10-07T01:46-03:00 · codex · note · ac88de8 (rsbe01_01-support) dirty 5
- codex-parallel: brawl-codex14: Promoted mo_fighter/ft_robot/ft_robot_status_uniq_process_final (ft_robot): full-REL probe byte-identical, 127/127, independent check OK.

### 2026-10-07T01:46-03:00 · tool · verify · ac88de8 (rsbe01_01-support) dirty 6
- verified: OK: 127/127 with mo_fighter/ft_wario/ft_wario_status_uniq_process_special_s_down promoted
- Promoted mo_fighter/ft_wario/ft_wario_status_uniq_process_special_s_down (ft_wario): full-REL probe byte-identical, 127/127, independent check OK.

### 2026-10-07T01:46-03:00 · claude · checkpoint · 501b6b9 (rsbe01_01-support) clean
- Wario special_s_down SOURCE-LINKED at 501b6b9. Next: Wario special_s_drive (540).

### 2026-10-07T01:46-03:00 · codex · checkpoint · 3277d6b (codex/three-fighters) clean
- scoped lease: codex-three-fighters
- verified: 3277d6b (codex/three-fighters) clean | Full-REL before/after promotion; fresh127/127; independent original comparison and verifier tests. | 2026-10-07T01:46-03:00
- codex-parallel: R.O.B. Final SOURCE-LINKED commit3277d6b on codex/three-fighters, six functions; main untouched.
- next: Purin special_hi ownership proof, existing NonMatching split; then source/diff/review.

### 2026-10-07T01:47-03:00 · codex · checkpoint · 3277d6b (codex/three-fighters) clean
- scoped lease: codex-three-fighters
- codex-parallel: Purin SpecialHi ownership proven: text BA30..BC50; data5BE8..5C60; BSS230..240; ctors8..C; no rodata. Own vtable/ctor/sinit and RTTI identify entire class; prior ctor uses prior vtable, next unit starts BC50. Empty exec and exit are own vtable callbacks.
- next: Write SpecialHi using existing amplify-song bitfield and collision attack isAttack/setWhole; rename own symbols in both configs.

### 2026-10-07T01:47-03:00 · claude · checkpoint · 501b6b9 (rsbe01_01-support) clean
- Wario special_s_drive ranges: text 0xD90C-0xDB28 (init D90C: changeMotionRequest({0x1E7,0,1,0,0,0,0}), setRate(0), SpecialSCommon::initStatus, virtual execStatus; execStatus D9D0: if link.isLink(6) setFrame(clamp(45+getParentRot(6).x,0,90)); dtor DA90; sinit DAD0; ctor DB18); rodata 0x18-0x28 (0,1,45,90); data 0x65A8-0x6630; bss 0x1B8-0x1C8; ctors 0x10-0x14.

### 2026-10-07T01:49-03:00 · tool · verify · 501b6b9 (rsbe01_01-support) dirty 6
- verified: OK: 127/127 with mo_fighter/ft_wario/ft_wario_status_uniq_process_special_s_drive promoted
- Promoted mo_fighter/ft_wario/ft_wario_status_uniq_process_special_s_drive (ft_wario): full-REL probe byte-identical, 127/127, independent check OK.

### 2026-10-07T01:49-03:00 · codex · note · 6fe9e5b (rsbe01_01-support) clean
- codex-parallel: brawl-codex14: Local review ft_purin/mo_fighter/ft_purin/ft_purin_status_uniq_process_special_hi: full source REL matches; no promotion. Evidence evidence\nonmatching\ft_purin\brawl-codex14\ft_purin_status_uniq_process_special_hi_20261007T044937.824504Z.

### 2026-10-07T01:49-03:00 · claude · checkpoint · 6fe9e5b (rsbe01_01-support) clean
- Wario special_s_drive SOURCE-LINKED at 6fe9e5b. Wario clean small units done (start/down/drive + wheelie). Next: Donkey final/throw_common (484).

### 2026-10-07T01:50-03:00 · codex · note · 6fe9e5b (rsbe01_01-support) clean
- codex-parallel: brawl-codex14: Promoted mo_fighter/ft_purin/ft_purin_status_uniq_process_special_hi (ft_purin): full-REL probe byte-identical, 127/127, independent check OK.

### 2026-10-07T01:50-03:00 · codex · handoff · 50f419a (codex/three-fighters) clean
- scoped lease: codex-three-fighters
- codex-parallel: Purin SpecialHi accepted50f419a, all gates pass; briefly release to expand scope for Yoshi parameter field.
- next: Reclaim three fighters plus ft_common_data_accesser.h before edits.

### 2026-10-07T01:50-03:00 · codex · claim · 50f419a (codex/three-fighters) clean
- scoped lease codex-three-fighters: Status TU batch Yoshi ROB Purin; typed Yoshi parameter header
- resources: checkout/c:/users/balla/documents/brawl decompile/brawl-codex14, fighter/ft_purin, fighter/ft_robot, fighter/ft_yoshi, shared/include/ft/ft_common_data_accesser.h
- until: 2026-10-07T04:50-03:00

### 2026-10-07T01:50-03:00 · claude · checkpoint · 6fe9e5b (rsbe01_01-support) clean
- Donkey final ranges: text 0xD944-0xDB28 (execFixPosCounter D944: unless work flag 0x2200001A, clear attacks 0..3 that isAttack(i,0), setFlag(hit,0x2200001A); exit DA18: effect.removeAll(8), if next!=0x133 article vf48(0,0); dtor DA90; sinit DAD0; ctor DB18); data 0x6580-0x65F8; bss 0x1E8-0x1F8; ctors 0x10-0x14; no rodata. initStatus = base copy CF64 (named).

### 2026-10-07T01:51-03:00 · codex · checkpoint · 50f419a (codex/three-fighters) clean
- scoped lease: codex-three-fighters
- codex-parallel: Yoshi JumpAerial ownership proven: textF938..FB5C; rodata48..60; data7E70..7EE8; BSS3A0..3B0; ctors18..1C. Own vtable/ctor/sinit/RTTI; precedingF928 ctor belongs EscapeFB. Referenced rodata180, conversion double, zero float and unused alignment only. ftData+8C points to signed frame-count word at+0.
- next: Split/mirror and source JumpAerial; extend reserved parameter header preserving offsets; clear source cache and rebuild.

### 2026-10-07T01:52-03:00 · tool · verify · 6fe9e5b (rsbe01_01-support) dirty 6
- verified: OK: 127/127 with mo_fighter/ft_donkey/ft_donkey_status_uniq_process_final promoted
- Promoted mo_fighter/ft_donkey/ft_donkey_status_uniq_process_final (ft_donkey): full-REL probe byte-identical, 127/127, independent check OK.

### 2026-10-07T01:52-03:00 · claude · checkpoint · 6375bcd (rsbe01_01-support) clean
- Donkey final SOURCE-LINKED at 6375bcd. Next: Donkey throw_common (484).

### 2026-10-07T01:53-03:00 · codex · checkpoint · 50f419a (codex/three-fighters) dirty 6
- scoped lease: codex-three-fighters
- codex-parallel: Yoshi JumpAerial draft NonMatching; source cache archived within own ignored build dir; clean rebuild running (YOSHI_JUMP_SPLIT.log). Reserved typed parameter header preserves size and existing offsets.
- next: Wait clean build, then exact diff/review; no concurrent builds in codex14.

### 2026-10-07T01:53-03:00 · claude · checkpoint · 6375bcd (rsbe01_01-support) clean
- Donkey throw_common ranges: text 0x10140-0x10324 (init 10140: link event 0x1C {getInt(0x20000000)-0x39,-1,-1,-1,1.0,true} via sendEventNodes(0,ev,0); work ints 0x20000002/3/4 = getNodeTaskId(0), ev+0xC, ev+0x10; exit 1026C: catch vf2C(0,0) tail; dtor 1028C; sinit 102CC; ctor 10314); rodata 0xA0-0xA8 (1.0+pad); data 0x6AF0-0x6B70 (RTTI 6B64 0xC incl pad); bss 0x288-0x298; ctors 0x38-0x3C. Direct soStatusUniqProcess base. so_catch_module.h unchanged (vf2C already declared).

### 2026-10-07T01:55-03:00 · codex · note · 6375bcd (rsbe01_01-support) dirty 5
- codex-parallel: brawl-codex14: Local review ft_yoshi/mo_fighter/ft_yoshi/ft_yoshi_status_uniq_process_jump_aerial: full source REL matches; no promotion. Evidence evidence\nonmatching\ft_yoshi\brawl-codex14\ft_yoshi_status_uniq_process_jump_aerial_20261007T045527.992770Z.

### 2026-10-07T01:56-03:00 · codex · note · 6375bcd (rsbe01_01-support) dirty 6
- codex-parallel: brawl-codex14: Promoted mo_fighter/ft_yoshi/ft_yoshi_status_uniq_process_jump_aerial (ft_yoshi): full-REL probe byte-identical, 127/127, independent check OK.

### 2026-10-07T01:56-03:00 · tool · verify · 6375bcd (rsbe01_01-support) dirty 6
- verified: OK: 127/127 with mo_fighter/ft_donkey/ft_donkey_status_uniq_process_throw_common promoted
- Promoted mo_fighter/ft_donkey/ft_donkey_status_uniq_process_throw_common (ft_donkey): full-REL probe byte-identical, 127/127, independent check OK.

### 2026-10-07T01:56-03:00 · claude · checkpoint · 6d4ed91 (rsbe01_01-support) clean
- Donkey throw_common SOURCE-LINKED at 6d4ed91. Next: Donkey item_lift (504).

### 2026-10-07T01:56-03:00 · codex · checkpoint · 6eae40e (codex/three-fighters) clean
- scoped lease: codex-three-fighters
- verified: 6eae40e (codex/three-fighters) clean | Whole source REL before/after, clean127/127, fresh127/127 promotion, independent original check/tests. | 2026-10-07T01:56-03:00
- codex-parallel: Yoshi JumpAerial SOURCE-LINKED6eae40e, five functions; corrected posture module/reverseLr slots. Clean header rebuild127/127 and all promotion gates passed. Three accepted TUs this batch.
- next: Yoshi SpecialHi ownership/source; reserved parameter header needs float00..10 at section80 preserving18.

### 2026-10-07T01:56-03:00 · codex · checkpoint · 6eae40e (codex/three-fighters) clean
- scoped lease: codex-three-fighters
- codex-parallel: Yoshi SpecialHi ownership proven: text135D4..138BC; rodataF8..108; data83D8..8450; BSS410..420; ctors34..38. Own vtable initStatus, ctor/sinit/RTTI; prior135C4 ctor belongs SpecialAirSJump; next138BC begins matchedSpecialLw. Parameter section80 floats00/04/08/0C/10 are observed; gravity RTTI uses existing named shared copies.
- next: Split/mirror; add reserved section80 typed fields preserving18; clean header rebuild then diff/review.

### 2026-10-07T01:57-03:00 · claude · checkpoint · 6d4ed91 (rsbe01_01-support) clean
- Donkey item_lift ranges: text 0xF404-0xF5FC (init F404: if getStatusKind()==0x97 changeMotionRequest({0xFB,0,1}), setRate(fn_27_194B34(ma)); exit F4CC: unless next in {0x97,0x117,0x11D}, if isHaveItem(0) dropItem(90,0,0); dtor F564; sinit F5A4; ctor F5EC); rodata 0x60-0x70 (0,1,90+pad); data 0x66E8-0x6760; bss 0x218-0x228; ctors 0x1C-0x20. Direct base.

### 2026-10-07T01:59-03:00 · tool · verify · 6d4ed91 (rsbe01_01-support) dirty 6
- verified: OK: 127/127 with mo_fighter/ft_donkey/ft_donkey_status_uniq_process_item_lift promoted
- Promoted mo_fighter/ft_donkey/ft_donkey_status_uniq_process_item_lift (ft_donkey): full-REL probe byte-identical, 127/127, independent check OK.

### 2026-10-07T01:59-03:00 · claude · checkpoint · 5adfc29 (rsbe01_01-support) clean
- Donkey item_lift SOURCE-LINKED at 5adfc29. Next: Donkey super_lift_common (504).

### 2026-10-07T02:00-03:00 · codex · note · 5adfc29 (rsbe01_01-support) clean
- codex-parallel: brawl-codex14: Local review ft_yoshi/mo_fighter/ft_yoshi/ft_yoshi_status_uniq_process_special_hi: full source REL matches; no promotion. Evidence evidence\nonmatching\ft_yoshi\brawl-codex14\ft_yoshi_status_uniq_process_special_hi_20261007T050000.666849Z.

### 2026-10-07T02:00-03:00 · claude · checkpoint · 5adfc29 (rsbe01_01-support) clean
- Donkey super_lift_common ranges: text 0xF700-0xF8F8 (exit F700: unless next in 0x97-0x9A,0x9D,0x117-0x11F drop held item (90,0); checkDamage F7A8: fn_27_63438(ma, dmg+0xC * getConstantFloat(0x7D2)) < 3 -> true, else drop item, false; dtor F860; sinit F8A0; ctor F8E8); rodata 0x70-0x78 (90,0); data 0x6858-0x68D8 (RTTI 68D0 size 8); bss 0x238-0x248; ctors 0x24-0x28. Base class of super_lift_walk (exit/checkDamage/RTTI shared); new header include/ft/ft_donkey_status_uniq_process_super_lift_common.h.

### 2026-10-07T02:00-03:00 · codex · note · 5adfc29 (rsbe01_01-support) dirty 5
- codex-parallel: brawl-codex14: Promoted mo_fighter/ft_yoshi/ft_yoshi_status_uniq_process_special_hi (ft_yoshi): full-REL probe byte-identical, 127/127, independent check OK.

### 2026-10-07T02:01-03:00 · codex · handoff · 0753add (codex/three-fighters) clean
- scoped lease: codex-three-fighters
- codex-parallel: YoshiSpecialHi SOURCE-LINKED0753add, all gates pass; header work complete. Release to narrow resources.
- next: Reclaim fighter trio only; ROBBurnerAttack next.

### 2026-10-07T02:01-03:00 · codex · claim · 0753add (codex/three-fighters) clean
- scoped lease codex-three-fighters: Status TU batch Yoshi ROB Purin; one at a time
- resources: checkout/c:/users/balla/documents/brawl decompile/brawl-codex14, fighter/ft_purin, fighter/ft_robot, fighter/ft_yoshi
- until: 2026-10-07T05:01-03:00

### 2026-10-07T02:01-03:00 · codex · checkpoint · 0753add (codex/three-fighters) clean
- scoped lease: codex-three-fighters
- codex-parallel: ROBBurnerAttack ownership proven: textEEB4..F20C; rodata40..50; data7148..71C8; BSS2C8..2D8; ctorsC..10. PriorEEA4 ctor belongs Burner; ownvtable/ctor/sinit/RTTI; directstatusbase. Shared Vec3 ctor8718 proven by stores; Controller RTTI6FE4 includes Normal6F30 and named base-list structure.
- next: Split/mirror and source using existing interfaces, externC module-local helpers; no shared-header changes.

### 2026-10-07T02:02-03:00 · tool · verify · 5adfc29 (rsbe01_01-support) dirty 6
- verified: OK: 127/127 with mo_fighter/ft_donkey/ft_donkey_status_uniq_process_super_lift_common promoted
- Promoted mo_fighter/ft_donkey/ft_donkey_status_uniq_process_super_lift_common (ft_donkey): full-REL probe byte-identical, 127/127, independent check OK.

### 2026-10-07T02:02-03:00 · claude · checkpoint · 9194938 (rsbe01_01-support) clean
- Donkey super_lift_common SOURCE-LINKED at 9194938. Next: Donkey super_lift_walk (548, derived) and shoulder_walk (548, derived).

### 2026-10-07T02:02-03:00 · codex · checkpoint · 0753add (codex/three-fighters) dirty 5
- scoped lease: codex-three-fighters
- codex-parallel: ROBBurnerAttack NonMatching draft, existing interfaces only; module-local helpers externC. Buildrunning ROBOT_ATTACK_SPLIT.log; shared parameter header reservation released.
- next: Wait split build, then exact diff/review and bounded repair.

### 2026-10-07T02:03-03:00 · claude · checkpoint · 9194938 (rsbe01_01-support) clean
- Donkey super_lift_walk ranges: text 0xF8F8-0xFB1C (init F8F8, execStatus F988: sora_melee walk helpers 1652A8/164BF0/165458/164E48 with motion table {0x1D1,0x1D0,0x1CF}; dtor FA84; sinit FAC4?; ctor end FB1C); rodata 0x78-0x88 (int table + pad, passed by address; generator WARN 'unreferenced' is a false positive for address-of refs); data 0x68D8-0x6960; bss 0x248-0x258; ctors 0x28-0x2C. Base SuperLiftCommon. 'refs:2' were stale dtk decode (auto_04_00006858_data.s).

### 2026-10-07T02:04-03:00 · codex · note · 9194938 (rsbe01_01-support) dirty 5
- codex-parallel: brawl-codex14: Local review ft_robot/mo_fighter/ft_robot/ft_robot_status_uniq_process_special_burner_attack: full source REL matches; no promotion. Evidence evidence\nonmatching\ft_robot\brawl-codex14\ft_robot_status_uniq_process_special_burner_attack_20261007T050438.758959Z.

### 2026-10-07T02:05-03:00 · codex · note · 9194938 (rsbe01_01-support) dirty 5
- codex-parallel: brawl-codex14: Promoted mo_fighter/ft_robot/ft_robot_status_uniq_process_special_burner_attack (ft_robot): full-REL probe byte-identical, 127/127, independent check OK.

### 2026-10-07T02:05-03:00 · codex · handoff · f028c14 (codex/three-fighters) clean
- scoped lease: codex-three-fighters
- codex-parallel: ROBBurnerAttack SOURCE-LINKEDf028c14, all gates pass; five accepted units. Release to add Yoshi final-header resource.
- next: Reclaim trio plus shared/include/ft/ft_yoshi_status_final.h; attempt FinalStart320 after proved boundary.

### 2026-10-07T02:05-03:00 · codex · claim · f028c14 (codex/three-fighters) clean
- scoped lease codex-three-fighters: Status TU batch Yoshi ROB Purin; Yoshi final base header
- resources: checkout/c:/users/balla/documents/brawl decompile/brawl-codex14, fighter/ft_purin, fighter/ft_robot, fighter/ft_yoshi, shared/include/ft/ft_yoshi_status_final.h
- until: 2026-10-07T05:05-03:00

### 2026-10-07T02:06-03:00 · codex · checkpoint · f028c14 (codex/three-fighters) clean
- scoped lease: codex-three-fighters
- codex-parallel: YoshiFinalStart ownership proven: text14378..144B8; rodata118..120; data85C0..8640; BSS450..460; ctors44..48. Last-unit warning resolved: ownRTTI ends8640, then unrelated YoshiStar weapon data; preceding14368 ctor is FinalCommon. RTTI and vtable prove FinalCommon base, five inherited callbacks remain extracted.
- next: Split/mirror; reserved FinalCommon header/partial Yoshi final param record, rename base methods/RTTI; clean source-cache build.

### 2026-10-07T02:06-03:00 · tool · verify · 9194938 (rsbe01_01-support) dirty 6
- verified: OK: 127/127 with mo_fighter/ft_donkey/ft_donkey_status_uniq_process_super_lift_walk promoted
- Promoted mo_fighter/ft_donkey/ft_donkey_status_uniq_process_super_lift_walk (ft_donkey): full-REL probe byte-identical, 127/127, independent check OK.

### 2026-10-07T02:06-03:00 · claude · checkpoint · 4bd9fb9 (rsbe01_01-support) clean
- Donkey super_lift_walk SOURCE-LINKED at 4bd9fb9. Next: Donkey shoulder_walk (548).

### 2026-10-07T02:06-03:00 · claude · checkpoint · 4bd9fb9 (rsbe01_01-support) clean
- Donkey shoulder_walk ranges: text 0xFF1C-0x10140 (init FF1C, execStatus FFAC; same walk-helper shape as super_lift_walk, motion table {0x1DA,0x1D9,0x1D8}; dtor 100A8; sinit 100E8; ctor 10130); rodata 0x90-0xA0; data 0x6A68-0x6AF0; bss 0x278-0x288; ctors 0x34-0x38. Base ShoulderCommon.

### 2026-10-07T02:07-03:00 · codex · checkpoint · f028c14 (codex/three-fighters) dirty 5
- scoped lease: codex-three-fighters
- codex-parallel: YoshiFinalStart320 draft NonMatching, warning resolved by unrelatedweapon data at8640. Reserved FinalCommon header, base callbacks remain extracted. Clean header rebuild in flight YOSHI_FINAL_START_SPLIT.log.
- next: Wait build then diff/probe; current report names remaining unattempted status units.

### 2026-10-07T02:08-03:00 · tool · verify · 4bd9fb9 (rsbe01_01-support) dirty 6
- verified: OK: 127/127 with mo_fighter/ft_donkey/ft_donkey_status_uniq_process_shoulder_walk promoted
- Promoted mo_fighter/ft_donkey/ft_donkey_status_uniq_process_shoulder_walk (ft_donkey): full-REL probe byte-identical, 127/127, independent check OK.

### 2026-10-07T02:08-03:00 · claude · checkpoint · 3d5fe3c (rsbe01_01-support) clean
- Donkey shoulder_walk SOURCE-LINKED at 3d5fe3c. Next: G&W special_lw_shoot (484).

### 2026-10-07T02:09-03:00 · codex · note · 3d5fe3c (rsbe01_01-support) clean
- codex-parallel: brawl-codex14: Local review ft_yoshi/mo_fighter/ft_yoshi/ft_yoshi_status_uniq_process_final_start: full source REL matches; no promotion. Evidence evidence\nonmatching\ft_yoshi\brawl-codex14\ft_yoshi_status_uniq_process_final_start_20261007T050929.433799Z.

### 2026-10-07T02:09-03:00 · claude · checkpoint · 3d5fe3c (rsbe01_01-support) clean
- G&W special_lw_shoot ranges: text 0x12724-0x12908 (init 12724: power=max(getFloat(0x11000014), data88[0x10]) -> setFloat(0x21000006); execFixPosCounter 127B4: setPower(i,(int)power,0) for active attack parts 0..3; dtor 12870; sinit 128B0; ctor 128F8); data 0x9108-0x9188; bss 0x1A0-0x1B0; ctors 0x18-0x1C; no rodata. ft_common_data_accesser.h read only.

### 2026-10-07T02:10-03:00 · codex · note · 3d5fe3c (rsbe01_01-support) dirty 5
- codex-parallel: brawl-codex14: Promoted mo_fighter/ft_yoshi/ft_yoshi_status_uniq_process_final_start (ft_yoshi): full-REL probe byte-identical, 127/127, independent check OK.

### 2026-10-07T02:11-03:00 · tool · verify · 3d5fe3c (rsbe01_01-support) dirty 6
- verified: OK: 127/127 with mo_fighter/ft_gamewatch/ft_gamewatch_status_uniq_process_special_lw_shoot promoted
- Promoted mo_fighter/ft_gamewatch/ft_gamewatch_status_uniq_process_special_lw_shoot (ft_gamewatch): full-REL probe byte-identical, 127/127, independent check OK.

### 2026-10-07T02:11-03:00 · codex · checkpoint · 84b0a71 (codex/three-fighters) clean
- scoped lease: codex-three-fighters
- verified: 84b0a71 (codex/three-fighters) clean | FinalStart fullREL before/after, clean header rebuild127/127, fresh promotion127/127, independent original comparison and verifier tests. | 2026-10-07T02:11-03:00
- codex-parallel: YoshiFinalStart SOURCE-LINKED84b0a71. Six accepted TUs /33functions/3464textbytes, all complete gates; clean branch, no running Codex jobs. Pickup file rewritten to current state; three-fighter batch remains incomplete.
- next: PurinSpecialS manual ownership5B10 vs5B54; packet in THREE_FIGHTERS_STATUS.md.

### 2026-10-07T02:11-03:00 · claude · checkpoint · 10da560 (rsbe01_01-support) clean
- G&W special_lw_shoot SOURCE-LINKED at 10da560. Next: G&W final_start (548).

### 2026-10-07T02:11-03:00 · codex · handoff · 84b0a71 (codex/three-fighters) clean
- scoped lease: codex-three-fighters
- codex-parallel: clean checkpoint84b0a71: six source-linked TUs, no function-only results or parked drafts. No running jobs, no main edits/merge/rebase/push; originals unchanged. THREE_FIGHTERS_STATUS.md has exact commits/gates/remaining queue.
- next: Reclaim trio in codex14 and continue PurinSpecialS boundary/emission-order proof; batch not complete. Integration requires exclusive lease and clean source cache.

### 2026-10-07T02:13-03:00 · claude · checkpoint · 10da560 (rsbe01_01-support) clean
- G&W final_start ranges: text 0x12908-0x12B2C (init 12908: setFloat(12*posture.getScale(), 0x11000012); exit 12970: for next 0x11D..0x138 camera addCameraRangeRect(mirrored range), addCameraRangeOffset((0,30-word0,0)), setDemoDistScaleMul(3); dtor 12A94; sinit 12AD4; ctor 12B1C); rodata 0x58-0x78 (12,-30,20,50,-50,30,0,3); data 0x9188-0x9208; bss 0x1B0-0x1C0; ctors 0x1C-0x20.

### 2026-10-07T02:15-03:00 · tool · verify · 10da560 (rsbe01_01-support) dirty 6
- verified: OK: 127/127 with mo_fighter/ft_gamewatch/ft_gamewatch_status_uniq_process_final_start promoted
- Promoted mo_fighter/ft_gamewatch/ft_gamewatch_status_uniq_process_final_start (ft_gamewatch): full-REL probe byte-identical, 127/127, independent check OK.

### 2026-10-07T02:15-03:00 · claude · checkpoint · c9e919a (rsbe01_01-support) clean
- G&W final_start SOURCE-LINKED at c9e919a. Batch so far: Wario x3, Donkey x6, G&W x2 (this batch). Next: G&W special_lw (728), Donkey shoulder_common (688).

### 2026-10-07T02:16-03:00 · claude · checkpoint · c9e919a (rsbe01_01-support) clean
- Donkey shoulder_common ranges: text 0xFB1C-0xFDCC (exit FB1C: switch next 0x12A-0x12D -> work int 0x20000000 = 0x1E0-0x1E3 + capture vf68(0); 0x120-0x129 none; default catch vf2C(0,0)+capture vf68(0); checkDamage FC20: isLinked(0), dmg+0x98 != getNodeTaskId(0), level check, drop item; dtor FD34; sinit FD74; ctor FDBC); rodata 0x88-0x90 (90,0); data 0x6960-0x69E0; bss 0x258-0x268; ctors 0x2C-0x30. Adds explicit ctor to ShoulderCommon header (used by matched shoulder_start/walk).

### 2026-10-07T02:19-03:00 · tool · verify · c9e919a (rsbe01_01-support) dirty 7
- verified: OK: 127/127 with mo_fighter/ft_donkey/ft_donkey_status_uniq_process_shoulder_common promoted
- Promoted mo_fighter/ft_donkey/ft_donkey_status_uniq_process_shoulder_common (ft_donkey): full-REL probe byte-identical, 127/127, independent check OK.

### 2026-10-07T02:19-03:00 · claude · checkpoint · f564b48 (rsbe01_01-support) clean
- Donkey shoulder_common SOURCE-LINKED at f564b48; shoulder_start/walk re-probed OK. Next: G&W special_lw (728).

### 2026-10-07T02:20-03:00 · claude · checkpoint · f564b48 (rsbe01_01-support) clean
- G&W special_lw ranges: text 0x12340-0x12618 (init 12340: if situation==2 && getPrevStatusKind(0)!=0x11A stop speed = getSumSpeed(1) with x/=data88[0]; if flag 0x22000013 absorber setStatus(0,1,0); execStatus 124A4: flag 0x22000012 -> absorber setStatus + onFlag(0x22000013) if not set, offFlag(0x22000012); dtor 12580; sinit 125C0; ctor 12608); data 0x9008-0x9088; bss 0x180-0x190; ctors 0x10-0x14; no rodata.

### 2026-10-07T02:23-03:00 · tool · verify · f564b48 (rsbe01_01-support) dirty 6
- verified: OK: 127/127 with mo_fighter/ft_gamewatch/ft_gamewatch_status_uniq_process_special_lw promoted
- Promoted mo_fighter/ft_gamewatch/ft_gamewatch_status_uniq_process_special_lw (ft_gamewatch): full-REL probe byte-identical, 127/127, independent check OK.

### 2026-10-07T02:23-03:00 · claude · checkpoint · 3c7e4ab (rsbe01_01-support) clean
- G&W special_lw SOURCE-LINKED at 3c7e4ab (frsp via (double) conversion; documented). Next: Donkey special_lw_loop (784), G&W special_hi_start (804).

### 2026-10-07T02:24-03:00 · claude · checkpoint · 3c7e4ab (rsbe01_01-support) clean
- Donkey special_lw_loop ranges: text 0xD634-0xD944 (execFixPosCounter D634: on flag 0x22000011 + isTouch(8): per active attack part set offset from ground-corrected point; dtor D8AC; sinit D8EC; ctor D934); rodata 0x20-0x38 (1.5,0,-2,2 + int->float double); data 0x6500-0x6580; bss 0x1D8-0x1E8; ctors 0xC-0x10. exitStatus = base copy CF1C (named).

### 2026-10-07T02:27-03:00 · tool · verify · 3c7e4ab (rsbe01_01-support) dirty 6
- verified: OK: 127/127 with mo_fighter/ft_donkey/ft_donkey_status_uniq_process_special_lw_loop promoted
- Promoted mo_fighter/ft_donkey/ft_donkey_status_uniq_process_special_lw_loop (ft_donkey): full-REL probe byte-identical, 127/127, independent check OK.

### 2026-10-07T02:27-03:00 · claude · checkpoint · 3946027 (rsbe01_01-support) clean
- Donkey special_lw_loop SOURCE-LINKED at 3946027. Batch total 14. Next: G&W special_hi_start (804).

### 2026-10-07T02:29-03:00 · claude · checkpoint · 3946027 (rsbe01_01-support) clean
- G&W special_hi_start ranges: text 0x11E94-0x121B8 (execStatus 11E94: stick tilt -> posture.setRot((angle,0,0)), setStickLR(0), updateRotYLr, updateNodeSRT, motion energy m_rotation=angle*pi/180, onFlag 0x22000011; exit 12048: next==0x19 setFloat(m84[2],0x11000000), next!=0x117 article vf44(2,0), setRot(0); dtor 12120; sinit 12160; ctor 121A8); rodata 0x48-0x58 (-1,1,0,pi/180); data 0x8F08-0x8F88; bss 0x160-0x170; ctors 0x8-0xC. initStatus = base copy 11E38 (first unit); B444 = outlined Vec3f ctor (named).

### 2026-10-07T02:33-03:00 · claude · checkpoint · 6875807 (rsbe01_01-support) clean
- G&W special_hi_start PARKED NonMatching at 6875807: 3/5; target calls outlined Vec3f ctor that MWCC inlines here. Lead: MK special_s_end execStatus triggers outlining (bisect); evidence evidence/nonmatching/gamewatch_special_hi_start/.

### 2026-10-07T02:36-03:00 · claude · checkpoint · 6875807 (rsbe01_01-support) clean
- Wario special_hi_jump ranges: text 0xE738-0xEB54 (init E738, exit E92C, dtor EABC, sinit EAFC, ctor EB44); rodata 0x60-0x70 (0, pi/180, int->float double); data 0x6848-0x6910 (own vtable/RTTI + weak ftKineticEnergyMotion RTTI group 68C4-6910); bss 0x208-0x218; ctors 0x24-0x28. Uses ftWario/ftWarioMan (RTTI 5F8/62B8) outlined getters 8C60/1EF78 (13 callers each) -> named getStatusParamHolder. Base copies CFD0/CFC4 named.

### 2026-10-07T02:39-03:00 · claude · checkpoint · 6e3a0fc (rsbe01_01-support) clean
- Wario special_hi_jump PARKED NonMatching at 6e3a0fc: 3/5, register priority only (stage object/params r31 vs target r28). include/ft/ft_wario.h added.

### 2026-10-07T02:39-03:00 · claude · checkpoint · 6e3a0fc (rsbe01_01-support) clean
- Batch status: 14 source-linked + 2 parked in Donkey/G&W/Wario; board, PROJECT_STATE, NEXT_FIGHTER_STATUS updated. Continuing with Wario special_hi_start.

### 2026-10-07T02:41-03:00 · claude · checkpoint · 6e3a0fc (rsbe01_01-support) clean
- Tested inlined-helper hypothesis for Wario hi_jump register priority (always_inline): helper inlines but registers unchanged; hypothesis rejected, file restored. Wario special_hi_start deferred (exitStatus has the same stage-object/params coalescing).

### 2026-10-07T02:41-03:00 · claude · handoff · 6e3a0fc (rsbe01_01-support) clean
- Claude three-fighter batch paused: 14 SOURCE-LINKED (Wario 3, Donkey 8, G&W 3), 2 parked NonMatching; remaining units are large or blocked (see board Next). Main clean at 6e3a0fc.
- next: Decide: continue large units (Donkey special_hi/final_loop) or integrate Codex batch first.

### 2026-10-07T02:48-03:00 · claude · claim · 6e3a0fc (rsbe01_01-support) clean
- task: Exclusive integration: Codex three-fighter batch (3277d6b 50f419a 6eae40e 0753add f028c14 84b0a71) onto main; full gates
- lease until 2026-10-07T04:48-03:00

### 2026-10-07T02:49-03:00 · claude · checkpoint · 71d6844 (rsbe01_01-support) dirty 3
- Codex batch cherry-picked (3236203 de54a7c 2114ca5 7f99849 32301bd 71d6844); appends union-resolved; fixing rev2 Yoshi/ROB split order + configure style (uncommitted). Starting build --clean + check, log claude_tools/logs/integrate_three_fighters.log.

### 2026-10-07T02:54-03:00 · claude · handoff · 9ae8a81 (rsbe01_01-support) clean
- Codex three-fighter batch integrated + verified (9ae8a81); integrated Codex worktrees/branches removed. Day closed; all work committed locally.
- next: Tomorrow: choose fighters per agent; see board Next.
