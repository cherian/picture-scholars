from pathlib import Path
import subprocess
W=Path(__file__).resolve().parent;R=W.parent.parents[2]
for script,args in [('proofread_ready.py',['2','6']),('finish_unit.py',[])]:
 subprocess.run(['python3','-u',str(W/script),*args],cwd=R,check=True)
print('ALL PROOFREAD WORK COMPLETE',flush=True)
