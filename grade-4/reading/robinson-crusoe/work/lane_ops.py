#!/usr/bin/env python3
"""Lane-local integration helpers; never changes the lesson-comic tools."""
import collections,hashlib,json,os,re,subprocess,sys
from pathlib import Path
W=Path(__file__).resolve().parent; U=W.parent; R=U.parents[2]
T=Path.home()/'.claude/skills/lesson-comic/tools'
def note(s):
    with (W/'LANE-NOTES.md').open('a') as f:f.write(s+'\n')
def manifest():return json.loads((U/'unit.json').read_text())
def chapter(n):return next(c for c in manifest()['chapters'] if c['n']==n)
def protect():
    original=json.loads((W/'rc1-base.json').read_text()); bad=[]
    for p,h in original['protected'].items():
        p=R/p
        if not p.exists() or hashlib.sha256(p.read_bytes()).hexdigest()!=h:bad.append(str(p))
    assert not bad, 'Protected files changed: '+str(bad)
    print('PROTECTED OK: Ch7–13 byte-identical ('+str(len(original['protected']))+' files)')
def ready(n):
    c=chapter(n); ch=U/c['slug']; back=W/f'ch{n:02d}'/'ready-snapshots'; back.mkdir(exist_ok=True)
    saved={}
    for old in manifest()['chapters']:
        if old['status']=='ready':
            p=U/old['slug']/'index.html'; saved[old['n']]=(p,p.read_bytes()); (back/f'ch{old["n"]:02d}.html').write_bytes(p.read_bytes())
    env=os.environ.copy(); env['PYTHONPATH']=str(W/'guard'); env['TMPDIR']=str(W/'tmp'); env['PYTHONUNBUFFERED']='1'; env['PATH']=str(W/'bin')+os.pathsep+env['PATH']
    log=W/f'ch{n:02d}'/'logs'/'ready.log'
    with log.open('w') as f:r=subprocess.run(['python3',str(T/'ready.py'),str(ch),'--root',str(R)],stdout=f,stderr=subprocess.STDOUT,env=env)
    for old_n,(p,old) in saved.items():
        new=p.read_bytes()
        if old==new:continue
        if old_n==n and r.returncode==0:continue
        if old_n<7 and old_n==n-1 and r.returncode==0:
            pat=rb'<p class="next" id="next">.*?</p>'; current=re.search(pat,new)
            assert current, 'Missing new Next line'
            replacement,count=re.subn(pat,lambda _:current[0],old); assert count==1
            p.write_bytes(replacement); note(f'Ch{n}: preserved Ch{old_n} page except intended Next line.')
        else:p.write_bytes(old); note(f'Ch{n}: restored already-ready Ch{old_n} page byte-for-byte.')
    protect(); print(log.read_text()[-5000:]); note(f'Ch{n}: ready.py exit {r.returncode}; full log {log.relative_to(U)}.');sys.exit(r.returncode)
def counts(n):
    c=chapter(n);s=(U/c['slug']/'data.js').read_text();d=json.loads(s[s.index('{'):s.rindex('}')+1]);sections=collections.Counter(p['sec'] for p in d['panels'])
    s=f'Ch{n}: panels {len(d["panels"])} by section {dict(sections)}; quiz {len(d["mc"]["items"])}; Fact/Fib {len(d["tf"]["items"])}; fill {sum(len(x["a"]) for b in d["fill"]["banks"] for x in b["items"])} blanks; Q&A {len(d["qa"]["items"])}; deep {len(d["deep"])}.'
    print(s);note(s)
def checkpoint(n):
    out=Path.home()/'worker-out/robinson-crusoe-1-6'; (out/'chapters').mkdir(parents=True,exist_ok=True);(out/'work').mkdir(exist_ok=True)
    for src,dst in [(str(U/chapter(n)['slug']),str(out/'chapters')+'/'),(str(W)+'/',str(out/'work')+'/')]:subprocess.run(['rsync','-a',src,dst],check=True)
    import shutil;shutil.copy2(U/'unit.json',out/'unit.json');note(f'Ch{n}: checkpoint rsync complete.'); print('CHECKPOINT OK',out)
if __name__=='__main__':
    op=sys.argv[1]
    if op=='protect':protect()
    else:globals()[op](int(sys.argv[2]))
