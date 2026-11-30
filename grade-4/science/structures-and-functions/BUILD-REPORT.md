# Build report: Structures and Functions of Living Things (CKSci Grade 4, Unit 3)

Built 2026-11-04 with the `lesson-comic` skill (pipeline v3). Nothing was pushed or published. PUSH_DEST and HER_MAC were never set. The skill was not committed. No other unit was touched, except that `build-index.py` regenerated the home `index.html`.

## Result

All 8 chapters are `ready` through `ready.py`. For every chapter, align.py, qa-check.py, the Codex content review (REVIEW OK, fingerprint current), all pictures accepted, qa.js, study.js and teacher-smoke.js exited 0. **No gate was waived.** One condition applies: study.js ran from a scratch copy of the tools with a one-line race fix. See "Gate condition" below.

| Ch | Title | Panels | AI scenes | SVG diagrams | Boss quiz | Fact or Fib | Traps | Try-its | Scored official keys | Rubric cards | Picture redos |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | Biological Organization | 36 | 13 | 23 | 34 | 20 | 7 | 4 | 6 | 3 | 2 (01, 02) |
| 2 | Organs and Organ Systems | 40 | 15 | 25 | 39 | 21 | 7 | 4 | 9 | 8 | 2 (10, 28) |
| 3 | Functions in Animals | 40 | 15 | 25 | 35 | 21 | 7 | 4 | 0 | 8 | 1 (28) |
| 4 | Functions in Plants | 40 | 15 | 25 | 33 | 22 | 7 | 4 | 9 | 8 | 1 (24) |
| 5 | Human Vision and Hearing | 40 | 15 | 25 | 33 | 21 | 7 | 4 | 8 | 11 | 2 (33, twice) |
| 6 | Animal Senses | 40 | 15 | 25 | 37 | 22 | 7 | 4 | 6 | 5 | 4 (13, 18, 22, 25) |
| 7 | Plant Responses | 38 | 13 | 25 | 35 | 22 | 7 | 4 | 4 | 5 | 0 |
| 8 | Helen Keller and Louis Braille | 40 | 15 | 25 | 36 | 20 | 7 | 4 | 6 | 8 | 0 |
| | **Total** | **314** | **116** | **198** | **282** | **169** | **56** | **32** | **48** | **56** | **12 generations** |

- The 116 AI pictures were all generated with Codex (`imageProvider: codex`); no Gemini was used. That took 128 generations, including the 12 redos. Style references: Chapter 1 panels 01 and 13.
- Each chapter has checkpoints of 3 items per section, 4 Think deep questions, cause, order and word-match games, 5-8 grown-up probes, a Big Question board where the Reader prints one, and a badge.
- Outputs:
  - `README.md` (Waves format)
  - `teacher.html`: 8 chapters, 608 cards, 52 probes
  - the unit `index.html`
  - the home `index.html`, which lists the unit

## Gate condition (read this)

**study.js has a timing race in the live skill.** Its nav check reads `#hsec` and `#here[aria-label]` right after `page.reload()`. The template fills both inside a `requestAnimationFrame` scheduled on `load`, so on this machine the read always lost the race. The symptoms were "the line is empty at the top of the page" and "accessible name ... (null)".

- It also fails the **published** Investigating Waves Chapter 4, which nobody changed, so this is not a content problem.
- Fix: one line in a scratch copy of the tools (`/tmp/u3scripts/skillcopy/tools/study.js`). After `prep()` it waits up to 5 s for the line to be non-empty. Every assertion stays the same.
- `ready.py` for all 8 chapters ran from that copy. Every other tool in the copy is byte-identical to the live skill.
- The fix is candidate L1 of the skill-learning pass (accepted by Codex, not promoted; see below). **Until it is promoted, the live study.js will keep failing every chapter, including the Waves ones.**

## Setup notes

