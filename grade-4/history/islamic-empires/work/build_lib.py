"""Shared builder for this unit: each work/chNN/build_data.py supplies content; this writes data.js, scenes.tsv, qa-evidence.json."""
import json, re
from pathlib import Path
EDGE = (' ONLY the people this scene names appear: no extra onlookers. No animals or buildings unless this scene names them.'
        ' One natural continuous picture painted to every edge, no frame, border, inset or blank band.'
        ' ABSOLUTELY NO TEXT, letters, numbers, calligraphy or pretend writing on anything.'
        ' Keep faces and main action below the upper third, with the same place simply continuing above.'
        ' No blood, wounds or bodies. The Prophet Muhammad never appears in any form.')
PICS = ('The user chose about 20 pictures per chapter for this unit (2026-12-06) to limit picture-making cost; every Reader section is still covered, '
        'and the questions and games keep the full standard.')
class Chapter:
    def __init__(s, file, slug, pages, sections):
        s.W = Path(file).resolve().parent; s.C = s.W.parent.parent / slug; s.C.mkdir(exist_ok=True)
        s.sections = sections; s.panels = []; s.scenes = []; s.mc = []; s.tf = []; s.fills = []; s.qa = []; s.ev = {}; s.deep = []; s.pages = pages; s.extra = {}
    def panel(s, sec, pg, slug, caption, book, scene, bubbles, alt, core=False, vocab=None, map=None, test=None):
        n = len(s.panels) + 1; name = f'{n:02d}-{slug}'; two = len(bubbles) > 1; bs = []
        for i, b in enumerate(bubbles):
            who, text = b[0], b[1]; kind = b[2] if len(b) > 2 else 'speech'
            bs.append(dict(who=who, kind=kind, text=text, x=(3 if i == 0 else 53) if two else 4, y=4, w=44 if two else 50, sx=(25 if i == 0 else 75) if two else 30, notail=True))
        p = dict(n=n, sec=sec, pg=pg, img=name + ('.svg' if map else '.webp'), alt=alt, caption=caption, book=book, bubbles=bs)
        if core: p['core'] = True
        if vocab: p['vocab'] = vocab
        if map: p['map'] = map
        if test: p['test'] = test
        s.panels.append(p)
        if scene: s.scenes.append((name, scene + EDGE))
    def quiz(s, id, panel, q, o, a, why, evidence=None, unit=False, sec=True):
        p = s.panels[panel - 1]; d = dict(id=id, q=q, o=o, a=a, why=why, src='Unit test' if unit else 'Practice', pg=p['pg'], panel=panel)
        if not unit: d['evidence'] = evidence or p['book']
        if sec and not unit: d['sec'] = p['sec']
        s.mc.append(d)
    def fib(s, panel, stmt, ans, why, evidence=None):
        p = s.panels[panel - 1]
        s.tf.append([stmt, ans, ('True. ' if ans else 'Fib. ') + why, dict(id=f'tf-{len(s.tf) + 1}', src='Practice', evidence=evidence or p['book'], pg=p['pg'], panel=panel)])
    def bank(s, title, extra, items):
        b = len(s.fills) + 1
        s.fills.append(dict(id=f'fill-bank-{b}', title=title, extra=extra, items=[dict(id=f'fill-{b}-{i}', src='book', practice=True, pg=pg, s=t, a=[a]) for i, (pg, t, a) in enumerate(items, 1)]))
    def ask(s, tgq, q, model, look, core=False, ev=None, src='tg'):
        d = dict(id=f'qa-{len(s.qa) + 1}', q=q, model=model, modelSrc=src, look=[dict(point=t, pg=p) for t, p in look])
        if tgq: d['tgq'] = tgq
        if core: d['core'] = True
        s.qa.append(d)
        if ev: s.ev[d['id']] = [list(x) for x in ev]
    def think(s, level, q, premises, starter, look, talk):
        s.deep.append(dict(id='deep-' + level, level=level, q=q, premises=[dict(text=t, pg=p) for t, p in premises], starter=starter, look=[dict(point=t, pg=p) for t, p in look], talk=talk))
    def write(s, vocab, badge, qa_intro, quiz_intro):
        fx = s.W / 'layout-fixes.json'                        # {"panel": [{x,y,w,sx,notail}, ...]}: bubble moves only
        for k, v in (json.loads(fx.read_text()) if fx.exists() else {}).items():
            for b, f in zip(s.panels[int(k) - 1]['bubbles'], v):
                b.update(f)
                if b.get('notail') is False: b.pop('notail')
        L = dict(meta=dict(pages=s.pages, standard=2, countExceptions=dict(pictures=PICS)), sections=s.sections, panels=s.panels,
                 vocab={k: dict(w=w, d=d) for k, w, d in vocab}, cards=[v[0] for v in vocab], matchWords=True,
                 mc=dict(mode='boss', title='Boss Quiz', intro=quiz_intro, items=s.mc),
                 tf=dict(mode='fib', title='Fact or Fib?', intro='Written for this comic. Check each claim against the book.', items=s.tf),
                 fill=dict(title='Fill in the book’s words', intro='Finish each sentence from the book. One word in each bank is extra.', banks=s.fills),
                 qa=dict(title='Answer in your own words', intro=qa_intro, items=s.qa), deep=s.deep, badge=dict(name=badge), **s.extra)
        (s.C / 'data.js').write_text('window.LESSON = ' + json.dumps(L, ensure_ascii=False, indent=1) + ';\n')
        (s.W / 'scenes.tsv').write_text(''.join(f'{a}\t{b}\n' for a, b in s.scenes))
        (s.W / 'qa-evidence.json').write_text(json.dumps(s.ev, ensure_ascii=False, indent=1) + '\n')
        print(f'{len(s.panels)} panels ({len(s.scenes)} pictures), {len(s.mc)} quiz, {len(s.tf)} fact-or-fib, {sum(len(b["items"]) for b in s.fills)} fill-ins, {len(s.qa)} Q&A')
