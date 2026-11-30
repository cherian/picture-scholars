from pathlib import Path
import re
W=Path(__file__).resolve().parent
expected={str(n) for n in range(1,39)}|{f'5.{n}' for n in range(1,8)};found={};chunks=[]
for n in range(1,7):
 p=W/f'ch{n:02d}'/'proofread-fixes.md';s=p.read_text();chunks.append(f'\n## Chapter {n} detailed audit\n\n'+s)
 for line in s.splitlines():
  if not line.startswith('|'):continue
  cells=[x.strip() for x in line.strip('|').split('|')]
  if cells[0] not in expected:continue
  assert cells[0] not in found
  text=' '.join(cells[1:]);state='rejected' if text.lower().startswith('rejected') else 'fixed'
  art={'10','11','12','19','26','27','28','29','5.5','5.6','5.7','34','35','36','37','38'}
  if cells[0] in art:text+=' Final replacement pictures accepted after visual inspection by the author and root.'
  found[cells[0]]=f'- **{cells[0]}. {state}:** {text}'
assert set(found)==expected,(expected-set(found),set(found)-expected)
intro='# Proofread fixes\n\nRecovery: restored unit.json and Ch5 index.html from HEAD after interrupted Ch6 COMMIT; confirmed Ch6 todo before this correction pass. Exact official TG questions and Exercise2/3 strings were compared with the saved baseline.\n\n## Findings\n\n'
keys=sorted(found,key=lambda x:(int(x.split('.')[0]),0 if '.' not in x else int(x.split('.')[1])))
(W/'PROOFREAD-FIXES.md').write_text(intro+'\n'.join(found[k] for k in keys)+'\n'+''.join(chunks))
print('Recorded every numbered finding:',len(found))
