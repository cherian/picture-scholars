#!/usr/bin/env python3
"""Chapter 3 diagrams (24 SVGs). Run: python3 -I diagrams.py <chapter-dir>.  Every label word is a word the Reader uses on pp. 13-22.
The Reader says colors come from different frequencies but never says WHICH color has which frequency, so no diagram pairs a color with a frequency."""
import math, os, sys
sys.path.insert(0, os.path.expanduser('~/.claude/skills/lesson-comic/tools'))
from svglib import *

OUT = os.path.abspath(sys.argv[1]); made = []
FA = FONT.replace('"', "'")
YEL = '#f5c518'


def save(name, out):
    open(os.path.join(OUT, name), 'w', encoding='utf-8').write(tail(out)); made.append(name)


def arrow(x1, y1, x2, y2, cls='dim', hl=26, color=None):
    a = math.atan2(y2 - y1, x2 - x1); hx, hy = x2 - hl * math.cos(a), y2 - hl * math.sin(a)
    px, py = -math.sin(a) * hl * .6, math.cos(a) * hl * .6
    st = f' style="stroke:{color}"' if color else ''; fs = f' style="fill:{color}"' if color else ''
    return (f'<line class="{cls}" x1="{f(x1)}" y1="{f(y1)}" x2="{f(hx)}" y2="{f(hy)}"{st}/>'
            f'<path class="dimh" d="M{f(x2)},{f(y2)}L{f(hx + px)},{f(hy + py)}L{f(hx - px)},{f(hy - py)}z"{fs}/>')


def sun(cx, cy, r=70):
    rays = ''.join(f'<line x1="{f(cx + (r + 14) * math.cos(k * math.pi / 6))}" y1="{f(cy + (r + 14) * math.sin(k * math.pi / 6))}" x2="{f(cx + (r + 44) * math.cos(k * math.pi / 6))}" y2="{f(cy + (r + 44) * math.sin(k * math.pi / 6))}" stroke="{GOLD}" stroke-width="10" stroke-linecap="round"/>' for k in range(12))
    return rays + f'<circle cx="{cx}" cy="{cy}" r="{r}" fill="{YEL}" stroke="#d99a00" stroke-width="6"/>'


def earth(cx, cy, r=80):
    return (f'<circle cx="{cx}" cy="{cy}" r="{r}" fill="#4fa8dc" stroke="{INK}" stroke-width="6"/>'
            f'<path d="M{cx - r * .6},{cy - r * .3} q{r * .3},{-r * .4} {r * .6},{-r * .1} q{r * .2},{r * .3} {-r * .1},{r * .5} q{-r * .3},{r * .1} {-r * .5},{-r * .4}z" fill="{GREEN}"/>'
            f'<path d="M{cx + r * .1},{cy + r * .2} q{r * .3},{-r * .2} {r * .5},{r * .1} q{-r * .1},{r * .4} {-r * .4},{r * .4}z" fill="{GREEN}"/>')


def moon(cx, cy, r=70):
    return f'<circle cx="{cx}" cy="{cy}" r="{r}" fill="#e8e6dc" stroke="{INK}" stroke-width="6"/><circle cx="{cx - 20}" cy="{cy - 15}" r="12" fill="#cfccbf"/><circle cx="{cx + 22}" cy="{cy + 20}" r="9" fill="#cfccbf"/>'


def bulb(cx, cy, s=1.0, glow=1.0):
    g = f'<circle cx="{cx}" cy="{cy}" r="{f(110 * s)}" fill="{YEL}" opacity="{0.45 * glow:.2f}"/>' if glow > 0 else ''
    return (g + f'<g transform="translate({f(cx)},{f(cy)}) scale({s})"><path d="M-55,10 C-80,-20 -70,-90 0,-95 C70,-90 80,-20 55,10 C40,28 35,40 32,60 H-32 C-35,40 -40,28 -55,10Z" fill="#fffbe6" stroke="{INK}" stroke-width="6"/>'
            f'<path d="M-20,58 V20 L-10,-10 L0,10 L10,-10 L20,20 V58" fill="none" stroke="#e07b00" stroke-width="6"/>'
            f'<rect x="-34" y="60" width="68" height="44" rx="6" fill="#9aa5ad" stroke="{INK}" stroke-width="6"/></g>')


