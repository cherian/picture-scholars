# Codex review (full) 2026-12-06T13:22:26

3 finding(s).

- **R1 medium** `timeline:610` [rejected]: Likelihood 5/5; impact 3/5. The timeline adds the date 610 CE, which read.txt does not state. Its provenance in keys.json does not satisfy the book-only factual-source rule. Book: "“Once, when Muhammad was asleep,” Yusuf answered with confidence, “the angel Gabriel came to him in a vision and told him to recite a verse.”" (p. 6). Fix: Replace the timeline array with [].
- **R2 medium** `mc-unit-q4` [rejected]: Likelihood 5/5; impact 3/5. The question changes worshipping God alone into following only God's word. The cited passage supports the former, not the latter. Book: "We honor him as God’s greatest messenger, but we worship God alone." (p. 6). Fix: Change q to “According to Yusuf, whom do Muslims worship alone?” Keep the existing options and answer index 3, and change src to “Practice”.
- **R3 medium** `mc:source labels` [rejected]: Likelihood 5/5; impact 2/5. Nine questions are labelled “Unit test”, but tg.txt contains no unit assessment. keys.json records external provenance; the claimed source is not present in tg.txt as required. Book: "The Big Question
Within the religion
of Islam, who is
Muhammad?" (p. 2). Fix: Change src to “Practice” for mc-unit-q1, mc-unit-q2, mc-unit-q3, mc-unit-q4, mc-unit-q12, mc-unit-q13, mc-unit-q16, mc-unit-q19, and mc-unit-q20. Replace mc.intro with “Practice questions based on the book.”
