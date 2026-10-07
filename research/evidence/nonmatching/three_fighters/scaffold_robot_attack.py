import importlib.util,re,sys
from pathlib import Path
root=Path(__file__).resolve().parents[3];br=root.parent/'brawl-codex14'
spec=importlib.util.spec_from_file_location('rename',root/'claude_tools/rename_syms.py');m=importlib.util.module_from_spec(spec);spec.loader.exec_module(m)
spec=importlib.util.spec_from_file_location('splits',root/'claude_tools/mk_status_splits.py');sp=importlib.util.module_from_spec(spec);sys.modules[spec.name]=sp;spec.loader.exec_module(sp);sp.ASM_ROOT=br/'build/RSBE01_01'
u='mo_fighter/ft_robot/ft_robot_status_uniq_process_special_burner_attack.cpp'
p=br/'config/RSBE01_01/rels/ft_robot/splits.txt';block=re.search(re.escape(u)+r':\n(?:[\t ].*\n)*',p.read_text()).group(0)
p=br/'config/RSBE01_02/rels/ft_robot/splits.txt';s=p.read_text();assert u not in s;p.write_text(s.rstrip()+'\n\n'+block)
a=['ftRobotStatusUniqProcessSpecialBurnerAttack','fn_120_F174','lbl_120_data_7148','lbl_120_data_71C0','fn_120_F1B4','fn_120_F1FC','lbl_120_bss_2D4','ft_robot_status_uniq_process_special_burner_attack','fn_120_EEB4=initStatus','fn_120_EFB8=execStatus','fn_120_EFFC=execFixPos','fn_120_F10C=exitStatus']
ren=m.build_status(a);ren['fn_120_8718']='__ct__5Vec3fFfff'
items,_=sp.parse('ft_robot');data=[i for i in items if i.section=='data']
classes=['soKineticEnergy','soKineticEnergyNormal','ftKineticEnergyController','soEnable','soNullable','soSuspendable']
for cls in classes:
 string=next(d for d in data if any('.string "'+cls+'"' in l for l in d.lines))
 rtti=next(d for d in data if sp.first_word(d)==string.name and d.size in [8,12])
 name='__RTTI__'+str(len(cls))+cls
 if rtti.name!=name:ren[rtti.name]=name
for v in ['RSBE01_01','RSBE01_02']:
 p=br/'config'/v/'rels/ft_robot/symbols.txt';s=p.read_text()
 for old,new in ren.items():
  s,n=re.subn(r'^'+re.escape(old)+r' = ',lambda _:new+' = ',s,flags=re.M);assert n==1,(old,n)
 p.write_text(s)
