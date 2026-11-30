// Run from the repo root with a local HTTP server, e.g. python3 -m http.server 8765.
// Uses the same real chapter pages as launch QA; no source chapter files are changed.
const assert = require('node:assert/strict');
const { playwright } = require(process.env.HOME + '/.claude/skills/lesson-comic/tools/pw.js');
const base = process.env.PS_TEST_URL || 'http://127.0.0.1:8765';
const first = '/grade-4/science/investigating-waves/ch01-describing-water-waves/';
const second = '/grade-4/reading/robin-hood/ch02-met-little-john/';
let browser;
let failures = 0;

async function settle(page) {
  await page.evaluate(() => new Promise(resolve => requestAnimationFrame(() => requestAnimationFrame(resolve))));
}
async function scrollToFraction(page, fraction) {
  await page.evaluate(f => scrollTo({top: document.documentElement.scrollHeight * f - innerHeight, behavior: 'instant'}), fraction);
  await settle(page);
}
async function openCount(page) { return page.locator('.ps-gate[open]').count(); }
async function visit(page, path) {
  await page.goto(base + path);
  await settle(page);
}
async function makePage(options = {}) {
  const context = await browser.newContext({ viewport: { width: 390, height: 844 }, reducedMotion: 'reduce', ...options });
  await context.route('https://buymeacoffee.com/**', route => route.fulfill({body: 'Coffee test destination'}));
  await context.route('**/grade-4/**', async route => {
    if (route.request().resourceType() !== 'document') return route.continue();
    const response = await route.fetch();
    const html = (await response.text()).replace('</head>', '<link rel="stylesheet" href="/landing/gate.css"><script src="/landing/gate.js" defer></script></head>');
    await route.fulfill({response, body: html});
  });
  await context.addInitScript(() => {
    window.PS = {coffee: 'https://buymeacoffee.com/picture-scholars-test'};
    window.coffeeEvents = [];
    window.gtag = (...args) => window.coffeeEvents.push(args);
  });
  const page = await context.newPage();
  page.setDefaultTimeout(5000);
  return {context, page};
}
async function seed(page, entries) {
  await visit(page, '/landing/index.html');
  await page.evaluate(values => { for (const [key, value] of Object.entries(values)) localStorage.setItem(key, value); }, entries);
}
async function test(name, run, options) {
  if (process.env.PS_TEST_FILTER && !name.includes(process.env.PS_TEST_FILTER)) return;
  const {context, page} = await makePage(options);
  try {
    await run(page, context);
    console.log('PASS ' + name);
  } catch (error) {
    failures++;
    console.error('FAIL ' + name + ': ' + error.message);
  } finally { await context.close(); }
}

