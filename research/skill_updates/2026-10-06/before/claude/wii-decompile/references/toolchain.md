# Toolchain and analysis

Use primary sources and the installed version's `--help` before running commands. Pin known working versions; do not install an arbitrary latest combination of Ghidra and plugins.

## Disc and executable tools

- decomp-toolkit: https://github.com/encounter/decomp-toolkit
- Project template for an unsupported title: https://github.com/encounter/dtk-template
- Object comparison: https://github.com/encounter/objdiff
- Emulator and debugger: https://github.com/dolphin-emu/dolphin

The toolkit exposes disc inspection/extraction/verification and DOL/REL analysis commands. Start with:

```bash
dtk --help
dtk disc info --help
dtk disc extract --help
dtk disc verify --help
dtk dol info --help
dtk rel info --help
```

Then supply inputs/output paths using that installed release's documented syntax. Use `disc info` to inspect partition identities and `disc extract` to extract the game partition. Verify which partitions and outputs the chosen command actually produced. A compressed or scrubbed image need not have the original full-disc hash; inspect verification diagnostics and extracted executable hashes rather than declaring corruption from container size alone.

For a new matching project, use the toolkit template after inspecting its current instructions. Keep section splits, symbol maps, linker script, relocations, and compiler settings under version control. Take special care when merging DOL/REL analysis images: preserve the tool's section/module mapping and do not report synthetic merged addresses as original runtime addresses.

## Ghidra

- Ghidra and its current installation/headless documentation: https://github.com/NationalSecurityAgency/ghidra
- DOL/REL loader and integrated console language support: https://github.com/Cuyler36/Ghidra-GameCube-Loader
- Historical language project, now integrated into the loader: https://github.com/aldelaro5/ghidra-gekko-broadway-lang

Select the compatible 32-bit big-endian console processor/loader reported by the installed extension. Do not hardcode a language ID based on an old tutorial. Confirm DOL sections and entry point, module imports/relocations, external references, small-data register assumptions, and instruction decoding before trusting pseudocode. Unresolved paired-single operations or bad function boundaries can make clean-looking output wrong.

For headless work, inspect the shipped `support/analyzeHeadless` help and documentation. A typical command shape is:

```text
<analyzeHeadless> <project-directory> <project-name> -import <main.dol> -scriptPath <script-directory> -postScript <export-script> <script-arguments>
```

This is a template, not a ready command: supply an installed compatible loader, actual paths, and an existing tested Ghidra script. On Windows use the provided launcher. Use a dedicated analysis project and bounded analysis timeout. Verify imports and analyzer logs. Headless Ghidra does not automatically emit a rebuildable C++ project; provide a script through the supported API for selected functions only when needed, test it on the installed version, and retain decompiler warnings and per-function failures alongside pseudocode.

Export function metadata, assembly and cross-references with any pseudocode. Keep decompiler-generated types distinct from verified structures. Apply GQR assumptions only when established from executable initialization or runtime evidence. Use Dolphin's debugger to test a specific hypothesis after mapping the correct version/module, and record the relevant state and observation.

## Validation levels

| Result | Required evidence |
|---|---|
| Identified image | Header, provenance, optional hash; identity still provisional |
| Extracted files | Tool success, paths, selected partition, file inventory |
| Analyzed function | Correct mapping, boundaries, relocations, assembly and references |
| Compilable candidate | Successful target toolchain build |
| Matching candidate | Project comparison for code plus relevant relocations/data |
| Behavioral candidate | Explicit tested scenarios and remaining limitations |
| Working port | Runtime implementation and hardware-service replacements validated |

Never collapse these levels into a single claim that the ROM was decompiled.
