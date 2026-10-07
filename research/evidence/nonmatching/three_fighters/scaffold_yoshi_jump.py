import importlib.util,re
from pathlib import Path
root=Path(__file__).resolve().parents[3];br=root.parent/'brawl-codex14'
spec=importlib.util.spec_from_file_location('rename',root/'claude_tools/rename_syms.py');m=importlib.util.module_from_spec(spec);spec.loader.exec_module(m)
u='mo_fighter/ft_yoshi/ft_yoshi_status_uniq_process_jump_aerial.cpp'
p=br/'config/RSBE01_01/rels/ft_yoshi/splits.txt';block=re.search(re.escape(u)+r':\n(?:[\t ].*\n)*',p.read_text()).group(0)
p=br/'config/RSBE01_02/rels/ft_yoshi/splits.txt';s=p.read_text();assert u not in s;p.write_text(s.rstrip()+'\n\n'+block)
a=['ftYoshiStatusUniqProcessJumpAerial','fn_95_FAC4','lbl_95_data_7E70','lbl_95_data_7EE0','fn_95_FB04','fn_95_FB4C','lbl_95_bss_3AC','ft_yoshi_status_uniq_process_jump_aerial','fn_95_F938=execStatus','fn_95_FA74=exitStatus']
for v in ['RSBE01_01','RSBE01_02']:
 p=br/'config'/v/'rels/ft_yoshi/symbols.txt';s=p.read_text()
 for old,new in m.build_status(a).items():
  s,n=re.subn(r'^'+re.escape(old)+r' = ',lambda _:new+' = ',s,flags=re.M);assert n==1,(old,n)
 p.write_text(s)
p=br/'include/ft/ft_common_data_accesser.h';s=p.read_text();s=s.replace('struct ftData {','// Yoshi aerial-jump parameter record. Original type/member names unknown.\nstruct ftDataSection8C {\n    int m_00; // Signed duration used by the aerial-jump status.\n};\n\nstruct ftData {');s=s.replace('u8 _8C[0xA4 - 0x8C];','ftDataSection8C* m_8C;\n    u8 _90[0xA4 - 0x90];');p.write_text(s)
