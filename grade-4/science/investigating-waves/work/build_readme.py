#!/usr/bin/env python3
"""Writes README.md for the Investigating Waves unit: status, how to use, panel-to-page tables for every ready/candidate chapter, source conflicts, caveats."""
import json, os, re
D = os.path.dirname(os.path.dirname(os.path.abspath(__file__))); U = json.load(open(os.path.join(D, 'unit.json')))
def lesson(slug):
    raw = open(os.path.join(D, slug, 'data.js'), encoding='utf-8').read(); return json.loads(raw[raw.index('{'):raw.rindex('}') + 1])
out = ['# Investigating Waves (Grade 4 science): comic lessons', '',
 'Source: Core Knowledge Science (CKSci) Grade 4, Unit 2, *Investigating Waves* (Student Reader and Teacher Guide, in `source/CKSci_G4_U2_Investigating-Waves.zip`). CC BY-NC-SA 4.0; this adaptation is not endorsed by the Core Knowledge Foundation.', '',
 '## What is here', '',
 '| Chapter | Status | Page |', '|---|---|---|']
for c in U['chapters']:
    has = os.path.exists(os.path.join(D, c['slug'], 'index.html'))
    out.append(f'| {c["n"]}. {c["title"]} | {c["status"] if has else "not built yet"} | ' + (f'`{c["slug"]}/index.html`' if has else '') + ' |')
out += ['', '* `index.html`: the unit page. `teacher.html`: the grown-up quiz page (quiz cards to read aloud, spoken questions, progress tracker; generated from the same verified question banks).',
 '* Each chapter page: comic panels (AI scenes plus hand-built SVG diagrams), vocabulary, an interactive lab, "Try it yourself" experiments, "Wait, is that true?" cards, checkpoints, a Boss quiz, Fact or Fib, games, deep questions and a badge. A Quick path button shows only the key panels.', '',
 '## Panel to Reader page (picture kind in brackets: S = AI scene, D = diagram)', '']
for c in U['chapters']:
    if not os.path.exists(os.path.join(D, c['slug'], 'data.js')): continue
    L = lesson(c['slug']); out += [f'### Chapter {c["n"]}: {c["title"]} (Reader pp. {L["meta"]["pages"]})', '', '| Panel | Reader page | Section | Picture | Quick path |', '|---|---|---|---|---|']
    for p in L['panels']: out.append(f'| {p["n"]} | {p["pg"]} | {L["sections"][p["sec"]]} | {"D" if p["img"].endswith(".svg") else "S"} `{p["img"]}` | {"yes" if p.get("core") else ""} |')
    out.append('')
