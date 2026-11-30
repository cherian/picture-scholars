#!/usr/bin/env python3
"""Chapter 6 diagrams (17 SVGs). Run: python3 -I diagrams.py <chapter-dir>.  Every label is a word the Reader uses on pp. 33-40.
The only digital code drawn is the Reader's own example: 01000001 represents the letter A."""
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


def sine(x0, x1, y, A, lam, color=INK, w=7):
    p = [(x, y - A * math.sin(2 * math.pi * (x - x0) / lam)) for x in range(int(x0), int(x1) + 1, 3)]
    return f'<path d="{d_line(p)}" fill="none" stroke="{color}" stroke-width="{w}" stroke-linecap="round"/>'


def square(x0, x1, y, A, bits, color=INK, w=7):
    step = (x1 - x0) / len(bits); d = f'M{x0},{y if bits[0] == "0" else y - A}'
    for i, bt in enumerate(bits):
        yy = y if bt == '0' else y - A; xa, xb = x0 + i * step, x0 + (i + 1) * step
        d += f' V{yy} H{xb}'
    return f'<path d="{d}" fill="none" stroke="{color}" stroke-width="{w}" stroke-linejoin="round"/>'


def tower(x, y, h=300):
    return (f'<path d="M{x - 60},{y} L{x},{y - h} L{x + 60},{y}" fill="none" stroke="#d1432f" stroke-width="10"/>'
            f'<path d="M{x - 40},{y - h * .3} H{x + 40} M{x - 25},{y - h * .6} H{x + 25}" stroke="#d1432f" stroke-width="8"/><circle cx="{x}" cy="{y - h}" r="12" fill="#d1432f"/>')


def phone(x, y, s=1.0):
    return f'<g transform="translate({x},{y}) scale({s})"><rect x="-45" y="-80" width="90" height="160" rx="16" fill="#25313b" stroke="{INK}" stroke-width="5"/><rect x="-35" y="-65" width="70" height="120" rx="6" fill="#bfe3f5"/></g>'


def radio_set(x, y):
    return f'<rect x="{x - 90}" y="{y - 60}" width="180" height="120" rx="16" fill="#c9a77c" stroke="{INK}" stroke-width="5"/><circle cx="{x - 40}" cy="{y}" r="30" fill="#8a6a44"/><rect x="{x + 10}" y="{y - 25}" width="60" height="16" rx="6" fill="{INK}"/>'


def tv(x, y):
    return f'<rect x="{x - 110}" y="{y - 80}" width="220" height="150" rx="14" fill="#25313b" stroke="{INK}" stroke-width="6"/><rect x="{x - 95}" y="{y - 65}" width="190" height="120" fill="#4fa8dc" opacity=".6"/><rect x="{x - 20}" y="{y + 70}" width="40" height="30" fill="#3a4a58"/>'


def d04():
    o = head(); o.append(tower(260, 760, 380))
    for k in range(4): o.append(f'<path d="M{330 + k * 60},{430 + k * 10} q40,120 0,{240 - k * 20}" fill="none" stroke="{BLUE}" stroke-width="9" stroke-linecap="round"/>')
    o.append(radio_set(1050, 480)); o.append(tv(1300, 700)); o.append(arrow(600, 520, 920, 490)); o.append(arrow(600, 640, 1150, 690))
    o.append(text(260, 840, 'broadcast station', 'tm mid', size=40)); o.append(text(1180, 860, 'receivers in TVs and radios', 'tm mid', size=40))
    o.append(text(800, 320, 'to broadcast: to transmit a signal in some form of a wave', 'tr mid', size=44))
    save('04-broadcast.svg', o)


