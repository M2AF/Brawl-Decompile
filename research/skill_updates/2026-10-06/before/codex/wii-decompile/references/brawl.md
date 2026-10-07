# Brawl workflow

## Start with the existing matching project

Primary project: https://github.com/doldecomp/brawl

Checked 2026-10-02: the README lists `RSBE01_02` (USA Rev 2). Treat this as a dated observation; recheck the current checkout before use. The raw header is expected to identify `RSBE01` with revision byte 2, but header identity is insufficient: modified or incomplete images can keep the same header. Confirm extracted binary hashes against the selected project configuration. Never rename a PAL, Japanese, Korean, or different USA revision to make it appear supported. Do not assume an undocumented version exists because `--version` is accepted.

In a fresh work directory, inspect the current README, license, configuration and local instructions. Standard documented bootstrap:

```bash
git clone https://github.com/doldecomp/brawl.git
cd brawl
git submodule update --init --recursive
```

Supply the verified image under `orig/RSBE01_02/` following the checkout's README. Retain the original; check free disk space before copying. Then:

```bash
python configure.py --help
python configure.py
ninja
```

Inspect generated `objdiff.json` and select a configured object in objdiff after the unchanged build succeeds. Save compiler and toolkit versions from the checkout. Keep the baseline and do not override failed expected hashes. Follow current OS-specific dependencies: native Windows is recommended upstream; Linux wrappers and macOS compatibility requirements vary. Do not execute blanket security-setting changes automatically.

## Locate engine code versus resources

Inventory `main.dol`, relocatable modules, archives, fighter resources, stage resources, and audio separately. Use actual extracted paths rather than guessing a fighter's module name. Match symbols to the exact module and revision. Account for modules loaded on demand; a function may not exist in the main executable.

Use BrawlCrate for supported Brawl resource formats, with backups and its current documentation:
https://github.com/soopercool101/BrawlCrate

Preserve moveset commands as data interpreted by an engine; exporting those scripts is different from reconstructing the engine itself. For a gameplay question such as hitstun or knockback, find data consumers and caller references before assigning a plausible-looking routine that name.

## First milestone

Deliver a disc/version report, unchanged build result, executable/module inventory, and one selected function's evidence. If a compatible baseline is established, reconstruct and compare that function. If the image is unsupported, continue independent extraction and analysis while reporting matching against the supported revision as blocked. If no ISO is present, prepare commands and ask for its local location; do not fabricate its version or claim a successful build.

## Revision 1 adaptation

First check whether an existing fork/workbench already provides Rev 1 support. For M2AF/Brawl-Decompile, follow [the workbench reference](m2af-workbench.md), which targets USA Rev 1 with a separately supplied source checkout. The following adaptation applies only when the selected source checkout genuinely lacks that target.

For a user reporting Revision 1, confirm the region as well as byte 7; USA Rev 1 should identify `RSBE01` with revision 1. Treat Rev 1 as unsupported by the documented matching configuration above until the actual checkout proves otherwise. Extraction, independent analysis, and resource inspection can proceed on that ISO.

To add a matching target, inspect how the checkout enumerates versions, selects compiler options, names modules, checks hashes, and builds each REL. Use Rev 2's configuration as a structural starting point only in an isolated development branch. Establish Rev 1's own executable/module hashes, section layouts, module IDs, relocation/import tables, symbols, splits, and expected outputs. Add a Rev 1 identifier following the checkout's conventions; do not imply that such an identifier already exists.

Align functions between revisions using actual instruction/control-flow patterns, strings, references, and module context. Validate each inferred symbol address individually. Do not copy Rev 2 addresses, translate every symbol by one global offset, or keep Rev 2 expected hashes. Record confidence and leave ambiguous symbols unknown. Reuse source only after comparing corresponding functions and compiling against Rev 1's correct settings.

The first adaptation milestone is an unchanged baseline that reconstructs Rev 1 outputs using the project's normal retained binary/assembly fallback. This baseline is build infrastructure, not newly decompiled source. Check DOL and REL outputs independently before attempting matching source changes. If the project pipeline cannot retain unsupported units or lacks required metadata, report that concrete limitation and retain independent Ghidra analysis as the next useful step. Never request another ROM revision as a prerequisite for analyzing the supplied Rev 1 image.
