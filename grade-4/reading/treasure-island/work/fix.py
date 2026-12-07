"""fix.py NN < pairs.json : exact one-time replacements in work/chNN/build_data.py"""
import json,sys
def fix(n,pairs):
    p=f'work/ch{n}/build_data.py'; s=open(p,encoding='utf-8').read()
    for a,b in pairs:
        if s.count(a)!=1: print(n,'COUNT',s.count(a),a[:80]); continue
        s=s.replace(a,b)
    open(p,'w',encoding='utf-8').write(s)
