# Chapter 3 content-review rounds

## Round 1

`codex-review.py run .../treasure-island --chapters 3` completed with five findings: three medium and two low. All met the lane's threshold for fixing. No findings were deferred or rejected.

| Finding | Item | Likelihood | Impact | Resolution |
|---|---|---|---|---|
| F1 medium | qa-4 | 5/5 | 3/5 | Replaced the guide's paper/Pew model with a labeled Reader-based sample. It explains the possible time limit and the four-o'clock inference. |
| F2 medium | tf-2 | 4/5 | 3/5 | Changed one day at least to only one day, making the fib unambiguously false. |
| F3 medium | qa-2 | 5/5 | 3/5 | Replaced the guide's claim that the unnamed gift is in the chest with a sample about the equal-share promise; revised the checklist to the lookout condition. |
| F4 low | qa-5 | 5/5 | 2/5 | Replaced the printed seen with the Reader's known in a labeled sample. |
| F5 low | panel 28 | 4/5 | 2/5 | Expanded citation and contiguous evidence to pp.20–21, covering both the demand and threat. |

Original guide questions and `keys.json` stay unchanged. Model substitutions are documented in `tg-edits.md`. The sample-answer intro and evidence were updated, then `build_data.py`, `align.py`, and `qa-check.py` passed. During this pass, the author also removed an unnecessary pointing gesture from panel 3 wording and separated quiet and sleep into different fill banks to reduce competing completions.

## Round 2

Full rerun completed with **zero findings**. `codex-review.py check` reports **REVIEW OK**. No pictures or picfix changes have been made.

The final `review.txt` changes were read against the Reader: the only changed scored item is the unambiguous one-day fib; the Q&A samples preserve the promises, inference and grief. A separate final audit verified every panel quote starts on its cited page, all five guide questions remain verbatim, the one retained guide model remains verbatim, and each of the five sections has exactly two checkpoint items.
