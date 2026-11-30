from pathlib import Path
import json,subprocess,sys
W=Path(__file__).resolve().parent;U=W.parent;R=U.parents[2];T=Path.home()/'.claude/skills/lesson-comic/tools'
def run(args): subprocess.run([str(a) for a in args],cwd=R,check=True)
for n in range(int(sys.argv[1]),7):
 cs=json.loads((U/'unit.json').read_text())['chapters'];c=next(c for c in cs if c['n']==n)
 if c['status']!='ready':run(['python3',W/'lane_ops.py','ready',n])
 run(['python3',T/'build-readme.py',U])
 paths=[U/c['slug'],U/'unit.json',U/'README.md',U/'index.html',R/'index.html']
 if n>1:paths.append(U/next(x for x in cs if x['n']==n-1)['slug']/'index.html')
 run(['git','add',*paths]);run(['git','commit','-m',f'Robinson Crusoe Ch {n}: {c["title"]} (standard 2, ready)'])
 run(['python3',W/'lane_ops.py','checkpoint',n])
