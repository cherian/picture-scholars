#!/usr/bin/env python3
"""Chapter 5 diagrams (12 SVGs). Run: python3 -I diagrams.py <chapter-dir>.  Every label is a word the Reader uses on pp. 27-32.
No Morse alphabet is drawn: the Reader never says which pattern stands for which letter."""
import math, os, sys
sys.path.insert(0, os.path.expanduser('~/.claude/skills/lesson-comic/tools'))
from svglib import *

OUT = os.path.abspath(sys.argv[1]); made = []
FA = FONT.replace('"', "'")
YEL = '#f5c518'


def save(name, out):
    open(os.path.join(OUT, name), 'w', encoding='utf-8').write(tail(out)); made.append(name)


def arrow(x1, y1, x2, y2, color=None, hl=26):
    a = math.atan2(y2 - y1, x2 - x1); hx, hy = x2 - hl * math.cos(a), y2 - hl * math.sin(a)
    px, py = -math.sin(a) * hl * .6, math.cos(a) * hl * .6
    st = f' style="stroke:{color}"' if color else ''; fs = f' style="fill:{color}"' if color else ''
    return (f'<line class="dim" x1="{f(x1)}" y1="{f(y1)}" x2="{f(hx)}" y2="{f(hy)}"{st}/>'
            f'<path class="dimh" d="M{f(x2)},{f(y2)}L{f(hx + px)},{f(hy + py)}L{f(hx - px)},{f(hy - py)}z"{fs}/>')


def box(x, y, w, h, s, size=40, fill='#fff', cls='tm'):
    return f'<rect x="{x}" y="{y}" width="{w}" height="{h}" rx="18" fill="{fill}" stroke="{INK}" stroke-width="5"/>' + text(x + w / 2, y + h / 2 + size * .36, s, cls + ' mid', size=size)


def big(x, y, s, size=120, color=INK):
    return f'<text x="{x}" y="{y}" text-anchor="middle" style="font:800 {size}px {FA};fill:{color}">{s}</text>'


def sine(x0, x1, y, A, lam, color=INK, w=7):
    p = [(x, y - A * math.sin(2 * math.pi * (x - x0) / lam)) for x in range(int(x0), int(x1) + 1, 3)]
    return f'<path d="{d_line(p)}" fill="none" stroke="{color}" stroke-width="{w}" stroke-linecap="round"/>'


def d06():
    o = head()
    for i, ch in enumerate('CAT'): o.append(f'<rect x="{430 + i * 260}" y="430" width="220" height="260" rx="20" fill="#fff" stroke="{INK}" stroke-width="6"/>' + big(540 + i * 260, 610, ch, 170))
    o.append(text(800, 330, 'each letter is a symbol', 'tr mid', size=58)); o.append(text(800, 780, 'letters are symbols that form words', 'tm mid', size=46))
    save('06-letters-are-symbols.svg', o)


def d08():
    o = head()
    o.append(f'<path d="M300,700 h260 v-120 l-130,-110 l-130,110z" fill="#fff" stroke="{INK}" stroke-width="7"/>')
    o.append(arrow(620, 600, 900, 600))
    o.append(f'<rect x="960" y="440" width="380" height="300" rx="20" fill="#bfe3f5" stroke="{INK}" stroke-width="6"/><path d="M1000,700 l80,-120 l60,80 l50,-60 l110,100z" fill="{GREEN}"/><path d="M1080,520 h140 v100 h-140z" fill="#c9a77c" stroke="{INK}" stroke-width="5"/><path d="M1060,520 l90,-60 l90,60z" fill="#d1432f" stroke="{INK}" stroke-width="5"/>')
    o.append(text(430, 790, 'a mark', 'tm mid', size=44)); o.append(text(1150, 800, 'something else', 'tm mid', size=44))
    o.append(text(800, 320, 'a symbol is a visible object or mark', 'tr mid', size=54)); o.append(text(800, 390, 'that stands for something else', 'tm mid', size=46))
    save('08-symbol.svg', o)


def dot(x, y): return f'<circle cx="{x}" cy="{y}" r="26" fill="{INK}"/>'
def dash(x, y): return f'<rect x="{x - 70}" y="{y - 20}" width="140" height="40" rx="20" fill="{INK}"/>'


