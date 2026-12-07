# Chapter 4 build progress

- Source and instruction reading complete: lesson-comic SKILL, entire runbook, Standard 2, gotchas, frozen brief, coverage table, character profiles, unit manifest, chapter Reader/guide/keys, pilot and Robin Hood Chapter 16 authoring models.
- `check-prereqs.sh --provider codex`: passed.
- `build_data.py`: 36 panels, 14 core, 20 Boss, 10 Fact/Fib, 8 fill-ins, 11 vocabulary cards, 5 guide Q&A (4 core), 4 deep questions, order/cause/book quotations.
- `align.py`: passed after correcting six first-pass mechanical checks and two remaining wording checks. No failed check was waived. Documented vocabulary meanings and semantically valid negation exceptions remain in `align-exceptions.txt`.
- `qa-check.py`: passed, all 5 Q&A items and 5 Reader evidence passages.
- Codex content review round 1: running.
- Pictures, image QA, page rendering, ready gate, and commit are delegated to lane owner; none performed here.

## Content review round 1

- F1 medium, likelihood 5/5, impact 3/5: fixed the black-spot caption so the deadline is not assigned to Jim. This was also caught in the manual answer audit.
- F2 medium, likelihood 5/5, impact 3/5: fixed guide Q4 with an explicitly labeled Reader-based sample model naming the scarce guineas. The guide question remains verbatim; `tg-edits.md` records the changed model, and `keys.json` remains unchanged.
- F3 low, likelihood 5/5, impact 2/5: rejected the blanket objection to authored vocabulary definitions. The frozen brief expressly allows these with `vocab` exceptions and visible authored-meaning labels; all four definitions have those. The guide itself supplies farthing/guinea/oilskin definitions. Definitions are not scored book facts.
- F4 low, likelihood 4/5, impact 2/5: fixed the lad’s ride from dusk to after dark.
- Rebuilt; `align.py` and `qa-check.py` both pass. No failed check waived.
- Content review round 2 is running against the revised content and recorded rejection.
- Manual audit: read all of `review.txt`; confirmed all 20 marked MC answers, 10 Fact/Fib answers, 8 fills, the order/cause links, quotation attributions, guide provenance, and deep-question premises against the Reader. After the Q4 correction, its sample says only what Reader p.28 supports.

## Text handoff complete

- Content review round 2: no new findings, zero open high/medium. One retained rejected low finding documents the permitted vocabulary definitions.
- `codex-review.py check .../ch04-sea-chest`: `REVIEW OK`.
- Final text gates: `align.py` and `qa-check.py` passed after the last content changes. All marked answers were read against their evidence.
- No images generated; image redo count is zero at text handoff. Images, layout composites, `ready.py`, and commit remain for the lane owner. No shared-file edits requested.
