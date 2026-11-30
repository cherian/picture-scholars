# rc1 execution log

Base: `0192d9d7855dc38b89c9becf85178b5c294ee2ed`. Branch verified: codex/robinson-crusoe-1-6/rc1.

Prerequisites: check-prereqs.sh --provider codex: ALL PREREQUISITES OK. Expected uncommitted unit.json entries confirmed. Protected Ch7–13 hashes saved in rc1-base.json.

Authoring delegated: author_12 (Ch1–2), author_34 (Ch3–4), author_56 (Ch5–6); root integrates, reviews art, readies and commits in chapter order.

Ruling: The approved plan supplies design and uses W/LANE-NOTES.md as its ledger; do not create extra workflow folders outside owned paths or edit skill files.

Ruling: build-index.py opens every unit index for writing. W/guard/sitecustomize.py buffers writes outside owned repository paths and permits them only if byte-identical, without touching those files. Guarded build-index.py passed; other unit indexes were identical and not written. Required child Python processes inherit PYTHONPATH for the same guard.
Ch3: panels 30 by section {'a': 8, 'b': 7, 'c': 7, 'd': 8}; quiz 16; Fact/Fib 8; fill 10 blanks; Q&A 8; deep 4.

Tool scratch: TMPDIR is W/tmp for picture generation and readiness, keeping tool temporary files inside the owned work directory.
Ch1: panels 33 by section {'a': 7, 'b': 7, 'c': 7, 'd': 7, 'e': 5}; quiz 15; Fact/Fib 8; fill 16 blanks; Q&A 11; deep 4.

Ch1 pilot failed twice before provider launch: gen3.sh exit127, missing `timeout` (not covered by check-prereqs). Confirmed command absent; W/bin/timeout provides only required numeric-duration invocation, tested exit7 propagation and expiry124. PATH scoped to W/bin; no shared tools modified.
Ch5: panels 36 by section {'a': 7, 'b': 7, 'c': 7, 'd': 7, 'e': 8}; quiz 17; Fact/Fib 8; fill 12 blanks; Q&A 12; deep 4.

Ch1 pilot 01-york inspected full-size: no people, no text/frame/margins; accepted. Remaining Ch1 images running Codex --streams3.
Parallel independent picture work delegated after content review: author12 Ch2; author34 Ch3 then4; author56 Ch5 then6. Every pilot is inspected before the remaining chapter images; readiness/commits strictly 1–6.
Ch1–2 author also ran qa-check with required policy in-memory (unit.json unchanged): both passed. Standard invocations exit0 with legacy skip; qa-evidence.json supplied for both.
Ch2: panels 34 by section {'a': 6, 'b': 8, 'c': 7, 'd': 6, 'e': 7}; quiz 15; Fact/Fib 8; fill 10 blanks; Q&A 10; deep 4.
Ch4: panels 36 by section {'a': 6, 'b': 8, 'c': 8, 'd': 8, 'e': 6}; quiz 15; Fact/Fib 8; fill 13 blanks; Q&A 10; deep 4.
Ch6: panels 35 by section {'a': 7, 'b': 6, 'c': 8, 'd': 7, 'e': 7}; quiz 17; Fact/Fib 8; fill 9 blanks; Q&A 8; deep 4.

Ch1 pictures 02-name,03-brothers,04-rambling,05-misery inspected and accepted: correct 3/1/1/3 named people, clean-shaven young Crusoe, period clothes, full bleed, no text/frame. Bubble layout to use blank sky in04 and upper wall in02.

Ch1 study-content first run: exactly the two allowed initial-navigation flakes; all other checks passed. Rerun1 started per approved flake rule.

Ch1 06-father and07-middle accepted after inspection: exactly2 correct people indoors. Rejected08-resolve: father and son incorrectly drawn on tropical island; redo requests explicit York indoor room, no palms/sea/rocks. Unit style stays unchanged. Content review will be rerun after final picfix changes.

Ch1 09-wears-off,10-mother,11-refusal inspected/accepted:1/2/2 correct people in English home, no frame/text. study-content rerun1 again only two known nav flakes; remaining study checks passed. Defer further reruns to complete-art page.

Ch1 rejected12-warning (parents on tropical beach),13-hull and14-no-word (unnamed background city buildings),15-aboard and16-waves (tropical island/palms instead of England). Unit style era is island-wide but must remain unchanged, so picfix explicitly states local England1651 setting for affected and remaining prompts. For20–33 fix was added before first candidates as prevention after observed repeated location drift, not an additional image rejection. All original candidates kept until generator archives them.

Ch1 17-sick,18-conscience,19-vow,20-calm inspected/accepted: single young Crusoe safely aboard, correct sea/weather sequence, no land/extra people. Rejected22-anchor for tropical palms/island at Yarmouth; its first prompt had already started before the local-setting fix. Tightened to open grey NorthSea water only.

