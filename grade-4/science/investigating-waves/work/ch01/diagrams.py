#!/usr/bin/env python3
"""Chapter 1 diagrams (22 SVGs). Run: python3 -I diagrams.py <chapter-dir>.  Every label word below is a word the Reader uses on pp. 1-4."""
import math, os, sys
sys.path.insert(0, os.path.expanduser('~/.claude/skills/lesson-comic/tools'))
from svglib import *

OUT = os.path.abspath(sys.argv[1]); made = []


def save(name, out):
    open(os.path.join(OUT, name), 'w', encoding='utf-8').write(tail(out)); made.append(name)


def arrow_line(x1, y1, x2, y2, cls='dim', hl=28):
    a = math.atan2(y2 - y1, x2 - x1); hx, hy = x2 - hl * math.cos(a), y2 - hl * math.sin(a)
    px, py = -math.sin(a) * hl * .6, math.cos(a) * hl * .6
    return (f'<line class="{cls}" x1="{f(x1)}" y1="{f(y1)}" x2="{f(hx)}" y2="{f(hy)}"/>'
            f'<path class="dimh" d="M{f(x2)},{f(y2)}L{f(hx + px)},{f(hy + py)}L{f(hx - px)},{f(hy - py)}z"/>')


def bolt(cx, cy, s=1.0):
    return f'<path transform="translate({f(cx)},{f(cy)}) scale({s})" d="M6,-44L-26,6H-4L-12,44L28,-10H6Z" fill="{GOLD}" stroke="{INK}" stroke-width="5" stroke-linejoin="round"/>'


def moving(inner, dur, dx, name='mv', extra=''):
    """A group that slides right by dx px over dur seconds, forever. dx must be a whole number of wavelengths so the loop is seamless."""
    return (f'<g style="animation:{name} {dur}s linear infinite;{extra}">{inner}</g>')


# ---------- 04: rings spread in all directions ----------
def d04():
    cx, cy, rx, ry = 800, 620, 660, 240
    css = ('.ring{fill:none;stroke:#fff;stroke-width:12;transform-origin:800px 620px;animation:ring 4.8s linear infinite}'
           '@keyframes ring{0%{transform:scale(.04);opacity:1}100%{transform:scale(1);opacity:0}}')
    o = head(css)
    o.append(f'<ellipse cx="{cx}" cy="{cy}" rx="{rx}" ry="{ry}" fill="#bfe3f5" stroke="{BLUE}" stroke-width="10"/>')
    for i in range(4): o.append(f'<ellipse class="ring" cx="{cx}" cy="{cy}" rx="{rx - 16}" ry="{ry - 12}" style="animation-delay:-{i * 1.2}s"/>')
    for k in range(8):
        a = k * math.pi / 4; r1, r2 = .26, .72
        o.append(arrow_line(cx + rx * r1 * math.cos(a), cy + ry * r1 * math.sin(a), cx + rx * r2 * math.cos(a), cy + ry * r2 * math.sin(a)))
    o.append(f'<circle cx="{cx}" cy="{cy}" r="26" fill="{RED}" stroke="#fff" stroke-width="8"/>')
    o.append(text(cx + 88, cy + 104, 'start', 'tm mid'))
    o.append(text(800, 345, 'all directions', 'tr mid', size=64))
    save('04-rings-all-directions.svg', o)


# ---------- 05: energy moves away from where it starts ----------
def d05():
    o = head(); base = 650
    o.append(wave(base, 22, 170, 420))
    o.append(f'<rect x="228" y="372" width="112" height="210" rx="20" fill="{RED}" stroke="{INK}" stroke-width="6"/>')
    o.append(f'<rect x="228" y="408" width="112" height="18" fill="#fff"/><rect x="228" y="444" width="112" height="18" fill="#fff"/>')
    o.append(f'<path d="M214,560 H400 Q430,560 430,598 Q430,632 396,634 H236 Q212,634 212,608Z" fill="{RED}" stroke="{INK}" stroke-width="6" stroke-linejoin="round"/>')
    o.append(text(284, 345, 'start', 'tm mid'))
    o.append(arrow_h(500, 1500, 520, both=False))
    o.append(text(1000, 480, 'energy moves away', 'tr mid', size=62))
    save('05-energy-moves-away.svg', o)


