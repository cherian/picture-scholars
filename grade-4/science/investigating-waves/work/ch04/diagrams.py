#!/usr/bin/env python3
"""Chapter 4 diagrams (16 SVGs). Run: python3 -I diagrams.py <chapter-dir>.  Every label is a word the Reader uses on pp. 23-26.
Only the Reader's own comparisons are drawn: radio longest (lowest energy), microwaves longer than infrared, infrared longer than red,
ultraviolet shorter than violet, X-rays between ultraviolet and gamma, gamma shortest (a lot of energy). Inside visible light only the two
ends (red, violet) are named; the Reader never pairs the colors in between with wavelengths."""
import math, os, sys
sys.path.insert(0, os.path.expanduser('~/.claude/skills/lesson-comic/tools'))
from svglib import *

OUT = os.path.abspath(sys.argv[1]); made = []
FA = FONT.replace('"', "'")
YEL = '#f5c518'; PUR = '#7b4fb0'


def save(name, out):
    open(os.path.join(OUT, name), 'w', encoding='utf-8').write(tail(out)); made.append(name)


def arrow(x1, y1, x2, y2, color=None, hl=26):
    a = math.atan2(y2 - y1, x2 - x1); hx, hy = x2 - hl * math.cos(a), y2 - hl * math.sin(a)
    px, py = -math.sin(a) * hl * .6, math.cos(a) * hl * .6
    st = f' style="stroke:{color}"' if color else ''; fs = f' style="fill:{color}"' if color else ''
    return (f'<line class="dim" x1="{f(x1)}" y1="{f(y1)}" x2="{f(hx)}" y2="{f(hy)}"{st}/>'
            f'<path class="dimh" d="M{f(x2)},{f(y2)}L{f(hx + px)},{f(hy + py)}L{f(hx - px)},{f(hy - py)}z"{fs}/>')


def sine(x0, x1, y, A, lam, color=INK, w=7):
    p = [(x, y - A * math.sin(2 * math.pi * (x - x0) / lam)) for x in range(int(x0), int(x1) + 1, 3)]
    return f'<path d="{d_line(p)}" fill="none" stroke="{color}" stroke-width="{w}" stroke-linecap="round" stroke-linejoin="round"/>'


def rainbow(x, y, w, h, rid='rb'):
    stops = ''.join(f'<stop offset="{i / 5:.2f}" stop-color="{c}"/>' for i, c in enumerate(('#d1432f', '#f28c28', '#f5c518', '#3f9a5b', '#2f84b8', PUR)))
    return f'<defs><linearGradient id="{rid}" x1="0" y1="0" x2="1" y2="0">{stops}</linearGradient></defs><rect x="{x}" y="{y}" width="{w}" height="{h}" rx="12" fill="url(#{rid})" stroke="{INK}" stroke-width="5"/>'


def sun(cx, cy, r=60):
    rays = ''.join(f'<line x1="{f(cx + (r + 12) * math.cos(k * math.pi / 6))}" y1="{f(cy + (r + 12) * math.sin(k * math.pi / 6))}" x2="{f(cx + (r + 38) * math.cos(k * math.pi / 6))}" y2="{f(cy + (r + 38) * math.sin(k * math.pi / 6))}" stroke="{GOLD}" stroke-width="9" stroke-linecap="round"/>' for k in range(12))
    return rays + f'<circle cx="{cx}" cy="{cy}" r="{r}" fill="{YEL}" stroke="#d99a00" stroke-width="6"/>'


def d02():
    o = head(); o.append(rainbow(240, 470, 1120, 160))
    o.append(text(800, 330, 'visible light', 'tr mid', size=64))
    o.append(text(800, 400, 'all the colors humans can see', 'tm mid', size=46))
    o.append(text(800, 720, 'all the wavelengths of light that humans can see', 'tm mid', size=40))
    save('02-visible-light.svg', o)


def d03():
    o = head(); o.append(sun(160, 430, 60))
    for i, c in enumerate(('#d1432f', '#3f9a5b', '#2f84b8')):
        o.append(arrow(240, 470 + i * 26, 640, 640 + i * 10, color=c))
    o.append(f'<circle cx="760" cy="690" r="110" fill="#d1432f" stroke="{INK}" stroke-width="6"/><path d="M760,580 q20,-50 60,-60" fill="none" stroke="{GREEN}" stroke-width="10"/>')
    o.append(arrow(870, 640, 1300, 470, color='#d1432f'))
    o.append(f'<path d="M1310,470 q60,-30 120,0 q-60,30 -120,0z" fill="#fff" stroke="{INK}" stroke-width="5"/><circle cx="1370" cy="470" r="16" fill="{INK}"/>')
    o.append(text(1150, 420, 'reflected', 'tr mid', size=46)); o.append(text(760, 860, 'the other colors are absorbed', 'tm mid', size=42))
    o.append(text(800, 300, 'the color of an object is the reflection of the wavelength for that color', 'tm mid', size=36))
    save('03-reflected-color.svg', o)


