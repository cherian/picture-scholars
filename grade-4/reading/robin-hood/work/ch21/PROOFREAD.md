# Chapter 21 coordinator corrections

Read the lesson-comic skill, chapter Reader (pp. 261–269), Teacher Guide questions, and build_data.py. Audited authored captions, alt text, bubbles, quiz questions/options/explanations, Fact or Fib, Q&A samples/checklists, and deep questions for royal John / Little John ambiguity. Reader quotations remain verbatim.

## Fixes

- Captions 9, 10, and 14 identify Prince John before succession. Caption 9 explicitly calls his mockery sarcastic.
- Captions 15–17 identify King John after Richard’s death, especially the scouting parties in panel 17, which immediately follows Little John’s return.
- Boss questions mc-5 and mc-9 now specify Prince John and King John respectively. mc-16 specifies Little John.
- Fact or Fib tf-4 specifies Prince John; tf-5 and its explanation specify King John.
- Q&A qa-3 now describes Prince John’s sarcastic smile and cold words about deer as a taunt that fires Robin’s blood, rather than presenting an ordinary order to kill deer. Added the sarcastic-smile sentence (p. 262) and taunt sentence (p. 263) to qa-evidence.json.
- Q&A qa-3 names Prince John and King Richard throughout; qa-4 and its checklist name King John; qa-8 names Little John.
- Existing alt text, bubbles, and deep questions already distinguished the characters. No speech-bubble text, positions, artwork, or image prompts changed.

## Builds and gates

- Rebuilt data.js, scenes.tsv, qa-evidence.json and associated chapter authoring artifacts with build_data.py.
- align.py: PASS (36 book fields, 176 text blocks, 18 quiz, 10 true/false, 4 deep; 13 existing exceptions).
- qa-check.py unit 21: PASS (9 Q&A items, 25 book sentences).
- build-page.py: PASS; regenerated chapter index.html.
- Bubble-layout inspection unnecessary: all bubble text and geometry unchanged.
- No content review or direct study run: coordinator will perform the combined review and serial original tests. No ready/status/shared-file edits, commits, or pushes.

No skill learnings this run.