# ---------- 06: same spacing, again and again (animated) ----------
def d06():
    lam, base, A = 300, 640, 90
    css = f'@keyframes mv{{from{{transform:translateX(0)}}to{{transform:translateX({lam}px)}}}}'
    o = head(css); inner = wave(base, A, lam, 0, -2 * lam, W + 2 * lam)
    for k in range(-2, 8):
        inner += dot(k * lam, base - A, 15)
        inner += arrow_h(k * lam + 20, k * lam + lam - 20, base - A - 70, both=True, head_len=22, cls='dim')
    o.append(moving(inner, 3.6, lam))
    o.append(text(800, 345, 'same spacing, again and again', 'tr mid', size=58))
    o.append(text(800, 415, 'a predictable pattern', 'tm mid'))
    save('06-predictable-patterns.svg', o)


# ---------- 11: wind pushes the ocean ----------
def d11():
    o = head(); base = 660
    o.append(wave(base, 26, 220, 100))
    for i, yy in enumerate((470, 540, 610)):
        p = [(120 + t, yy + 14 * math.sin(t / 26 + i)) for t in range(0, 700, 6)]
        o.append(f'<path d="{d_line(p)}" fill="none" stroke="#8aa2b4" stroke-width="12" stroke-linecap="round"/>')
        o.append(f'<path d="M850,{yy}l-34,-22v44z" fill="#8aa2b4" transform="translate(0,{f(14 * math.sin(700 / 26 + i) - 0)})"/>')
    o.append(text(480, 400, 'wind: moving air', 'tm mid', size=52))
    for x in (1010, 1140, 1270): o.append(arrow_v(x, 480, 640, both=False))
    o.append(text(1140, 440, 'energy transfers to the water', 'tr mid', size=46))
    save('11-wind-pushes-water.svg', o)


# ---------- 13: more and more energy ----------
def d13():
    o = head(); amps = (24, 62, 112); bolts = (1, 3, 5)
    for c, (x0, A, nb) in enumerate(zip((60, 590, 1120), amps, bolts)):
        o.append(f'<clipPath id="c{c}"><rect x="{x0}" y="380" width="420" height="480" rx="22"/></clipPath>')
        o.append(f'<rect x="{x0}" y="380" width="420" height="480" rx="22" fill="#fff" opacity=".55" stroke="{INK}" stroke-width="5"/>')
        o.append(f'<g clip-path="url(#c{c})">' + wave(760, A, 240, x0 + 120, x0, x0 + 420, 860) + '</g>')
        for b in range(nb): o.append(bolt(x0 + 210 - (nb - 1) * 32 + b * 64, 450, .9))
    o.append(arrow_h(120, 1480, 330, both=False))
    o.append(text(800, 310, 'more and more energy', 'tr mid', size=56))
    save('13-more-energy-bigger-waves.svg', o)


# ---------- 14: floating objects bob up and down (animated) ----------
def d14():
    lam, base, A = 400, 650, 60; T = 4
    css = (f'@keyframes mv{{from{{transform:translateX(0)}}to{{transform:translateX({lam}px)}}}}'
           f'@keyframes bob{{0%,100%{{transform:translateY(0)}}50%{{transform:translateY({2 * A}px)}}}}')
    o = head(css)
    o.append(moving(wave(base, A, lam, 0, -lam, W + lam), T, lam))
    o.append(f'<g style="animation:bob {T}s ease-in-out infinite">{duck(800, base - A - 26, 1.0)}</g>')
    o.append(arrow_v(960, base - A - 50, base + A - 20))
    o.append(text(800, 400, 'bob up and down', 'tr mid', size=64))
    o.append(text(800, 462, 'objects floating on the water', 'tm mid', size=46))
    save('14-floating-things-bob.svg', o)