def d04():
    o = head(); o.append(rainbow(240, 470, 820, 140, 'rb4'))
    o.append(f'<rect x="1100" y="470" width="260" height="140" rx="12" fill="#e9e1f5" stroke="{INK}" stroke-width="5" stroke-dasharray="16 10"/>')
    o.append(sine(1110, 1350, 540, 40, 40, PUR, 6))
    o.append(text(260, 660, 'red', 'tm', size=42)); o.append(text(1040, 660, 'violet', 'tm end', size=42))
    o.append(text(1230, 670, 'ultraviolet', 'tr mid', size=46)); o.append(text(1230, 720, 'we cannot see it', 'tm mid', size=36))
    o.append(text(800, 330, 'ultraviolet: a shorter wavelength than visible violet light', 'tr mid', size=44))
    save('04-ultraviolet.svg', o)


def d06():
    o = head(); o.append(rainbow(560, 470, 800, 140, 'rb6'))
    o.append(f'<rect x="240" y="470" width="280" height="140" rx="12" fill="#f6dccf" stroke="{INK}" stroke-width="5" stroke-dasharray="16 10"/>')
    o.append(sine(250, 510, 540, 40, 170, '#d1432f', 6))
    o.append(text(580, 660, 'red', 'tm', size=42)); o.append(text(1340, 660, 'violet', 'tm end', size=42))
    o.append(text(380, 670, 'infrared', 'tr mid', size=46)); o.append(text(380, 720, 'we cannot see it', 'tm mid', size=36))
    o.append(text(800, 330, 'infrared: wavelengths longer than visible red light', 'tr mid', size=46))
    save('06-infrared.svg', o)


def d07():
    o = head()
    o.append(f'<rect x="200" y="380" width="1200" height="460" rx="20" fill="#1c2f6b" stroke="{INK}" stroke-width="6"/>')
    o.append(f'<path d="M420,540 h220 v220 q0,40 -40,40 h-140 q-40,0 -40,-40z" fill="#f28c28" stroke="{INK}" stroke-width="5"/><path d="M640,590 q70,0 70,60 q0,60 -70,60" fill="none" stroke="#f28c28" stroke-width="22"/>')
    o.append(f'<rect x="950" y="600" width="170" height="170" rx="20" fill="#5aa0d8" stroke="{INK}" stroke-width="5"/>')
    o.append(f'<text x="530" y="510" text-anchor="middle" style="font:700 40px {FA};fill:#fff">warmer</text>')
    o.append(f'<text x="1035" y="570" text-anchor="middle" style="font:700 40px {FA};fill:#fff">cooler</text>')
    o.append(text(800, 320, 'infrared cameras let us see warmer and cooler objects', 'tr mid', size=44))
    save('07-infrared-camera.svg', o)


def d09():
    css = '@keyframes beam{0%,100%{opacity:.25}50%{opacity:.85}}.bm{animation:beam 1.4s ease-in-out infinite}'
    o = head(css)
    o.append(f'<rect x="160" y="560" width="110" height="250" rx="40" fill="#3a4a58" stroke="{INK}" stroke-width="6"/><circle cx="215" cy="610" r="16" fill="#d1432f"/>')
    for k in range(3): o.append(f'<circle cx="{190 + (k % 2) * 50}" cy="{670 + (k // 2) * 50}" r="14" fill="#8aa0b0"/>')
    o.append(f'<path class="bm" d="M270,600 L1080,520 L1080,620 Z" fill="#d1432f" opacity=".5"/>')
    o.append(f'<rect x="1080" y="420" width="380" height="260" rx="16" fill="#25313b" stroke="{INK}" stroke-width="8"/><rect x="1105" y="445" width="330" height="210" fill="#4fa8dc" opacity=".55"/><rect x="1230" y="680" width="80" height="60" fill="#3a4a58"/>')
    o.append(text(660, 520, 'a beam of infrared light', 'tr mid', size=48)); o.append(text(660, 760, 'we cannot see the beam', 'tm mid', size=40))
    o.append(text(800, 320, 'changes occur when the energy hits the TV', 'tm mid', size=44))
    save('09-remote-beam.svg', o)


