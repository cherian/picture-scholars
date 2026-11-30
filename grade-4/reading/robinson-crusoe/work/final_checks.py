from pathlib import Path
import hashlib,json,re,subprocess
W=Path(__file__).resolve().parent;U=W.parent;R=U.parents[2]
m=json.loads((U/'unit.json').read_text());base=json.loads((W/'rc1-base.json').read_text());baseline=json.loads((W/'proofread-baseline.json').read_text())
assert [c['n'] for c in m['chapters']]==list(range(1,14))
assert all(c['status']=='ready' for c in m['chapters'])
for c in m['chapters'][:6]:
 n=c['n'];s=(U/c['slug']/'data.js').read_text();d=json.loads(s[s.index('{'):s.rindex('}')+1])
 assert d['meta']['standard']==2 and len(d['panels'])>=30 and len(d['mc']['items'])>=15 and len(d['tf']['items'])>=8 and len(d['deep'])==4
 assert (U/c['slug']/c['cover']).is_file()
 assert [list((q['id'],q['q'])) for q in d['qa']['items']]==baseline[str(n)]['qa'], f'Ch{n} official questions changed'
 tg={i['id']:{k:i.get(k) for k in ('s','a','tg','src','pg','tgpg')} for b in d['fill']['banks'] for i in b['items'] if i.get('tg')}
 assert tg==baseline[str(n)]['tgfill'],f'Ch{n} TG fills changed'
 log=(W/f'ch{n:02d}'/'logs'/'ready.log').read_text()
 for required in ['ok   align: ALIGN PASSED','ok   qa-check: QA CHECK SKIPPED','ok   codex-review: REVIEW OK','ok   qa.js: QA PASSED','ok   study.js: STUDY CHECK PASSED','READY:']:
  assert required in log, f'Ch{n} missing readiness evidence: {required}'
 print(f'Ch{n}: READY; ALIGN/QA/STUDY/REVIEW passed; qa-check legacy skip exit0; TG wording preserved')
for name,prefix in [(U/'index.html',''),(R/'index.html','grade-4/reading/robinson-crusoe/')]:
 nums=[int(x) for x in re.findall(r'href="'+re.escape(prefix)+r'ch(\d{2})-[^"/]+/index.html"',name.read_text())]
 nums=list(dict.fromkeys(nums));assert nums==list(range(1,14)),(name,nums);print(name.relative_to(R),'Chapters1–13 ordered')
c=m['chapters'][5];page=(U/c['slug']/'index.html').read_text();nextline=re.search(r'<p class="next" id="next">.*?</p>',page)[0];assert m['chapters'][6]['slug'] in nextline
for p,h in base['protected'].items():assert hashlib.sha256((R/p).read_bytes()).hexdigest()==h,p
print('Ch6 Next->Ch7; Ch7–13 all403 protected files byte-identical')
print('FINAL CHECKS PASSED')
