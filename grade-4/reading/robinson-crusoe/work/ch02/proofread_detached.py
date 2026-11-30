#!/usr/bin/env python3
"""Detached subprocess runner: records the actual command exit beside its log."""
import json,os,subprocess,sys,time
from pathlib import Path
log=Path(sys.argv[1]);cmd=sys.argv[2:];started=time.time()
with log.open('a',buffering=1) as out:
 out.write('COMMAND '+json.dumps(cmd)+'\n')
 try:
  rc=subprocess.run(cmd,stdout=out,stderr=subprocess.STDOUT,env=os.environ.copy()).returncode
 except BaseException as e:
  out.write(repr(e)+'\n');rc=255
 out.write(f'ACTUAL_EXIT {rc}\n')
log.with_suffix(log.suffix+'.exit.json').write_text(json.dumps({'command':cmd,'exit':rc,'started':started,'finished':time.time()})+'\n')
sys.exit(rc)
