#!/usr/bin/env node
// Usage: node publish/test-kid.js /tmp/codex-lanes-scratch/<run>/out
// Exercises the copied site without unit.json, work/ keys, or a web server.
const assert = require('node:assert/strict');
const fs = require('node:fs');
const path = require('node:path');
const { pathToFileURL } = require('node:url');

const BOOKS = [
  { slug: 'robin-hood', name: 'Robin Hood', emblem: '🏹', chapters: Array.from({ length: 21 }, (_, i) => i + 1),
    colours: { light: 'rgb(40, 99, 65)', dark: 'rgb(143, 201, 158)' } },
  { slug: 'robinson-crusoe', name: 'Robinson Crusoe', emblem: '⛵', chapters: Array.from({ length: 13 }, (_, i) => i + 1),
    colours: { light: 'rgb(36, 95, 135)', dark: 'rgb(139, 191, 224)' } },
];
const GOLD = { light: 'rgb(169, 124, 31)', dark: 'rgb(217, 168, 70)' };
const normal = text => text.replace(/\s+/g, ' ').trim();

async function noHorizontalScroll(page, label) {
  const sizes = await page.evaluate(() => ({
    viewport: document.documentElement.clientWidth,
    page: document.documentElement.scrollWidth,
    body: document.body.scrollWidth,
  }));
  assert.ok(sizes.page <= sizes.viewport + 1 && sizes.body <= sizes.viewport + 1,
    `${label}: horizontal scroll ${JSON.stringify(sizes)}`);
}

async function imagesLoaded(page, label) {
  await page.evaluate(() => { for (const image of document.images) image.loading = 'eager'; });
  await page.waitForFunction(() => [...document.images].every(image => image.complete));
  const broken = await page.evaluate(() => [...document.images]
    .filter(image => !image.naturalWidth).map(image => image.getAttribute('src')));
  assert.deepEqual(broken, [], `${label}: broken images`);
}

async function paneVisible(page, route) {
  const pane = page.locator(`.pane[data-s="${route}"]`);
  await pane.waitFor({ state: 'visible' });
  assert.equal(decodeURIComponent(new URL(page.url()).hash.slice(1)), route, 'wrong hash route');
  assert.equal(await page.locator('.pane:visible').count(), 1, 'more than one pane is visible');
  assert.equal(await page.locator('#home').isVisible(), false, 'home is still visible');
  await noHorizontalScroll(page, route);
  return pane;
}

async function borderColour(locator, colour, label) {
  const borders = await locator.evaluateAll(elements => elements.map(element => {
    const style = getComputedStyle(element);
    return { colour: style.borderTopColor, width: parseFloat(style.borderTopWidth) };
  }));
  assert.ok(borders.length > 0, `${label}: no cards`);
  for (const border of borders) {
    assert.equal(border.colour, colour, `${label}: wrong border colour`);
    assert.ok(border.width >= 3, `${label}: book border is missing or too thin`);
  }
}

async function shelfVisible(page, scheme) {
  const shelf = await paneVisible(page, 'reading');
  assert.equal(await shelf.locator('a.book-card').count(), 2, 'Reading must show exactly two books');
  assert.equal(await shelf.locator('a[href*="/ch"]').count(), 0, 'chapters are mixed into the book shelf');
  for (const book of BOOKS) {
    const card = shelf.locator('a.book-card').filter({ hasText: book.name });
    assert.equal(await card.count(), 1, `${book.name}: missing or duplicate book card`);
    const text = normal(await card.textContent());
    assert.ok(text.includes(book.emblem), `${book.name}: missing shelf emblem`);
    assert.ok(text.includes(`Chapters ${book.chapters[0]}–${book.chapters.at(-1)}`),
      `${book.name}: wrong chapter range (${text})`);
    await borderColour(card, book.colours[scheme], book.name);
  }
  await imagesLoaded(page, 'Reading shelf');
  return shelf;
}

