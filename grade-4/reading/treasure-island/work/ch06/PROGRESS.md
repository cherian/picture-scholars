# Chapter 6 build progress

- Required shared instructions and models were read during Chapter 4; this chapter's complete Reader, guide section, keys, report and assessment were read before authoring. Shared guide vocabulary and glossaries are identical to Chapter 4's Part I material.
- `build_data.py`: 33 panels, 14 core, 20 Boss, 10 Fact/Fib, 8 fills, 13 cards, 4 core guide questions (3 printed models and 1 evidenced sample), 4 deep questions, required games.
- First align pass found 4 mechanical issues: cuts/cut wording in two explanations, a size distractor with equal evidence overlap, and an unrelated negation in the three-companions Fib evidence. All fixed; no failed check waived.
- First qa-check found a page-start edge case for the sentence beginning “These fellows who” at the end of p.42. Its evidence now includes the preceding verbatim sentence “Others know of this paper.” and correctly cites pp.42–43. No source text altered.
- Final authoring checks before review: `align.py` PASSED; `qa-check.py` PASSED (4 Q&A items, 5 Reader evidence passages).
- Content review round 1 running. No pictures, layout, ready gate or commit performed by this content subagent.

## Content review round 1

- One low finding, likelihood 5/5, impact 2/5: scene 22 called the reverse of the map plain, but the back has directions. Fixed by keeping the entire paper below the crop so neither written side is visible.
- Manual wording audit: added “they” to the squire’s description of ships/towns sank or plundered; clarified landlocked harbors as almost surrounded by land. These are observed clarity issues, not speculative expansions.
- Rebuilt; `align.py` and `qa-check.py` pass. No rejected or deferred review finding and no waived check.
- Round 2 running against these final changes.
- Manual answer audit: all 20 MC, 10 Fib, 8 fill-ins, cause/order links, real quotation attributions, guide models, sample Q4 and deep premises read against the Reader. Guide Q2's exact model manually checked across pp.40–42.