def eye(cx, cy, s=1.0):
    return (f'<g transform="translate({f(cx)},{f(cy)}) scale({s})"><path d="M-90,0 Q0,-70 90,0 Q0,70 -90,0Z" fill="#fff" stroke="{INK}" stroke-width="6"/>'
            f'<circle r="34" fill="#5b8a3c"/><circle r="15" fill="{INK}"/></g>')


def label_box(x, y, w, h, s, cls='tm', size=44):
    return f'<rect x="{x}" y="{y}" width="{w}" height="{h}" rx="16" fill="#fff" stroke="{INK}" stroke-width="5"/>' + text(x + w / 2, y + h / 2 + size * .36, s, cls + ' mid', size=size)


def d02():
    o = head(); o.append(sun(260, 560, 90))
    o.append(arrow(400, 560, 1050, 560)); o.append(text(720, 520, 'light is a form of energy', 'tr mid', size=50))
    o.append(f'<rect x="1100" y="640" width="400" height="60" fill="{GREEN}"/>')
    for k in range(4): o.append(f'<path d="M{1160 + k * 90},640 q-10,-90 30,-150 q40,40 -20,150" fill="{GREEN}" stroke="{INK}" stroke-width="4"/>')
    o.append(text(800, 800, 'energy is transferred from one place to another', 'tm mid', size=44))
    save('02-light-is-energy.svg', o)


def d03():
    o = head()
    o.append(text(800, 330, 'unlike sound, light does not need a medium', 'tr mid', size=50))
    o.append(f'<rect x="560" y="400" width="480" height="420" rx="20" fill="#14202b" stroke="{INK}" stroke-width="6"/>')
    o.append(f'<text x="800" y="452" text-anchor="middle" style="font:700 44px {FA};fill:#fff">empty space</text>')
    o.append(f'<text x="800" y="502" text-anchor="middle" style="font:600 36px {FA};fill:#cfe3ef">no matter at all</text>')
    # sound row: stops at the empty space
    o.append(text(250, 610, 'sound', 'tm mid', size=48)); o.append(arrow(330, 600, 545, 600))
    o.append(f'<path d="M575,575 l50,50 m0,-50 l-50,50" stroke="{RED}" stroke-width="12" stroke-linecap="round"/>')
    # light row: goes straight through
    o.append(text(250, 760, 'light', 'tr mid', size=48)); o.append(arrow(330, 750, 1450, 750, color='#e0a800'))
    o.append(text(1270, 720, 'transfers through', 'tm mid', size=40))
    save('03-light-needs-no-medium.svg', o)


def d04():
    o = head(); o.append(sun(220, 600, 100)); o.append(earth(1420, 600, 70))
    o.append(f'<rect x="0" y="380" width="1600" height="440" fill="#14202b" opacity=".08"/>')
    o.append(arrow(360, 600, 1330, 600, color='#e0a800'))
    o.append(text(840, 540, 'about 93 million miles', 'tr mid', size=52)); o.append(text(840, 690, '(150 million kilometers)', 'tm mid', size=44))
    o.append(text(840, 800, 'through empty space', 'tm mid', size=44))
    save('04-sun-to-earth-distance.svg', o)


def d07():
    css = '@keyframes gl{0%,100%{opacity:.25}50%{opacity:.7}}.gl{animation:gl 1.6s ease-in-out infinite}'
    o = head(css)
    o.append(f'<circle class="gl" cx="800" cy="560" r="230" fill="{YEL}"/>'); o.append(bulb(800, 570, 2.0, glow=0))
    o.append(f'<path d="M800,780 V860 H330 V600" fill="none" stroke="{INK}" stroke-width="10"/><path d="M830,780 V830 H1280 V600" fill="none" stroke="{INK}" stroke-width="10"/>')
    o.append(text(330, 560, 'electricity', 'tm mid', size=46)); o.append(text(330, 610, 'passes through', 'tm mid', size=46))
    o.append(text(1290, 520, 'the filament', 'tr mid', size=48)); o.append(text(1290, 575, 'glows brightly', 'tr mid', size=48))
    o.append(arrow(1150, 540, 860, 560))
    save('07-filament-glows.svg', o)