# ---------- 17: regular patterns ----------
def d17():
    base, A, lam = 640, 100, 320; o = head()
    for k in range(5):
        if k % 2 == 0: o.append(f'<rect x="{k * lam}" y="400" width="{lam}" height="460" fill="#fff" opacity=".45"/>')
    o.append(wave(base, A, lam, lam / 2))
    for k in range(5): o.append(dot(lam / 2 + k * lam, base - A, 15))
    o.append(text(800, 345, 'regular patterns', 'tr mid', size=70))
    o.append(text(800, 415, 'not random', 'tm mid'))
    save('17-regular-patterns.svg', o)


# ---------- 18: repeating structure (animated) ----------
def d18():
    base, A, lam = 640, 100, 320
    css = ('@keyframes hop{0%{transform:translateX(0)}20%{transform:translateX(320px)}40%{transform:translateX(640px)}60%{transform:translateX(960px)}80%{transform:translateX(1280px)}}'
           '.win{fill:#f1b52f;fill-opacity:.32;stroke:#f1b52f;stroke-width:9;animation:hop 5s step-end infinite}')
    o = head(css); o.append(wave(base, A, lam, lam / 2))
    o.append(f'<rect class="win" x="4" y="470" width="{lam - 8}" height="330" rx="14"/>')
    o.append(text(800, 345, 'repeating structure', 'tr mid', size=70))
    o.append(text(800, 415, 'the same shape, one wave after another', 'tm mid'))
    save('18-repeating-structure.svg', o)


# ---------- 20: a typical wave from the side, with its parts ----------
def d20():
    base, A, lam, xc = 640, 100, 560, 380; c2 = xc + lam; o = head(); cy, ty = base - A, base + A
    o.append(wave(base, A, lam, xc))
    o.append(guide_v(xc, cy, 400)); o.append(guide_v(c2, cy, 400)); o.append(arrow_h(xc, c2, 420))
    o.append(text((xc + c2) / 2, 385, 'Wavelength', 'mid')); o.append(dot(xc, cy)); o.append(dot(c2, cy))
    o.append(text(xc - 40, cy - 8, 'Crest', 'end')); o.append(text(c2 + 40, cy - 8, 'Crest'))
    for tx in (100, 660, 1220):
        o.append(arrow_v(tx, 812, ty + 28, both=False)); o.append(text(tx, 868, 'Trough', 'mid', size=48))
    o.append(guide_h(cy, c2, 1450)); o.append(guide_h(ty, 660, 1450)); o.append(arrow_v(1400, cy, ty))
    o.append(text(1400, 500, 'Wave height', 'mid', size=50))
    save('20-typical-wave-side-view.svg', o)


# ---------- 21: crest ----------
def d21():
    base, A, lam, xc = 650, 140, 1000, 800; o = head(); cy = base - A
    hl = [(x, cosy(x, base, A, lam, xc)) for x in range(640, 961, 8)]
    o.append(wave(base, A, lam, xc))
    o.append(f'<path d="{d_line(hl)}L960,{f(hl[-1][1])}L640,{f(hl[0][1])}Z" fill="{GOLD}" opacity=".55"/>')
    o.append(f'<path class="wl" d="{d_line(hl)}" style="stroke:{GOLD};stroke-width:16"/>'); o.append(f'<path class="wl" d="{d_line(hl)}" style="stroke:{DEEP};stroke-width:10"/>')
    o.append(guide_h(cy)); o.append(dot(800, cy, 22))
    o.append(text(800, 440, 'crest', 'tr mid tb')); o.append(text(800, 345, 'the highest part of a wave', 'tm mid'))
    save('21-crest.svg', o)


