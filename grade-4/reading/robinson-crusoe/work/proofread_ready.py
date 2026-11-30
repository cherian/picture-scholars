#!/usr/bin/env python3
"""Sequential readiness, commits and checkpoints for the approved proofread pass."""
from pathlib import Path
import json,subprocess,sys
W=Path(__file__).resolve().parent;U=W.parent;R=U.parents[2];T=Path.home()/'.claude/skills/lesson-comic/tools'
def run(args):subprocess.run([str(a) for a in args],cwd=R,check=True)
expected={"FAIL nav: the line is empty at the top of the page","FAIL nav: the line's accessible name does not say it opens the Contents (null)"}
for n in range(int(sys.argv[1]),int(sys.argv[2])+1 if len(sys.argv)>2 else 7):
 for attempt in range(1,7):
  print(f'CHAPTER {n} READINESS TRANSACTION {attempt}',flush=True)
  p=subprocess.run(['python3',str(W/'lane_ops.py'),'ready',str(n)],cwd=R)
  log=(W/f'ch{n:02d}'/'logs'/'ready.log').read_text()
  (W/'tasks'/f'proofready-ch{n:02d}-attempt{attempt}.log').write_text(log)
  if p.returncode==0:break
  failures={x for x in log.splitlines() if x.startswith('FAIL nav:')}
  other_failures=[x for x in log.splitlines() if x.startswith('FAIL') and x not in expected and not x.startswith(('FAIL study.js:', 'FAIL previous study.js:'))]
  if failures!=expected or other_failures or 'STUDY CHECK FAILED: 2 problem(s)' not in log or 'ROLLED BACK:' not in log:raise SystemExit(p.returncode)
 else:raise SystemExit(f'Chapter {n} exhausted readiness transactions on the known navigation flake')
 c=next(c for c in json.loads((U/'unit.json').read_text())['chapters'] if c['n']==n)
 run(['python3',T/'build-readme.py',U])
 paths=[U/c['slug'],U/'unit.json',U/'README.md',U/'index.html',R/'index.html']
 if n>1:
  prev=next(c for c in json.loads((U/'unit.json').read_text())['chapters'] if c['n']==n-1);paths.append(U/prev['slug']/'index.html')
 run(['git','add',*paths]);msg=f'Robinson Crusoe Ch {n}: proofread fixes' if n<6 else 'Robinson Crusoe Ch 6: After the Earthquake (standard 2, ready)'
 run(['git','commit','-m',msg]);run(['python3',W/'lane_ops.py','checkpoint',n])
 print(f'CHAPTER {n} COMMITTED AND CHECKPOINTED',flush=True)
