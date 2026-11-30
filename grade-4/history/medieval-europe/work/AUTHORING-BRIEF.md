# Authoring brief: Medieval Europe Chapters 1–4

Model shape: references/example-v2-data.js and the ready Robin Hood Ch6–7 data.js in this worktree. Follow ~/.claude/skills/lesson-comic/references/standard-v2.md and gotchas.md. This is the approved plan; do not ask questions or redesign the pipeline.

## Sources
- Core Knowledge History and Geography Grade 4 Medieval Europe Student Reader, bundled CKHG zip; CC BY-NC-SA 4.0 with the existing non-endorsement credit. PDF page = printed page + 6.
- Bundled Teacher Guide validated directly: 11,808,229 bytes, %PDF magic, cover names Medieval Europe and Teacher Guide. It supplies guided questions AND model answers, activity sheets, and official answer keys. Do not claim it has no answers.
- work/chNN/sr.txt is extract.py raw text trimmed at headings. read.txt is the same text with printed-page markers. Three interior paragraphs per chapter were visually checked against the PDF; shared heading pages contain no misplaced labels. Use these, not read-text.py or tg-text.py.
- Read the entire sr.txt and tg.txt before authoring. Reader wording outranks conflicting TG paraphrases.

## Content
30+ panels in book order, 4–6 sections, 8–16 core panels, 15+ Boss items, at least 2 checkpoint questions per section, 8+ Fact or Fib, 4 Think deep (why/compare/whatif/judge), vocabulary and word matching, cause or order games where the Reader supports them, 8+ book fill-ins, and four core Q&A items using actual TG guided-reading questions verbatim. Include extra Q&A only where useful. Set meta.standard=2.
For TG models use modelSrc=tg only when copying the supplied answer; use sample for newly written answers and qa-evidence.json for every sample. Supply evidence even for TG models where possible. Do not fabricate book quotations to fill a game. An order game requires dates or explicit order, not page order.
Official unit MC items retain their exact options/order and keys. Activity keys must be copied from report.txt or the validated full TG. For exercises that do not fit the page, record the official key separately without inventing a scorable version. No count waivers.

## Align traps
- Fact/Fib explanation starts True. or Fib. and cites the Reader page.
- Vocabulary definitions use the Reader glossary.
- Wrong numeric distractors need num exceptions; avoid needless number traps.
- Negation count can need a narrow documented neg exception after checking the meaning.
- Full-sentence exceptions only for real PDF sidebar/page/caption interruptions verified by eye.
- Evidence for Q&A must START on its stated page. A cross-page sentence cites both.
- Right MC options must match evidence better than wrong options, and only one option may be defensible.

## Sensitive or uncertain material
Explain Romans’ word barbarians as their label, not a fact about other peoples. Preserve Ch1 legend/Church belief versus historians’ explanations, and hedges such as may, probably, parts of, almost. Religious beliefs remain attributed to their believers. No gore or displayed deaths. Keep historical beer/wine descriptions historical; no invitation for a child to drink.

## Pictures and maps
work/characters.json is FROZEN for this lane before review. Use {KEY} tokens only where that person/place belongs. Describe roles and exact people needed; do not globally add a character.txt. Every scene ends: ONLY the people this scene names appear: no extra onlookers. No town, castle, houses or bridge anywhere unless this scene names them. ABSOLUTELY NO TEXT anywhere: no letters, numbers, labels or captions.
Scenes fill the image edge to edge, faces/action below upper quarter; no margin, frame, inset, blank strip or border copied from refs. Images use Codex only, two streams managed by main agent. SVG maps use maps.json + maps.mjs, never AI. Modern geographic borders and approximate historical outlines must be identified as such in the map key.

## Ownership
Authors edit only their chNN-* and work/chNN directories. Do not change unit.json, shared characters/brief, Ch5, indexes, tools, main checkout or other lane. Do not generate images, run ready.py, commit or push. Main agent owns integration, pictures, ready gate and chapter commits. Each review finding gets likelihood 1–5 and impact 1–5 in work/chNN/OVERNIGHT.md; defer only likelihood<=2 AND impact<=3, while all real high/medium findings must be resolved for the gate.
