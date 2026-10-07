---
name: wii-cpp-layout-recover
description: Recover Wii/CodeWarrior C++ classes, field layouts, inheritance, vtables, RTTI candidates, constructors, destructors, and adjustment thunks from binary evidence. Use when Brawl decompilation needs verified headers, object sizes, virtual-call decoding, or C++ context for m2c/Ghidra.
---

# Wii C++ Layout Recovery

Read [layout evidence patterns](references/layout-patterns.md) before emitting class declarations.

## Establish the ABI and evidence

Identify exact game revision, module, compiler settings, existing headers, symbol demangler, and known ABI behavior. Preserve raw mangled names beside interpreted names. Treat names/types from a different revision or fan-maintained header as hypotheses until checked against this target. Do not assume an Itanium-style vtable or desktop pointer size applies to CodeWarrior.

Collect allocation sites, initialization calls, constructors/destructors, vptr stores, virtual call sequences, direct field accesses, object copies, array strides, RTTI-like structures, and adjustment thunks. Trace whether the base register is the complete object, a base subobject, an embedded member, or a transient pointer. Check when constructors overwrite an inherited vptr and when destructors restore it.

## Build an evidence table

For each candidate field record offset, width, access instruction, read/write direction, value source, candidate type, and confidence. Distinguish verified access width from exact declared type. A 4-byte store can be a pointer, float bits, integer, enum, or part of an aggregate. Infer arrays from index scaling and repeated bounded accesses, not repeated offsets alone.

Collect total-size evidence from allocation, constructor clearing, copy length, alignment, and array stride independently. Do not equate the largest observed field end with complete object size. Leave unobserved gaps as explicitly sized unknown regions only when their boundaries are justified. Preserve alignment and padding; do not force packed layout to make a guess fit.

## Recover virtual dispatch and inheritance

Trace indirect dispatch from object to vptr to slot to call. Verify the table region, relocation targets, entry stride, metadata entries and slot numbering using the actual ABI. Distinguish function tables from arrays of callbacks and jump tables. Interpret thunks as pointer adjustment plus a call/tail-call when that matches their instructions. Do not count an adjustment thunk as a separate semantic method.

Require evidence for base-subobject offsets and relationships; adjacent vptrs alone do not prove multiple inheritance. Separate embedded polymorphic members from bases. Cross-check constructor/destructor ordering and `this` adjustments. Report RTTI and dynamic type assertions as tentative when metadata is missing or ambiguous.

## Emit minimal usable declarations

Prefer adding verified members to existing project headers over duplicating a parallel class universe. Write the smallest declaration needed for the current function, using the project's naming and ABI conventions. Keep unknown fields and guessed semantic names clearly marked. Verify declarations with the actual target compiler and suitable size/offset checks supported by the project. Use `offsetof` only for types where the language and compiler support it; never assume a host compiler's layout validates a polymorphic target class.

Recompile affected units and compare memory offsets, vtables, relocations, method symbols, and source-link behavior. Check that new headers do not silently shadow unrelated declarations. In BrawlTool perform a clean rebuild after adding/shadowing headers when required by its build cache. Report layout confidence independently of source matching.

## Deliver the result

Provide a field/slot table, allocation/stride evidence, candidate inheritance diagram only when useful, minimal header changes, unresolved alternatives, target-compiler checks, and affected-unit comparison results. If evidence is sparse, deliver partial declarations and an explicit next observation instead of an invented full class.

## Brawl Rev 1 integration

For `M2AF/Brawl-Decompile`, inspect the current root README, `research/brawltool/README.md`, CLI implementation, and local project/handoff instructions. Target USA Rev 1 (`RSBE01_01`) only after input identity is confirmed. Resolve the separate adapted source checkout with explicit `--repo` before the command or `BRAWLTOOL_REPO`; do not replace it with upstream Rev 2. Run BrawlTool from `research/` using the configured Python environment. A public workbench clone omits its separate source checkout and some local tools. Do not treat saved logs as a fresh verification.

Use the workbench's existing `build`, `check`, `diff`, `probe`, and `review` commands after inspecting their current help. Do not equate 127/127 binary verification using original-object fallbacks with recovered source. Preserve originals, hashes, version-specific symbols, and the promotion gates. Use the user's existing authorization and local ownership rules for reversible work. Do not invoke broad autopilot/integration/cleanup actions for a narrow analysis task. Keep generated assembly and binary evidence private. Do not spawn agents unless separately authorized.

## Agent portability

Keep this folder intact. Place it in `.claude/skills/` for Claude Code or `.agents/skills/` for Codex. Resolve references/scripts relative to this skill's actual directory. Treat the skills as workflows that use installed tools; do not claim they bundle Ghidra, a compiler, an emulator, or game inputs. When inputs or tools are absent, complete available analysis and report the exact blocker.
