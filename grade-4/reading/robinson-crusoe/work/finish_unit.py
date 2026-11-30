#!/usr/bin/env python3
from pathlib import Path
import json,os,subprocess
W=Path(__file__).resolve().parent;U=W.parent;R=U.parents[2];T=Path.home()/'.claude/skills/lesson-comic/tools'
def run(args,env=None):subprocess.run([str(a) for a in args],cwd=R,check=True,env=env)
run(['python3',W/'merge_proofread.py'])
p=W/'readme-sources.md';marker='\n## Recorded chapter decisions\n';s=p.read_text().split(marker)[0]+marker
for n in range(1,14):
 q=W/f'ch{n:02d}'/'tg-edits.md'
 if q.exists():
  t=q.read_text();s+=f'\n### Chapter {n}\n\n'+('\n'.join(t.splitlines()[1:]) if t.startswith('#') else t)+'\n'
p.write_text(s)
run(['python3',T/'build-readme.py',U]);run(['python3',T/'codex-review.py','run',U,'--unit']);run(['python3',T/'codex-review.py','check','--unit',U])
for c in json.loads((U/'unit.json').read_text())['chapters'][:6]:
 run(['python3',T/'build-page.py',U/c['slug']]);run(['node',T/'qa.js',U/c['slug']]);run(['python3',T/'codex-review.py','check',U/c['slug']])
env=os.environ.copy();env['PYTHONPATH']=str(W/'guard');env['TMPDIR']=str(W/'tmp');run(['python3',T/'build-index.py',R],env)
run(['python3',W/'final_checks.py'])
base=json.loads((W/'rc1-base.json').read_text());basecommit=base.get('base') or base.get('commit') or '0192d9d7855dc38b89c9becf85178b5c294ee2ed'
run(['git','diff','--exit-code',basecommit,'--','grade-4/reading/robinson-crusoe/ch0[7-9]*','grade-4/reading/robinson-crusoe/ch1[0-3]*'])
paths=[U/'README.md',U/'unit.json',U/'index.html',R/'index.html']+[U/c['slug']/'index.html' for c in json.loads((U/'unit.json').read_text())['chapters'][:6]];run(['git','add',*paths])
if subprocess.run(['git','diff','--cached','--quiet'],cwd=R).returncode:run(['git','commit','-m','Robinson Crusoe Ch 1–6: final sources and unit review'])
run(['python3',W/'lane_ops.py','checkpoint',6]);run(['git','status','--short'])
assert not subprocess.check_output(['git','status','--porcelain'],cwd=R).strip(),'Working tree is not clean'
print('UNIT COMPLETE: REVIEW OK; protected chapters unchanged; clean working tree',flush=True)