def d05():
    o = head()
    o.append(box(40, 500, 340, 140, 'sounds or pictures', 34)); o.append(arrow(385, 570, 475, 570))
    o.append(sine(490, 1110, 570, 50, 120, BLUE, 8)); o.append(text(800, 680, 'a wave signal in a unique pattern', 'tr mid', size=40))
    o.append(arrow(1125, 570, 1215, 570)); o.append(box(1220, 500, 340, 140, 'sounds or pictures', 34))
    o.append(text(800, 320, 'a device changes them to a wave signal, and another device changes it back', 'tm mid', size=36))
    save('05-change-and-back.svg', o)


def d06():
    o = head(); o.append(sine(160, 1440, 580, 120, 340, '#2f84b8', 10))
    o.append(text(800, 320, 'analog: a continuous wave', 'tr mid', size=58))
    o.append(text(800, 800, 'its pattern varies as it travels', 'tm mid', size=44))
    save('06-analog-wave.svg', o)


def d08():
    o = head()
    o.append(f'<circle cx="560" cy="600" r="250" fill="#1c1c1c" stroke="{INK}" stroke-width="6"/><circle cx="560" cy="600" r="70" fill="#d1432f"/><circle cx="560" cy="600" r="10" fill="#fff"/>')
    for r in (110, 150, 190, 230): o.append(f'<circle cx="560" cy="600" r="{r}" fill="none" stroke="#444" stroke-width="3"/>')
    o.append(f'<path d="M1000,360 L700,520" stroke="#9aa5ad" stroke-width="18" stroke-linecap="round"/><circle cx="700" cy="522" r="12" fill="{INK}"/>')
    o.append(sine(940, 1460, 700, 60, 130, '#2f84b8', 8)); o.append(text(1200, 820, 'a flow of electrical energy', 'tm mid', size=40))
    o.append(text(800, 300, 'the needle moves up and down on the record', 'tr mid', size=48))
    save('08-phonograph-needle.svg', o)


def d10():
    o = head()
    for i, dg in enumerate('0123456789'):
        o.append(f'<rect x="{150 + i * 132}" y="470" width="110" height="150" rx="16" fill="#fff" stroke="{INK}" stroke-width="5"/>')
        o.append(f'<text x="{205 + i * 132}" y="575" text-anchor="middle" style="font:800 80px {FA};fill:{INK}">{dg}</text>')
    o.append(text(800, 330, 'digit means number', 'tr mid', size=60))
    o.append(text(800, 720, 'digital communication turns information into number patterns', 'tm mid', size=40))
    save('10-digit-means-number.svg', o)


def d11():
    o = head(); bits = '0110100110'
    o.append(square(180, 1420, 680, 220, bits, '#2f84b8', 10))
    for i, bt in enumerate(bits): o.append(f'<text x="{180 + (i + .5) * 124}" y="790" text-anchor="middle" style="font:800 56px {FA};fill:{INK}">{bt}</text>')
    o.append(text(800, 330, 'digital: separate bits, not continuous', 'tr mid', size=56))
    o.append(text(800, 400, 'often only the numbers 0 and 1', 'tm mid', size=44))
    save('11-digital-bits.svg', o)


def switch(x, y, on):
    lever = f'<line x1="{x}" y1="{y}" x2="{x + (40 if on else -40)}" y2="{y - 80}" stroke="{INK}" stroke-width="22" stroke-linecap="round"/>'
    return f'<rect x="{x - 90}" y="{y - 20}" width="180" height="90" rx="20" fill="#cfd6dc" stroke="{INK}" stroke-width="6"/>' + lever + f'<circle cx="{x}" cy="{y - 150}" r="38" fill="{YEL if on else "#5b6f80"}" stroke="{INK}" stroke-width="5"/>'


def d12():
    o = head(); o.append(switch(500, 680, True)); o.append(switch(1100, 680, False))
    o.append(text(500, 830, 'on', 'tr mid', size=54)); o.append(text(1100, 830, 'off', 'tm mid', size=54))
    o.append(text(800, 320, 'think of a digital signal as a switch being turned on and off', 'tr mid', size=42))
    save('12-on-off-switch.svg', o)


