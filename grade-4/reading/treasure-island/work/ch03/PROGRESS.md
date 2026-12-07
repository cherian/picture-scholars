# Chapter 3 content handoff

Text authoring complete: 35 planned pictures across five sections, 14 core panels, 18 Boss Practice items, 10 Fact-or-Fib Practice items, two checkpoints per section, eight fill-ins, 11 cards, five verbatim guide Q&A questions (four core), and four deep questions. Order, cause/effect, word match, comic speakers and book-quotation games are included.

`build_data.py`, `align.py`, and `qa-check.py` pass. The first two alignment attempts exposed negation false positives, overly broad evidence for the week-in-bed answer, ambiguous machine speaker prefixes, attribution context, a short checklist, and a few paraphrase words outside the checker’s vocabulary. These were resolved by tighter evidence, explicit source context, clearer wording and two documented negation exceptions.

Read the complete `review.txt` and checked every marked MC/Fact-or-Fib answer, game answer, Q&A model and source page against the Reader. Independent review round 1 returned three medium and two low findings; all were fixed. Round 2 completed with zero findings, and `codex-review.py check` reports REVIEW OK. `review-rounds.md` records each finding, its likelihood/impact ratings and resolution.

Source choices are in `readme-rows.md`. Reader chronology controls over the guide summary; the death has no added medical diagnosis. Q&A 1 keeps the printed guide model, while Q&A 2–5 use evidenced samples to preserve opinion and the Reader's exact limits. All five guide questions and `keys.json` remain unchanged. Model substitutions are recorded in `tg-edits.md`. No shared-file changes are proposed.

Pictures, image review, layout composites, browser tests, `ready.py`, and committing remain with the main lane agent. No images have been generated and no files outside the delegated Chapter 3 paths have been edited.
