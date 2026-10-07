# Mismatch diagnosis

Primary comparison tools:
https://github.com/encounter/objdiff
https://github.com/encounter/decomp-toolkit

Project-specific wrapper:
https://github.com/M2AF/Brawl-Decompile

Inspect the actual checkout's tool versions, command help, source-link mechanism, and promotion implementation. No instruction-score threshold substitutes for its required complete comparisons.

| Difference | First evidence to inspect | Candidate investigation |
|---|---|---|
| Entire prologue/ABI differs | Compiler, flags, function signature | Hidden return/this parameters, ABI configuration |
| Load/store width differs | Field/type and extension instructions | Signedness, narrowing, pointer versus aggregate |
| Registers or spill slots differ | Value lifetimes, expression order | Temporaries, calls, aliasing, inlining |
| Branch structure differs | Conditions and CFG | Short-circuit order, loop form, switch construction |
| Same code but different references | Relocations and symbol binding | Linkage, section, symbol identity, split ownership |
| Constants/data differ | Exact literals, precision, initialization | Numeric type, ordering, alignment and static lifetime |
| Function match but REL probe fails | Full linkage and untouched sections | Data/BSS, relocation streams, padding, other source units |
| Build passes while candidate fails | Build rule and fallback selection | Confirm candidate is actually linked |

Preserve input hashes, command lines and before/after diffs. Byte comparisons are meaningful only for corresponding output representations. Compare final DOL/REL bytes when a full byte match is the target; use relocation-aware object diagnostics for intermediate ELF objects.

## Minimal experiment record

Capture target unit/function, mismatch location, proposed cause, one source change, target compiler command, object comparison, relevant data/relocations, module probe result, and decision to retain/revert. Do not allow unattended variations to race another writer or leave temporary modifications behind.

For M2AF, a review is private evidence collection. Promotion retains probe → matching/allowlist update → global verification → independent check → re-probe with rollback. Record the required techniques/undefined-behavior review. The selected worktree and real source checkout matter as much as a clean-looking diff.