# ---------- 22: trough ----------
def d22():
    base, A, lam, xc = 600, 140, 1000, 300; o = head(); ty = base + A
    o.append(wave(base, A, lam, xc, fill_to=900))
    hl = [(x, cosy(x, base, A, lam, xc)) for x in range(640, 961, 8)]
    o.append(f'<path d="{d_line(hl)}L960,{f(hl[-1][1])}L640,{f(hl[0][1])}Z" fill="{GOLD}" opacity=".55"/>')
    o.append(f'<path class="wl" d="{d_line(hl)}" style="stroke:{GOLD};stroke-width:16"/>'); o.append(f'<path class="wl" d="{d_line(hl)}" style="stroke:{DEEP};stroke-width:10"/>')
    o.append(guide_h(ty)); o.append(dot(800, ty, 22))
    o.append(text(800, 345, 'the lowest part of a wave', 'tm mid')); o.append(text(800, 440, 'trough', 'tr mid tb'))
    o.append(text(800, 862, '(say: trof)', 'tm mid', size=46))
    save('22-trough.svg', o)


# ---------- 23: wavelength ----------
def d23():
    base, A, lam, xc = 660, 120, 800, 400; o = head(); cy = base - A
    o.append(wave(base, A, lam, xc)); o.append(guide_v(xc, cy, 400)); o.append(guide_v(xc + lam, cy, 400))
    o.append(arrow_h(xc, xc + lam, 420)); o.append(dot(xc, cy, 18)); o.append(dot(xc + lam, cy, 18))
    o.append(text(800, 385, 'wavelength', 'tr mid', size=70)); o.append(text(800, 490, 'from one crest to the next crest', 'tm mid'))
    save('23-wavelength.svg', o)


# ---------- 24: wave height ----------
def d24():
    base, A, lam, xc = 650, 130, 800, 500; o = head(); cy, ty = base - A, base + A
    o.append(wave(base, A, lam, xc)); o.append(guide_h(cy, xc, 1380)); o.append(guide_h(ty, xc + lam / 2, 1380))
    o.append(arrow_v(1300, cy, ty)); o.append(dot(xc, cy, 18)); o.append(dot(xc + lam / 2, ty, 18))
    o.append(text(1345, 640, 'wave', 'tr', size=64)); o.append(text(1345, 712, 'height', 'tr', size=64))
    o.append(text(xc, cy - 40, 'top of the crest', 'tm mid', size=46)); o.append(text(xc + lam / 2, ty + 70, 'bottom of the trough', 'tm mid', size=46))
    save('24-wave-height.svg', o)


# ---------- 25: energy moves left to right, boat bobs (animated) ----------
def d25():
    lam, base, A, T = 420, 670, 70, 4.2
    css = (f'@keyframes mv{{from{{transform:translateX(0)}}to{{transform:translateX({lam}px)}}}}'
           f'@keyframes bob{{0%,100%{{transform:translateY(0)}}50%{{transform:translateY({2 * A}px)}}}}')
    o = head(css); o.append(moving(wave(base, A, lam, 0, -lam, W + lam), T, lam))
    o.append(f'<g style="animation:bob {T}s ease-in-out infinite">{boat(840, base - A + 10, .9)}</g>')
    o.append(arrow_h(300, 1300, 390, both=False)); o.append(text(800, 345, 'energy moves left to right', 'tr mid', size=60))
    save('25-energy-left-to-right.svg', o)


# ---------- 26: high or low crests, deep or shallow troughs ----------
def d26():
    o = head(); base = 655
    o.append('<clipPath id="L"><rect x="0" y="300" width="796" height="600"/></clipPath><clipPath id="R"><rect x="804" y="300" width="796" height="600"/></clipPath>')
    o.append('<g clip-path="url(#L)">' + wave(base, 130, 300, 150, 0, 800) + '</g>')
    o.append('<g clip-path="url(#R)">' + wave(base, 45, 300, 950, 800, 1600) + '</g>')
    o.append(f'<line x1="800" y1="300" x2="800" y2="900" stroke="{INK}" stroke-width="6"/>')
    o.append(dot(450, base - 130, 15)); o.append(text(450, base - 130 - 38, 'high crest', 'mid', size=50))
    o.append(dot(300, base + 130, 15)); o.append(text(300, 862, 'deep trough', 'tr mid', size=46))
    o.append(dot(1250, base - 45, 15)); o.append(text(1250, base - 45 - 38, 'low crest', 'mid', size=50))
    o.append(dot(1100, base + 45, 15)); o.append(text(1100, base + 45 + 70, 'shallow trough', 'tr mid', size=46))
    save('26-high-low-crests.svg', o)


