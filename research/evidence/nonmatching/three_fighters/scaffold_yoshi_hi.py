import importlib.util,re
from pathlib import Path
root=Path(__file__).resolve().parents[3];br=root.parent/'brawl-codex14'
spec=importlib.util.spec_from_file_location('rename',root/'claude_tools/rename_syms.py');m=importlib.util.module_from_spec(spec);spec.loader.exec_module(m)
u='mo_fighter/ft_yoshi/ft_yoshi_status_uniq_process_special_hi.cpp'
p=br/'config/RSBE01_01/rels/ft_yoshi/splits.txt';block=re.search(re.escape(u)+r':\n(?:[\t ].*\n)*',p.read_text()).group(0)
p=br/'config/RSBE01_02/rels/ft_yoshi/splits.txt';s=p.read_text();assert u not in s;p.write_text(s.rstrip()+'\n\n'+block)
a=['ftYoshiStatusUniqProcessSpecialHi','fn_95_13824','lbl_95_data_83D8','lbl_95_data_8448','fn_95_13864','fn_95_138AC','lbl_95_bss_41C','ft_yoshi_status_uniq_process_special_hi','fn_95_135D4=initStatus']
for v in ['RSBE01_01','RSBE01_02']:
 p=br/'config'/v/'rels/ft_yoshi/symbols.txt';s=p.read_text()
 for old,new in m.build_status(a).items():
  s,n=re.subn(r'^'+re.escape(old)+r' = ',lambda _:new+' = ',s,flags=re.M);assert n==1,(old,n)
 p.write_text(s)
p=br/'include/ft/ft_common_data_accesser.h';s=p.read_text().replace('struct ftDataSection80 {\n    u8 _00[0x18];','struct ftDataSection80 {\n    float m_00;\n    float m_04;\n    float m_08;\n    float m_0C;\n    float m_10;\n    u8 _14[4];');p.write_text(s)
