#!/usr/bin/env python3
"""Chapter 2 diagrams (27 SVGs). Run: python3 -I diagrams.py <chapter-dir>.  Every label word below is a word the Reader uses on pp. 5-12.
Animations are CSS-only, loop seamlessly and stop under reduced motion (svglib.head adds that rule)."""
import math, os, sys
sys.path.insert(0, os.path.expanduser('~/.claude/skills/lesson-comic/tools'))
from svglib import *

OUT = os.path.abspath(sys.argv[1]); made = []
FA = FONT.replace('"', "'")


def save(name, out):
    open(os.path.join(OUT, name), 'w', encoding='utf-8').write(tail(out)); made.append(name)


def arrow(x1, y1, x2, y2, cls='dim', hl=26):
    a = math.atan2(y2 - y1, x2 - x1); hx, hy = x2 - hl * math.cos(a), y2 - hl * math.sin(a)
    px, py = -math.sin(a) * hl * .6, math.cos(a) * hl * .6
    return (f'<line class="{cls}" x1="{f(x1)}" y1="{f(y1)}" x2="{f(hx)}" y2="{f(hy)}"/>'
            f'<path class="dimh" d="M{f(x2)},{f(y2)}L{f(hx + px)},{f(hy + py)}L{f(hx - px)},{f(hy - py)}z"/>')


def particle(x, y, r=16, fill='#9fc7e0', extra=''):
    return f'<circle cx="{f(x)}" cy="{f(y)}" r="{r}" fill="{fill}" stroke="{INK}" stroke-width="4"{extra}/>'


def ear_icon(cx, cy, s=1.0):
    """A simple outer ear (a C shape), facing left."""
    return (f'<g transform="translate({f(cx)},{f(cy)}) scale({s})"><path d="M40,-70 C-40,-80 -60,0 -20,40 C0,60 -10,80 10,90 C40,100 60,60 50,20 C45,0 70,-20 60,-45 C55,-62 48,-68 40,-70Z" fill="#f2c9a5" stroke="{INK}" stroke-width="6" stroke-linejoin="round"/>'
            f'<path d="M30,-40 C0,-40 -10,0 15,15" fill="none" stroke="{INK}" stroke-width="5" stroke-linecap="round"/></g>')


def bell_icon(cx, cy, s=1.0):
    return (f'<g transform="translate({f(cx)},{f(cy)}) scale({s})"><path d="M-70,60 C-70,-10 -50,-80 0,-80 C50,-80 70,-10 70,60 L90,80 H-90Z" fill="{GOLD}" stroke="{INK}" stroke-width="7" stroke-linejoin="round"/>'
            f'<circle cx="0" cy="92" r="16" fill="{INK}"/><rect x="-12" y="-104" width="24" height="26" rx="6" fill="{INK}"/></g>')


def speaker_icon(cx, cy, s=1.0):
    return (f'<g transform="translate({f(cx)},{f(cy)}) scale({s})"><rect x="-70" y="-100" width="140" height="200" rx="16" fill="#3a4a58" stroke="{INK}" stroke-width="6"/>'
            f'<circle cx="0" cy="25" r="52" fill="#25313b" stroke="#8aa0b0" stroke-width="6"/><circle cx="0" cy="25" r="16" fill="#8aa0b0"/><circle cx="0" cy="-60" r="18" fill="#25313b" stroke="#8aa0b0" stroke-width="5"/></g>')


def car_icon(cx, cy, s=1.0):
    return (f'<g transform="translate({f(cx)},{f(cy)}) scale({s})"><path d="M-90,0 V-30 Q-90,-40 -78,-42 L-50,-46 L-25,-75 H40 L70,-46 L88,-40 Q96,-36 96,-26 V0Z" fill="{RED}" stroke="{INK}" stroke-width="6" stroke-linejoin="round"/>'
            f'<path d="M-18,-66 H10 V-46 H-38Z M20,-66 H36 L56,-46 H20Z" fill="#cfe8f6"/><circle cx="-52" cy="4" r="20" fill="{INK}"/><circle cx="56" cy="4" r="20" fill="{INK}"/></g>')


