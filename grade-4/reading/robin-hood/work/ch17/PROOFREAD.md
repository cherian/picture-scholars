# Chapter 17 approved proofreading

- Removed active Little John references from stale image fixes; builder uses unnamed Lincoln-green yeomen in panels 02, 11, 23, 24, 28. Panel 02 now has three unnamed companions rather than naming Much and Will in a generic band scene.
- Preserved verbatim Reader book/evidence and Teacher Guide questions.
- Panel 25 caption: “Robin knocked one soldier’s sword away; an archer’s arrow stopped the other.”
- QA 6 sample: “He says Will must be hanged and not die valiantly.” Exact requested “dying valiantly” failed align unknown-word check, so the grammatical Reader-grounded wording uses “die valiantly”; coordinator notified.
- Rebuilt data.js, scenes.tsv, qa-evidence.json via build_data.py.
- ALIGN PASSED; QA CHECK PASSED (11 items, 26 sentences).
- images.py redo --fix queued 02-rough-cloaks, 11-quiet-entry, 23-rally-call, 24-townspeople-help, 28-arthur-joins. Accepted images untouched. Replacement accepted count: 0/5.
- CONTENT READY sent to coordinator; generation waits for combined REVIEW OK.
- No commit, ready, push, shared file edits, or study.js runs.

Coordinator confirmed combined review exit 0 and REVIEW OK for chapter 17. Retained prior justified rejection of the prior-chapter promise finding. Generation launched for exactly the five queued replacements with IMAGE_PROVIDER=codex and --streams 3.

Initial replacement inspection: accepted 02, 23, 28 (3/5). Rejected 11 for water in the dry moat and 24 for forest instead of Nottingham street; stronger fixes queued. Retry was prematurely launched just before coordinator clarified that picfix changes invalidate the review fingerprint. Stopped only this chapter's retry process tree before acceptance, marked 11 redo through images.py, and started renewed chapter content review. No premature retry accepted.

Final image loop: renewed full content review passed with REVIEW OK before retrying; 11 corrected to a completely dry moat and 24 to a paved Nottingham street. All five replacements accepted through images.py (5/5), overall 36/36 accepted. Initial visual reject count 2; no accepted source image overwritten. Genall jobs finished.

Built page and 1280/740 composites. Inspected every replacement against Reader roles, counts, dress, setting and safe moment. Adjusted only bubble placement in layout-fixes.json: panel02 moved/widened into the upper right to avoid a companion’s face at740; panel23 moved right and tail aimed at Robin. Final align and qa-check pass. qa.js passed before final bubble adjustments; final run pending below. No direct study tests run.

Final verification complete: inspected corrected02/23 at both1280/740 with faces unobscured and23 tail aimed at Robin. Other replaced11/24/28 inspected at both sizes. Final qa.js passed all eight light/dark viewport cases; final codex-review check REVIEW OK; align and qa-check pass. Heavy jobs stopped. Parent owns original study tests and ready gate.
