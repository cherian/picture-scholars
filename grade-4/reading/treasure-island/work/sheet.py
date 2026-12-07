"""sheet.py chNN-slug out.png : sheet of current candidates, and remember exactly which ones were on it"""
import json,subprocess,sys,os
T=os.path.expanduser('~/.claude/skills/lesson-comic/tools/images.py'); ch,out=sys.argv[1:3]
im=json.load(open(f'work/{ch[:4]}/images.json')); json.dump(sorted(k for k,v in im.items() if v['status']=='candidate'),open(f'work/{ch[:4]}/seen.json','w'))
print(subprocess.run(['python3',T,'sheet',ch,'--out',out],capture_output=True,text=True).stdout)
