#!/usr/bin/env python3
"""Run one checked task in a detached session; preserve output and actual exit."""
from pathlib import Path
import json,os,re,subprocess,sys
W=Path(__file__).resolve().parent
if sys.argv[1]=='--child':
 label=sys.argv[2];args=sys.argv[3:]
 try:code=subprocess.run(args,cwd=W.parent.parents[2]).returncode
 except BaseException as e:print(repr(e),flush=True);code=125
 (W/'tasks'/f'{label}.exit').write_text(str(code)+'\n');sys.exit(code)
label=sys.argv[1];assert re.fullmatch(r'[a-zA-Z0-9_-]+',label);args=sys.argv[2:];assert args
p=W/'tasks';p.mkdir(exist_ok=True);exitfile=p/f'{label}.exit';assert not exitfile.exists(), 'Use a fresh task label'
with (p/f'{label}.log').open('w') as f:
 child=subprocess.Popen([sys.executable,__file__,'--child',label,*args],cwd=W.parent.parents[2],stdin=subprocess.DEVNULL,stdout=f,stderr=subprocess.STDOUT,start_new_session=True)
(p/f'{label}.json').write_text(json.dumps({'pid':child.pid,'command':args})+'\n');print(f'STARTED {label} pid={child.pid}; log={p/label}.log; exit={exitfile}')