def glass_icon(cx, cy, s=1.0, cls=''):
    return (f'<g transform="translate({f(cx)},{f(cy)}) scale({s})"{cls}><path d="M-70,-150 H70 Q74,-60 0,-20 Q-74,-60 -70,-150Z" fill="#e3f2fb" stroke="{INK}" stroke-width="6" stroke-linejoin="round"/>'
            f'<rect x="-7" y="-22" width="14" height="110" fill="#e3f2fb" stroke="{INK}" stroke-width="5"/><ellipse cx="0" cy="92" rx="62" ry="14" fill="#e3f2fb" stroke="{INK}" stroke-width="6"/></g>')


def label_box(x, y, w, h, s, cls='tm', size=44, fill='#fff'):
    return (f'<rect x="{f(x)}" y="{f(y)}" width="{f(w)}" height="{f(h)}" rx="18" fill="{fill}" stroke="{INK}" stroke-width="5"/>'
            + text(x + w / 2, y + h / 2 + size * .36, s, cls + ' mid', size=size))


# ---------- 02: vocal cords move back and forth quickly (animated) ----------
def d02():
    css = ('@keyframes vl{0%,100%{transform:translateX(0)}50%{transform:translateX(-34px)}}@keyframes vr{0%,100%{transform:translateX(0)}50%{transform:translateX(34px)}}'
           '.cl{animation:vl .32s ease-in-out infinite}.cr{animation:vr .32s ease-in-out infinite}')
    o = head(css)
    o.append(f'<ellipse cx="800" cy="610" rx="300" ry="210" fill="#f6d9c8" stroke="{INK}" stroke-width="7"/>')
    o.append(f'<ellipse cx="800" cy="610" rx="230" ry="160" fill="#7a3b3b" stroke="{INK}" stroke-width="5"/>')
    o.append(f'<g class="cl"><path d="M770,470 Q700,610 770,750 Q740,610 770,470Z" fill="#fbe6dc" stroke="{INK}" stroke-width="6" stroke-linejoin="round"/></g>')
    o.append(f'<g class="cr"><path d="M830,470 Q900,610 830,750 Q860,610 830,470Z" fill="#fbe6dc" stroke="{INK}" stroke-width="6" stroke-linejoin="round"/></g>')
    o.append(arrow_h(560, 700, 860, both=True)); o.append(arrow_h(900, 1040, 860, both=True))
    o.append(text(260, 520, 'vocal', 'tm mid')); o.append(text(260, 576, 'cords', 'tm mid'))
    o.append(arrow(330, 560, 690, 600, cls='dim'))
    o.append(text(1330, 560, 'back and forth', 'tr mid', size=50)); o.append(text(1330, 620, 'quickly', 'tr mid', size=50))
    o.append(text(800, 330, 'vibrate', 'tr mid', size=72))
    save('02-vocal-cords-vibrate.svg', o)


# ---------- 04: the vocal cord passes its motion energy to the surrounding air ----------
def d04():
    css = ('@keyframes jig{0%,100%{transform:translateX(-10px)}50%{transform:translateX(10px)}}'
           '.j{animation:jig .4s ease-in-out infinite}')
    o = head(css)
    o.append(f'<g class="j"><rect x="180" y="380" width="70" height="420" rx="35" fill="#fbe6dc" stroke="{INK}" stroke-width="6"/></g>')
    o.append(text(215, 860, 'vocal cord', 'tm mid', size=42))
    k = 0
    for row in range(5):
        for col in range(9):
            x = 340 + col * 130 + (row % 2) * 60; y = 420 + row * 90
            near = col < 3
            st = f' style="animation-delay:-{(col * .07):.2f}s"' if near else ''
            o.append(f'<g class="{"j" if near else ""}"{st}>' + particle(x, y, 20, '#9fc7e0' if not near else BLUE) + '</g>'); k += 1
    o.append(arrow(300, 330, 700, 330)); o.append(text(500, 300, 'motion energy', 'tr mid', size=50))
    o.append(text(1150, 330, 'the surrounding air', 'tm mid', size=48))
    save('04-cord-to-air.svg', o)


