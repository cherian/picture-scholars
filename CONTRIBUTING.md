# Contributing to Picture Scholars

Picture Scholars turns books and lessons into illustrated chapters that children can read and practise with. You can fix a chapter, add one, or improve the site. Changes to the chapter-making tools belong in [cherian/lesson-comic](https://github.com/cherian/lesson-comic); chapters and this website belong in [cherian/picture-scholars](https://github.com/cherian/picture-scholars).

The [Make your own guide](https://picturescholars.com/make-your-own/) walks through a first chapter.

## Get a working copy

Use a partial clone so Git fetches older image versions only when needed:

```sh
git clone --filter=blob:none https://github.com/cherian/picture-scholars.git
cd picture-scholars
git switch -c your-chapter-or-fix
git clone https://github.com/cherian/lesson-comic.git ~/.claude/skills/lesson-comic
git -C ~/.claude/skills/lesson-comic checkout $(cat .lesson-comic-rev)
```

If you already have the skill clone, run `git -C ~/.claude/skills/lesson-comic fetch origin` before checking out the pin. The `.lesson-comic-rev` file chooses the version used by CI. Use that version for content work so your generated pages and checks match CI.

The authoring tools need Claude Code, Codex CLI, Gemini image access through nano-banana, Python 3 with Pillow, `cwebp`, Poppler's `pdftotext`, coreutils' `timeout`, and Node.js with Playwright. Follow the skill's README and run its prerequisite check. On macOS, the build dependencies can be installed with:

```sh
python3 -m pip install Pillow
brew install webp poppler coreutils
npm ci --prefix ~/.claude/skills/lesson-comic/tools
npm install --global playwright@1.58.2
npx playwright@1.58.2 install chromium
```

The public site's image build uses macOS fonts; CI runs on macOS too. Tests find the skill at `~/.claude/skills/lesson-comic`. Set `LESSON_COMIC_SKILL` to a different checkout path if needed. Set `LESSON_COMIC_ROOT` to this repository when running authoring tools from elsewhere.

## Make or change a chapter

1. Choose a source you have the right to use. Record its title, edition, publisher, source link and license in the unit's `unit.json`. Keep any Teacher Guide exclusions and required credits. The contributor is responsible for permission to share the source material and resulting chapter.
2. Start Claude Code from this repository and use `/lesson-comic`. Give it the source, grade, subject and chapter you want to build. Follow the skill's extraction, writing, image, review and ready steps. Keep source archives in the ignored `source/` folder.
3. Check the words, pictures, questions and answers against the source. New and changed chapters need their own Q&A evidence and a fresh content review record, even if older chapters in that unit use legacy evidence.
4. Rebuild the chapter and unit pages through the skill. Open the result at a phone width and a desktop width, in both light and dark mode. Try the questions and navigation.
5. Run the local checks below and open a pull request. Fill in the source and license fields and tick the rights attestation in the PR template. For a new unit, those fields must match its manifest. Add its shelf to the library so readers can find it.

Chapter data must be strict JSON in the wrapper `window.LESSON = <JSON>;`. Do not add executable code to a chapter's `data.js`. Keep formatting within the supported HTML and SVG allowlists; the validation job checks it before running authoring tools.

For a new unit, put the source description in a plain-text `source` string in `unit.json` and copy that exact string into the PR's `Source:` field. Include the book title, edition, publisher and source link there. The PR's `License:` field must match `license.name` or `license.url` in the manifest. Repeat the template's `Unit:`, `Source:` and `License:` block when adding more than one unit.

## What to commit

- The chapter's `data.js`, generated `index.html`, accepted WebP panels, maps and other final assets.
- Its unit's `unit.json`, regenerated unit index, and a regenerated `teacher.html` when the unit uses one and has the inputs needed to rebuild it.
- The text inputs and evidence needed to check or rebuild the chapter: `*.txt`, `*.json`, `*.tsv`, `*.md`, `*.py`, and `assets/*.b64` under the unit's `work/` folder. This includes reader and guide extracts, keys, scenes, shared character files, map inputs, rubrics, Q&A evidence, exceptions and review records.
- The source credits, license and any required exclusions. See [LICENSE.md](LICENSE.md).

Leave source archives, image candidates, rejected art, PNG masters, caches, logs and build output out of Git. The ignore rules admit only the listed text inputs under `work/`; do not use `git add -f` to work around them. Keep original image masters backed up locally. Review `git diff --cached` before committing and remove personal information or credentials.

The public build removes grown-up quiz keys. Chapter sample answers in `qa.items[].model` remain visible on purpose; they belong in the source repository too. Keep their source notices.

## Check a pull request

Run the skill's chapter checks and content review for the chapter you changed, then check the public build:

```sh
python3 publish/build-web.py
python3 publish/check-web.py
python3 publish/test-web.py
python3 publish/test-publish.py
python3 publish/test-check-web.py
node publish/test-web-browser.js
```

CI validates chapter data and markup first. For every touched unit it checks all chapters. Existing chapters must keep every passing result recorded in `ci-baseline.json` at the PR's base commit. New or changed chapters, and chapters absent from that baseline, must pass every required check, have a fresh review, and match a regeneration of their committed HTML. A skill pin change checks every unit. A grandfathered Teacher Guide page must keep its recorded hash until its missing inputs are recovered.

Changes confined to existing chapter folders and their supporting `work/` files can merge when the checks pass. Everything else requires maintainer review through CODEOWNERS, including a new book, any unit's `unit.json` or unit index page, site code, publishing code, workflows, the baseline, and the skill pin. Fix the chapter or its evidence when a check fails; do not weaken the baseline in your PR.

## For maintainers

Publish skill changes in `cherian/lesson-comic` first, including changes promoted by the skill's learning pass. After every skill push, open a PR here that sets `.lesson-comic-rev` to the published commit. Review and merge that pin bump after CI checks all units. The pin must name a published commit, not `PENDING`.

Before publishing merged contributions, start from the content checkout on `main` and pull without creating a merge commit:

```sh
git switch main
git pull --ff-only origin main
git -C ~/.claude/skills/lesson-comic fetch origin
git -C ~/.claude/skills/lesson-comic checkout $(cat .lesson-comic-rev)
python3 publish/build-web.py
python3 publish/check-web.py
env -u CLOUDFLARE_API_TOKEN -u CF_API_TOKEN wrangler pages deploy publish/web --project-name picture-scholars --branch preview
```

Check the preview in a browser before running `publish/deploy-web.sh` for production. A normal `publish/push.sh` publishes the configured web target and also mirrors the kid site. Its Mac account and host come from the ignored `private/config.env` file as `HER_MAC`; there is no default host. The local `PUSH_DEST` override is for transport tests. Never commit the private configuration.

Use `111813+cherian@users.noreply.github.com` as the repository commit email. Before a public push, inspect `git log --format='%an %ae %cn %ce'` and scan the diff for secrets and personal information. Merged chapter contributions go live on the next publishing run.

