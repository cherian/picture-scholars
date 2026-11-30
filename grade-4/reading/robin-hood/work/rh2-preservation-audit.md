# Lane rh2 preservation audit

Status: PASS.

Time: 2026-11-09T11:31:25+00:00.
Baseline: `65e361432c42fda108212bd34145b848cebefa70`.
HEAD: `260f3e429cc781201ded889cf61098051fa45ba1` → `260f3e429cc781201ded889cf61098051fa45ba1`.

| Check | Result |
| --- | --- |
| Ch1–10 data.js hashes | PASS |
| Ch1–9 tracked bytes and path sets | PASS |
| Ch10 exact Next-only difference | PASS |
| Frozen shared characters | PASS |
| Owned tracked change scope | PASS |
| Standalone Reader PDF excluded | PASS |
| Ch11 accepted images and lifecycle | PASS |
| Ch12 accepted images and lifecycle | PASS |
| Ch13 accepted images and lifecycle | PASS |
| Ch14 accepted images and lifecycle | PASS |
| Ch15 accepted images and lifecycle | PASS |
| Root-index generated scope | PASS |
| Stable final-commit snapshot | PASS |

| Chapter | Accepted/deframed PNGs | Redos |
| --- | ---: | ---: |
| 11 | 42 | 6 |
| 12 | 57 | 25 |
| 13 | 40 | 6 |
| 14 | 40 | 5 |
| 15 | 32 | 5 |

No findings. All command exits, tracked path sets, blob/hash comparisons, lifecycle counts and accepted PNG hashes are recorded in `rh2-preservation-audit.json`.

Reproduce: `python3 -I grade-4/reading/robin-hood/work/rh2-preservation-audit.py`.

Commands used: read-only `git branch`, `rev-parse`, `ls-tree`, `ls-files`, `diff`, `show`, `log`, `status`; Python JSON, byte and hash comparisons. No build, browser, image-lifecycle, ready, staging or commit command ran.

- Snapshot after final chapter commits; parent still owns final Git-status confirmation.
- No content/browser gates, generators, lifecycle mutations, readiness or commit commands run.
- Root-index scope is checked by exact comparison, without rerunning its generator.