# ---------- 05: air particles bump into each other: the energy passes along (animated) ----------
def d05():
    n, T = 12, 2.4
    css = '@keyframes push{0%,100%{transform:translateX(0)}12%{transform:translateX(56px)}26%{transform:translateX(0)}}'
    o = head(css)
    for i in range(n):
        x = 160 + i * 115
        o.append(f'<g style="animation:push {T}s ease-in-out infinite;animation-delay:{i * T / n * .9:.2f}s">' + particle(x, 620, 34) + '</g>')
    o.append(arrow(160, 760, 1450, 760)); o.append(text(800, 830, 'from air particle to air particle', 'tr mid', size=50))
    o.append(text(800, 450, 'tiny, invisible particles bump into each other', 'tm mid', size=46))
    save('05-particles-bump.svg', o)


# ---------- 06: the pattern of motion moves through the air as a sound wave (animated) ----------
def d06():
    T = 1.6
    css = '@keyframes jig{0%,100%{transform:translateX(-18px)}50%{transform:translateX(18px)}}'
    o = head(css)
    o.append(speaker_icon(170, 620, .9))
    for col in range(22):
        x = 320 + col * 56; delay = -((22 - col) * T / 7)          # a later column starts later: the bunching moves right while each particle only rocks in place
        for row in range(6):
            o.append(f'<g style="animation:jig {T}s ease-in-out infinite;animation-delay:{delay:.2f}s">' + particle(x + (row % 2) * 14, 450 + row * 66, 14, '#2f84b8') + '</g>')
    o.append(arrow(320, 360, 1500, 360)); o.append(text(900, 330, 'a sound wave moves through the air', 'tr mid', size=52))
    o.append(text(900, 860, 'each particle only vibrates back and forth', 'tm mid', size=40))
    save('06-sound-wave-moves.svg', o)


# ---------- 07: air is matter: tiny particles too small to be seen ----------
def d07():
    o = head()
    o.append(f'<circle cx="1040" cy="590" r="250" fill="#fff" stroke="{INK}" stroke-width="12"/>')
    import random; r = random.Random(7)
    for _ in range(26):
        a = r.random() * 2 * math.pi; d = math.sqrt(r.random()) * 210
        o.append(particle(1040 + d * math.cos(a), 590 + d * math.sin(a), 15))
    o.append(f'<line x1="1215" y1="765" x2="1380" y2="880" stroke="{INK}" stroke-width="34" stroke-linecap="round"/>')
    o.append(text(330, 520, 'air is matter,', 'tr mid', size=58)); o.append(text(330, 590, 'a gas', 'tr mid', size=58))
    o.append(text(330, 690, 'tiny particles', 'tm mid')); o.append(text(330, 745, 'too small to be seen', 'tm mid'))
    save('07-air-is-matter.svg', o)


# ---------- 09: the bell vibrates, the air vibrates, you hear the bell ----------
def d09():
    css = '@keyframes rb{0%,100%{transform:rotate(-4deg)}50%{transform:rotate(4deg)}}.rb{transform-origin:260px 470px;animation:rb .3s ease-in-out infinite}'
    o = head(css)
    o.append(f'<g class="rb">{bell_icon(260, 580, 1.1)}</g>')
    for i in range(4): o.append(f'<path d="M{430 + i * 90},450 Q{470 + i * 90},600 {430 + i * 90},750" fill="none" stroke="{BLUE}" stroke-width="10" stroke-linecap="round" opacity="{1 - i * .18:.2f}"/>')
    for j in range(3):
        for i in range(5): o.append(particle(820 + i * 70 + (j % 2) * 30, 520 + j * 90, 14))
    o.append(ear_icon(1390, 600, 1.4))
    o.append(text(260, 830, 'the bell vibrates', 'tm mid', size=44)); o.append(text(940, 830, 'the air vibrates', 'tm mid', size=44)); o.append(text(1360, 830, 'you hear the bell', 'tr mid', size=44))
    save('09-bell-chain.svg', o)