async function bookVisible(page, book, scheme) {
  const pane = await paneVisible(page, `reading/${book.slug}`);
  const heading = pane.locator('h2');
  const headingText = normal(await heading.textContent());
  assert.ok(headingText.includes(book.name) && headingText.includes(book.emblem),
    `${book.name}: heading is missing the book name or emblem`);
  assert.equal(await heading.evaluate(element => getComputedStyle(element).color), book.colours[scheme],
    `${book.name}: wrong heading colour`);
  assert.match(normal(await pane.locator('a.back').textContent()), /All Reading books$/,
    `${book.name}: missing shelf back link`);
  const cards = pane.locator('a.card');
  assert.equal(await cards.count(), book.chapters.length, `${book.name}: wrong chapter count`);
  assert.deepEqual((await cards.locator('b').allTextContents()).map(normal),
    book.chapters.map(number => `Chapter ${number}`), `${book.name}: wrong chapter labels or order`);
  const destinations = await cards.evaluateAll(elements => elements.map(element => element.getAttribute('href')));
  for (let i = 0; i < destinations.length; i++) {
    assert.ok(destinations[i].includes(`/reading/${book.slug}/ch${String(book.chapters[i]).padStart(2, '0')}-`),
      `${book.name}: chapter links to the wrong book or number: ${destinations[i]}`);
  }
  const other = BOOKS.find(candidate => candidate.slug !== book.slug);
  assert.equal((await pane.textContent()).includes(other.name), false, `${book.name}: contains the other book`);
  await borderColour(cards, book.colours[scheme], `${book.name} chapters`);
  await imagesLoaded(page, `${book.name} chapters`);
  return pane;
}

async function chapterWorks(page, book, scheme, screenshot) {
  const badge = page.locator('.eyebrow.book-badge');
  assert.equal(await badge.count(), 1, `${book.name}: missing or duplicate book badge`);
  assert.ok(await badge.isVisible(), `${book.name}: book badge is hidden`);
  assert.equal(normal(await badge.textContent()).toLowerCase(),
    `${book.emblem} ${book.name} · Chapter ${book.chapters[0]}`.toLowerCase(), `${book.name}: wrong badge text`);
  assert.ok((await page.title()).startsWith(`${book.name} · Chapter ${book.chapters[0]}:`),
    `${book.name}: tab title does not identify the book and chapter`);
  assert.equal(await badge.evaluate(element => getComputedStyle(element).color), book.colours[scheme],
    `${book.name}: wrong badge colour`);
  for (const [selector, edge] of [['header.hero', 'Top'], ['nav.here', 'Left']]) {
    const border = await page.locator(selector).evaluate((element, edge) => {
      const style = getComputedStyle(element);
      return { colour: style[`border${edge}Color`], width: parseFloat(style[`border${edge}Width`]) };
    }, edge);
    assert.equal(border.colour, book.colours[scheme], `${book.name}: wrong ${selector} accent colour`);
    assert.ok(border.width > 0, `${book.name}: missing ${selector} accent`);
  }
  await imagesLoaded(page, book.name);
  const panels = await page.evaluate(() => ({
    expected: window.LESSON.panels.length,
    rendered: document.querySelectorAll('section.panel figure.art').length,
  }));
  assert.ok(panels.expected > 0, `${book.name}: no comic panels in lesson`);
  assert.equal(panels.rendered, panels.expected, `${book.name}: comic panels did not render`);
  assert.ok(await page.locator('section.panel figure.art').first().isVisible(), `${book.name}: comic is hidden`);
  await noHorizontalScroll(page, `${book.name} chapter`);
  await page.screenshot({ path: screenshot });

  await page.locator('#here').click();
  const contents = page.locator('dialog#toc');
  await contents.waitFor({ state: 'visible' });
  assert.equal(normal(await contents.locator('h2').textContent()), 'Contents', `${book.name}: Contents did not open`);
  await noHorizontalScroll(page, `${book.name} Contents`);
  await contents.getByRole('button', { name: 'Close', exact: true }).click();
  await contents.waitFor({ state: 'hidden' });

  const option = page.locator('#quiz .q:visible .opts button').first();
  assert.ok(await option.count(), `${book.name}: no clickable quiz option`);
  assert.ok(await option.isEnabled(), `${book.name}: quiz option is disabled before answering`);
  await option.click();
  const registered = await option.evaluate(button => button.classList.contains('on') ||
    button.classList.contains('bad') || button.getAttribute('aria-pressed') === 'true');
  assert.ok(registered, `${book.name}: quiz option click did not register`);
  await noHorizontalScroll(page, `${book.name} quiz`);
}

