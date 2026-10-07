---
name: wii-codewarrior-match
description: Diagnose Wii/CodeWarrior C/C++ compilation mismatches and iteratively achieve verified binary matches. Use for Brawl objdiff analysis, register/stack differences, instruction scheduling, data/relocation mismatches, full-REL probes, compiler configuration, and source promotion gates.
---

# Wii CodeWarrior Matching

Read [mismatch diagnosis](references/mismatch-diagnosis.md) before tuning candidate source.

## Freeze a trustworthy baseline

Identify target revision, module/unit, original binary/object hash, symbols/splits, compiler executable/version, full flags, includes and linker configuration. Build unchanged inputs using the actual project toolchain. Confirm the candidate was compiled and selected for comparison; an original-object fallback can conceal broken candidate code.

For M2AF, use explicit BrawlTool checkout selection and current help. Its per-unit comparison, full-REL probe, global build and independent check are different gates. Inspect source linkage and verified allowlists, but never alter them to hide a mismatch. Do not claim a fresh pass from an old log.

Optionally snapshot exact inputs or compare output bytes with `scripts/binary_compare.py`:

```text
python <skill-dir>/scripts/binary_compare.py <original> <candidate> --limit 12
```

The helper streams hashes and counts byte differences. It returns 0 for identical bytes, 1 for differences, 2 for errors. It does not understand relocations or object equivalence; different ELF metadata can produce differing hashes while a target code region matches. Use objdiff/project checks for the comparison appropriate to each build stage.

## Diagnose before editing

Compare the first meaningful instruction/data/relocation mismatch and its dependencies. Categorize tool/configuration problems, unresolved symbols, wrong function boundaries, ABI/signature issues, control-flow differences, register lifetime/stack differences, data layout/initializers, relocation/linkage, and instruction scheduling. Resolve wrong compiler flags or types before source permutation. Keep debug-format or container differences separate from gameplay output.

Use assembly plus compiler output to test one source hypothesis at a time. Inspect signedness, promotions, casts, constant types, reference/pointer semantics, argument order, hidden parameters, and inline behavior. Use equivalent source forms only when they preserve target semantics and are supported by the compiler. Do not repair a match by changing target bytes, expected hashes, split boundaries to omit differences, or allowlist flags.

## Iterate with bounded experiments

Keep a log of hypothesis, minimal source change, compile command, comparison and side effects. Prefer changes supported by a mismatch explanation over blind mass rewrites. Inspect the workbench's `variants` implementation before using it; it edits the real source temporarily and restores it. Work on isolated copies when concurrent editing is possible. Bound any permutation search and preserve the best candidate plus verified evidence. Stop and re-evaluate if an instruction score improves while layout or semantics get worse.

Treat percentage/instruction-score improvements as diagnostics. Inspect relocations, relevant sections, BSS/layout and linkage before declaring a match. A module probe using other original units establishes a match for that source substitution in context, not decompilation of the entire module.

## Promote through the existing gates

Run the required current per-unit diff and full source replacement probe. Apply the project's version-specific promotion mechanism only after its gates pass; retain complete-build, independent-check and re-probe requirements and rollback behavior. Review undefined behavior and header effects and record required project documentation. After header shadowing or compiler setting changes, rebuild affected cached objects as required.

Report exact source-linked units and verification outcomes. Distinguish function-level matches, full-unit matches, full-module substitutions, and 127/127 outputs that still retain originals. If byte matching remains unresolved, label the candidate nonmatching and preserve the smallest next hypothesis.

## Brawl Rev 1 integration

For `M2AF/Brawl-Decompile`, inspect the current root README, `research/brawltool/README.md`, CLI implementation, and local project/handoff instructions. Target USA Rev 1 (`RSBE01_01`) only after input identity is confirmed. Resolve the separate adapted source checkout with explicit `--repo` before the command or `BRAWLTOOL_REPO`; do not replace it with upstream Rev 2. Run BrawlTool from `research/` using the configured Python environment. A public workbench clone omits its separate source checkout and some local tools. Do not treat saved logs as a fresh verification.

Use the workbench's existing `build`, `check`, `diff`, `probe`, and `review` commands after inspecting their current help. Do not equate 127/127 binary verification using original-object fallbacks with recovered source. Preserve originals, hashes, version-specific symbols, and the promotion gates. Use the user's existing authorization and local ownership rules for reversible work. Do not invoke broad autopilot/integration/cleanup actions for a narrow analysis task. Keep generated assembly and binary evidence private. Do not spawn agents unless separately authorized.

## Agent portability

Keep this folder intact. Place it in `.claude/skills/` for Claude Code or `.agents/skills/` for Codex. Resolve references/scripts relative to this skill's actual directory. Treat the skills as workflows that use installed tools; do not claim they bundle Ghidra, a compiler, an emulator, or game inputs. When inputs or tools are absent, complete available analysis and report the exact blocker.
