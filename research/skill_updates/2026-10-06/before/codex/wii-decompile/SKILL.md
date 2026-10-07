---
name: wii-decompile
description: Inspect and extract Nintendo Wii ISO disc images, analyze PowerPC DOL and REL binaries, and incrementally reconstruct verified C/C++ code. Use for Wii ROM decompilation, Super Smash Bros. Brawl reverse engineering, Ghidra setup, Brawl matching decompilation, and executable or asset triage. Support Claude Code and Codex with local terminal access.
---

# Wii Decompile

## Establish the target

Read the local project instructions and inspect available files and tools before changing anything. Treat decompilation as an evidence-driven engineering task, not a single ISO-to-source conversion. Separate four results: disc extraction, asset interpretation, decompiler pseudocode, and compiled matching source. Never label pseudocode as the original source or claim a complete port from extraction alone.

For the user's M2AF/Brawl-Decompile workbench or any project already configured for Rev 1, read [M2AF workbench](references/m2af-workbench.md) first and reuse its existing pipeline. Do not start revision support from scratch when it already exists. Otherwise default Brawl requests to the existing community matching project plus a small first function. Read [Brawl workflow](references/brawl.md). For other Wii titles or unsupported Brawl revisions, read [Toolchain and analysis](references/toolchain.md). Use existing authorization to inspect inputs and prepare reversible changes. Ask only for missing information that blocks the next step, such as the ISO location or desired subsystem.

## 1. Identify inputs without modifying them

Run the bundled standard-library Python script using its absolute path resolved from this skill directory:

```bash
python scripts/triage.py disc '/path/to/game.iso' --output '/path/to/work/disc-report.json'
python scripts/triage.py tree '/path/to/extracted-game' --output '/path/to/work/binary-report.json'
```

The first command reads the raw disc header, reports game ID and revision, and optionally streams a SHA-256 with `--hash`. The second lists files, hashes DOL/REL binaries, and inspects their headers. Reports refuse overwrites. Read JSON `errors` even when the command exits successfully. These checks detect basic structural problems; they do not validate Wii partition encryption, disc completeness, file authenticity, executable semantics, or REL relocation streams.

Handle ISO, compressed images, extracted trees, and executables differently. Do not parse RVZ/WBFS as raw ISO. Use a supported disc tool for those formats. Check storage before creating a second large disc copy. Preserve the original image. Record file hashes, game ID, disc revision, tool versions, repository revision, and commands. Do not infer the target revision from a filename or game ID alone.

## 2. Choose a route

- **Brawl matching source:** Verify project-supported revision and executable hashes, follow its build system, and work on its current source/configuration.
- **Understand a function or subsystem:** Extract the executable and required modules, load them with correct address mappings and relocations, then collect assembly, references, and pseudocode.
- **Models, textures, sounds, animations, or moveset data:** Use the appropriate resource parser. Route Brawl resources to BrawlCrate where supported. Do not mistake resource or moveset editing for engine C++ decompilation.
- **Native port:** First reconstruct or recompile code and design replacements for Wii OS, GX graphics, audio, input, and timing. Describe this as a separate project; do not promise portability from a matching build.

## 3. Extract and establish a reproducible baseline

Use documented local tool help and pinned upstream documentation; never invent flags or guessed download URLs. Prefer the Brawl project's extraction pipeline when using its matching build. For independent work, use decomp-toolkit or Dolphin to select the game partition and extract its filesystem and system files. Keep update partitions distinct. Locate `main.dol` and all relevant `.rel` modules; search archives if needed. Preserve relative paths, hashes, module IDs, and provenance.

Create separate input, analysis, source, and build areas. Keep images, extracted assets, keys, and generated proprietary binary material outside public source control. Use only user-provided game inputs; never include a game image or keys in the skill. Follow the upstream compiler/tool acquisition instructions and license terms rather than bundling toolchains.

First build the unchanged project. Save exact baseline status and errors. If installation or downloads are blocked, report the specific missing dependency and continue available local analysis; do not pretend a build or decompilation ran.

## 4. Analyze Wii code correctly

Treat Broadway as 32-bit big-endian PowerPC with console-specific instructions. Use a compatible DOL/REL loader and processor support. Apply DOL section load addresses and zero-initialized BSS; do not import the entire DOL as a raw blob at address zero. Resolve REL imports and section-relative relocations against the correct main executable and module set. Never equate REL file offsets with runtime addresses.

Import only version-matched symbols. Inspect calling conventions, `r2`/`r13` small-data bases, stack frames, `this` pointers, vtables, thunks, floats, and paired-single instructions. Track uncertainty explicitly. Treat strings, debug messages, and cross-references as evidence for names, not proof of source structure. Verify Ghidra's JDK and extension compatibility before installation; read the analysis reference for headless operation.

For the first target, collect function address or module/section/offset, boundaries, assembly, caller/callee references, original bytes or object identity, known types, and build configuration. Select a bounded function with useful callers and few dependencies. Avoid starting by exporting the whole game as thousands of unrelated C files.

## 5. Reconstruct and verify incrementally

1. Preserve original evidence and write a concise behavioral hypothesis.
2. Recover types, control flow, constants, object layout, side effects, and calling convention from assembly plus references.
3. Write a small candidate C/C++ implementation following the repository conventions.
4. Compile with the project's specified compiler, flags, headers, and ABI. Do not substitute host GCC/Clang and call it a binary match.
5. Compare the candidate object/function with its original using the project's objdiff configuration or documented diff tooling. Separate instruction mismatches from relocations, data/layout differences, and compiler scheduling.
6. Iterate using specific mismatch evidence. Never modify the original, expected hashes, reference assembly, or match flags to hide differences. Mark a unit matching only after the project's required comparison passes.
7. For behaviorally equivalent work, report it as nonmatching and use appropriate emulator/debugger checks or targeted tests. Compilation and plausible pseudocode alone do not establish equivalence.

Record work in a compact ledger: target identity, evidence, hypothesis, candidate file, compile command, comparison result, unresolved issues, and next action. Preserve checkpoints so another agent can resume without repeating extraction. Report completion as a measured set of functions/modules; distinguish existing upstream work from newly reconstructed code.

## Completion report

State what was identified, extracted, analyzed, reconstructed, and validated. Include exact blockers and the next executable step. If no ISO was accessible, say the skill/workflow is ready but no game decompilation was performed. Do not ask the user to upload a multi-gigabyte ISO when a local path in their coding environment will suffice.

## Portability

Keep this folder intact with `SKILL.md`, `references/`, and `scripts/`. In a local Claude Code project, place the folder at `.claude/skills/wii-decompile/`. In local Codex, use `.agents/skills/wii-decompile/`. Resolve script paths relative to the installed folder instead of assuming the terminal starts there. Chat-only agents need a connected terminal/workspace and external tools before they can execute this workflow.