out += ['## Where the Teacher Guide and the Reader disagree (the Reader wins)', '',
 '* **Unit Assessment Q1 (official key: a and c).** Option d, "Objects move in the direction of the wave," is supported by the Reader (p. 2: "The surfer moves forward as the wave pushes the board toward the shore"). It is therefore NOT a scored "Unit test" item on her page. It is a card on the grown-up page with the conflict explained.',
 '* **Unit Assessment Q3 and Q7** ask for "amplitude" and for frequency/wavelength relationships. "Amplitude" first appears on p. 19 (Chapter 3), so both are grown-up cards with Chapter 3. The Reader never states the frequency-wavelength relationship in words; the Q3 card says so.',
 '* **Lesson 2 of the Teacher Guide** names amplitude, frequency and wavelength for Chapter 1 and says waves carry more energy with greater height and shorter wavelengths. The Reader says only that a wave with a high crest, a deep trough, and short wavelength can toss a boat about (p. 4). The page follows the Reader.',
 '* **Lesson 2** says energy reaches ocean waves "by wind and gravitational forces." The Reader says the waves you can see are caused "mostly by wind" (p. 2). The page follows the Reader.',
 '* **Lesson 6 (Chapter 2)**: to break a glass the sound must match the glass\'s pitch and be loud enough. The Reader says a sound that can break a glass "does not have to be extremely loud" (p. 10). Chapter 2 follows the Reader (Fact or Fib tf-17, trap card 3).',
 '* **Unit Assessment Q6 (official key: a, d, f).** The Reader supports only (a), a sound at a particular pitch shattering a glass (p. 10); it says nothing about ears ringing (d) or a phone vibrating (f), and (f) is arguably a vibration making sound rather than sound causing a change. NOT scored on her page; it is a card on the grown-up page.',
 '* **Unit Assessment Q5** (draw sound in solids, liquids, gases) expects particles close together / farther apart / farthest apart. The Reader states only the speed order (p. 9), not particle spacing. Her page does not show spacing (panel 11 shows a solid block, a liquid and a gas).',
 '* **Activity Page 6.2 (official key)**: whisper and train go to the smaller and larger amplitude graphs; mouse squeak and tuba to the shorter and longer wavelength graphs. On her page these are scored "Unit test" picture questions using the Reader\'s own wave lines (p. 8: lower crest = quieter, greater height = louder, greater frequency = higher pitch). The Reader does not name trains, mice or tubas; the question supplies that the train is loud, the squeak high and the tuba deep.', '',
 '* **Unit Assessment Q8 (official key: yes, yes, no, no, no, no)**: the Reader names only the sun (a light source) and the moon (not one). Those two are scored Fact or Fib items in Chapter 3; the cell phone, mirror, window and lampshade are a grown-up card.',
 '* **Unit Assessment Q9 model response** says atoms absorb photons; the Reader never mentions atoms or photons. The grown-up card asks only for what the Reader teaches (empty space, transparent, translucent, opaque).',
 '* **Unit Assessment Q10 and Q11** (solar oven) are not in the Reader; the cards point to light as energy (pp. 13-14) and light causing change (p. 20).',
 '* **Activity Page 11.1 (Chapter 4)**: the official key says microwaves are used for radar; the Reader says radar uses radio waves (p. 26). The key also lists harms the Reader never states (radio-wave burns, microwaves damaging cells). Her page scores only the four uses the Reader states (radio: communication; microwaves: heating food; X-rays: medical images; gamma rays: radiation therapy); the rest is a grown-up card.',
 '* **Chapter 4 Reader text**: the PDF lost the spaces in many sentences; they were restored from the PDF\'s layout text and checked to be the same characters (the raw extract is kept as work/ch04/sr.raw.txt).',
 '* **Activity Page 12.1 (Chapter 5)**: all five keyed waves (Morse code: sound; lighthouse and traffic signal: light; two-way radio and cell phone: radio) agree with the Reader and are scored "Unit test" items. Its list of everyday symbols (recycling, poison...) is not in the Reader and is not used.',
 '* **Unit Assessment Q13** model answer mentions flags; the Reader does not. The grown-up card points to the Reader\'s own examples (Morse clicks, telephone, two-way radio). Q14 and Q15 are open tasks (grown-up cards).',
 '* **Activity Page 14.1 (Chapter 6)** key mentions a cable box; the Reader says transmitter and receiver. Grown-up card only; no letter-keyed items in Chapter 6.',
 '* **Chapters 5 and 6 Reader text**: lost spaces restored from the PDF layout text, characters verified identical (raw extracts kept as work/ch05/sr.raw.txt and work/ch06/sr.raw.txt).',
 '## Caveats, stated plainly', '',
 '* Speech bubbles are our dramatization (Mia and Ms. Reyes). They are not quotations from the book. The "What the book says" box under each panel is copied from the Reader.',
 '* The Reader asks, on p. 4, which of the bottom waves has crests that "occur more frequently" and does not print the answer. Our answer (the bottom wave in the right-hand pair, whose crests are more closely together) is our reasoning from the book\'s sentence about short wavelengths. It appears only in the spoken questions on the grown-up page, where it is labeled as reasoning.',
 '* The sand castle panel (29) and the rubber duck (14) are illustrations of "greater changes" and "floating objects." No question asks about them.',
 '* The scenes are AI-generated and the diagrams are drawn by program; none is from the book. Every diagram label and word was checked against the Reader.',
 '* Chapter 1 gained quiz items on 2026-10-11 (Boss 21 -> 30, Fact or Fib 13 -> 20, 4 checkpoints per section). A badge earned on the old, smaller bank stays earned.',
 '* Chapter 2: the sound lab and the Match the sound game play a pure tone (frequency = crests x 100 Hz, volume capped low) only after a tap. A pure tone is our model of a sound, not a sound from the book. The shark (42) and spider (43) scenes are illustrations; no question asks about details drawn in them.', '']
open(os.path.join(D, 'README.md'), 'w', encoding='utf-8').write('\n'.join(out)); print('README.md written')
