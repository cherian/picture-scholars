#!/usr/bin/env node
// Public build browser checks; blocks analytics collection requests before sending.
// Usage: node publish/test-web-browser.js [WEB_DIR]
const assert = require('node:assert/strict');
const fs = require('node:fs');
const path = require('node:path');
const http = require('node:http');
const skill = process.env.LESSON_COMIC_SKILL || path.join(require('node:os').homedir(), '.claude/skills/lesson-comic');
const { playwright } = require(path.join(skill, 'tools/pw.js'));
const out = path.resolve(process.argv[2] || path.join(__dirname, 'web'));
const qa = path.join(__dirname, '.qa');
fs.mkdirSync(qa, { recursive: true });
const screenshots = path.join(__dirname, 'screenshots');
fs.mkdirSync(screenshots, { recursive: true });
const types = {'.html':'text/html', '.css':'text/css', '.js':'text/javascript', '.webp':'image/webp', '.svg':'image/svg+xml', '.jpg':'image/jpeg', '.png':'image/png', '.woff2':'font/woff2'};
const server = http.createServer((req, res) => {
  let name = decodeURIComponent(new URL(req.url, 'http://localhost').pathname);
  let file = path.resolve(out, '.' + name);
  if (!file.startsWith(out + path.sep) && file !== out) { res.writeHead(403).end(); return; }
  if (name.endsWith('/')) file = path.join(file, 'index.html');
  if (!fs.existsSync(file)) { file = path.join(out, '404.html'); res.statusCode = 404; }
  res.setHeader('Content-Type', types[path.extname(file)] || 'application/octet-stream');
  fs.createReadStream(file).pipe(res);
});
const chapters = [
  '/grade-4/history/medieval-europe/ch01-changing-times/',
  '/grade-4/reading/robin-hood/ch01-became-an-outlaw/',
  '/grade-4/reading/robinson-crusoe/ch01-the-first-voyage/',
  '/grade-4/science/investigating-waves/ch01-describing-water-waves/',
  '/grade-4/science/structures-and-functions/ch01-biological-organization/',
];
const units = chapters.map(route => route.slice(0, route.lastIndexOf('/ch')) + '/');
const publicPages = ['/', '/chapters/', '/privacy/', '/thanks/', '/make-your-own/',
  '/make-your-own/setup/', '/make-your-own/first-chapter/', '/make-your-own/contribute/',
  '/takedown/', '/404.html', ...units, ...chapters];
const github = 'https://github.com/cherian/picture-scholars';
const first = chapters[3];
const second = '/grade-4/reading/robin-hood/ch02-met-little-john/';
const expectedGA = 'G-X5W6G2R010';
const expectedCoffee = 'https://buymeacoffee.com/picturescholars';

async function intercept(context, requests) {
  // Install before creating any page, including localhost/preview checks. A
  // regression that enables GA there must still never send a collection hit.
  await context.route(/(?:google-analytics\.com|analytics\.google\.com)\/|\/collect(?:[/?]|$)/, async route => {
    requests.push({ url: route.request().url(), body: route.request().postData() || '' });
    await route.abort();
  });
}

async function makeContext(browser, options = {}) {
  const context = await browser.newContext({serviceWorkers:'block', reducedMotion:'reduce', ...options});
  const captured = [];
  await intercept(context, captured);
  await context.route(/^https?:\/\/(?:www\.)?buymeacoffee\.com\//, route => route.fulfill({
    contentType: 'text/html', body: '<p>Coffee destination intercepted by browser QA.</p>',
  }));
  return {context, captured};
}

function collectionEvents(request) {
  const common = new URL(request.url).searchParams;
  // GA can send event parameters in the URL or in newline-separated POST data.
  return (request.body ? request.body.split('\n') : ['']).map(body => {
    const parameters = new URLSearchParams(common);
    for (const [key, value] of new URLSearchParams(body)) parameters.set(key, value);
    return parameters;
  });
}

async function waitForCollection(page, captured, event, pathname, placement, after = 0) {
  const deadline = Date.now() + 20000;
  while (Date.now() < deadline) {
    const found = captured.slice(after).flatMap(collectionEvents).find(query => {
      return query.get('en') === event && query.get('dl') &&
        new URL(query.get('dl')).pathname === pathname &&
        (!placement || query.get('ep.placement') === placement);
    });
    if (found) return found;
    await page.waitForTimeout(200);
  }
  assert.fail(`No captured ${event}${placement ? ' (' + placement + ')' : ''} for ${pathname}`);
}