- **Zip.** sha256 `ebc1961d…acfee` was verified. The zip was copied (not moved) into `source/`; the original is still in `~/cksci-src/`.
- **Page offsets.** Reader pdf page = printed page + 6. Teacher Guide pdf page = printed page + 6. `trim: false`, with inclusive page ranges set by hand. Ch1 = TG lessons 1-2, Ch2 = 3-4, Ch3 = 5, Ch4 = 6-7, Ch5 = 8-10, Ch6 = 11-12, Ch7 = 13-14, Ch8 = Unit Review (from the TG Sample Pacing Guide). The full mapping is in `unit.json` `pageRangeNote`. I checked the first and last lines of every chapter's sr.txt.
- **Teacher Guide.** It is in the zip and passes find-sources.py's own validation rule. find-sources.py only searches the web, so it recorded `not-found-after-search` (134 attempts). `sources.json` now says `found`, location `zip`, and keeps the web record as `webSearch`.
- **Reader text.** `read-text.py` layout mode mixed the CKSci sidebars into sentences, so the raw extract.py text was kept. Lost spaces were restored from the layout text, with only-spaces-changed verified per chapter. The raw extract is in `work/chNN/sr.raw.txt`. `read.txt` was made by splitting at the page footers.
- **tg.txt.** Each chapter's tg.txt = its lesson pages + all Teacher Resources: activity pages, Unit Assessment, answer keys and evaluation guide. Lesson-only text is kept as `tg.lessons.txt`. Without this, Codex could not verify any Unit test key.
- **Lexile.** `readingLevel` cites 770L from the Reader's back cover.
- **Codex unit review** (unit.json, README, sources.json): REVIEW OK. One finding (an uncited 770L) was fixed.

## Caveats

- **Keys turned into rubrics or not scored.** 56 official items are grown-up cards instead of scored items: open, drawing or research items, plus every key the Reader contradicts or does not support. Each conflict is listed in `README.md`. The main ones:
  - Ch2 UA Q2: the key includes the brain; the Reader names only eyes and ears.
  - Ch2 AP 3.1/3.2: the key includes a circulatory system, which the Reader never names.
  - Ch3 AP 5.3: uses examples that are not in the Reader, so Ch3 has no scored official items.
  - Ch4 AP 6.1: roots absorbing nutrients and both stem functions are not in Chapter 4.
  - Ch5 AP 9.1 steps 2-5: ear parts the Reader never names.
  - Ch5 AP 8.1 Q3/Q4.
  - Ch6 Q11/Q12 and AP 12.1: cat whiskers, nose and skin.
  - Ch7: Lesson 13 calls temperature responses tropisms; the Reader says they are not.
  - Ch8: most of UR.2/UR.3 reviews earlier chapters.
- **Judgment calls in scoring.**
  - Ch5 UA Q7: the middle blank is scored with the Reader's word "convert". The key says "process or any similar words".
  - Ch4 "roots absorb water": the Reader only implies it.
  - Ch2's activity-page items are labeled with their activity page rather than "Unit test". The other chapters label keyed activity-page items "Unit test", as align.py requires. This is inconsistent across chapters but harmless: every keyed item is still checked against keys.json.
- **Image flaws left in** (none affects a book fact; no question asks about drawn details):
  - Small unrequested background wildlife (a bird, a frog, a rabbit) in a few scenes. Examples: Ch1 05, 26 and 29; Ch2 33; Ch5 03.
  - Nia and/or Mr. Ortiz appear in some scenes meant to show the animal alone. These are Ch2 11 (mouse) and 25 (squirrel), Ch5 18 (rabbit) and Ch6 30 (spider). All of them show calm, safe distances.
  - Every picture that put a person right next to a wild animal was redone without people: Ch2 chimp; Ch3 cheetah; Ch6 elephant, bear and snake (plus the owl).
  - Ch2 10 is a stylized blue whale.
  - Ch3 26: the octopus is drawn in an aquarium; the bubble says it squeezed into a crack, and it is shown beside one.
  - In Ch8, Helen Keller is drawn with open eyes turned toward people, which is how the authoring agent described her. She is shown learning through touch, as the Reader says.
- **Diagrams.** All 198 diagrams are hand-built SVG (`work/svgbio.py` + `work/chNN/diagrams.py`). Labels use only Reader words. Body, eye and ear structures are friendly schematic shapes, not anatomy and not to scale (approximate).
- **No interactive lab.** The template has only wave labs (water, sound, light), as in Waves Chapters 4-6. A living-things lab would need a new shared-template feature with its own tests and a regression pass on other units, so it was not built.
- **Commentary in the shared scene suffix.** The `{ONLY}` clause in `work/characters.json` was tightened once during Chapter 1, after unrequested animals appeared and a standing adult's face sat in the bubble zone. That made the earlier reviews stale; every chapter was reviewed again afterwards.
- **Chapter order.** Chapter 5 became ready before Chapter 4, because Chapter 4's first ready run rolled back on a teacher-smoke failure. Its tf-2 evidence was in no panel's book quote; the fix was to add that sentence to the panel and run a new Codex review. ready.py rebuilt the Next links, and the final sweep checks them.
- **Helpers.** Chapters 2-8 were authored by seven parallel helper agents, all following `work/AUTHORING-BRIEF.md` with Chapter 1 as the model. Each passed align, qa-check and the Codex review itself. I made all pictures and ran every ready gate myself.