def d11():
    css = '@keyframes rg{0%{transform:scale(.15);opacity:1}100%{transform:scale(1);opacity:0}}.rg{transform-origin:800px 610px;animation:rg 3s linear infinite}'
    o = head(css)
    for i in range(3): o.append(f'<circle class="rg" cx="800" cy="610" r="300" fill="none" stroke="#e0a800" stroke-width="10" style="animation-delay:-{i}s"/>')
    o.append(bulb(800, 630, .9))
    for k in range(8):
        a = k * math.pi / 4; o.append(arrow(800 + 150 * math.cos(a), 610 + 150 * math.sin(a) * .8, 800 + 300 * math.cos(a), 610 + 300 * math.sin(a) * .8, color='#e0a800'))
    o.append(text(800, 300, 'light waves transfer outward in all directions', 'tr mid', size=50))
    save('11-all-directions.svg', o)


def d12():
    o = head(); o.append(bulb(230, 620, .9))
    for k, (y, A) in enumerate(((480, 40), (620, 40), (760, 40))):
        p = [(380 + x, y + A * math.sin(2 * math.pi * x / 160)) for x in range(0, 1050, 6)]
        o.append(f'<path d="{d_line(p)}" fill="none" stroke="#e0a800" stroke-width="9" stroke-linecap="round"/>')
    o.append(text(800, 320, 'light waves are also known as radiation', 'tr mid', size=50))
    o.append(text(800, 380, 'radiate: travel in waves', 'tm mid', size=46))
    save('12-radiate.svg', o)


def d13():
    css = '@keyframes zip{0%{transform:translateX(0)}100%{transform:translateX(1300px)}}.zp{animation:zip .6s linear infinite}'
    o = head(css)
    o.append(bulb(170, 540, .8)); o.append(f'<line x1="280" y1="560" x2="1520" y2="560" class="guide"/>')
    o.append(f'<clipPath id="tr"><rect x="280" y="500" width="1260" height="120"/></clipPath><g clip-path="url(#tr)"><g class="zp"><circle cx="300" cy="560" r="26" fill="#e0a800"/><rect x="170" y="550" width="120" height="20" rx="10" fill="#e0a800" opacity=".5"/></g></g>')
    o.append(text(800, 680, 'about 186,000 miles per second', 'tr mid', size=56)); o.append(text(800, 750, 'or about 300,000 kilometers per second', 'tm mid', size=46))
    o.append(text(800, 830, 'remarkably fast!', 'tm mid', size=46))
    save('13-speed-of-light.svg', o)


def d14():
    o = head()
    o.append(text(800, 300, 'in the same five seconds', 'tr mid', size=56))
    o.append(f'<path d="M100,520 H700" stroke="{INK}" stroke-width="12"/><rect x="230" y="440" width="26" height="140" fill="#b98e5f" stroke="{INK}" stroke-width="5"/><rect x="540" y="440" width="26" height="140" fill="#b98e5f" stroke="{INK}" stroke-width="5"/>')
    o.append(arrow(110, 600, 690, 600)); o.append(text(400, 670, 'sound: across a', 'tm mid', size=42)); o.append(text(400, 720, 'one-mile-long bridge', 'tm mid', size=42))
    o.append(earth(1150, 560, 110))
    o.append(f'<ellipse cx="1150" cy="560" rx="170" ry="40" fill="none" stroke="#e0a800" stroke-width="8" stroke-dasharray="20 10"/>')
    o.append(text(1150, 760, 'light: thirty-seven times', 'tr mid', size=42)); o.append(text(1150, 810, 'the distance of Earth’s equator', 'tr mid', size=42))
    save('14-five-seconds.svg', o)


def d15():
    css = '@keyframes orb{to{transform:rotate(360deg)}}.ob{transform-origin:800px 610px;animation:orb 1.2s linear infinite}'
    o = head(css); o.append(earth(800, 610, 150))
    o.append(f'<ellipse cx="800" cy="610" rx="230" ry="230" fill="none" stroke="#e0a800" stroke-width="6" stroke-dasharray="18 12"/>')
    o.append(f'<g class="ob"><circle cx="1030" cy="610" r="22" fill="#e0a800"/></g>')
    o.append(text(800, 320, 'around Earth at the equator', 'tm mid', size=48)); o.append(text(800, 380, '7.5 times in one second', 'tr mid', size=56))
    save('15-around-earth.svg', o)


