---
name: wii-dol-rel-analyze
description: Map and inspect Wii DOL executables and REL modules, decode module/import relationships, and resolve section/file/runtime address distinctions. Use for Brawl module analysis, Ghidra loading, relocation investigation, address translation, and executable header inspection.
---

# Wii DOL and REL Analysis

Read [address and relocation workflow](references/address-workflow.md) before address conversion or import resolution.

## Inspect structure first

Identify input revision and provenance. Inventory the main executable and relevant modules, including those inside archives. Use `scripts/inspect_binary.py` for read-only DOL/REL structural reports:

```text
python <skill-dir>/scripts/inspect_binary.py <file.dol-or-rel>
python <skill-dir>/scripts/inspect_binary.py <module.rel> --rel-section 1 --section-offset 0x20
python <skill-dir>/scripts/inspect_binary.py <main.dol> --address 0x80004000
```

Read every `errors` field. The helper inspects headers, section bounds, and import table entries; it does not validate or apply relocation streams. Its address conversion assumes structurally valid section mappings, which must be confirmed with the actual loader/config. It refuses unsupported formats and impossible mappings. Report BSS as memory-only, not a place to read bytes from the file.

## Keep four address spaces explicit

Record each location as raw file offset, section-relative offset, loader/analysis address, or observed runtime address. For REL use module ID + section index + section offset as the stable identity. Never translate a module by adding one guessed base to every section. Preserve any merged ELF's synthetic section mapping and label its addresses accordingly. Require a module's actual runtime section bases before calculating runtime locations.

For DOL, map initialized sections through declared load addresses and file offsets. Model BSS zero-initialization separately. Check section bounds, overlaps, alignment, entry point, and imported analyzer memory map. Do not import all bytes at address zero. Do not infer unused bytes are instructions.

## Resolve module dependencies

Identify REL version, module ID, section table, import entries, relocation table, and relevant prolog/epilog/unresolved hooks using documented tools. Decode relocations with decomp-toolkit or the installed compatible loader and verify against the format implementation. Record target module and section, addend, relocation type, and source location. Treat missing modules as unresolved; do not fill them with nearby symbol addresses.

Account for relocation-stream cursor rules and control records, branch range/alignment limits, and instruction-field relocations. Verify module-zero/main-executable behavior from the actual format/tool implementation rather than assuming it is an ordinary REL section. Retain relocation provenance when splitting objects or comparing candidates. Consult primary documentation and installed `--help`; do not implement relocations from memory.

## Load and analyze

Use compatible Ghidra console processor/loader support or an explicitly verified merged analysis image. Verify main sections, BSS, relocations, external references, and functions after import. Match symbols by revision and module. Confirm an address-derived hypothesis with real cross-references or debugger observations; distinguish observed runtime state from a static layout.

Create a dependency graph only if it clarifies the actual module relationships. Produce a mapping table with module/section, file offset, size, analysis base, runtime base when known, and unresolved imports. Keep unknown values unknown. Feed correctly mapped assembly to reconstruction; a structural report alone is not decompilation.

## Brawl Rev 1 integration

For `M2AF/Brawl-Decompile`, inspect the current root README, `research/brawltool/README.md`, CLI implementation, and local project/handoff instructions. Target USA Rev 1 (`RSBE01_01`) only after input identity is confirmed. Resolve the separate adapted source checkout with explicit `--repo` before the command or `BRAWLTOOL_REPO`; do not replace it with upstream Rev 2. Run BrawlTool from `research/` using the configured Python environment. A public workbench clone omits its separate source checkout and some local tools. Do not treat saved logs as a fresh verification.

Use the workbench's existing `build`, `check`, `diff`, `probe`, and `review` commands after inspecting their current help. Do not equate 127/127 binary verification using original-object fallbacks with recovered source. Preserve originals, hashes, version-specific symbols, and the promotion gates. Use the user's existing authorization and local ownership rules for reversible work. Do not invoke broad autopilot/integration/cleanup actions for a narrow analysis task. Keep generated assembly and binary evidence private. Do not spawn agents unless separately authorized.

## Agent portability

Keep this folder intact. Place it in `.claude/skills/` for Claude Code or `.agents/skills/` for Codex. Resolve references/scripts relative to this skill's actual directory. Treat the skills as workflows that use installed tools; do not claim they bundle Ghidra, a compiler, an emulator, or game inputs. When inputs or tools are absent, complete available analysis and report the exact blocker.