def d13():
    o = head(); bits = '01000001'
    for i, bt in enumerate(bits):
        o.append(f'<rect x="{220 + i * 120}" y="460" width="100" height="140" rx="14" fill="{YEL if bt == "1" else "#fff"}" stroke="{INK}" stroke-width="5"/>')
        o.append(f'<text x="{270 + i * 120}" y="560" text-anchor="middle" style="font:800 80px {FA};fill:{INK}">{bt}</text>')
    o.append(arrow(1200, 530, 1330, 530))
    o.append(f'<rect x="1340" y="440" width="170" height="180" rx="18" fill="#fff" stroke="{INK}" stroke-width="6"/><text x="1425" y="575" text-anchor="middle" style="font:800 120px {FA};fill:#d1432f">A</text>')
    o.append(text(800, 330, '01000001 represents the letter A', 'tr mid', size=56))
    o.append(text(800, 720, 'it would take a lot of 0s and 1s to write your name', 'tm mid', size=42))
    save('13-letter-a.svg', o)


def d15():
    o = head()
    o.append(sine(360, 1400, 470, 80, 260, '#2f84b8', 9)); o.append(text(320, 484, 'analog', 'tr end', size=48))
    o.append(square(360, 1400, 760, 160, '0110011010', INK, 9)); o.append(text(320, 714, 'digital', 'tr end', size=48))
    o.append(text(800, 320, 'how are they similar and different?', 'tm mid', size=48))
    save('15-analog-vs-digital.svg', o)


def d17():
    o = head(); o.append(phone(200, 600, 1.4))
    o.append(f'<rect x="120" y="545" width="160" height="60" rx="20" fill="#fff" stroke="{INK}" stroke-width="4"/>')
    o.append(arrow(320, 600, 520, 600)); bits = '0110100101'
    for i, bt in enumerate(bits): o.append(f'<text x="{580 + i * 64}" y="620" text-anchor="middle" style="font:800 64px {FA};fill:{INK}">{bt}</text>')
    o.append(text(800, 320, 'a cell phone turns your message into a pattern of 0s and 1s', 'tr mid', size=44))
    o.append(text(800, 760, 'cell phones use digital signals to send messages', 'tm mid', size=42))
    save('17-message-to-digits.svg', o)


def d19():
    o = head(); o.append(phone(180, 650, 1.1)); o.append(tower(620, 820, 380)); o.append(tower(1020, 820, 380)); o.append(phone(1420, 650, 1.1))
    for (x1, x2) in ((240, 560), (680, 960), (1080, 1360)): o.append(f'<line x1="{x1}" y1="{470}" x2="{x2}" y2="{470}" stroke="{BLUE}" stroke-width="7" stroke-dasharray="20 12"/>')
    o.append(text(800, 320, 'the tower relays the signal', 'tr mid', size=48))
    o.append(text(800, 880, 'to another tower or directly to the receiving cell phone', 'tm mid', size=38))
    save('19-tower-relay.svg', o)


def d21():
    o = head(); bits = '0110100101'
    for i, bt in enumerate(bits): o.append(f'<text x="{180 + i * 64}" y="620" text-anchor="middle" style="font:800 64px {FA};fill:{INK}">{bt}</text>')
    o.append(arrow(820, 600, 1060, 600)); o.append(phone(1260, 600, 1.4))
    o.append(f'<rect x="1180" y="545" width="160" height="60" rx="20" fill="#fff" stroke="{INK}" stroke-width="4"/>')
    o.append(text(800, 320, 'the receiving phone changes the pattern back to a message', 'tr mid', size=44))
    save('21-digits-to-message.svg', o)


def sat(x, y):
    return f'<rect x="{x - 40}" y="{y - 25}" width="80" height="50" rx="8" fill="#cfd6dc" stroke="{INK}" stroke-width="5"/><rect x="{x - 130}" y="{y - 15}" width="80" height="30" fill="#2f84b8" stroke="{INK}" stroke-width="4"/><rect x="{x + 50}" y="{y - 15}" width="80" height="30" fill="#2f84b8" stroke="{INK}" stroke-width="4"/>'