# ---------- 27: long and short wavelengths ----------
def d27():
    o = head(); b1, b2 = 560, 760
    o.append(wave(b1, 70, 720, 360, fill=False)); o.append(wave(b2, 70, 180, 90, fill=False))
    o.append(guide_v(360, b1 - 70, 408)); o.append(guide_v(1080, b1 - 70, 408)); o.append(arrow_h(360, 1080, 424))
    o.append(dot(360, b1 - 70, 15)); o.append(dot(1080, b1 - 70, 15))
    o.append(text(720, 318, 'long wavelength', 'tr mid', size=58)); o.append(text(720, 384, 'a large distance from one crest to the next', 'ts', 'mid', size=46))
    for k in range(9): o.append(dot(90 + 180 * k, b2 - 70, 11))
    o.append(arrow_h(450, 630, b2 - 118, head_len=18)); o.append(text(1240, b2 - 118 + 14, 'crests closely together', 'ts', anchor='end', size=46))
    o.append(text(60, 872, 'short wavelength', 'tr', size=54))
    save('27-long-short-wavelengths.svg', o)


# ---------- 31: the speed of energy transfer varies (animated) ----------
def d31():
    lam = 200
    css = (f'@keyframes mvf{{to{{transform:translateX({lam}px)}}}}@keyframes mvs{{to{{transform:translateX({lam}px)}}}}')
    o = head(css)
    o.append(f'<g style="animation:mvf 1.1s linear infinite">{wave(520, 46, lam, 0, -lam, W + lam, fill=False)}</g>')
    o.append(f'<g style="animation:mvs 4.4s linear infinite">{wave(790, 46, lam, 0, -lam, W + lam, fill=False)}</g>')
    o.append(arrow_h(240, 1460, 400, both=False)); o.append(text(850, 372, 'moving quickly', 'tr mid', size=54))
    o.append(arrow_h(240, 700, 660, both=False)); o.append(text(470, 632, 'moving slowly', 'tr mid', size=54))
    o.append(text(800, 300, 'the speed of energy transfer varies', 'tm mid', size=46))
    save('31-speed-varies.svg', o)


# ---------- 32/33: crests passing a post in the same amount of time (animated) ----------
def crest_post(name, n, line1, line2):
    lam, base, A, T, xp = 300, 700, 70, 6, 1150; x_c0 = xp % lam
    css = (f'@keyframes mv{{to{{transform:translateX({n * lam}px)}}}}@keyframes spin{{to{{transform:rotate(360deg)}}}}'
           f'@keyframes flash{{0%{{opacity:1;transform:scale(1.15)}}22%,100%{{opacity:0;transform:scale(.4)}}}}'
           '.hand{transform-origin:1420px 420px;animation:spin 6s linear infinite}'
           f'.fl{{transform-origin:{xp}px {base - A}px;animation:flash {T / n}s ease-out infinite}}')
    o = head(css)
    left = -(n + 2) * lam                      # the group slides right by n*lam, so it must start that far to the left or the frame empties out mid-loop
    inner = wave(base, A, lam, x_c0 - lam, left, W + lam)
    for k in range(-(n + 2), 10): inner += dot(x_c0 + k * lam, base - A, 14)
    o.append(moving(inner, T, n * lam))
    o.append(post(xp, 330, 880, flag=True)); o.append(f'<circle class="fl" cx="{xp}" cy="{base - A}" r="44" fill="{GOLD}" stroke="{INK}" stroke-width="6"/>')
    o.append(f'<circle cx="1420" cy="420" r="96" fill="#fff" stroke="{INK}" stroke-width="8"/><line class="hand" x1="1420" y1="420" x2="1420" y2="356" stroke="{RED}" stroke-width="9" stroke-linecap="round"/><circle cx="1420" cy="420" r="9" fill="{INK}"/><rect x="1400" y="304" width="40" height="18" rx="5" fill="{INK}"/>')
    o.append(text(1420, 552, 'same amount', 'tm mid', size=46)); o.append(text(1420, 604, 'of time', 'tm mid', size=46))
    o.append(text(60, 340, line1, 'ts', size=50))
    o.append(text(60, 410, line2, 'tr', size=62))
    save(name, o)