def d11():
    o = head(); xs = 260
    for i, kind in enumerate(['dot', 'dash', 'dot', 'dot', 'dash', 'dash', 'dot']):
        o.append(dot(xs, 600) if kind == 'dot' else dash(xs + 60, 600)); xs += 110 if kind == 'dot' else 230
    o.append(text(800, 320, 'a code is a pattern of symbols', 'tr mid', size=58))
    o.append(text(800, 760, 'codes can be patterns you see or patterns you hear', 'tm mid', size=44))
    save('11-code-is-a-pattern.svg', o)


def d13():
    o = head()
    o.append(dot(450, 560)); o.append(text(450, 680, 'dot', 'tr mid', size=56))
    o.append(dash(1100, 560)); o.append(text(1100, 680, 'dash', 'tr mid', size=56))
    o.append(text(800, 320, 'Morse code uses patterns of dots and dashes', 'tr mid', size=50))
    o.append(text(800, 790, 'they stand for letters and numbers', 'tm mid', size=44))
    save('13-dots-and-dashes.svg', o)


def click(x, y, on=True):
    dash_ = '' if on else ' stroke-dasharray="12 8"'
    return f'<rect x="{x}" y="{y}" width="90" height="90" rx="14" fill="{YEL if on else '#fff'}" stroke="{INK}" stroke-width="5"{dash_}/>'


def d15():
    o = head()
    o.append(text(220, 520, 'dot', 'tr end', size=50)); o.append(click(280, 455))
    o.append(text(220, 720, 'dash', 'tr end', size=50)); o.append(click(280, 655)); o.append(click(390, 655, False)); o.append(click(500, 655, False))
    o.append(text(680, 515, 'one short click', 'tm', size=44))
    o.append(text(680, 690, 'a click followed by a pause', 'tm', size=44)); o.append(text(680, 745, 'the length of two more clicks', 'tm', size=44))
    o.append(text(800, 320, 'the clicks of Morse code', 'tm mid', size=50))
    save('15-dot-and-dash-clicks.svg', o)


def flashes(o, y, pattern, label):
    o.append(text(330, y + 14, label, 'tm end', size=40))
    x = 380
    for on in pattern:
        o.append(f'<rect x="{x}" y="{y - 40}" width="70" height="80" rx="10" fill="{YEL if on else "#24324a"}" stroke="{INK}" stroke-width="4"/>'); x += 80


def d18():
    o = head()
    flashes(o, 500, [1, 0, 1, 0, 1, 0, 0, 0, 1, 0, 1, 0, 1, 0], 'lighthouse 1')
    flashes(o, 680, [1, 1, 1, 0, 0, 1, 0, 0, 1, 1, 1, 0, 0, 1], 'lighthouse 2')
    o.append(text(800, 320, 'every lighthouse uses a unique pattern of flashes', 'tr mid', size=48))
    o.append(arrow(380, 800, 1490, 800)); o.append(text(940, 860, 'time', 'tm mid', size=40))
    save('18-lighthouse-patterns.svg', o)


def d20():
    o = head()
    o.append(f'<rect x="300" y="380" width="200" height="480" rx="40" fill="#25313b" stroke="{INK}" stroke-width="6"/>')
    for i, c in enumerate(('#d1432f', YEL, '#3f9a5b')): o.append(f'<circle cx="400" cy="{460 + i * 160}" r="62" fill="{c}" stroke="{INK}" stroke-width="5"/>')
    o.append(text(1000, 560, 'red, green, or yellow', 'tr mid', size=52))
    o.append(text(1000, 650, 'stop, go, or begin to slow down', 'tm mid', size=46))
    o.append(text(800, 320, 'these colors let drivers know what to do', 'tr mid', size=50))
    save('20-traffic-light-colors.svg', o)