# ---------- 11: a medium: solid, liquid, gas ----------
def d11():
    o = head()
    o.append('<rect x="100" y="400" width="400" height="360" rx="22" fill="#fff" stroke="#1f2f3d" stroke-width="6"/>')
    o.append('<rect x="160" y="470" width="280" height="220" rx="10" fill="#c9a77c" stroke="#1f2f3d" stroke-width="6"/>')
    for k in range(5): o.append(f'<path d="M170,{500 + k * 40} q70,-14 140,0 t120,0" fill="none" stroke="#8a6a44" stroke-width="5"/>')
    o.append('<rect x="600" y="400" width="400" height="360" rx="22" fill="#fff" stroke="#1f2f3d" stroke-width="6"/>')
    o.append('<path d="M640,520 q40,-18 80,0 t80,0 t80,0 t80,0 V720 H640Z" fill="#4fa8dc" opacity=".8"/>')
    o.append('<rect x="1100" y="400" width="400" height="360" rx="22" fill="#eef7fc" stroke="#1f2f3d" stroke-width="6"/>')
    import random; r = random.Random(5)
    pts_ = []
    while len(pts_) < 9:
        x, y = 1150 + r.random() * 300, 450 + r.random() * 260
        if all((x - a) ** 2 + (y - c) ** 2 > 70 ** 2 for a, c in pts_): pts_.append((x, y))
    for x, y in pts_: o.append(particle(x, y, 14, '#cfe3ef'))
    o.append(text(300, 830, 'solid', 'tr mid', size=56)); o.append(text(800, 830, 'liquid', 'tr mid', size=56)); o.append(text(1300, 830, 'gas', 'tr mid', size=56))
    o.append(text(800, 330, 'each one is a type of medium', 'tm mid', size=50))
    save('11-medium.svg', o)


# ---------- 16: volume: the loudness of a sound, measured in decibels (dB) ----------
def d16():
    o = head(); cx, cy, R = 800, 800, 380
    o.append(f'<path d="M{cx - R},{cy} A{R},{R} 0 0 1 {cx + R},{cy}" fill="#fff" stroke="{INK}" stroke-width="8"/>')
    for i in range(11):
        a = math.pi - i * math.pi / 10; x1, y1 = cx + (R - 10) * math.cos(a), cy - (R - 10) * math.sin(a); x2, y2 = cx + (R - 50) * math.cos(a), cy - (R - 50) * math.sin(a)
        o.append(f'<line x1="{f(x1)}" y1="{f(y1)}" x2="{f(x2)}" y2="{f(y2)}" stroke="{INK}" stroke-width="6"/>')
    o.append(f'<path d="M{cx - R + 60},{cy} A{R - 60},{R - 60} 0 0 1 {cx},{cy - R + 60}" fill="none" stroke="{GREEN}" stroke-width="26"/>')
    o.append(f'<path d="M{cx},{cy - R + 60} A{R - 60},{R - 60} 0 0 1 {cx + R - 60},{cy}" fill="none" stroke="{RED}" stroke-width="26"/>')
    o.append(f'<line x1="{cx}" y1="{cy}" x2="{cx + 230}" y2="{cy - 220}" stroke="{INK}" stroke-width="14" stroke-linecap="round"/><circle cx="{cx}" cy="{cy}" r="26" fill="{INK}"/>')
    o.append(text(cx - R + 30, cy + 70, 'faint and quiet', 'tm', size=44)); o.append(text(cx + R - 30, cy + 70, 'strong and loud', 'tr', 'end', size=44))
    o.append(text(800, 300, 'volume: the loudness of a sound', 'tr mid', size=58))
    o.append(text(800, 365, 'measured in decibels (dB)', 'tm mid', size=46))
    save('16-volume.svg', o)