def d32(): crest_post('32-many-crests-fast.svg', 5, 'several crests pass in a short time', 'moving quickly')
def d33(): crest_post('33-few-crests-slow.svg', 2, 'fewer crests pass in the same amount of time', 'moving slowly')


# ---------- 34/35/36: the Reader's wave-line figures ----------
def crest_xs(x, w, ncrest, n=None):
    lam = w * .96 / ncrest; return [x + 8 + .75 * lam + k * lam for k in range(ncrest)]


def d34():
    o = head(); x, w = 280, 880
    for (y, A) in ((300, 95), (590, 40)):
        s, g = graph_box(x, y, w, 240, A, 4); o.append(s)
    for cx in crest_xs(x, w, 4): o.append(f'<line class="guide" x1="{f(cx)}" y1="300" x2="{f(cx)}" y2="830"/>')
    o.append(text(1290, 420, 'tall', 'tm')); o.append(text(1290, 720, 'short', 'tm'))
    o.append(text(800, 250, 'same wavelength, different heights', 'tr mid', size=54))
    save('34-same-wavelength-different-heights.svg', o)


def d35():
    o = head(); x, w = 280, 880
    for (y, nc) in ((300, 3), (590, 6)):
        s, g = graph_box(x, y, w, 240, 80, nc); o.append(s)
        for yy in (g['mid'] - 80, g['mid'] + 80): o.append(f'<line class="guide" x1="{x}" y1="{f(yy)}" x2="{x + w}" y2="{f(yy)}"/>')
    o.append(text(1290, 420, 'long', 'tm')); o.append(text(1290, 720, 'short', 'tm'))
    o.append(text(800, 250, 'same height, different wavelengths', 'tr mid', size=54))
    save('35-same-height-different-wavelengths.svg', o)


def d36():
    o = head(); xs = (110, 860); ys = (300, 590); bw, bh = 640, 230
    spec = {(0, 0): (95, 4), (0, 1): (40, 4), (1, 0): (80, 4), (1, 1): (80, 7)}
    for ci, x in enumerate(xs):
        for ri, y in enumerate(ys):
            A, nc = spec[(ci, ri)]; s, _ = graph_box(x, y, bw, bh, A, nc); o.append(s)
    for (cx, cy, L_) in ((xs[0] + 60, ys[1] + 52, 'A'), (xs[1] + 60, ys[1] + 52, 'B')):
        o.append(f'<circle cx="{cx}" cy="{cy}" r="38" fill="{GOLD}" stroke="{INK}" stroke-width="6"/><text x="{cx}" y="{cy + 18}" text-anchor="middle" style="font:800 52px {FONT.replace(chr(34), chr(39))};fill:{INK}">{L_}</text>')
    o.append(text(800, 250, 'look at the bottom wave in each pair', 'tr mid', size=50))
    save('36-which-crests-more-often.svg', o)
    # the left pair is the left column (same wavelength, different heights); the right column has the same height, different wavelengths


for fn in (d04, d05, d06, d11, d13, d14, d17, d18, d20, d21, d22, d23, d24, d25, d26, d27, d31, d32, d33, d34, d35, d36): fn()
print(len(made), 'diagrams written to', OUT)
