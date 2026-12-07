"""layout.py chNN-slug : apply work/chNN/bubble-moves.json {"panel": {"x":..,"y":..,"w":..,"sx":..}} to the first bubble in data.js (layout only)"""
import json,re,sys,os
ch=sys.argv[1]; f=f'work/{ch[:4]}/bubble-moves.json'
if os.path.exists(f):
    s=open(ch+'/data.js',encoding='utf-8').read(); L=json.loads(re.sub(r'^\s*window\.LESSON\s*=\s*|;\s*$','',s))
    for k,v in json.load(open(f)).items(): next(p for p in L['panels'] if p['n']==int(k))['bubbles'][0].update(v)
    open(ch+'/data.js','w',encoding='utf-8').write('window.LESSON = '+json.dumps(L,ensure_ascii=False,indent=1)+';\n')