def d23():
    o = head(); o.append('<path d="M0,900 Q800,640 1600,900Z" fill="#4fa8dc"/>'); o.append(phone(800, 720, .9))
    for x, y in ((280, 430), (800, 360), (1320, 470)):
        o.append(sat(x, y)); o.append(f'<line x1="{x}" y1="{y + 30}" x2="800" y2="640" stroke="{BLUE}" stroke-width="6" stroke-dasharray="18 10"/>')
    o.append(text(800, 280, 'a phone broadcasts radio waves to three different satellites', 'tr mid', size=42))
    save('23-three-satellites.svg', o)


def d24():
    o = head(); o.append(phone(200, 640, 1.0))
    for i, (x, lbl) in enumerate(((620, 'close'), (1000, 'farther'), (1400, 'farthest'))):
        y = 430 + i * 0; o.append(sat(x, 430 + i * 90)); o.append(arrow(260, 600, x - 140, 440 + i * 90, color=BLUE))
    o.append(text(800, 300, 'each satellite is a different distance from the phone', 'tr mid', size=46))
    o.append(text(800, 830, 'so the radio waves take different amounts of time', 'tm mid', size=42))
    save('24-different-distances.svg', o)


def d25():
    o = head()
    o.append(box(120, 470, 420, 160, 'measures how long', 40)); o.append(arrow(550, 550, 650, 550))
    o.append(box(660, 470, 380, 160, 'calculations', 42)); o.append(arrow(1050, 550, 1150, 550))
    o.append(box(1160, 470, 340, 160, 'your location', 42, '#fff6d6', 'tr'))
    o.append(text(800, 320, 'how the phone finds where it is', 'tm mid', size=48))
    o.append(text(800, 740, 'the signal is a simple one, a radio wave', 'tm mid', size=42))
    save('25-gps-calculates.svg', o)


def d28():
    o = head()
    o.append(f'<path d="M140,560 H1300 q120,0 120,60 q0,60 -120,60 H140z" fill="#25313b" stroke="{INK}" stroke-width="6"/>')
    import random; r = random.Random(4)
    for _ in range(30):
        y = 580 + r.random() * 80; o.append(f'<line x1="160" y1="{y:.0f}" x2="1300" y2="{y:.0f}" stroke="#bfe3f5" stroke-width="4" opacity=".7"/>')
    for k in range(6): o.append(f'<circle cx="{300 + k * 180}" cy="{600 + (k % 3) * 20}" r="12" fill="{YEL}"/>')
    o.append(text(800, 320, 'light travels along bundles of thin, flexible glass fibers', 'tr mid', size=44))
    o.append(text(800, 780, 'the fibers are bundled inside the cable', 'tm mid', size=42))
    save('28-fiber-cable.svg', o)


def d30():
    o = head(); xs = (90, 400, 710, 1020, 1330); lbls = ('information', 'digital code', 'flashes of light', 'the receiver', 'your device')
    for i, (x, l) in enumerate(zip(xs, lbls)):
        o.append(box(x, 500, 240, 140, l, 32, '#fff6d6' if i == 2 else '#fff'))
        if i < 4: o.append(arrow(x + 245, 570, x + 305, 570))
    o.append(text(800, 330, 'how a fiber optic cable sends a signal', 'tr mid', size=50))
    o.append(text(800, 760, 'a transmitter changes it to code, then to light waves in the cable', 'tm mid', size=36))
    save('30-fiber-steps.svg', o)


for fn in (d04, d05, d06, d08, d10, d11, d12, d13, d15, d17, d19, d21, d23, d24, d25, d28, d30): fn()
print(len(made), 'diagrams written to', OUT)
