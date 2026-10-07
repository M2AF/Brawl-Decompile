"""Validate the installed documentation update; no game inputs or build writes."""
from concurrent.futures import ThreadPoolExecutor
from pathlib import Path
import difflib
import hashlib
import json
import re
import subprocess
import sys

ROOT = Path(__file__).resolve().parents[3]
OUT = Path(__file__).resolve().parent
USER = Path("C:/Users/balla")
NAMES = ("wii-decompile", "wii-dol-rel-analyze", "wii-cpp-layout-recover", "wii-codewarrior-match")
VALIDATOR = USER / ".codex/skills/.system/skill-creator/scripts/quick_validate.py"


def validate(entry):
    runtime, name = entry
    folder = USER / ("." + runtime) / "skills" / name
    result = subprocess.run([sys.executable, str(VALIDATOR), str(folder)],
                            text=True, capture_output=True)
    return {"runtime": runtime, "skill": name, "exit_code": result.returncode,
            "output": (result.stdout + result.stderr).strip()}


def files(folder):
    return {p.relative_to(folder).as_posix(): hashlib.sha256(p.read_bytes()).hexdigest()
            for p in folder.rglob("*") if p.is_file() and "__pycache__" not in p.parts}


entries = [(runtime, name) for runtime in ("codex", "claude") for name in NAMES]
with ThreadPoolExecutor(max_workers=8) as pool:
    validations = list(pool.map(validate, entries))

parity = []
patch = []
changed = []
link_errors = []
for name in NAMES:
    codex = USER / ".codex/skills" / name
    claude = USER / ".claude/skills" / name
    left, right = files(codex), files(claude)
    parity.append({"skill": name, "equal": left == right, "file_count": len(left), "sha256": left})
    for runtime in ("codex", "claude"):
        folder = USER / ("." + runtime) / "skills" / name
        before = OUT / "before" / runtime / name
        for path in sorted(folder.rglob("*.md")):
            relative = path.relative_to(folder)
            prior = before / relative
            old = prior.read_text(encoding="utf-8") if prior.exists() else ""
            new = path.read_text(encoding="utf-8")
            if old != new:
                patch.extend(difflib.unified_diff(old.splitlines(True), new.splitlines(True),
                                                 fromfile=str(path) + ".before", tofile=str(path)))
                changed.append({"file": str(path), "sha256": hashlib.sha256(path.read_bytes()).hexdigest()})
            for target in re.findall(r"\]\(([^\s)]+)\)", new):
                if "://" in target or target.startswith("#"):
                    continue
                local = target.split("#", 1)[0]
                if local and not (path.parent / local).exists():
                    link_errors.append({"file": str(path), "target": target})

docs = ("PROJECT_STATE.md", "IMPLEMENTATION_SPEC.md", "FUTURE_PORT_ROADMAP.md",
        "CLAUDE_HANDOFF.md", "CODEX_RESUME.md", "STRATEGY_UPDATE_2026-10-06.md", "CLAUDE_NEXT_TASK.md")
for name in docs:
    path = ROOT / "research" / name
    for target in re.findall(r"\]\(([^\s)]+)\)", path.read_text(encoding="utf-8")):
        if "://" in target or target.startswith("#"):
            continue
        local = target.split("#", 1)[0]
        if local and not (path.parent / local).exists():
            link_errors.append({"file": str(path), "target": target})

success = all(v["exit_code"] == 0 for v in validations) and all(p["equal"] for p in parity) and not link_errors
report = {"date": "2026-10-06", "scope": "Installed skills, documentation links and dual-runtime parity only; no game build",
          "success": success, "skill_validation": validations, "folder_parity": parity,
          "changed_unique_markdown_files": len(changed), "local_link_errors": link_errors}
(OUT / "skill_changes.patch").write_text("".join(patch), encoding="utf-8")
(OUT / "changed_manifest.json").write_text(json.dumps(changed, indent=2) + "\n", encoding="utf-8")
(OUT / "validation.json").write_text(json.dumps(report, indent=2) + "\n", encoding="utf-8")
print(json.dumps({k: v for k, v in report.items() if k != "folder_parity"}, indent=2))
print("Folder parity:", ", ".join(f"{p['skill']}={p['equal']} ({p['file_count']} files)" for p in parity))
sys.exit(0 if success else 1)