Ch1 23-real-storm,24-leak inspected and accepted:2 named people safely on storm deck; empty flooded wooden hold.21-punch rejected for island/palms in background (its prompt started before preventive fix); repeated redo after batch candidate marking to ensure it remains queued.

Ch1 25-pump accepted: two named people working pump aboard.26-help rejected for5 visible rowers instead of4 named in scene;27-rope rejected invented foreground people and clear sky;28-ship-sinks rejected upright distant ship and large distinct foreground portraits. Tightened fixes to distant count4, object-only rope, visibly sinking stern/tiny rescue boat respectively.

Ch1 29-safe accepted: Crusoe alone by empty rescue boat on temperate shore, no injury/text/frame.31-calling rejected extra unnamed sailing ship in background; preserve two-person shore conversation with empty sea.

Ch1 32-london,33-looking-back accepted: temperate English countryside with named London skyline, one young Crusoe, no dome/modern landmark/text/frame.30-melancholy rejected extra ship; tightened to3 named people and empty sea. Initial batch done:20 accepted,13 redos now generating. Content review refresh started for current picfix fingerprint.

Root review refresh: panel33 explicitly labels its reflective bubble Older Crusoe and its scene as a visual memory, preserving the older-narrator timing of p10. Existing young-journey illustration is a recap, not an assertion that he had the later insight then. Narrowed mc13 explanation page to9.

Ch1 replacement08,12,13,14 inspected and accepted: English room/English quay settings corrected;2/2/2/1 people respectively; no extra ships/buildings. Checked14 full-size to distinguish wooden rigging from a possible extra figure: no extra figure. Layout positions recorded in ch01/layout.json for faces.

Ch1 replacements15,16,21,22,26,27,28 inspected/accepted. Correct English/open-water settings,1 boarding man,2 companions,1 anchored vessel,exactly4 rescue rowers verified full-size,object-only rope,visibly sinking tilted stern/tiny rescue boat. No frames/text/blood. Refreshed content review after explicit Older Crusoe attribution: REVIEW OK.

Ch1 all33 final pictures accepted. Inspected all9 desktop composite sheets; moved10 and30 bubbles to avoid face/head overlap. No other composite issues. QA PASSED across light/dark and desktop/phone; readiness runs full gates next.
Ch1: ready.py exit 0; full log work/ch01/logs/ready.log.
Ch1: checkpoint rsync complete.

Ch1 committed bf1b33a (The First Voyage,standard2,ready). Checkpoint copied chapter+allW+unit.json to ~/worker-out/robinson-crusoe-1-6 immediately after commit. Root independently inspected every accepted Ch2/Ch3 contact sheet as well; no further art defects.
Ch2: ready.py exit 1; full log work/ch02/logs/ready.log.

Ch2 ready attempt1: all gates passed except exactly two known nav flakes. Tool rollback then attempted identical copy2 to unrelated unit index; ownership guard blocked it, with no tracked change. Added guarded_copy2 to skip byte-identical protected restore before content or metadata writes. Verified unchanged hash/mtime/ctime on protected RobinHood index using W backup. Retry readiness; shared tools untouched.

Read-only independent content audit (author12) CLEAN:59 TG study questions exact after whitespace normalization; four core per chapter; every section2–3 checkpoints;22 TG book vocab items accounted (21used,1title-only justified omission); misnumbering documented; Xury conditional freedom and all sensitive asides verified. Root independently inspected all36 accepted Ch5 images/contact sheets: no additional defects.
Ch2: ready.py exit 1; full log work/ch02/logs/ready.log.

Ch2 ready attempt2: only two allowed nav flakes; guarded rollback now completed normally and all protected files remained exact. Ready attempt3 started under approved retry rule.
Ch2: ready.py exit 1; full log work/ch02/logs/ready.log.

Ch2 ready attempt3: again only two documented initial-nav assertions failed; all functional checks passed. Rolled back cleanly. Starting permitted attempt4.
Ch2: ready.py exit 1; full log work/ch02/logs/ready.log.

Ch2 ready attempt4: own study PASSED, then previous Ch1 failed only exact two nav flakes, so whole transaction rolled back. W/bin/node now automates approved full-study retry up to6 per gate, only when the complete failure set is exactly the two named assertions. Any other failure stops immediately. Tested failure classifier rejects extra/one-only failures and non-study node commands forward unchanged. Real checker untouched; every attempt logged in chapter/logs/study-retries.log. Ready attempt5 follows using this explicit approved rule.