def d10():
    o = head()
    for k in range(3): o.append(arrow(330, 470 + k * 50, 820, 540 + k * 50, color='#d1432f'))
    o.append(f'<rect x="860" y="480" width="440" height="260" rx="20" fill="#c9a77c" stroke="{INK}" stroke-width="6"/>')
    for k in range(3): o.append(f'<path d="M{960 + k * 120},460 q-20,-40 0,-80 q20,-40 0,-80" fill="none" stroke="#d1432f" stroke-width="8" stroke-linecap="round"/>')
    o.append(text(560, 450, 'infrared light', 'tr mid', size=46)); o.append(text(1080, 800, 'matter warms up', 'tm mid', size=44))
    o.append(text(800, 300, 'infrared light is the kind of light that heats matter', 'tm mid', size=44))
    save('10-infrared-heats.svg', o)


def d13():
    o = head()
    names = ('radio waves', 'microwaves', 'infrared', 'visible light', 'ultraviolet', 'X-rays', 'gamma rays')
    for i, n in enumerate(names):
        x = 120 + i * 196
        o.append(f'<rect x="{x}" y="480" width="180" height="110" rx="14" fill="#fff" stroke="{INK}" stroke-width="5"/>')
        o.append(f'<text x="{x + 90}" y="545" text-anchor="middle" style="font:700 26px {FA};fill:{INK}">{n}</text>')
    o.append(f'<rect x="96" y="452" width="1400" height="166" rx="20" fill="none" stroke="#e0a800" stroke-width="8" stroke-dasharray="18 12"/>')
    o.append(text(800, 330, 'all of these are light energy', 'tr mid', size=56))
    o.append(text(800, 390, 'also called electromagnetic energy', 'tm mid', size=44))
    o.append(text(800, 720, 'all of these forms of light are capable of causing changes', 'tm mid', size=40))
    save('13-electromagnetic-energy.svg', o)


SPEC = (('radio waves', 360), ('microwaves', 230), ('infrared', 150), ('visible light', 100), ('ultraviolet', 60), ('X-rays', 38), ('gamma rays', 24))


def d14():
    o = head(); y = 560
    for i, (n, lam) in enumerate(SPEC):
        x0 = 80 + i * 210
        if n == 'visible light': o.append(rainbow(x0, y - 45, 190, 90, 'rb14'))
        else: o.append(sine(x0, x0 + 190, y, 34, lam, INK, 6))
        o.append(f'<text x="{x0 + 95}" y="{y + 100}" text-anchor="middle" style="font:700 30px {FA};fill:{INK}">{n}</text>')
    o.append(arrow(1500, 760, 120, 760)); o.append(text(800, 820, 'longer wavelength', 'tm mid', size=40))
    o.append(text(240, 440, 'longest', 'tr mid', size=40)); o.append(text(1430, 440, 'shortest', 'tr mid', size=40))
    o.append(text(800, 320, 'from the longest wavelength to the shortest', 'tm mid', size=46))
    save('14-wavelength-order.svg', o)


def d15():
    o = head(); o.append(sine(160, 1440, 600, 90, 34, PUR, 6))
    o.append(text(800, 330, 'gamma rays: the shortest wavelength', 'tr mid', size=54)); o.append(text(800, 400, 'they have a lot of energy', 'tm mid', size=46))
    save('15-gamma-rays.svg', o)


def d17():
    o = head()
    for i, (n, lam) in enumerate((('ultraviolet', 70), ('X-rays', 44), ('gamma rays', 26))):
        y = 470 + i * 140
        o.append(sine(420, 1300, y, 40, lam, INK if n != 'X-rays' else '#d1432f', 6))
        o.append(text(380, y + 14, n, 'tr end' if n == 'X-rays' else 'tm end', size=42))
    o.append(text(800, 320, 'X-rays: longer than gamma rays, shorter than ultraviolet', 'tr mid', size=44))
    save('17-xrays.svg', o)


def d19():
    o = head()
    o.append(sine(420, 1300, 500, 50, 260, '#d1432f', 7)); o.append(text(380, 514, 'microwaves', 'tr end', size=42))
    o.append(sine(420, 1300, 700, 50, 150, INK, 7)); o.append(text(380, 714, 'infrared', 'tm end', size=42))
    o.append(text(800, 320, 'microwaves: wavelengths longer than infrared light', 'tr mid', size=46))
    save('19-microwaves.svg', o)


