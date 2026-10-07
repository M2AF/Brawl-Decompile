import importlib.util,re
from pathlib import Path
root=Path(__file__).resolve().parents[3];br=root.parent/'brawl-codex14'
spec=importlib.util.spec_from_file_location('rename',root/'claude_tools/rename_syms.py');m=importlib.util.module_from_spec(spec);spec.loader.exec_module(m)
u='mo_fighter/ft_yoshi/ft_yoshi_status_uniq_process_final_start.cpp'
p=br/'config/RSBE01_01/rels/ft_yoshi/splits.txt';block=re.search(re.escape(u)+r':\n(?:[\t ].*\n)*',p.read_text()).group(0)
p=br/'config/RSBE01_02/rels/ft_yoshi/splits.txt';s=p.read_text();assert u not in s;p.write_text(s.rstrip()+'\n\n'+block)
a=['ftYoshiStatusUniqProcessFinalStart','fn_95_14420','lbl_95_data_85C0','lbl_95_data_8638','fn_95_14460','fn_95_144A8','lbl_95_bss_45C','ft_yoshi_status_uniq_process_final_start','fn_95_14378=initStatus']
ren=m.build_status(a);cls='ftYoshiStatusUniqProcessFinalCommon';c=str(len(cls))+cls
ren.update({'fn_95_142E0':'__dt__'+c+'Fv','fn_95_14368':'__ct__'+c+'Fv','lbl_95_data_8548':'__vt__'+c,'lbl_95_data_85B8':'__RTTI__'+c})
for old,meth,suffix in [('fn_95_13B78','execStatus',''),('fn_95_13F70','execFixPosCounter',''),('fn_95_14168','execFixPos',''),('fn_95_14228','exitStatus','i'),('fn_95_142D8','checkDamage','Pv')]:ren[old]=meth+'__'+c+'FP16soModuleAccesser'+suffix
for v in ['RSBE01_01','RSBE01_02']:
 p=br/'config'/v/'rels/ft_yoshi/symbols.txt';s=p.read_text()
 for old,new in ren.items():
  s,n=re.subn(r'^'+re.escape(old)+r' = ',lambda _:new+' = ',s,flags=re.M);assert n==1,(old,n)
 p.write_text(s)