(async () => {
  browser = await playwright.chromium.launch({headless: true});
  try {
    await test('first chapter stays clear and records last chapter', async page => {
      await visit(page, first);
      await scrollToFraction(page, 0.8);
      assert.equal(await openCount(page), 0);
      assert.equal(await page.evaluate(() => localStorage.getItem('ps-first-chapter')), first);
      assert.equal(await page.evaluate(() => localStorage.getItem('ps-last-chapter')), first);
    });
    await test('second chapter waits for one third; Escape closes once per view', async page => {
      await visit(page, first);
      await visit(page, second);
      assert.equal(await openCount(page), 0, 'note must not open at arrival');
      await scrollToFraction(page, 0.30);
      assert.equal(await openCount(page), 0, 'note must stay closed below one third');
      await scrollToFraction(page, 0.35);
      assert.equal(await openCount(page), 1, 'note opens after one third');
      await page.keyboard.press('Escape');
      await settle(page);
      assert.equal(await openCount(page), 0);
      assert.equal(await page.evaluate(() => document.documentElement.classList.contains('ps-gated')), false);
      await scrollToFraction(page, 0.75);
      assert.equal(await openCount(page), 0, 'closed note must not open again this view');
      assert.equal(await page.evaluate(() => localStorage.getItem('ps-last-chapter')), second);
    });
    await test('Contents jump opens note; close button restores reading', async page => {
      await seed(page, {'ps-first-chapter': first});
      await visit(page, second);
      assert.equal(await openCount(page), 0);
      await page.locator('#here').click();
      await page.locator('#toc a[href="#quiz"]').click();
      await page.locator('.ps-gate[open]').waitFor();
      await page.getByRole('button', {name: 'Close', exact: true}).click();
      await settle(page);
      assert.equal(await openCount(page), 0);
      assert.equal(await page.evaluate(() => getComputedStyle(document.documentElement).overflow === 'hidden'), false);
    });
    await test('restored deep scroll on reload opens note', async page => {
      await visit(page, second);
      await scrollToFraction(page, 0.7);
      const before = await page.evaluate(() => scrollY);
      await page.evaluate(path => localStorage.setItem('ps-first-chapter', path), first);
      await page.reload();
      await page.locator('.ps-gate[open]').waitFor();
      assert.ok(await page.evaluate(() => scrollY) > before / 2, 'browser restored a deep position');
    });
    await test('blocked localStorage still opens only after scrolling', async (page, context) => {
      await context.addInitScript(() => Object.defineProperty(window, 'localStorage', {get() { throw new DOMException('Blocked', 'SecurityError'); }}));
      await visit(page, second);
      assert.equal(await openCount(page), 0);
      await scrollToFraction(page, 0.35);
      assert.equal(await openCount(page), 1);
      await page.getByRole('button', {name: 'Keep reading', exact: true}).click();
      await settle(page);
      assert.equal(await openCount(page), 0);
    });
    await test('thanks sets one-year supporter status and returns to chapter', async page => {
      await visit(page, first);
      await visit(page, second);
      const now = Date.now();
      await visit(page, '/landing/thanks.html');
      const supporter = await page.evaluate(() => JSON.parse(localStorage.getItem('ps-supporter')));
      assert.ok(supporter && Math.abs(supporter.until - now - 365 * 86400000) < 10000);
      assert.ok((await page.locator('meta[name="robots"]').getAttribute('content')).split(',').includes('noindex'));
      await page.locator('a[href="' + second + '"]').click();
      await scrollToFraction(page, 0.7);
      assert.equal(await openCount(page), 0);
    });
    await test('thanks falls back to all chapters for unsafe stored return paths', async page => {
      for (const path of ['javascript:alert(1)', '//example.com/', '/grade-4/../../landing/index.html']) {
        await seed(page, {'ps-last-chapter': path});
        await visit(page, '/landing/thanks.html');
        assert.equal(await page.locator('#return-to-chapter').getAttribute('href'), 'library.html');
      }
    });
    await test('thanks explains when storage cannot save supporter status', async (page, context) => {
      await context.addInitScript(() => Object.defineProperty(window, 'localStorage', {get() { throw new DOMException('Blocked', 'SecurityError'); }}));
      await visit(page, '/landing/thanks.html');
      assert.match(await page.locator('#support-status').innerText(), /couldn’t save/);
      assert.equal(await page.locator('#return-to-chapter').getAttribute('href'), 'library.html');
      await visit(page, second);
      await scrollToFraction(page, 0.35);
      assert.equal(await openCount(page), 1);
    });
    await test('expired supporter status allows the note', async page => {
      await seed(page, {'ps-first-chapter': first, 'ps-supporter': JSON.stringify({until: Date.now() - 1000})});
      await visit(page, second);
      assert.equal(await openCount(page), 0);
      await scrollToFraction(page, 0.35);
      assert.equal(await openCount(page), 1);
    });
    await test('gate query forces preview even for a supporter', async page => {
      await seed(page, {'ps-first-chapter': first, 'ps-supporter': JSON.stringify({until: Date.now() + 86400000})});
      await visit(page, first + '?gate');
      assert.equal(await openCount(page), 1);
      await visit(page, '/landing/gate-preview.html');
      assert.equal(await openCount(page), 1);
    });
    await test('note uses window.PS coffee URL and emits coffee_click', async page => {
      await visit(page, second + '?gate');
      assert.equal(await page.locator('.ps-gate-coffee').getAttribute('href'), 'https://buymeacoffee.com/picture-scholars-test');
      await page.locator('.ps-gate-coffee').click();
      assert.deepEqual(await page.evaluate(() => window.coffeeEvents), [['event', 'coffee_click', {placement: 'note'}]]);
      await settle(page);
      assert.equal(await openCount(page), 0);
    });
    await test('home coffee button emits coffee_click', async page => {
      await visit(page, '/landing/index.html');
      await page.locator('[data-coffee="home"]').evaluate(a => a.addEventListener('click', event => event.preventDefault()));
      await page.locator('[data-coffee="home"]').click();
      assert.deepEqual(await page.evaluate(() => window.coffeeEvents), [['event', 'coffee_click', {placement: 'home'}]]);
    });
    await test('home Boss demo matches the real chapter retry and explanation', async page => {
      await visit(page, first);
      const question = page.locator('#quiz [data-id="mc-1"]');
      await question.locator('button[data-i="1"]').click();
      const retry = await question.locator('.fb').innerText();
      await question.locator('button[data-i="0"]').click();
      const explanation = await question.locator('.fb').innerText();
      await visit(page, '/landing/index.html');
      const demo = page.locator('.demo.quiz');
      await demo.locator('button[data-i="1"]').click();
      assert.equal(await demo.locator('.verdict').innerText(), retry);
      assert.equal(await demo.locator('button[data-i="1"]').isDisabled(), true);
      await demo.locator('button[data-i="0"]').click();
      assert.equal(await demo.locator('.verdict').innerText(), explanation);
      assert.equal(await demo.locator('.opts button:not(:disabled)').count(), 0);
    });
    for (const width of [390, 1440]) for (const colorScheme of ['light', 'dark']) {
      await test('home and library fit ' + width + 'px ' + colorScheme, async page => {
        for (const file of ['index.html', 'library.html']) {
          await visit(page, '/landing/' + file);
          await page.evaluate(() => document.fonts.ready);
          const sizes = await page.evaluate(() => ({width: innerWidth, document: document.documentElement.scrollWidth, body: document.body.scrollWidth}));
          assert.ok(sizes.document <= sizes.width && sizes.body <= sizes.width, file + ' overflows: ' + JSON.stringify(sizes));
          assert.ok(await page.locator('footer a[href="privacy.html"]').count(), file + ' links to privacy');
        }
      }, {viewport: {width, height: 900}, colorScheme});
    }
  } finally { await browser.close(); }
  console.log(failures ? failures + ' checks failed' : 'All landing/gate checks passed');
  process.exitCode = failures ? 1 : 0;
})().catch(error => { console.error(error); process.exitCode = 1; });