# ---------- graph helpers for the Reader's wave lines ----------
def one_graph(o, y, A, nc, label, lab_cls='tm', x=330, w=900, h=250):
    s, g = graph_box(x, y, w, h, A, nc); o.append(s)
    o.append(text(x + w + 90, y + h / 2 + 16, label, lab_cls, size=48))
    return g


# ---------- 18: frequency: the number of times a wave crests over a period of time ----------
def d18():
    o = head(); x, y, w, h = 200, 420, 1200, 300
    s, g = graph_box(x, y, w, h, 100, 6); o.append(s)
    lam = g['lam']
    for k in range(6): o.append(dot(x + 8 + .75 * lam + k * lam, g['mid'] - 100, 15))
    o.append(f'<rect x="{x + 4}" y="{y - 20}" width="{w * .96 + 8}" height="{h + 40}" fill="none" stroke="{GOLD}" stroke-width="8" stroke-dasharray="20 14" rx="10"/>')
    o.append(text(800, 800, 'a period of time', 'tm mid', size=46))
    o.append(text(800, 330, 'frequency: how many times the wave crests', 'tr mid', size=54))
    save('18-frequency.svg', o)


# ---------- 19: the greater the frequency, the higher the pitch ----------
def d19():
    o = head()
    one_graph(o, 300, 80, 3, 'lower pitch')
    one_graph(o, 600, 80, 8, 'higher pitch', 'tr')
    o.append(text(800, 260, 'the greater the frequency, the higher the pitch', 'tr mid', size=50))
    save('19-greater-frequency-higher-pitch.svg', o)


# ---------- 21: a wave line is a model in the form of a graph ----------
def d21():
    o = head(); s, g = graph_box(330, 400, 940, 330, 110, 4); o.append(s)
    o.append(text(800, 300, 'a wave line', 'tr mid', size=64)); o.append(text(800, 360, 'a model that takes the form of a graph', 'tm mid', size=46))
    save('21-wave-line-graph.svg', o)


def d22():
    o = head(); g = one_graph(o, 380, 120, 4, 'louder', 'tr', h=360)
    o.append(arrow_v(330 + 8 + .75 * g['lam'], g['mid'] - 120, g['mid'] + 120)); o.append(text(800, 320, 'greater height: a louder sound', 'tr mid', size=56))
    save('22-greater-height-louder.svg', o)


def d23():
    o = head(); g = one_graph(o, 380, 40, 4, 'quieter', 'tm', h=360)
    o.append(text(800, 320, 'the lower crest: a quieter sound', 'tr mid', size=56))
    save('23-lower-crest-quieter.svg', o)


def ab_badge(x, y, L_):
    return f'<circle cx="{x}" cy="{y}" r="40" fill="{GOLD}" stroke="{INK}" stroke-width="6"/><text x="{x}" y="{y + 18}" text-anchor="middle" style="font:800 52px {FA};fill:{INK}">{L_}</text>'


def d24():
    o = head()
    one_graph(o, 300, 40, 4, ''); one_graph(o, 600, 110, 4, '')
    o.append(ab_badge(260, 425, 'A')); o.append(ab_badge(260, 725, 'B'))
    o.append(text(800, 255, 'which represents a louder sound?', 'tr mid', size=56))
    save('24-which-is-louder.svg', o)


def d25():
    o = head(); one_graph(o, 380, 90, 9, 'higher pitch', 'tr', h=360)
    o.append(text(800, 320, 'greater frequency: a higher pitch', 'tr mid', size=56))
    save('25-higher-pitch.svg', o)


def d26():
    o = head(); one_graph(o, 380, 90, 3, 'lower pitch', 'tm', h=360)
    o.append(text(800, 320, 'less frequency: a lower pitch', 'tr mid', size=56))
    save('26-lower-pitch.svg', o)