## Codex usage problems

- **No quota, rate-limit or spending errors** in any review or image run.
- **`timeout` is not installed on this Mac.** gen3.sh calls `timeout 580 codex exec`, so the first image call failed (exit 127). I put a Python `timeout` stand-in on PATH for the image runs only (`/tmp/u3scripts/bin/timeout`). check-prereqs.sh does not test for it. This is skill-learning candidate L2.
- The Codex MCP server failed to connect this session. That does not matter here: the tools call the `codex` CLI directly, which worked.

## Skill-learning pass

`~/.lesson-comic-learnings/2026-11-04-cksci-structures-unit/`. It used 2 of 2 review rounds and 2 of 5 Codex calls.

**Accepted by Codex:**
- **L1:** the study.js race fix.
- **L2:** a portable timeout in gen3.sh (fallback to gtimeout, then perl, with process-group kill). I tested it locally: it returns 124 on timeout, keeps normal exit codes and leaves no stray processes.

**Pending (Codex asked for revisions, and the review budget is spent):**
- **L3:** find-sources.py validates a Teacher Guide that is already in the zip. A revised version was tested locally on a scratch copy and works. Codex still wants the `pdfs.teacherGuide` install contract honored.
- **L4:** runbook: assessment pages in tg.txt, and the fallback for sidebar-mixed text.
- **L5:** gotchas: say "no people" explicitly in empty scenes, and redo any person-beside-a-wild-animal picture. Codex thinks the second rule is too broad as written.
- **L6:** standard-v2: Fact-or-Fib evidence must be in some panel's book quote. Codex says the wording "only at ready.py" is inaccurate.

**Not promoted.** `skill-learn.py apply` staged L1 and L2, but `tests/run-all.sh` failed. The **unpatched live skill fails the same suites on the same scratch school** (images 12, text 8, readme 3, align 3, ready 3 failures; template 2, where the staged copy fails only 1). So the failures existed before the patches. Cause: the suites expect gitignored Robin Hood `source/robin-hood.zip` and `work/chNN/tg.txt` files. Those are present neither in `~/dev/Sandbox/school` (the default scratch source, which lacks the unit content) nor in this worktree.

skill-learn will not promote without a green suite, and I did not override it. **The live skill is unchanged.** To finish: restore the Robin Hood fixtures, rerun `skill-learn.py apply`, then `check` and `promote`. Then rerun the live study.js on every chapter of this unit and of Waves.

Maintenance proposal for the user (too large for a learning candidate): add `timeout`/`gtimeout` and the test fixtures to `check-prereqs.sh` / `tests/run-all.sh` setup, so the learning loop can run on a fresh machine.

## Final sweep

After all ready runs (chapter | align.py | qa-check.py | qa.js | study.js with the race fix | Codex review check):

```
ch01-biological-organization | ALIGN PASSED | QA CHECK PASSED:  | QA PASSED | STUDY CHECK PASSED | REVIEW OK
ch02-organs-and-organ-systems | ALIGN PASSED | QA CHECK PASSED:  | QA PASSED | STUDY CHECK PASSED | REVIEW OK
ch03-functions-in-animals | ALIGN PASSED | QA CHECK PASSED:  | QA PASSED | STUDY CHECK PASSED | REVIEW OK
ch04-functions-in-plants | ALIGN PASSED | QA CHECK PASSED:  | QA PASSED | STUDY CHECK PASSED | REVIEW OK
ch05-human-vision-and-hearing | ALIGN PASSED | QA CHECK PASSED:  | QA PASSED | STUDY CHECK PASSED | REVIEW OK
ch06-animal-senses | ALIGN PASSED | QA CHECK PASSED:  | QA PASSED | STUDY CHECK PASSED | REVIEW OK
ch07-plant-responses | ALIGN PASSED | QA CHECK PASSED:  | QA PASSED | STUDY CHECK PASSED | REVIEW OK
ch08-helen-keller-and-louis-braille | ALIGN PASSED | QA CHECK PASSED:  | QA PASSED | STUDY CHECK PASSED | REVIEW OK
TEACHER PAGE PASSED
LIVE study.js ch01: STUDY CHECK FAILED: 2 problem(s)
```

The last line is the live, unpatched study.js on Chapter 1: it fails with the same two nav-race messages, exactly as it does on the published Waves Chapter 4. This is why L1 matters.
