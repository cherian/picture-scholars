# Chapter 17 author-stage sign-off

Plan step 1 text and author stages completed, 2026-11-10. Source extraction heading check: OK.

Panel plan: The Landless Son 6; Lost Lands and Taxes 5; John and the Pope 5; The Great Charter 6; The Seal and the Copies 6; The Rule of Law 5. Total 33 pictures, 16 core panels. No map is needed.

Study layer: 18 Boss questions, exactly 3 checkpoint questions for each of 6 sections, 12 Fact or Fib items, 8 short fill-in answers (maximum 6 letters), 5 vocabulary cards with word matching, 3 cause-and-effect pairs, 3 dated ordering steps, 4 core Q&A items, 4 deep questions covering all levels, badge.

Read `review.txt` in full after alignment. Confirmed every marked quiz answer, all Fact or Fib values and explanations, the order and cause pairs, fill-in words, sample Q&A answers, and deep-question premises against the Reader. Checked Unit Assessment Q21 and key c against the extracted full Teacher Guide question/key pages. Revised the copies fib to test their distribution around the kingdom, avoiding an unsupported material contrast.

Validation:

- `extract.py grade-4/history/medieval-europe 17`: exit 0, heading check OK.
- `python3 work/ch17/build_data.py`: exit 0, 33 panels.
- `align.py ch17-magna-carta`: exit 0, ALIGN PASSED, zero exceptions.
- `qa-check.py grade-4/history/medieval-europe 17`: exit 0, 4 Q&A items, 13 supporting Reader sentences.
- Data inspection: every checkpoint has 3 questions; all scene character tokens exist; `read.txt` matches heading-trimmed `sr.txt` exactly after removing printed page markers and whitespace.

Source caveats are in `source-notes.md`. Pictures, layout, browser tests and readiness remain pending the main lane’s content-review gate. No picture generation, readiness changes or commits performed during this stage.
