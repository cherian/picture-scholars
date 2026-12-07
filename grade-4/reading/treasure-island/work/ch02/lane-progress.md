# Lane ti-a — Chapter 2 progress

- Branch verified: `codex/g4-books/ti-a`; worktree initially clean.
- `check-prereqs.sh --provider codex`: ALL PREREQUISITES OK.
- Text: 34 panels, 14 core, 19 Boss Practice, 10 Fact/Fib, 8 fills, 8 vocabulary cards, 4 core Q&A (3 exact guide models + 1 sample), 4 deep, order/cause/bookQuotes/word match.
- Authoring alignment first failed on negation detection, inflected common words, a cause-pair token match and one missing checklist point. Corrected wording, added the checklist point, and documented verified negation exceptions. Second pass flagged `gets`; rephrased that sentence. Final align and qa-check passed.
- `codex-review.py run ... --chapters 2`: round 1, 0 findings; `check`: REVIEW OK.
- Read every marked answer in `review.txt` against its evidence: all 19 Boss, 10 Fact/Fib, fill banks, order, causes, quotations and Q&A checked.
- Before first genall: `df -h ~` reported 14 GiB available. Generation uses Codex, three streams.
- Art plan: A7/B7/C7/D6/E7; no map. All injuries/treatment outside art; source facts retained in text. Stroke cause remains uncertain.
- No shared-file changes, new official scoring keys, or waived checks.

Pending: pictures and visual review, any redo review, composites, ready gate, commit.