def d21():
    o = head(); o.append(sine(160, 1440, 600, 90, 520, '#2f84b8', 8))
    o.append(text(800, 320, 'radio waves: the longest wavelengths', 'tr mid', size=54)); o.append(text(800, 390, 'and the lowest energy', 'tm mid', size=46))
    o.append(text(800, 820, 'they can carry signals over long distances', 'tm mid', size=42))
    save('21-radio-waves.svg', o)


def d27():
    o = head()
    o.append('<path d="M0,900 Q800,620 1600,900Z" fill="#4fa8dc"/>')
    o.append(f'<rect x="740" y="660" width="120" height="200" rx="20" fill="#25313b" stroke="{INK}" stroke-width="6"/><rect x="755" y="680" width="90" height="150" rx="6" fill="#bfe3f5"/>')
    for k, (x, y) in enumerate(((260, 420), (800, 360), (1340, 420))):
        o.append(f'<rect x="{x - 40}" y="{y - 25}" width="80" height="50" rx="8" fill="#cfd6dc" stroke="{INK}" stroke-width="5"/><rect x="{x - 130}" y="{y - 15}" width="80" height="30" fill="#2f84b8" stroke="{INK}" stroke-width="4"/><rect x="{x + 50}" y="{y - 15}" width="80" height="30" fill="#2f84b8" stroke="{INK}" stroke-width="4"/>')
        o.append(f'<line x1="{x}" y1="{y + 30}" x2="800" y2="650" stroke="#e0a800" stroke-width="6" stroke-dasharray="16 10"/>')
    o.append(text(800, 300, 'GPS: a phone in contact with a network of satellites', 'tm mid', size=44))
    save('27-gps.svg', o)


def d28():
    o = head()
    o.append(sun(330, 560, 70)); o.append(text(330, 760, 'sunburn', 'tm mid', size=44))
    o.append(f'<rect x="700" y="470" width="200" height="200" rx="14" fill="#1c2b3a" stroke="{INK}" stroke-width="6"/><path d="M760,500 v140 M840,500 v140" stroke="#fff" stroke-width="20" stroke-linecap="round"/>')
    o.append(text(800, 740, 'too much exposure', 'tm mid', size=40)); o.append(text(800, 790, 'to X-rays', 'tm mid', size=40))
    o.append(sine(1120, 1440, 570, 50, 30, PUR, 6)); o.append(text(1280, 740, 'gamma rays', 'tm mid', size=40)); o.append(text(1280, 790, 'can damage living tissue', 'tm mid', size=36))
    o.append(text(800, 320, 'some forms of radiation can also be harmful', 'tr mid', size=50))
    save('28-some-radiation-harmful.svg', o)


def d29():
    o = head(); cx, cy, R = 800, 600, 220
    o.append(f'<circle cx="{cx}" cy="{cy}" r="{R}" fill="{YEL}" stroke="{INK}" stroke-width="10"/>')
    for k in range(3):
        a0 = math.radians(-90 + k * 120 - 30); a1 = math.radians(-90 + k * 120 + 30); r0, r1 = 50, 180
        p = (f'M{f(cx + r0 * math.cos(a0))},{f(cy + r0 * math.sin(a0))} L{f(cx + r1 * math.cos(a0))},{f(cy + r1 * math.sin(a0))} '
             f'A{r1},{r1} 0 0 1 {f(cx + r1 * math.cos(a1))},{f(cy + r1 * math.sin(a1))} L{f(cx + r0 * math.cos(a1))},{f(cy + r0 * math.sin(a1))} A{r0},{r0} 0 0 0 {f(cx + r0 * math.cos(a0))},{f(cy + r0 * math.sin(a0))}Z')
        o.append(f'<path d="{p}" fill="{INK}"/>')
    o.append(f'<circle cx="{cx}" cy="{cy}" r="34" fill="{INK}"/>')
    o.append(text(800, 300, 'this hazard symbol warns of harmful radiation', 'tr mid', size=48))
    save('29-hazard-symbol.svg', o)


for fn in (d02, d03, d04, d06, d07, d09, d10, d13, d14, d15, d17, d19, d21, d27, d28, d29): fn()
print(len(made), 'diagrams written to', OUT)