def d22():
    o = head()
    o.append(f'<path d="M180,540 l160,-80 v240 l-160,-80z" fill="#9aa5ad" stroke="{INK}" stroke-width="6"/>')
    x = 400
    for i, on in enumerate([1, 1, 0, 1, 0, 0, 1, 1, 0, 1]):
        if on:
            for k in range(3): o.append(f'<path d="M{x + k * 18},{500 - k * 8} q30,80 0,{160 + k * 16}" fill="none" stroke="{BLUE}" stroke-width="9" stroke-linecap="round"/>')
        x += 110
    o.append(text(800, 330, 'each foghorn makes its own unique pattern of sounds', 'tr mid', size=46))
    o.append(text(800, 800, 'sound waves sent out in a pattern', 'tm mid', size=44))
    save('22-foghorn-pattern.svg', o)


def d25():
    o = head()
    o.append(box(80, 470, 280, 160, 'your voice', 44)); o.append(arrow(370, 550, 500, 550))
    o.append(box(500, 470, 360, 160, 'electrical energy', 36, '#fff6d6'))
    o.append(f'<path d="M870,550 H1060" stroke="{INK}" stroke-width="10" stroke-dasharray="24 12"/>'); o.append(text(965, 520, 'wires', 'tm mid', size=40))
    o.append(arrow(1070, 550, 1170, 550)); o.append(box(1180, 470, 340, 160, 'sound again', 44))
    o.append(text(800, 330, 'a telephone: sound to electrical energy and back', 'tr mid', size=48))
    save('25-telephone-energy.svg', o)


def radio(x, y):
    return f'<rect x="{x}" y="{y}" width="110" height="200" rx="20" fill="#3a4a58" stroke="{INK}" stroke-width="6"/><rect x="{x + 70}" y="{y - 90}" width="16" height="90" fill="{INK}"/><circle cx="{x + 55}" cy="{y + 70}" r="30" fill="#25313b"/>'


def d27():
    o = head(); o.append(radio(200, 480)); o.append(radio(1290, 480))
    o.append(sine(340, 1260, 520, 40, 160, '#2f84b8', 7))
    o.append(text(255, 760, 'sound energy', 'tm mid', size=38)); o.append(text(255, 805, 'from your voice', 'tm mid', size=38))
    o.append(text(800, 610, 'radio waves', 'tr mid', size=50)); o.append(text(1345, 760, 'back to', 'tm mid', size=38)); o.append(text(1345, 805, 'sound energy', 'tm mid', size=38))
    o.append(text(800, 330, 'a two-way radio: no wires', 'tr mid', size=54))
    save('27-two-way-radio.svg', o)


def d29():
    o = head()
    o.append(f'<path d="M0,900 Q800,560 1600,900Z" fill="#4fa8dc"/>')
    pts = [(200, 760), (480, 470), (800, 600), (1120, 470), (1400, 760)]
    for (x1, y1), (x2, y2) in zip(pts, pts[1:]): o.append(f'<line x1="{x1}" y1="{y1}" x2="{x2}" y2="{y2}" stroke="#e0a800" stroke-width="8" stroke-dasharray="20 12"/>')
    for x, y in pts[1:-1]: o.append(f'<circle cx="{x}" cy="{y}" r="22" fill="#e0a800" stroke="{INK}" stroke-width="5"/>')
    for x, y in (pts[0], pts[-1]): o.append(f'<rect x="{x - 26}" y="{y - 46}" width="52" height="92" rx="10" fill="#25313b" stroke="{INK}" stroke-width="5"/>')
    o.append(text(800, 320, 'radio waves bounce from place to place', 'tr mid', size=50))
    o.append(text(800, 390, 'until they reach the person you are talking to', 'tm mid', size=42))
    save('29-cell-phone-bounce.svg', o)


def d30():
    o = head()
    o.append(box(140, 450, 380, 140, 'gestures', 46)); o.append(box(610, 450, 380, 140, 'symbols', 46)); o.append(box(1080, 450, 380, 140, 'codes', 46))
    for x in (330, 800, 1270): o.append(arrow(x, 600, x, 690))
    o.append(box(300, 700, 1000, 120, 'a signal transfers a pattern', 46, '#fff6d6', 'tr'))
    o.append(text(800, 320, 'often light waves or sound waves', 'tm mid', size=48))
    save('30-signals-transfer-patterns.svg', o)


for fn in (d06, d08, d11, d13, d15, d18, d20, d22, d25, d27, d29, d30): fn()
print(len(made), 'diagrams written to', OUT)