def d27():
    o = head(); xs = (90, 850); ys = (330, 610); bw, bh = 620, 220
    spec = {(0, 0): (95, 4, 'loud'), (0, 1): (35, 4, 'soft'), (1, 0): (75, 8, 'high-pitched'), (1, 1): (75, 3, 'low-pitched')}
    for ci, x in enumerate(xs):
        for ri, y in enumerate(ys):
            A, nc, lab = spec[(ci, ri)]; s, _ = graph_box(x, y, bw, bh, A, nc, ticks=False); o.append(s)
            o.append(text(x + bw / 2, y + bh + 50, lab, 'tm mid', size=42))
    o.append(text(400, 285, 'height: loud or soft', 'tr mid', size=48)); o.append(text(1160, 285, 'frequency: high or low', 'tr mid', size=48))
    save('27-two-kinds-of-wave-lines.svg', o)


# ---------- 29: it takes time for the vibrations to move through the air (animated) ----------
def d29():
    css = '@keyframes go{0%{transform:translateX(0);opacity:1}85%{transform:translateX(1000px);opacity:1}100%{transform:translateX(1000px);opacity:0}}'
    o = head(css)
    o.append(speaker_icon(200, 640, .8)); o.append(ear_icon(1390, 640, 1.3))
    o.append(f'<line x1="290" y1="640" x2="1300" y2="640" class="guide"/>')
    o.append(f'<g style="animation:go 2.4s linear infinite">' + ''.join(f'<path d="M{300 + i * 26},560 Q{330 + i * 26},640 {300 + i * 26},720" fill="none" stroke="{BLUE}" stroke-width="10" stroke-linecap="round"/>' for i in range(3)) + '</g>')
    o.append(text(800, 330, 'it does take time', 'tr mid', size=60)); o.append(text(800, 400, 'to move through the air from one place to another', 'tm mid', size=44))
    save('29-takes-time.svg', o)


# ---------- 30: about 1,124 feet (343 meters) per second: over three football fields ----------
def d30():
    o = head()
    for i in range(3):
        x = 140 + i * 450
        o.append(f'<rect x="{x}" y="560" width="420" height="230" fill="{GREEN}" stroke="#fff" stroke-width="8"/>')
        for k in range(1, 6): o.append(f'<line x1="{x + k * 70}" y1="566" x2="{x + k * 70}" y2="784" stroke="#fff" stroke-width="4" opacity=".7"/>')
    o.append(arrow(140, 500, 1500, 500)); o.append(text(820, 470, 'over three football fields in one second', 'tr mid', size=50))
    o.append(text(800, 330, 'about 1,124 feet (343 meters) per second', 'tm mid', size=50))
    o.append(text(800, 860, 'when the conditions are right', 'tm mid', size=40))
    save('30-three-football-fields.svg', o)


def thermo(x, y, fill, h):
    return (f'<rect x="{x - 26}" y="{y}" width="52" height="300" rx="26" fill="#fff" stroke="{INK}" stroke-width="6"/>'
            f'<rect x="{x - 12}" y="{y + 300 - h}" width="24" height="{h}" rx="12" fill="{fill}"/><circle cx="{x}" cy="{y + 320}" r="44" fill="{fill}" stroke="{INK}" stroke-width="6"/>')


def d31():
    o = head()
    o.append(f'<g transform="translate(0,-40) scale(1)">{thermo(150, 330, RED, 250)}</g>'); o.append(f'<g>{thermo(280, 410, BLUE, 60)}</g>')
    o.append(arrow(400, 470, 1450, 470)); o.append(text(920, 440, 'hotter air: a little faster', 'tr mid', size=50))
    o.append(arrow(400, 700, 1250, 700)); o.append(text(820, 670, 'colder air: a little slower', 'tm mid', size=50))
    o.append(text(800, 260, 'air temperature affects the speed of sound', 'tm mid', size=46))
    save('31-temperature.svg', o)


