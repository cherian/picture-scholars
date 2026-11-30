# Ch18 agent handoff (in progress)

Owned chapter: ch18-a-new-kind-of-government; no ready/commit/shared edits by agent.
36 panels: a11, b8, c15, d2. 18 Boss items; four checkpoints x3; 8 Fact/Fib; six fills; vocab match plus three cause pairs; four deep; badge.

## Commands/results
- `cat` SKILL.md/runbook/gotchas/standard-v2/me3 handoff/progress and model ch17/build_data.py: exit0 (one combined read output truncated; standard separately read).
- default `python3 extract.py UNIT 18`: exit1, interpreter incompatible f-string syntax; reran `/opt/homebrew/bin/python3` (3.14), exit0, heading OK. All later tool scripts use Homebrew Python/PATH.
- Native `extract.py UNIT18`: exit0. No tg-text.py or unit-wide read-text.py used. read.txt retains native heading-trimmed sr.txt with only verified page markers added.
- `build_data.py`: all runs exit0.
- `align.py CH`: initial runs exit1 (answer similarity, true-label vocabulary, missing panel vocab, four QA requirement, numerical distractors); corrected. Latest exit0, one explicit elected/not-appointed negation exception, 36 book fields,18Boss,8Fib,4deep.
- `qa-check.py UNIT18`: initial exit1 due missing page blocks; corrected verified page markers. Latest exit0,4QA/9evidence sentences.
- `codex-review.py run UNIT --chapters18`: round1 exit0/two findings (medium QA attribution and low cross-page cite), fixed. Round2 exit0/one medium (official Q23 stem unsupported Reader premise), adapted with root approval. Round3 exit0/two medium (official assessment absent tg.txt; incorrect thirteenth-century scene for1300s), fixed. Round4 pending.
- `pdftotext -raw -f200 -l200 TG assessment-page.txt`, equivalent PDF220 key: exit0. Appended verbatim to tg.txt, native chapter retained in tg.chapter.txt, same prior-chapter evidence pattern.
- `images.py --help`: exit1 by tool help design; only read usage.

## Source decisions
- Reader pp130–135 governs facts; TG-only1265 omitted.
- Official Q22 b unchanged. Q23 options and official key c retained, stem adapted to avoid claiming Henry III dismissed first Parliament; Reader only says disbanded. Exact original is unscored in keys.json. Root approved.
- Modern setting is explicitly Reader’s account; no named current officeholders. Two modern illustrations follow Reader’s palace/monarchy discussion; no live-current facts imported.
- Simon’s death taught in restrained text only; planned art empty hall, no violence or dead people.

## Picture stage update
- Content review round4 exit0/zero findings; `check` exit0 REVIEW OK before original art.
- `genall.sh CH --streams3` with shared timeout shim/Homebrew PATH and owned TMPDIR: exit0,36 originals. No transient retry was needed.
- `images.py sheet`, `borders`, visual inspection and `accept` used throughout: exit0.33 accepted,3archived originals marked redo24/32/34. No accepted image overwritten. Detailed per-image log art-review.md.
- `build-page.py CH --allow-missing` pilot exit0; `comp.js CH work/ch18/pilot1280light` exit0; first panel740/390 screenshot script exit0. All3widths inspected, good.
- `node work/ch18/fill-check.js` pilot exit0:390px/CSSzoom2,6bank+6blankbuttons fit, longest word elected; no horizontaloverflow. Saved JSON/screenshot.
- Fresh post-picfix content review round5 exit0/zero findings, `check` exit0 REVIEW OK before replacements. Three replacement generation running.

## Final verification update
- Replacement `genall.sh CH --streams3`: exit0; all3 inspected/accepted. Final36accepted,3rejectedoriginals archived,0deframed. Fresh review gate passed before replacements.
- `build-page.py CH`: exit0. `comp.js CH composites1280light` and `740light`: both exit0; all72finishedpanelcomposites inspected. No bubble layout changes needed.
- `qa.js CH`: exit0 (1280/740/660/390, light+dark).
- `align.py CH`, `qa-check.py UNIT18`, `codex-review.py check CH`: exit0/ALIGN PASSED/QA CHECK PASSED/REVIEW OK after art.
- `node work/ch18/fill-check.js`: final exit0;6bank/6blankbuttons fit at390px/CSSzoom2, nohorizontaloverflow; elected83pxblankfits.
- Initial `study.js` exit1: navinitialization timing failures during4concurrentChromiumchecks, plus revealedBQtitle Representatives overflow at200%. Standalone repeat exit1 with ONLY reproducible BQoverflow; navpassed. Systematic-debugging skill read, rootcause verified: unbreakable boldtitle. Changed only firstBQreasonheading to Groups; facts and panels unchanged. align/qa-check/build exit0. Fresh review and finalstudy underway.

## COMPLETE: author/art/layout gate

Final fresh review round6: exit0/zero findings; `check CH` exit0 REVIEW OK. Final standalone `study.js CH`: exit0/STUDY CHECK PASSED. Final postheadingfix `qa.js CH`: exit0/QA PASSED. `git diff --check -- CH`: exit0. Final36acceptedimages,18Boss,4checkpointsx3,8Fib,6fills,4QA,2games(wordmatch/cause),4deep,badge. No changes outside owned Ch18/workCh18. No ready, commit, push or browserwindowopen performed by agent; root owns ready and chaptercommit. All requested checks complete; root’s unitreview/readystatus/commit remain intentionally pending.

Only deferred art:03and18decorativebaronheadbandL2/I1;04andotherdistantincidentalsettingbuildingsL2/I1. No fact or quiz relies on these. No human inspection was available; agent inspected every raw image and all72composites; root independently approved06/19/25/26.

Source differences for README: omitTG-only1265; adaptedofficialQ23stem removes unsupportedHenryIIIdismissalclaim, preservingofficialoptions/keycwithoriginalstemunscoredinkeys. NativeTGextractionplusverbatimofficialPDF200and220appendices. Reader modernParliamentaccount retainedwithoutnamingcurrentofficeholders.

Questions for coordinator: none. Ready to hand off.