def d16():
    o = head(); o.append(sun(220, 600, 100)); o.append(earth(1420, 600, 70))
    o.append(arrow(360, 600, 1330, 600, color='#e0a800'))
    o.append(text(840, 540, 'about 150 million kilometers', 'tm mid', size=46))
    o.append(text(840, 700, 'about 500 seconds', 'tr mid', size=56)); o.append(text(840, 770, '8 min 20 sec', 'tr mid', size=50))
    o.append(text(800, 320, 'how much time does it take for the sun’s light to reach Earth?', 'tm mid', size=40))
    save('16-sunlight-to-earth-time.svg', o)


def d18():
    o = head(); o.append(sun(200, 520, 80)); o.append(moon(900, 520, 90)); o.append(eye(1380, 760, .9))
    o.append(arrow(320, 520, 790, 520, color='#e0a800')); o.append(arrow(970, 590, 1290, 730, color='#e0a800'))
    o.append(text(900, 360, 'the moon reflects light from the sun', 'tr mid', size=50))
    o.append(text(560, 480, 'sunlight', 'tm mid', size=42)); o.append(text(900, 680, 'bounces off', 'tm mid', size=42))
    save('18-moon-reflects.svg', o)


def d20():
    o = head()
    for i, (name, kind, fill) in enumerate((('air', 'a transparent gas', '#f4fbff'), ('water', 'a transparent liquid', '#bfe3f5'), ('clear glass', 'a transparent solid', '#e3f2fb'))):
        x = 120 + i * 480
        o.append(f'<rect x="{x + 80}" y="440" width="240" height="280" rx="16" fill="{fill}" stroke="{INK}" stroke-width="6"/>')
        o.append(arrow(x, 580, x + 400, 580, color='#e0a800'))
        o.append(text(x + 200, 780, name, 'tr mid', size=48)); o.append(text(x + 200, 830, kind, 'tm mid', size=38))
    o.append(text(800, 330, 'light passes right through', 'tm mid', size=50))
    save('20-transparent.svg', o)


def d24():
    o = head()
    specs = (('transparent', 1.0, 0.0, 'light fully passes'), ('translucent', .45, .35, 'some light, slight shadow'), ('opaque', 0.0, .95, 'no light, sharper shadow'))
    for i, (name, light, shade, line) in enumerate(specs):
        x = 80 + i * 500
        o.append(f'<path d="M{x},540 L{x + 140},500 L{x + 140},580Z" fill="{INK}"/><rect x="{x - 40}" y="520" width="50" height="40" rx="6" fill="{INK}"/>')
        o.append(f'<path d="M{x + 140},500 L{x + 210},460 L{x + 210},620 L{x + 140},580Z" fill="#e0a800" opacity=".5"/>')
        fill = {'transparent': '#e3f2fb', 'translucent': '#f2e6c9', 'opaque': '#8a6a44'}[name]
        o.append(f'<rect x="{x + 210}" y="430" width="34" height="220" fill="{fill}" stroke="{INK}" stroke-width="5"/>')
        if light > 0: o.append(f'<path d="M{x + 244},460 L{x + 380},420 L{x + 380},660 L{x + 244},620Z" fill="#e0a800" opacity="{.5 * light:.2f}"/>')
        o.append(f'<rect x="{x + 380}" y="420" width="20" height="240" fill="#fff" stroke="{INK}" stroke-width="4"/>')
        if shade > 0: o.append(f'<rect x="{x + 380}" y="490" width="20" height="100" fill="#14202b" opacity="{shade:.2f}"/>')
        o.append(text(x + 230, 740, name, 'tr mid', size=46)); o.append(text(x + 230, 795, line, 'tm mid', size=34))
    o.append(text(800, 330, 'how much light passes through?', 'tm mid', size=50))
    save('24-three-kinds.svg', o)


def d28():
    o = head()
    for k, nc in enumerate((3, 5, 8)):
        y = 430 + k * 110
        p = [(350 + x, y + 36 * math.sin(2 * math.pi * nc * x / 900)) for x in range(0, 900, 4)]
        o.append(f'<path d="{d_line(p)}" fill="none" stroke="{INK}" stroke-width="7"/>')
    for k, c in enumerate(('#2f84b8', '#d1432f', '#f1b52f', '#7b4fb0', '#3f9a5b')):      # a mixed row, NOT lined up with the waves: the Reader never pairs a color with a frequency
        o.append(f'<circle cx="{560 + k * 120}" cy="770" r="36" fill="{c}" stroke="{INK}" stroke-width="5"/>')
    o.append(text(800, 330, 'light waves occur with different frequencies', 'tm mid', size=44))
    o.append(text(800, 860, 'different colors are a result of the different frequencies of light', 'tr mid', size=40))
    save('28-frequencies-colors.svg', o)


