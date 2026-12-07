"""accept-all.py chNN-slug [slug-to-leave ...] : accept every candidate listed on the sheet just reviewed (list saved by sheet.py)"""
import json,subprocess,sys,os
T=os.path.expanduser('~/.claude/skills/lesson-comic/tools/images.py'); ch=sys.argv[1]; keep=set(sys.argv[2:])
seen=json.load(open(f'work/{ch[:4]}/seen.json')); go=[s for s in seen if s not in keep]
if go: print(subprocess.run(['python3',T,'accept',ch]+go,capture_output=True,text=True).stdout.count('accepted'),'accepted')