def d32():
    o = head()
    rows = (('gas', 430, 520), ('liquid', 590, 900), ('solid', 750, 1300))
    for name, y, x2 in rows:
        o.append(f'<line x1="300" y1="{y}" x2="1500" y2="{y}" class="guide"/>')
        o.append(arrow(300, y, x2, y)); o.append(text(260, y + 16, name, 'tm end', size=48))
    o.append(text(1470, 590 - 24, 'more quickly', 'tm end', size=42)); o.append(text(1500, 750 - 24, 'even more quickly', 'tr end', size=46))
    o.append(text(800, 320, 'sound waves move through a medium', 'tm mid', size=50))
    save('32-gas-liquid-solid-speed.svg', o)


def d33():
    o = head()
    o.append(f'<path d="M80,700 H1520" stroke="{INK}" stroke-width="16"/>')
    for x in (420, 1180):
        o.append(f'<rect x="{x - 30}" y="430" width="60" height="400" fill="#b98e5f" stroke="{INK}" stroke-width="6"/>')
        o.append(f'<path d="M{x},440 Q{x - 300 if x == 420 else x - 380},690 {80 if x == 420 else 800},690" fill="none" stroke="{INK}" stroke-width="6"/>')
        o.append(f'<path d="M{x},440 Q{x + 380 if x == 420 else x + 300},690 {800 if x == 420 else 1520},690" fill="none" stroke="{INK}" stroke-width="6"/>')
    o.append(car_icon(240, 690, .8))
    o.append(arrow_h(100, 1500, 780, both=True)); o.append(text(800, 840, 'about a mile long', 'tm mid', size=44))
    o.append(text(470, 330, 'a car: two minutes', 'tm mid', size=50)); o.append(text(1170, 330, 'a sound: about five seconds', 'tr mid', size=50))
    save('33-bridge.svg', o)


def d34():
    o = head()
    o.append(car_icon(250, 520, 1.0)); o.append(arrow(380, 500, 760, 500)); o.append(text(790, 515, 'a car: one mile per minute', 'tm', size=48))
    o.append(speaker_icon(250, 740, .6)); o.append(arrow(380, 740, 1460, 740)); o.append(text(380, 690, 'sound: one mile in five seconds', 'tr', size=48))
    o.append(text(800, 300, 'about twelve times faster', 'tr mid', size=62)); o.append(text(800, 370, 'than a car on a highway', 'tm mid', size=46))
    save('34-car-vs-sound.svg', o)


# ---------- 38: a matched pitch makes the glass vibrate (animated) ----------
def d38():
    css = '@keyframes shake{0%,100%{transform:translateX(-6px)}50%{transform:translateX(6px)}}.sh{animation:shake .12s linear infinite}'
    o = head(css)
    o.append(speaker_icon(250, 630, .9))
    lam = 120
    o.append(wave(630, 50, lam, 360, 340, 1000, fill=False, cls_line='wl'))
    o.append(f'<g class="sh">{glass_icon(1240, 720, 1.4)}</g>')
    o.append(text(670, 470, 'pitch matched just right', 'tr mid', size=50))
    o.append(text(1240, 330, 'the glass vibrates', 'tm mid', size=48))
    o.append(text(670, 820, 'does not have to be extremely loud', 'tm mid', size=44))
    save('38-matched-pitch.svg', o)


# ---------- 40: sound waves break kidney stones into smaller pieces ----------
def d40():
    o = head()
    o.append(speaker_icon(220, 620, .8))
    for i in range(5): o.append(f'<path d="M{360 + i * 70},500 Q{400 + i * 70},620 {360 + i * 70},740" fill="none" stroke="{BLUE}" stroke-width="10" stroke-linecap="round"/>')
    o.append(f'<path d="M820,560 l60,-40 l70,30 l20,70 l-50,60 l-80,-10 l-30,-60z" fill="#c9b18a" stroke="{INK}" stroke-width="6" stroke-linejoin="round"/>')
    o.append(arrow(1000, 620, 1150, 620))
    for (x, y) in ((1240, 560), (1330, 620), (1250, 680), (1400, 560), (1420, 680)):
        o.append(f'<path d="M{x},{y} l24,-16 l26,12 l6,26 l-20,22 l-28,-4 l-12,-22z" fill="#c9b18a" stroke="{INK}" stroke-width="5" stroke-linejoin="round"/>')
    o.append(text(220, 820, 'the source', 'tm mid', size=44)); o.append(text(530, 820, 'sound waves', 'tr mid', size=44))
    o.append(text(880, 820, 'a kidney stone', 'tm mid', size=44)); o.append(text(1330, 820, 'smaller pieces', 'tm mid', size=44))
    save('40-kidney-stones.svg', o)