def d29():
    o = head()
    o.append(f'<rect x="200" y="700" width="1200" height="110" fill="#2f84b8" stroke="{INK}" stroke-width="6"/>')
    cols = (('#d1432f', False), ('#3f9a5b', False), ('#2f84b8', True), ('#f1b52f', False))
    for i, (c, refl) in enumerate(cols):
        x0 = 260 + i * 70
        o.append(arrow(x0, 360, x0 + 380, 690, color=c))
        if refl: o.append(arrow(x0 + 380, 690, x0 + 780, 380, color=c))
        else: o.append(f'<circle cx="{x0 + 380}" cy="730" r="14" fill="{c}"/>')
    o.append(text(1250, 440, 'reflects blue', 'tr mid', size=50)); o.append(text(800, 860, 'a blue material absorbs the other frequencies', 'tm mid', size=44))
    o.append(text(800, 300, 'a material can reflect some light and absorb the rest', 'tm mid', size=44))
    save('29-reflect-absorb.svg', o)


def d30():
    o = head(); o.append(sun(180, 470, 70))
    o.append(f'<path d="M700,520 l70,-40 h120 l70,40 l-40,60 h-30 v220 h-200 v-220 h-30z" fill="#2f84b8" stroke="{INK}" stroke-width="6"/>')
    o.append(arrow(280, 500, 690, 600, color='#e0a800')); o.append(arrow(1000, 620, 1300, 700, color='#2f84b8')); o.append(eye(1400, 730, .8))
    o.append(text(800, 330, 'a blue shirt reflects blue light waves', 'tr mid', size=50))
    o.append(text(1150, 820, 'into our eyes', 'tm mid', size=42))
    save('30-blue-shirt.svg', o)


def d31():
    o = head()
    o.append(f'<rect x="380" y="430" width="340" height="340" fill="#2f84b8" stroke="{INK}" stroke-width="6"/><rect x="880" y="430" width="340" height="340" fill="{YEL}" stroke="{INK}" stroke-width="6"/>')
    o.append(text(550, 830, 'blue', 'tm mid', size=46)); o.append(text(1050, 830, 'yellow', 'tm mid', size=46))
    o.append(text(800, 330, 'color is the only way the two squares differ', 'tr mid', size=50))
    save('31-two-squares.svg', o)


def wave_box(o, x, y, w, h, A, nc, col='#e0a800'):
    o.append(f'<rect x="{x}" y="{y}" width="{w}" height="{h}" rx="10" fill="#fff" stroke="{INK}" stroke-width="5"/>')
    p = [(x + 10 + t, y + h / 2 + A * math.sin(2 * math.pi * nc * t / (w - 20))) for t in range(0, w - 20, 4)]
    o.append(f'<path d="{d_line(p)}" fill="none" stroke="{col}" stroke-width="8" stroke-linecap="round"/>')


def d33():
    o = head(); wave_box(o, 200, 420, 820, 340, 140, 4); o.append(bulb(1300, 600, 1.1, glow=1.6))
    o.append(text(800, 320, 'greater amplitude: more energy, brighter', 'tr mid', size=52))
    save('33-greater-amplitude-brighter.svg', o)


def d34():
    o = head(); wave_box(o, 200, 420, 820, 340, 40, 4); o.append(bulb(1300, 600, 1.1, glow=.25))
    o.append(text(800, 320, 'lower amplitude: dimmer, less intense', 'tr mid', size=52))
    save('34-lower-amplitude-dimmer.svg', o)


def d35():
    o = head(); wave_box(o, 280, 380, 900, 220, 85, 4); wave_box(o, 280, 640, 900, 220, 30, 4)
    o.append(text(800, 300, 'same wavelength, different heights', 'tr mid', size=50))
    o.append(text(1360, 500, 'taller', 'tm mid', size=44)); o.append(text(1360, 760, 'lower', 'tm mid', size=44))
    save('35-what-can-you-conclude.svg', o)


