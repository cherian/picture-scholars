# Chapter20 final agent handoff

STATUS: done (delegated build scope; root retains ready/commit/unit integration)

## Deliverable

`ch20-joan-of-arc/`: data.js, generated index.html,35accepted Codex pictures. Standard2; Reader printed144–153. Six sections picture counts6/9/9/3/4/4.19Boss questions including verbatim official UnitQ24/keya; exactly3checkpoint questions per section;7Fact/Fib;8short-word fills (max6letters);6vocabulary cards/word-match game;4core exact TG questions with Reader sample answers and15evidence sentences;4deep questions; badge; official1429timeline card. No maps, AI diagrams, or SVGs.

All marked answers in review.txt checked against Reader. Every candidate inspected against Reader/prompt for roles, posture, counts, safety and text.35accepted final images; one rejected original01 archived. No accepted image overwritten. `art-review.md` records every panel and root's independent15/18/22spotcheck.

## Commands and results

Tools called by absolute `~/.claude/skills/lesson-comic/tools/` paths. Python was `/opt/homebrew/bin/python3`; generation PATH prepended owned shared `work/me4-lane/bin` timeout shim and `/opt/homebrew/bin`, TMPDIR=owned `work/ch20/tmp`.

- Read SKILL.md, runbook Pipelinev3, standardv2, gotchas, me3 final handoff, ch17 build_data.py, full sr.txt/tg excerpts/report/assessment, registry and manifest:0.
- Initial system-python `extract.py UNIT20`:1 (old Python f-string SyntaxError). Installed Python retry:0, heading checkOK, native TG extraction. No tg-text.py.
- `unzip -p` TG/Reader PDFs into owned work/ch20; `pdftotext -raw` official UnitQ24/AP20.1/Reader physical pages150–159:0. `read.txt` preserves native heading-trimmed Reader text with printed-page annotations for provenance, matching ch17shape.
- `read-text.py UNIT`:0, reports no readText block, no generated output; subsequently used native Reader text as required.
- `build_data.py`: all executions0. Final lesson counts above.
- `align.py CH`: initial1 (12authoring issues), then1 (3new QA checklist vocabulary words); corrected. Final0, ALIGN PASSED,3documented semantic/source exceptions. Final log align-final.log.
- `qa-check.py UNIT20`:0,4Q&A/15Reader sentences. qa-check-final.log.
- `codex-review.py run UNIT --chapters20`: five runs, all0. Round1identified soldier injury implication and deep citation; fixed. Official TG1429timeline finding rejected with native extract report provenance, retained in record. Later rounds checked vocabulary, QA, short fills, page annotations, stronger no-architecture suffix and picfix. Final check0 REVIEW OK, current after layout-only change. review-final.log.
- `codex-review.py resolve CH F1 rejected --reason...`:0; reason explains coordinator-required official TG timeline/key provenance.
- `genall.sh CH --streams1 01-a-teenage-hero`: initial3, underlying127twice because timeout absent. Root supplied shared shim; retry0. Original pilot rejected for unrequested town; `images.py redo ... --fix ...`:0; explicit zero-architecture suffix/picfix reviewed before regeneration. Redo batch0, accepted after inspection.
- `genall.sh CH --streams3` remaining34:0, no transient API/quota errors. No backoff needed. images.py accept for all35finals:0.
- `images.py sheet`:0 for all inspection batches. `images.py borders --status accepted`:0;28/29flags are natural ceiling beams, visually confirmed no frame/margin. No deframe needed.
- `build-page.py CH --allow-missing`:0 for accepted pilot only; expected missing34warning. `pilot.js`:0;1280/740/390screenshots inspected.
- Final `build-page.py CH`:0. `comp.js CH ...1280 light` and740light:0; all35composites inspected at both widths. Narrowed34bubble width90→35to clear statue head; rebuilt/recaptured both, verified34full-size. Only layout fields changed; content review remains current.
- `qa.js CH`:0 before/after layout adjustment, final QA PASSED. qa-final.log.
- `study.js CH`:0;34gradable items,4coreQA,4deep,badge,6vocab,8fills, keyboard/reload/reset/blocked storage/200%zoom checks. study-final.log.
- `fill-check.js`:0 on pilot and final page at390px/CSSzoom2; all bank/blank scrollWidth≤clientWidth, no horizontal overflow. Screenshot inspected. fill-200.log/png and fill-final.log.
- Routine mkdir/cat/rg/ls/inspection/log writes:0 except absent timeout/coreutils lookups1. No browser open, push, ready, commit, main edit or shared-file edit.

## Reader/TG decisions and deferred issues

- Official TG timeline gives1429; Reader gives three days of fighting but no year. This additional official study fact is explicitly keyed/documented, not presented as a Reader date. Official AP20.1 cross-chapter eight-item key retained unscored; this chapter's six-vocabulary matching game follows Reader definitions.
- Visions remain Joan's belief; court recognition remains legend; governor's change of mind remains unexplained. TG's likely-never-seen-dauphin suggestion is not asserted because Reader allows seeing his picture before.
- Text teaches injury, death sentence and execution without graphic detail. Images show living people/clean bandages, empty street, scholars and statues; no stake/burning, blood, visible wounds, corpses, killing or execution.
- Deferred15earlyarmor continuity: L2/I1. Reader does not date acquisition; no question depends on clothing. Root independently approved. All other art issues resolved. Decorative generic heraldry is not used as factual evidence.
- Borders28/29natural ceiling lines are false positives, not waived frames.

## Root handoff

Ready/unitstatus, chapter-order commits, shared navigation/indexes/README and final unit-review are intentionally untouched. Root can run ready-owned.py for20after19. No outstanding chapter build work. No questions.
