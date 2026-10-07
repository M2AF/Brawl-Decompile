# Wii skill strategy update — October 6, 2026

Four installed skills were updated in both `.codex/skills` and `.claude/skills`:
wii-decompile, wii-dol-rel-analyze, wii-cpp-layout-recover and
wii-codewarrior-match. The update covers bounded local recognition, hardware/API
inventories, confidence/provenance, established compiler settings, privacy and
matching gates. Analysis helper implementation remains a next task.

`before/` and `before_manifest.json` preserve the prior Markdown files and hashes.
`skill_changes.patch` shows the generic documentation edits; `changed_manifest.json`
records the 12 changed unique files. These contain no target disassembly.
`revise_skills.py` is the one-time migration record and expects the original
anchors/new-file absence; do not rerun it against the updated installations.

Run the safe read-only validation against the installations with system Python:

```text
python research/skill_updates/2026-10-06/validate_update.py
```

It validates eight skill folders, compares whole-folder SHA-256 manifests across
runtimes, checks local Markdown links and refreshes this directory's report/diff.
It uses system Python's existing PyYAML for the skill-creator validator. It does
not build the game or inspect proprietary game inputs.

Current plan: `research/STRATEGY_UPDATE_2026-10-06.md`.
Claude's next task: `research/CLAUDE_NEXT_TASK.md`.
