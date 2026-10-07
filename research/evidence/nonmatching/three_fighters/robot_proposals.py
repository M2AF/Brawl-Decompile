import importlib.util,sys
from pathlib import Path
root=Path(__file__).resolve().parents[3]
s=importlib.util.spec_from_file_location('splits',root/'claude_tools/mk_status_splits.py');m=importlib.util.module_from_spec(s);sys.modules[s.name]=m;s.loader.exec_module(m)
m.ASM_ROOT=root.parent/'brawl-codex14/build/RSBE01_01'
sys.argv=['mk_status_splits.py','ft_robot','--prefix','ftRobot'];m.main()