async function homeVisible(page) {
  await page.locator('#home').waitFor({ state: 'visible' });
  assert.equal(await page.locator('.pane:visible').count(), 0, 'a pane is still visible on home');
  await noHorizontalScroll(page, 'home');
}

async function directSubject(page, subject, chapters, scheme) {
  const label = subject[0].toUpperCase() + subject.slice(1);
  await page.locator('#home').getByRole('link', { name: label, exact: true }).click();
  let pane = await paneVisible(page, subject);
  assert.equal(await pane.locator('a.book-card').count(), 0, `${label}: unexpected book shelf`);
  assert.equal(await pane.locator('a.card').count(), chapters.length, `${label}: wrong chapter count`);
  const labels = (await pane.locator('a.card b').allTextContents()).map(normal);
  labels.forEach((text, i) => assert.ok(text.endsWith(` · Chapter ${chapters[i]}`), `${label}: wrong chapter label ${text}`));
  await borderColour(pane.locator('a.card'), GOLD[scheme], label);
  await imagesLoaded(page, label);
  await pane.locator('a.card').first().click();
  await page.waitForLoadState('load');
  assert.equal(await page.locator('.book-badge').count(), 0, `${label}: Reading badge leaked into chapter`);
  assert.equal(normal(await page.locator('.hdrlinks .here').textContent()), `Chapter ${chapters[0]}`, `${label}: chapter label changed`);
  await noHorizontalScroll(page, `${label} chapter`);
  await page.locator('.hdrlinks a').last().click();
  pane = await paneVisible(page, subject);
  await pane.locator('a.back').click();
  await homeVisible(page);
}

async function scienceShelf(page, indexURL) {
  await page.locator('#home').getByRole('link', { name: 'Science', exact: true }).click();
  const shelf = await paneVisible(page, 'science');
  assert.equal(await shelf.locator('a.book-card').count(), 2, 'Science must show exactly two books');
  assert.equal(await shelf.locator('a[href*="/ch"]').count(), 0, 'Science: chapters are mixed into the book shelf');
  for (const [slug, count] of [['investigating-waves', 6], ['structures-and-functions', 8]]) {
    await page.goto(`${indexURL}#science/${slug}`);
    const pane = await paneVisible(page, `science/${slug}`);
    assert.equal(await pane.locator('a.card').count(), count, `${slug}: wrong chapter count`);
    await imagesLoaded(page, slug);
    await pane.locator('a.card').first().click();
    await page.waitForLoadState('load');
    assert.equal(await page.locator('.book-badge').count(), 0, `${slug}: Reading badge leaked into chapter`);
    assert.equal(normal(await page.locator('.hdrlinks .here').textContent()), 'Chapter 1', `${slug}: chapter label changed`);
    await noHorizontalScroll(page, `${slug} chapter`);
    await page.goto(indexURL);
  }
  await homeVisible(page);
}

