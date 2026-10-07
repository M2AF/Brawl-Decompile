"""Validate both installed scoped-lease packages and write parity evidence."""
import hashlib
import json
from pathlib import Path
import subprocess
import sys

home = Path("C:/Users/balla")
files = ["SKILL.md", "references/protocol.md", "scripts/handoff.py", "scripts/scoped_leases.py", "scripts/test_scoped_leases.py"]
report = {"files": {}, "tests": {}, "skill_validation": {}}
for runtime in ("codex", "claude"):
    root = home / ("." + runtime) / "skills/agent-handoff"
    report["files"][runtime] = {file: hashlib.sha256((root / file).read_bytes()).hexdigest() for file in files}
    result = subprocess.run([sys.executable, str(root / "scripts/test_scoped_leases.py")], capture_output=True, text=True)
    report["tests"][runtime] = {"exit_code": result.returncode, "output": result.stdout + result.stderr}
    result = subprocess.run([sys.executable, str(home / ".codex/skills/.system/skill-creator/scripts/quick_validate.py"), str(root)], capture_output=True, text=True)
    report["skill_validation"][runtime] = {"exit_code": result.returncode, "output": result.stdout + result.stderr}
report["byte_identical"] = report["files"]["codex"] == report["files"]["claude"]
report["passed"] = report["byte_identical"] and all(result["exit_code"] == 0 for group in ("tests", "skill_validation") for result in report[group].values())
Path(__file__).with_name("validation.json").write_text(json.dumps(report, indent=2) + "\n")
print(json.dumps({"passed": report["passed"], "byte_identical": report["byte_identical"]}))
sys.exit(0 if report["passed"] else 1)