# ---------- 41: how a human hears ----------
def d41():
    o = head()
    o.append(ear_icon(170, 600, 1.6))
    o.append(f'<rect x="300" y="565" width="330" height="70" rx="30" fill="#f2c9a5" stroke="{INK}" stroke-width="6"/>')
    o.append(f'<ellipse cx="660" cy="600" rx="22" ry="110" fill="#f7b6a0" stroke="{INK}" stroke-width="6"/>')
    o.append(f'<rect x="700" y="520" width="300" height="160" rx="40" fill="#bfe3f5" stroke="{INK}" stroke-width="6"/>')
    sp = [(1180 + (110 - t * 9) * math.cos(t * .55), 600 + (110 - t * 9) * math.sin(t * .55)) for t in range(0, 12)]
    o.append(f'<path d="{d_line([(x, y) for x, y in sp])}" fill="none" stroke="{INK}" stroke-width="22" stroke-linecap="round"/><path d="{d_line(sp)}" fill="none" stroke="#bfe3f5" stroke-width="12" stroke-linecap="round"/>')
    for k in range(9): a = k * .7; o.append(f'<line x1="{f(1180 + 70 * math.cos(a))}" y1="{f(600 + 70 * math.sin(a))}" x2="{f(1180 + 92 * math.cos(a))}" y2="{f(600 + 92 * math.sin(a))}" stroke="{RED}" stroke-width="5"/>')
    o.append(arrow(300, 470, 1300, 470)); o.append(text(800, 430, 'sound moves along', 'tr mid', size=48))
    for x, l1, l2 in ((170, 'the ear', 'funnels sound'), (465, 'the ear', 'canal'), (660, 'the', 'eardrum'), (850, 'fluid', ''), (1180, 'hairs in', 'the cochlea')):
        o.append(text(x, 790, l1, 'tm mid', size=40))
        if l2: o.append(text(x, 838, l2, 'tm mid', size=40))
    o.append(text(800, 320, 'sound goes from air to liquid before we hear', 'tm mid', size=44))
    save('41-human-ear.svg', o)


# ---------- 51: hearing compared ----------
def d51():
    o = head(); x0, unit = 420, 68
    for i, (name, v, lab, col) in enumerate((('a human', 1, '', '#8aa0b0'), ('a dog', 4, 'about four times better', BLUE), ('greater wax moth', 15, 'about fifteen times better', RED))):
        y = 420 + i * 150
        o.append(f'<rect x="{x0}" y="{y}" width="{v * unit}" height="90" rx="14" fill="{col}" stroke="{INK}" stroke-width="5"/>')
        o.append(text(x0 - 30, y + 62, name, 'tm end', size=44))
        if lab: o.append(text(x0 + v * unit + 24 if v < 10 else x0 + 24, y + 62 + (0 if v < 10 else 100), lab, 'ts' if v < 10 else 'tr', size=42))
    o.append(text(800, 320, 'how well each one hears', 'tm mid', size=50))
    save('51-hearing-compared.svg', o)


for fn in (d02, d04, d05, d06, d07, d09, d11, d16, d18, d19, d21, d22, d23, d24, d25, d26, d27, d29, d30, d31, d32, d33, d34, d38, d40, d41, d51): fn()
print(len(made), 'diagrams written to', OUT)