async function scenario(browser, indexURL, screenshotDir, width, scheme) {
  const context = await browser.newContext({ viewport: { width, height: 900 }, colorScheme: scheme });
  const page = await context.newPage();
  page.setDefaultTimeout(15000);
  const errors = [];
  page.on('pageerror', error => errors.push(`${page.url()}: ${error.message}`));
  page.on('console', message => { if (message.type() === 'error') errors.push(`${page.url()}: ${message.text()}`); });
  const shot = name => path.join(screenshotDir, `${name}-${width}-${scheme}.png`);
  try {
    await page.goto(indexURL);
    await homeVisible(page);
    await page.locator('#home').getByRole('link', { name: 'Reading', exact: true }).click();
    let shelf = await shelfVisible(page, scheme);
    await page.screenshot({ path: shot('reading'), fullPage: true });
    for (const book of BOOKS) {
      const shelfCover = await shelf.locator('a.book-card').filter({ hasText: book.name }).locator('img').getAttribute('src');
      await shelf.locator('a.book-card').filter({ hasText: book.name }).click();
      let pane = await bookVisible(page, book, scheme);
      assert.equal(await pane.locator('a.card').first().locator('img').getAttribute('src'), shelfCover,
        `${book.name}: shelf cover is not the first ready chapter cover`);
      await page.screenshot({ path: shot(`${book.slug}-chapters`), fullPage: true });
      await pane.locator('a.back').click();
      shelf = await shelfVisible(page, scheme);
      await shelf.locator('a.book-card').filter({ hasText: book.name }).click();
      pane = await bookVisible(page, book, scheme);
      await pane.locator('a.card').first().click();
      await page.waitForLoadState('load');
      await chapterWorks(page, book, scheme, shot(`${book.slug}-chapter`));
      await page.locator('.hdrlinks').getByRole('link', { name: book.name, exact: true }).click();
      pane = await bookVisible(page, book, scheme);
      await pane.locator('a.card').first().click();
      await page.locator('.hdrlinks').getByRole('link', { name: 'Reading', exact: true }).click();
      shelf = await shelfVisible(page, scheme);
    }
    await shelf.locator('a.back').click();
    await homeVisible(page);
    await directSubject(page, 'history', Array.from({ length: 21 }, (_, i) => i + 1), scheme);
    await scienceShelf(page, indexURL);
    await page.goto(`${indexURL}#reading/robinson-crusoe`);
    await bookVisible(page, BOOKS[1], scheme);
    assert.deepEqual(errors, [], 'page errors or console errors');
  } finally {
    await context.close();
  }
}

async function main() {
  assert.equal(process.argv.length, 3, 'Usage: node publish/test-kid.js OUT_DIR');
  const out = path.resolve(process.argv[2]);
  assert.ok(fs.existsSync(path.join(out, '.kid-build')), 'OUT_DIR must be an existing kid build');
  const screenshotDir = path.join(path.dirname(out), 'screenshots');
  fs.mkdirSync(screenshotDir, { recursive: true });
  const indexURL = pathToFileURL(path.join(out, 'index.html')).href;
  const skill = process.env.LESSON_COMIC_SKILL || path.join(require('node:os').homedir(), '.claude/skills/lesson-comic');
  const { playwright } = require(path.join(skill, 'tools/pw.js'));
  const browser = await playwright.chromium.launch();
  let failures = 0;
  try {
    for (const scheme of ['light', 'dark']) for (const width of [1280, 390]) {
      const label = `${width}px ${scheme}`;
      try {
        await scenario(browser, indexURL, screenshotDir, width, scheme);
        console.log(`PASS ${label}: shelf, both books, chapters, Contents, quizzes, breadcrumbs, direct subjects, deep link`);
      } catch (error) {
        failures++;
        console.error(`FAIL ${label}: ${error.stack || error}`);
      }
    }
  } finally {
    await browser.close();
  }
  console.log(`Screenshots: ${screenshotDir}`);
  console.log(failures ? `KID SMOKE FAILED: ${failures} scenario(s)` : 'KID SMOKE PASSED: 4 scenarios');
  if (failures) process.exitCode = 1;
}

main().catch(error => { console.error(error.stack || error); process.exitCode = 1; });