def d36():
    o = head()
    o.append(f'<rect x="0" y="600" width="1600" height="300" fill="#4fa8dc" opacity=".55"/>')
    o.append(text(1450, 560, 'air', 'tm mid', size=48)); o.append(text(1450, 680, 'water', 'tm mid', size=48))
    o.append(arrow(300, 330, 800, 600, color='#e0a800')); o.append(arrow(800, 600, 1000, 870, color='#e0a800'))
    o.append(f'<line x1="800" y1="420" x2="800" y2="880" class="guide"/>')
    o.append(text(470, 720, 'slows down and', 'tm mid', size=42)); o.append(text(470, 770, 'changes direction', 'tm mid', size=42))
    save('36-air-to-water.svg', o)


def d38():
    o = head(); cx, cy = 830, 560                                  # the top corner of the barrier
    o.append(f'<rect x="760" y="{cy}" width="70" height="{900 - cy}" fill="{INK}"/>')
    for k in range(4): o.append(f'<line x1="{360 + k * 100}" y1="400" x2="{360 + k * 100}" y2="880" stroke="#e0a800" stroke-width="8"/>')
    for k in range(4):
        r = 90 + k * 110
        o.append(f'<path d="M{cx + r},400 V{cy} A{r},{r} 0 0 1 {cx},{cy + r}" fill="none" stroke="#e0a800" stroke-width="8"/>')
    o.append(text(800, 320, 'light also bends at the corners of barriers', 'tr mid', size=50))
    o.append(text(480, 380, 'light', 'tm mid', size=42)); o.append(text(690, 860, 'barrier', 'tm end', size=40))
    save('38-bends-at-corners.svg', o)


def d43():
    o = head(); o.append(eye(280, 600, 1.3))
    o.append(arrow(60, 600, 160, 600, color='#e0a800'))
    o.append(f'<path d="M400,600 C560,600 640,520 800,560 S1060,640 1180,600" fill="none" stroke="{RED}" stroke-width="12" stroke-dasharray="26 14"/>')
    o.append(f'<path d="M1180,520 C1180,440 1280,410 1350,430 C1430,400 1520,450 1520,520 C1560,560 1540,650 1480,670 C1460,720 1380,730 1330,700 C1270,730 1190,700 1190,650 C1150,620 1160,560 1180,520Z" fill="#f7b6a0" stroke="{INK}" stroke-width="6"/>')
    o.append(text(280, 760, 'light waves', 'tm mid', size=42)); o.append(text(280, 810, 'enter the eye', 'tm mid', size=42))
    o.append(text(800, 700, 'a nerve: an electrical signal', 'tr mid', size=44)); o.append(text(1360, 790, 'the brain', 'tm mid', size=44))
    o.append(text(800, 330, 'the brain translates the signal into sight', 'tm mid', size=46))
    save('43-eye-to-brain.svg', o)


def flower(cx, cy, ang):
    head_ = f'<g transform="translate({cx},{cy - 220}) rotate({ang})">' + ''.join(f'<ellipse cx="{f(62 * math.cos(t * math.pi / 6))}" cy="{f(62 * math.sin(t * math.pi / 6))}" rx="26" ry="12" transform="rotate({t * 30} {f(62 * math.cos(t * math.pi / 6))} {f(62 * math.sin(t * math.pi / 6))})" fill="{YEL}" stroke="#c99400" stroke-width="2"/>' for t in range(12)) + f'<circle r="40" fill="#8a5a2b" stroke="{INK}" stroke-width="5"/></g>'
    return f'<path d="M{cx},{cy} Q{cx},{cy - 120} {f(cx + 60 * math.sin(math.radians(ang)))},{cy - 200}" fill="none" stroke="{GREEN}" stroke-width="14"/>' + head_


def d50():
    o = head()
    o.append(f'<path d="M180,560 Q800,300 1420,560" fill="none" class="guide"/>')
    for (x, y), ang in (((300, 500), -25), ((800, 400), 0), ((1300, 500), 25)):
        o.append(sun(x, y, 36).replace('stroke-width="10"', 'stroke-width="6"'))
        o.append(flower(x, 880, ang))
    o.append(text(800, 320, 'as the sun moves across the sky, the flower heads turn', 'tm mid', size=44))
    save('50-sunflower-turns.svg', o)


for fn in (d02, d03, d04, d07, d11, d12, d13, d14, d15, d16, d18, d20, d24, d28, d29, d30, d31, d33, d34, d35, d36, d38, d43, d50): fn()
print(len(made), 'diagrams written to', OUT)