Root independently inspected all35 accepted Ch6 images: proper old-home fence continuity, foot-driven wheel, wreck now accessible at ebb, no pickaxe/pot, awakening alone from dream, square bottle, exactly3 supper eggs, blank/edge-on Bible, no text/frame. Agent final full-illustration study loop exhausted6 with only the known2 timing failures; earlier content study passed. Root ready6 still must pass real study gate; no waiver. Launcher also stops on any stderr.
Ch2: preserved Ch1 page except intended Next line.
Ch2: ready.py exit 0; full log work/ch02/logs/ready.log.
Ch2: checkpoint rsync complete.
Ch3: preserved Ch2 page except intended Next line.
Ch3: ready.py exit 0; full log work/ch03/logs/ready.log.
Ch3: checkpoint rsync complete.
Ch4: ready.py exit 1; full log work/ch04/logs/ready.log.
Ch4: preserved Ch3 page except intended Next line.
Ch4: ready.py exit 0; full log work/ch04/logs/ready.log.
Ch4: checkpoint rsync complete.
Ch5: preserved Ch4 page except intended Next line.
Ch5: ready.py exit 0; full log work/ch05/logs/ready.log.
Ch5: checkpoint rsync complete.
Ch6: ready.py exit 1; full log work/ch06/logs/ready.log.

## Coordinator proofread pass
Restored unit.json and Ch5 index from HEAD after interrupted Ch6 COMMIT; confirmed Ch6 todo. No ready/study processes survived. Ch7–13 protected hashes passed. Delegated numbered corrections 1–12 (author12), 13–29 (author34), 5.1–5.7 and 30–38 (author56). Long tasks now run detached with explicit exit markers. Re-readiness launcher preserves the target chapter’s own corrected page while restoring other ready chapter pages.
Ch1: ready.py exit 1; full log work/ch01/logs/ready.log.
Ch1: ready.py exit 0; full log work/ch01/logs/ready.log.
Ch1: checkpoint rsync complete.

Proofread authoring complete: all45 numbered findings fixed;50 distinct final picture replacements accepted and independently inspected by root. Ch1 used approved caption trim. Required TG questions and exercise sentences preserved exactly against baseline for all6 chapters. Ch5 TG today rational ambiguity retained explicitly per coordinator. Final composites checked; Ch4 bubbles18/32/33 repositioned after new art. All agents report current ALIGN PASSED, qa-check legacy skip exit0, REVIEW OK and QA PASSED. Ch1 proofread readiness committed7b2b780 and checkpointed. Detached checked pipeline proofready-2-6-final now runs remaining readiness/commits/checkpoints, then unit review and final validation.
Ch2: ready.py exit 0; full log work/ch02/logs/ready.log.
Ch2: checkpoint rsync complete.
Ch3: ready.py exit 0; full log work/ch03/logs/ready.log.
Ch3: checkpoint rsync complete.
Ch4: ready.py exit 0; full log work/ch04/logs/ready.log.
Ch4: checkpoint rsync complete.
Ch5: ready.py exit 0; full log work/ch05/logs/ready.log.
Ch5: checkpoint rsync complete.
Ch6: preserved Ch5 page except intended Next line.
Ch6: ready.py exit 0; full log work/ch06/logs/ready.log.
Ch6: checkpoint rsync complete.

Final unit review: corrected Ch1/2 authoring-note claims of verbatim TG models; clarified Reader authority vs labelled TG interpretation; documented key corrections; clarified required TG credit scope and chapter-specific scene overrides without changing locked unit style or required credit. Reading-level metadata now states a Grade4 target for newly written explanations, not a universal claim about source quotes. No lesson data/pictures changed.

Unit review F1 remaining: clarified TG credit to separate reproduced/adapted TG contributions from original sample answers and added Reader exercises. Kept full TG title, author, copyright, CC exclusion and unchanged CoreKnowledge non-endorsement notice. Final render applies clarified credit only to newCh1–6 pages; protectedCh7–13 remain byte-identical. Render-only metadata change; all6 pages receive fresh QA and review checks, with completed interactive readiness evidence retained.

Unit review rights-scope followup: read supplied TG PDF title page and Publisher’s Note directly with pdftotext. README now reproduces the complete supplied use notice, distinguishes separate TG copyright from Reader CC grant, and describes family-only as project distribution policy rather than a permission grant. Clarified Q&A rule includes labelled original samples, and source map marks salvaging title-only/omitted. No lesson/data/style/protected files changed.
Ch6: checkpoint rsync complete.

FINAL DONE: Chapter6 committed9b12da5; proofread commits1–5:7b2b780,93ce5d1,0d59784,2c458a9,560a16a. Final sources/unit-review/credit commitdfa4e24. All6 readiness gates completed; final credit-only renders passed QA/review checks. Unit REVIEW OK. All13 chapters ready and indexes ordered1–13; Ch6Next7. Protected403 files byte-identical; locked style and CoreKnowledge CC notice unchanged. Correct lane branch; gitstatusclean; no push. qa-check legacy skips exit0; Ch5 explicit TGtoday ambiguity retained as directed. All45 proofread findings fixed,50 distinct picture replacements inspected.
Ch6: checkpoint rsync complete.