async function settle(page) {
  await page.evaluate(() => new Promise(resolve => requestAnimationFrame(() => requestAnimationFrame(resolve))));
}

async function visit(page, url) {
  await page.goto(url, {waitUntil:'networkidle'});
  await page.evaluate(() => document.fonts.ready);
  await settle(page);
  const pathname = new URL(url).pathname;
  if (chapters.includes(pathname) || pathname === second) {
    assert.equal(await page.locator('script[src$="/data.js"]').count(), 1, 'load the built chapter data exactly once');
    assert.equal(await page.locator('head script[src="/gate.js"]').count(), 1, 'load the built gate exactly once');
  }
}

async function scrollToFraction(page, fraction) {
  await page.evaluate(f => scrollTo({top: document.documentElement.scrollHeight * f - innerHeight, behavior:'instant'}), fraction);
  await settle(page);
}

async function gateCount(page) {
  return page.locator('.ps-gate[open]').count();
}

async function assertReadingUnlocked(page) {
  assert.equal(await gateCount(page), 0);
  assert.equal(await page.evaluate(() => document.documentElement.classList.contains('ps-gated')), false);
  assert.equal(await page.evaluate(() => getComputedStyle(document.documentElement).overflow === 'hidden'), false);
}

async function layout(browser, base) {
  const failures = [];
  const tapMeasurements = [];
  for (const colorScheme of ['light', 'dark']) for (const width of [390, 1280]) {
    const {context, captured} = await makeContext(browser, { viewport: {width, height: 900}, colorScheme });
    await context.addInitScript(() => localStorage.setItem('ps-first-chapter', location.pathname));
    const page = await context.newPage();
    const errors = [], analytics = [];
    page.on('pageerror', error => errors.push(error.message));
    page.on('request', req => { if (/googletagmanager|google-analytics/.test(req.url())) analytics.push(req.url()); });
    for (const route of publicPages) {
      await visit(page, base + route);
      await page.evaluate(() => { for (const i of document.images) i.loading = 'eager'; });
      await page.waitForFunction(() => [...document.images].every(i => i.complete), null, {timeout: 30000});
      const state = await page.evaluate(() => ({
        width: document.documentElement.clientWidth, scroll: document.documentElement.scrollWidth,
        body: document.body.scrollWidth,
        broken: [...document.images].filter(i => !i.naturalWidth).map(i=>i.src),
        png: [...document.images].filter(i => /\.png(?:[?#]|$)/.test(i.src)).map(i=>i.src),
        transcript: !!document.getElementById('chapter-text'),
      }));
      if (Math.max(state.scroll, state.body) > state.width + 1) failures.push(`${route} ${width} ${colorScheme}: overflow document=${state.scroll}px body=${state.body}px`);
      assert.deepEqual(state.broken, [], route + ': broken pictures');
      assert.deepEqual(state.png, [], route + ': source PNG was not converted');
      assert.ok(await page.locator('a[href="/privacy/"]').count(), route + ': missing privacy link');
      if (route === '/' || route === '/chapters/') {
        assert.ok(await page.locator(`header a[href="${github}"]`).isVisible(), route + ': GitHub header link must be visible');
        assert.ok(await page.locator('a[href="/make-your-own/"]').count(), route + ': missing maker guide link');
      }
      if (route === '/') {
        for (const link of await page.locator('header nav a, header .coffee').all()) {
          await link.focus();
          const focus = await link.evaluate(item => {
            const style = getComputedStyle(item), box = item.getBoundingClientRect();
            const spill = parseFloat(style.outlineWidth) + parseFloat(style.outlineOffset);
            return {width: parseFloat(style.outlineWidth), top: box.top - spill,
              stageTop: Math.max(0, item.closest('.stage').getBoundingClientRect().top)};
          });
          assert.equal(focus.width, 3, 'homepage header keeps its 3px focus ring');
          assert.ok(focus.top >= focus.stageTop, `homepage ${width} ${colorScheme}: header focus ring is clipped above the stage`);
          await link.evaluate(item => item.blur());
        }
      }
      if (route === '/takedown/') {
        assert.ok(await page.locator('a[href="mailto:hello@picturescholars.com"]').isVisible(), route + ': missing public contact');
      }
      if (route.startsWith('/make-your-own/')) {
        assert.equal(await page.locator('header a[href="/make-your-own/"]').getAttribute('aria-current'), 'page', route + ': current guide header link');
      }
      const tapSelectors = ['footer summary'];
      if (route === '/') tapSelectors.push('header nav a', 'header .coffee');
      if (chapters.includes(route)) {
        assert.equal(state.transcript, false, route + ': duplicate crawlable text after rendering');
        assert.equal(await page.locator('main > section.panel .narr').first().count(), 1);
        assert.equal(await page.locator(`footer a[href="${github}"]`).count(), 1, route + ': GitHub footer link');
        assert.equal(await page.locator(`a[href="${github}"]`).count(), 1, route + ': GitHub belongs only in the footer');
        const links = page.locator('footer nav[aria-label="Site"] a');
        assert.deepEqual(await links.allTextContents(), ['Make your own', 'GitHub', 'Report a concern', 'Privacy']);
        assert.equal(await page.locator('footer a[href="/privacy/"]').count(), 1, route + ': Privacy shares the site links row');
        const tops = await links.evaluateAll(items => items.map(item => item.getBoundingClientRect().top));
        assert.ok(Math.max(...tops) - Math.min(...tops) < 1, route + ': footer links must fit in one row');
        tapSelectors.push('footer nav[aria-label="Site"] a');
      }
      const targets = await page.locator(tapSelectors.join(', ')).evaluateAll(items => items.map(item => ({
        label: item.textContent.trim(), height: item.getBoundingClientRect().height,
      })));
      for (const target of targets) {
        assert.ok(target.height >= 44, `${route} ${width} ${colorScheme}: ${target.label} tap height ${target.height}px is below 44px`);
      }
      if (targets.length) tapMeasurements.push({route, width, colorScheme, targets});
      const label = route === '/' ? 'home' : route === '/chapters/' ? 'library' : route.replace(/^\/|\/$/g, '').replaceAll('/', '-').replace(/\.html$/, '');
      await page.screenshot({path:path.join(screenshots, `${label}-${width}-${colorScheme}.png`), fullPage:route.startsWith('/make-your-own/')});
      if (route === chapters[0]) {
        await page.locator('footer').screenshot({path:path.join(screenshots, `${label}-footer-${width}-${colorScheme}.png`)});
      }
    }
    assert.deepEqual(errors, [], `${width} ${colorScheme}: browser errors`);
    assert.deepEqual(analytics, [], 'localhost without ga_debug must not load analytics');
    assert.deepEqual(captured, [], 'localhost without ga_debug must not collect analytics');
    console.log(`PASS assets/text ${width}px ${colorScheme}: ${publicPages.length} public routes, WebP, no duplicate text; GA quiet`);
    await context.close();
  }
  fs.writeFileSync(path.join(screenshots, 'tap-targets.json'), JSON.stringify(tapMeasurements, null, 2));
  console.log(`PASS tap targets: ${tapMeasurements.length} page/viewport/theme measurements, all at least 44px`);
  return failures;
}

async function noJavaScript(browser, base) {
  const {context} = await makeContext(browser, {javaScriptEnabled:false});
  const page = await context.newPage();
  for (const route of chapters) {
    const raw = fs.readFileSync(path.join(out, route, 'data.js'), 'utf8');
    const lesson = JSON.parse(raw.slice(raw.indexOf('{'), raw.lastIndexOf('}') + 1));
    await page.goto(base + route);
    const block = page.locator('main #chapter-text');
    assert.equal(await block.isVisible(), true);
    const content = (await block.innerText()).replace(/\s+/g, ' ');
    // DOM text is decoded by Chromium, including HTML entities in source lessons.
    for (const panel of lesson.panels) {
      for (const part of [panel.caption, ...panel.bubbles.map(b=>b.text)]) {
        const plain = await page.locator('#chapter-text').evaluate((el, html) => {
          const div = document.createElement('div'); div.innerHTML=html;
          return div.textContent.replace(/\s+/g,' ').trim();
        }, part);
        assert.ok(content.includes(plain), `${route}: missing rendered text ${plain.slice(0,50)}`);
      }
    }
  }
  console.log('PASS JavaScript disabled: every caption and bubble in five representative chapters remains readable');
  await context.close();
}

async function gate(browser, base) {
  const failures = [];
  async function test(name, run) {
    const {context, captured} = await makeContext(browser, {viewport:{width:390, height:844}});
    const page = await context.newPage();
    page.setDefaultTimeout(10000);
    const errors = [];
    page.on('pageerror', error => errors.push(error.message));
    try {
      await run(page, context);
      assert.deepEqual(errors, [], name + ': browser errors');
      assert.deepEqual(captured, [], name + ': localhost without ga_debug must not collect analytics');
      console.log('PASS built gate: ' + name);
    } catch (error) {
      failures.push(name + ': ' + error.message);
      console.error('FAIL built gate: ' + name + ': ' + error.message);
    } finally { await context.close(); }
  }
  async function seed(page, entries) {
    await visit(page, base + '/');
    await page.evaluate(values => {
      for (const [key, value] of Object.entries(values)) {
        if (value === null) localStorage.removeItem(key);
        else localStorage.setItem(key, value);
      }
    }, entries);
  }
  async function blockStorage(context) {
    await context.addInitScript(() => Object.defineProperty(window, 'localStorage', {
      get() { throw new DOMException('Blocked by browser QA', 'SecurityError'); },
    }));
  }
  await test('first chapter stays clear and records the return path', async page => {
    await visit(page, base + first);
    await scrollToFraction(page, 0.8);
    assert.equal(await gateCount(page), 0);
    assert.equal(await page.evaluate(() => localStorage.getItem('ps-first-chapter')), first);
    assert.equal(await page.evaluate(() => localStorage.getItem('ps-last-chapter')), first);
  });
  await test('second chapter waits until one third; Escape closes once per view', async page => {
    await visit(page, base + first);
    await visit(page, base + second);
    assert.equal(await gateCount(page), 0, 'arrival must stay clear');
    await scrollToFraction(page, 0.30);
    assert.equal(await gateCount(page), 0, 'below one third must stay clear');
    await scrollToFraction(page, 0.35);
    await page.locator('.ps-gate[open]').waitFor();
    await page.keyboard.press('Escape');
    await settle(page);
    await assertReadingUnlocked(page);
    await scrollToFraction(page, 0.75);
    assert.equal(await gateCount(page), 0, 'closed note must not reopen in this view');
    assert.equal(await page.evaluate(() => localStorage.getItem('ps-last-chapter')), second);
  });
  await test('Contents jump to a late panel opens the note; Close restores reading', async page => {
    await seed(page, {'ps-first-chapter':first});
    await visit(page, base + second);
    assert.equal(await gateCount(page), 0);
    const lastPanel = await page.evaluate(() => window.LESSON.panels.at(-1).n);
    await page.locator('#here').click();
    const link = page.locator(`#toc a[href="#p${lastPanel}"]`);
    if (!await link.isVisible()) {
      const group = await link.evaluate(a => a.closest('ul').id);
      await page.locator(`#toc button[aria-controls="${group}"]`).click();
    }
    await link.click();
    await page.locator('.ps-gate[open]').waitFor();
    assert.equal(new URL(page.url()).hash, '#p' + lastPanel);
    await page.locator('.ps-gate-x').click();
    await settle(page);
    await assertReadingUnlocked(page);
  });
  await test('restored deep scroll on reload opens the note', async page => {
    await visit(page, base + second);
    await scrollToFraction(page, 0.7);
    const before = await page.evaluate(() => scrollY);
    await page.evaluate(value => localStorage.setItem('ps-first-chapter', value), first);
    await page.reload({waitUntil:'networkidle'});
    await page.locator('.ps-gate[open]').waitFor();
    assert.ok(await page.evaluate(() => scrollY) > before / 2, 'browser must restore a deep position');
  });
  await test('blocked storage still waits for scrolling; Keep reading closes', async (page, context) => {
    await blockStorage(context);
    await visit(page, base + second);
    assert.equal(await gateCount(page), 0);
    await scrollToFraction(page, 0.30);
    assert.equal(await gateCount(page), 0);
    await scrollToFraction(page, 0.35);
    await page.locator('.ps-gate[open]').waitFor();
    await page.locator('.ps-gate-keep').click();
    await settle(page);
    await assertReadingUnlocked(page);
  });
  await test('thanks saves one year, returns to the last chapter, and suppresses the note', async page => {
    await visit(page, base + first);
    await visit(page, base + second);
    const before = Date.now();
    await visit(page, base + '/thanks/');
    const supporter = await page.evaluate(() => JSON.parse(localStorage.getItem('ps-supporter')));
    const year = 365 * 86400000;
    assert.ok(supporter.until >= before + year && supporter.until <= Date.now() + year, 'supporter expiry must be one year');
    assert.ok((await page.locator('meta[name="robots"]').getAttribute('content')).split(',').includes('noindex'));
    assert.equal(await page.locator('#return-to-chapter').getAttribute('href'), second);
    await page.locator('#return-to-chapter').click();
    await page.waitForURL(base + second);
    await settle(page);
    await scrollToFraction(page, 0.7);
    assert.equal(await gateCount(page), 0, 'supporter must stay clear on the second chapter');
  });
  await test('thanks falls back to all chapters for missing or unsafe return paths', async page => {
    for (const value of [null, 'javascript:alert(1)', '//example.com/', '/grade-4/../../landing/index.html']) {
      await seed(page, {'ps-last-chapter':value});
      await visit(page, base + '/thanks/');
      assert.equal(await page.locator('#return-to-chapter').getAttribute('href'), '/chapters/');
    }
  });
  await test('thanks explains blocked storage and leaves the note available', async (page, context) => {
    await blockStorage(context);
    await visit(page, base + '/thanks/');
    assert.match(await page.locator('#support-status').innerText(), /couldn’t save/);
    assert.equal(await page.locator('#return-to-chapter').getAttribute('href'), '/chapters/');
    await visit(page, base + second);
    await scrollToFraction(page, 0.35);
    await page.locator('.ps-gate[open]').waitFor();
  });
  await test('expired supporter status allows the note after scrolling', async page => {
    await seed(page, {'ps-first-chapter':first, 'ps-supporter':JSON.stringify({until:Date.now() - 1000})});
    await visit(page, base + second);
    assert.equal(await gateCount(page), 0);
    await scrollToFraction(page, 0.35);
    await page.locator('.ps-gate[open]').waitFor();
  });
  await test('gate query still forces the note for a supporter', async page => {
    await seed(page, {'ps-first-chapter':first, 'ps-supporter':JSON.stringify({until:Date.now() + 86400000})});
    await visit(page, base + first + '?gate');
    await page.locator('.ps-gate[open]').waitFor();
  });
  return failures;
}

async function clickCoffee(page, captured, selector, pathname, placement) {
  const link = page.locator(selector);
  assert.equal(await link.getAttribute('href'), expectedCoffee, placement + ': wrong coffee destination');
  // Exercise the real click listener while keeping this test on the chapter.
  // The context also fulfills any coffee navigation if a link escapes this guard.
  await link.evaluate(element => element.addEventListener('click', event => event.preventDefault()));
  const after = captured.length;
  await link.click();
  const event = await waitForCollection(page, captured, 'coffee_click', pathname, placement, after);
  assert.equal(event.get('tid'), expectedGA);
  assert.equal(event.get('ep.placement'), placement);
}

async function ga(browser, base) {
  const {context, captured} = await makeContext(browser);
  const page = await context.newPage();
  for (const route of ['/', '/chapters/', '/privacy/', '/thanks/', '/404.html', '/grade-4/science/investigating-waves/', chapters[3]]) {
    await page.goto(base + route + '?ga_debug');
    await page.waitForFunction(() => typeof window.gtag === 'function');
    const config = await page.evaluate(() => {
      const calls = window.dataLayer.filter(x => x[0] === 'config');
      return {ps:window.PS, config:calls[0] && Array.from(calls[0])};
    });
    assert.deepEqual(config.ps, {coffee:expectedCoffee, ga:expectedGA});
    assert.equal(config.config[1], expectedGA);
    assert.equal(config.config[2].allow_google_signals, false);
    assert.equal(config.config[2].allow_ad_personalization_signals, false);
    assert.equal(config.config[2].send_page_view, undefined, 'use default page_view');
    const view = await waitForCollection(page, captured, 'page_view', route);
    assert.equal(view.get('tid'), expectedGA);
    if (route === '/') await clickCoffee(page, captured, '[data-coffee="home"]', '/', 'home');
  }
  await page.evaluate(value => {
    localStorage.removeItem('ps-supporter');
    localStorage.setItem('ps-first-chapter', value);
  }, first);
  await visit(page, base + second + '?ga_debug');
  await waitForCollection(page, captured, 'page_view', second);
  await scrollToFraction(page, 0.35);
  await page.locator('.ps-gate[open]').waitFor();
  await clickCoffee(page, captured, '.ps-gate-coffee', second, 'note');
  await assertReadingUnlocked(page);
  fs.writeFileSync(path.join(qa, 'analytics-captured.json'), JSON.stringify(captured, null, 2));
  console.log(`PASS GA debug: eight page_view routes and real home/note coffee_click events captured/aborted with ${expectedGA}`);
  await context.close();
  const {context:preview, captured:previewCaptured} = await makeContext(browser);
  const previewRequests = [];
  preview.on('request', req => { if (/googletagmanager|google-analytics/.test(req.url())) previewRequests.push(req.url()); });
  await preview.route('https://preview.picture-scholars.pages.dev/**', async route => {
    const url = new URL(route.request().url());
    const response = await preview.request.get(base + url.pathname + url.search);
    await route.fulfill({response});
  });
  const previewPage = await preview.newPage();
  await previewPage.goto('https://preview.picture-scholars.pages.dev/', {waitUntil:'networkidle'});
  assert.equal(await previewPage.evaluate(() => typeof window.gtag), 'undefined');
  assert.deepEqual(previewRequests, [], 'preview hostname must not load analytics');
  assert.deepEqual(previewCaptured, [], 'preview hostname must not collect analytics');
  await preview.close();
  const {context:production, captured:prodCaptured} = await makeContext(browser);
  await production.route('https://picturescholars.com/**', async route => {
    const url = new URL(route.request().url());
    const response = await production.request.get(base + url.pathname + url.search);
    await route.fulfill({response});
  });
  const prod = await production.newPage();
  await prod.goto('https://picturescholars.com/');
  await prod.waitForFunction(() => typeof window.gtag === 'function');
  const prodView = await waitForCollection(prod, prodCaptured, 'page_view', '/');
  assert.equal(prodView.get('tid'), expectedGA);
  await clickCoffee(prod, prodCaptured, '[data-coffee="home"]', '/', 'home');
  await visit(prod, 'https://picturescholars.com' + first);
  await visit(prod, 'https://picturescholars.com' + second);
  const prodChapterView = await waitForCollection(prod, prodCaptured, 'page_view', second);
  assert.equal(prodChapterView.get('tid'), expectedGA);
  assert.equal(await gateCount(prod), 0, 'production chapter arrival must stay clear');
  await scrollToFraction(prod, 0.35);
  await prod.locator('.ps-gate[open]').waitFor();
  await clickCoffee(prod, prodCaptured, '.ps-gate-coffee', second, 'note');
  await assertReadingUnlocked(prod);
  console.log('PASS preview quiet; production hostname page_view + real home/note coffee_click events captured/aborted without flag');
  fs.writeFileSync(path.join(qa, 'analytics-production-captured.json'), JSON.stringify(prodCaptured, null, 2));
  await production.close();
}

(async () => {
  await new Promise(resolve => server.listen(0, '127.0.0.1', resolve));
  const base = `http://127.0.0.1:${server.address().port}`;
  const browser = await playwright.chromium.launch();
  try {
    const failures = await layout(browser, base);
    await noJavaScript(browser, base);
    const gateFailures = await gate(browser, base);
    await ga(browser, base);
    assert.deepEqual(failures, [], 'horizontal overflow');
    assert.deepEqual(gateFailures, [], 'built gate behavior');
  }
  finally { await browser.close(); await new Promise(resolve => server.close(resolve)); }
})().catch(error => { console.error(error.stack); process.exitCode=1; });
