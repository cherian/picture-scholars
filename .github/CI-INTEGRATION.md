# CI integration at cutover

The site lane implements the workflow and policy helpers. This checkout cannot yet run the full contribution workflow: `.lesson-comic-rev` is deliberately `PENDING`, the base branch has no `ci-baseline.json`, the public skill checkout is not available, and the current local `qa-check.py` has no required-mode interface. CI fails on these conditions. There is no fallback that marks missing checks as passing.

The coordinator must complete the following integration before the first public PR. These are concrete adapter contracts for this implementation, not claims about files produced by another lane.

## Skill pin and Q&A evidence

Replace `PENDING` with the full lowercase 40-character commit SHA of the tested public `cherian/lesson-comic` revision. A pin change checks every unit against its baseline. It does not regenerate every historical chapter.

The pinned skill must implement:

```sh
python3 tools/qa-check.py --help
python3 tools/qa-check.py UNIT_DIR CHAPTER_NUMBER --required
```

`--help` must exit zero and list `--required`. With `--required`, evidence checks must run even when `unit.json` says `qaEvidence: legacy`. The helper refuses a checker that does not advertise that interface. The skill lane owns the actual required-mode implementation and its negative tests.

The existing interfaces used here are `align.py CHAPTER_DIR`, `codex-review.py check CHAPTER_DIR`, `qa.js CHAPTER_DIR`, `study.js CHAPTER_DIR`, `build-page.py CHAPTER_DIR --name OUTPUT_PATH`, `build-teacher.py UNIT_DIR`, and `teacher-smoke.js UNIT_DIR`. Chapter regeneration writes to a temporary file. Teacher regeneration receives a temporary copy of the manifest, chapter data, and rubrics and never overwrites the committed teacher page.

The workflow sets `LESSON_COMIC_ROOT` and `LESSON_COMIC_SKILL`; the latter points to `.ci-lesson-comic`. Playwright is pinned to `1.58.2`.

## Base baseline format

`publish/ci_checks.py` currently consumes the following explicit version-1 adapter format. The coordinator must either have the baseline producer emit it or adapt this helper to the producer's agreed format. The site lane has not generated or fabricated baseline measurements.

```json
{
  "version": 1,
  "chapters": {
    "grade-4/science/structures-and-functions/ch01-biological-organization": {
      "align": false,
      "qa-check": false,
      "codex-review": false,
      "qa": true,
      "study": false
    }
  },
  "units": {
    "grade-4/science/structures-and-functions": {
      "teacher-smoke": true,
      "teacher": {
        "matches": false,
        "sha256": "REPLACE_WITH_THE_MEASURED_64_CHARACTER_SHA256"
      }
    },
    "grade-4/science/investigating-waves": {
      "teacher-smoke": true,
      "teacher": { "matches": true }
    }
  }
}
```

The booleans above illustrate the schema only. Measure every actual outcome before writing the baseline. Every recorded chapter must have all five check booleans. Chapters absent from the base baseline require all checks, including during a skill pin change. Each science unit needs a `teacher-smoke` boolean and `teacher.matches`. A false `teacher.matches` requires the SHA-256 of the exact committed `teacher.html`; any later change to that page fails until the rubric inputs are recovered and the baseline is deliberately updated on the base branch.

The helper always reads this file with `git show BASE_SHA:ci-baseline.json`. A PR's changes to its own copy cannot relax its checks. Each check still runs for every chapter in a touched unit. A previously passing check must pass. New chapters, chapters absent from the base baseline, changed chapter files, and changed `work/chNN/` inputs require all checks, required Q&A evidence, a fresh review, and a matching regenerated `index.html`. Changes to shared unit inputs touch the entire unit; unchanged chapters recorded in the baseline retain its requirements. Unit manifests and unit index pages require CODEOWNER review, including those in new units. Manifest changes alone do not force regeneration of patched historical pages recorded in the baseline.

## Source declaration

New units must add a nonempty plain-text `source` string to `unit.json`. The PR template's `Source:` line must equal that string. Its `License:` line must equal `license.name` or `license.url`, using the existing manifest license object. A PR adding several units repeats the `Unit: grade-N/subject/slug`, `Source:`, and `License:` block. Existing units need the checked rights box and completed PR fields but are not required to acquire a new manifest field merely to pass unrelated site changes.

## Static validation and remaining skill work

The Python-only `validate` job runs before both tool jobs. The `web` job also waits for `content`, so a hand-edited chapter page must pass its regeneration comparison before the public browser suite can load it. `ci_validate.py` parses strict `window.LESSON = <JSON>;` wrappers, all strings in chapter data, map pins, and unit manifests, and namespace-resolved SVG XML, including uppercase SVG extensions. It checks allowlisted HTML with entity decoding and a re-serialization comparison. It rejects unfinished tags, script/event handlers, encoded unsafe links, external SVG resources, and CSS escape/import/URL bypasses. Existing SVG styles and animation properties are allowlisted from the 323 checked-in SVGs. The content policy rejects chapter data omitted from its unit manifest.

One existing content file still needs the skill/content lane's planned leading-comment removal: `grade-4/history/medieval-europe/ch05-charlemagne/data.js`. The static check currently reports that file and passes the other 68 chapters and all 323 SVGs. This lane does not own that content file.

The skill lane must still prove that every loader uses strict JSON without evaluating `data.js`, map titles and labels use `textContent`, and data-derived attributes use DOM properties. The site validator does not claim to implement those template or loader changes. The final cutover verification must also exercise a stale-review PR, a malicious `meta.creditExtra` PR, the required-evidence negative case, and the complete workflow with the real pinned skill and real base baseline.

Finally, enable main-branch protection with required CI checks and CODEOWNER review. Adding CODEOWNERS does not configure branch protection by itself.
