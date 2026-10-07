import importlib.util, re
from pathlib import Path
root=Path(__file__).resolve().parents[3]
spec=importlib.util.spec_from_file_location('rename',root/'claude_tools/rename_syms.py')
m=importlib.util.module_from_spec(spec);spec.loader.exec_module(m)
args=['ftPurinStatusUniqProcessSpecialHi','fn_124_BBB8','lbl_124_data_5BE8','lbl_124_data_5C58','fn_124_BBF8','fn_124_BC40','lbl_124_bss_23C','ft_purin_status_uniq_process_special_hi','fn_124_BA30=initStatus','fn_124_BAB0=execStatus','fn_124_BAB4=execFixPos','fn_124_BBB4=exitStatus']
for ver in ['RSBE01_01','RSBE01_02']:
 p=root.parent/'brawl-codex14/config'/ver/'rels/ft_purin/symbols.txt'
 s=p.read_text()
 for old,new in m.build_status(args).items():
  s,n=re.subn(r'^'+re.escape(old)+r' = ',lambda _:new+' = ',s,flags=re.M)
  assert n==1,(ver,old,n)
 p.write_text(s)
