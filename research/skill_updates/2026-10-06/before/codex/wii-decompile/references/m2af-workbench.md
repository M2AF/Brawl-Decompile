# M2AF Brawl-Decompile workbench

User's project: https://github.com/M2AF/Brawl-Decompile

Inspected main at `57d051042fde40f297d6beb1a0ff9bb9c7e83a60` on 2026-10-02. Re-read current files before execution: the workbench changes independently of its separate Brawl source checkout.

## Inspect the actual workspace

Read repository instructions, root README, `research/brawltool/README.md`, `research/brawltool/cli.py`, `research/brawltool/common.py`, and relevant operations in `research/brawltool/ops.py`. Inspect current handoff/lease instructions if present locally. The public clone omits several local helpers and coordination documents, the source checkout, and parts of the toolchain. A successful workbench clone does not establish a runnable matching environment.

This workbench explicitly targets USA Rev 1 (`RSBE01_01`); do not treat it as a plain Rev 2 upstream checkout. Identify the actual user's ISO before attributing that version to it. Resolve the separate configured Brawl checkout via an explicit `--repo` or `BRAWLTOOL_REPO`; inspect its version config and current branch. Do not replace a locally adapted source checkout with a fresh upstream clone.

Use `--repo` before the subcommand. Confirm the reported checkout and branch before writing files. In isolated worktrees, preserve the tool's integration/lease restrictions. This skill does not authorize spawning parallel agents by itself.

## Run the existing verification pipeline

Run from `research/` using the appropriate Python environment:

```bash
python -m brawltool --help
python -m brawltool --repo '/absolute/path/to/brawl-checkout' build
python -m brawltool --repo '/absolute/path/to/brawl-checkout' check
python -m brawltool --repo '/absolute/path/to/brawl-checkout' rank --top 10
```

On Windows the `brawltool-cli.bat` launcher supports the same ordering; inspect its environment resolution. If a source checkout, verifier, originals, or compiler is absent, report that specific blocker. Do not invent local binaries or recover missing game inputs from an arbitrary remote download.

Require current build output confirming the expected 127 executable verifications and an independent check. This can still use retained original objects. Track source-linked units, function matches, and full-module source probes separately. Do not cite checked-in logs as evidence of a fresh successful build.

## Use evidence before promotion

For a selected actual module and unit (without its `.cpp` extension), inspect subcommand help, then use:

```text
python -m brawltool --repo <checkout> draft <module> <unit>
python -m brawltool --repo <checkout> diff <module> <unit>
python -m brawltool --repo <checkout> probe <module> <unit>
python -m brawltool --repo <checkout> review <module> <unit>
```

Use `errors <unit>` for compilation diagnostics and `variants` only after inspecting its real-source edits and restoration behavior. Avoid running variants against a file another process is editing. Treat m2c output as a draft. Review collects private evidence; it does not establish global build verification or promote anything. Interpret its exit statuses from current code/help: a nonmatch is different from a tool/precondition failure.

Inspect the current full-REL probe: which unit is replaced from source, which other units stay as original fallbacks, and which byte ranges/output are compared. A passing probe proves the selected replacement in that linkage context; it does not mean all module code was recovered.

Use the existing promotion gates when a candidate is ready: full probe, version-specific MatchingFor/allowlist update, complete build, independent check, and re-probe. Keep rollback behavior and expected hashes intact. Read the workbench's documentation requirements for techniques and undefined-behavior review. Do not use `autopilot`, `integrate`, or `cleanup` for a simple analysis request: these have broader commit/merge/delete effects. Inspect their scope and local ownership instructions if the user requests those operations.

## Resume efficiently

Inspect current source/config and private evidence before relying on progress HTML or dated logs. Preserve original inputs and target metadata. Use the project's existing journal when available; otherwise keep a small task ledger in the active workspace. Refresh status only after distinguishing newly verified results from inherited state.
