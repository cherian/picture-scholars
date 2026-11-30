// The first chapter stays clear. Other chapters show one closable coffee note
// after the bottom of the reader's viewport reaches a third of the document.
(() => {
  const COFFEE = 'https://buymeacoffee.com/'; // site.json supplies the public URL through window.PS
  const here = location.pathname.replace(/index\.html$/, '');
  const forced = new URLSearchParams(location.search).has('gate');
  let isFirst = false;
  let supporter = false;
  try {
    // The preview is not a chapter and must not replace the reader's return link.
    if (here.startsWith('/grade-4/')) localStorage.setItem('ps-last-chapter', here);
    try {
      const saved = JSON.parse(localStorage.getItem('ps-supporter'));
      supporter = saved && Number.isFinite(saved.until) && saved.until > Date.now();
    } catch (e) { /* An invalid or missing supporter record gives no exemption. */ }
    if (!forced) {
      let first = localStorage.getItem('ps-first-chapter');
      if (!first) { localStorage.setItem('ps-first-chapter', here); first = here; }
      isFirst = first === here;
    }
  } catch (e) {
    // With storage blocked, still show the note after scrolling.
    isFirst = false;
    supporter = false;
  }
  if (!forced && (isFirst || supporter)) return;

  let opened = false;
  let scheduled = false;
  const events = ['scroll', 'load', 'pageshow', 'hashchange'];
  function open() {
    opened = true;
    events.forEach(event => removeEventListener(event, schedule));
    const d = document.createElement('dialog');
    d.className = 'ps-gate';
    d.setAttribute('aria-labelledby', 'ps-gate-h');
    d.setAttribute('aria-describedby', 'ps-gate-copy');
    d.innerHTML = '<div class="ps-gate-band"><div class="ps-gate-in">' +
      '<h2 id="ps-gate-h">Every chapter here is free.</h2>' +
      '<p id="ps-gate-copy">I made these comics for my daughter’s Grade 4 books, then shared them for other families to use. The pictures and hosting cost money. If the lessons help your child and you’d like to chip in, you can buy me a coffee.</p>' +
      '<div class="ps-gate-acts"><a class="ps-gate-coffee" target="_blank" rel="noopener">Buy me a coffee</a>' +
      '<button class="ps-gate-keep" type="button" autofocus>Keep reading</button></div>' +
      '<p class="ps-gate-kid">Not a grown-up? Tap Keep reading.</p></div>' +
      '<button class="ps-gate-x" type="button" aria-label="Close"><svg width="20" height="20" viewBox="0 0 20 20" fill="none" stroke="currentColor" stroke-width="2.2" stroke-linecap="round" aria-hidden="true"><path d="M4 4l12 12M16 4L4 16"/></svg></button></div>';
    const coffee = d.querySelector('.ps-gate-coffee');
    coffee.href = (window.PS && window.PS.coffee) || COFFEE;
    coffee.addEventListener('click', () => {
      if (window.gtag) window.gtag('event', 'coffee_click', {placement: 'note'});
      d.close();
    });
    d.querySelectorAll('button').forEach(button => button.addEventListener('click', () => d.close()));
    d.addEventListener('close', () => {
      document.documentElement.classList.remove('ps-gated');
      d.remove();
    }, {once: true});
    document.body.append(d);
    document.documentElement.classList.add('ps-gated');
    d.showModal();
  }
  function check() {
    scheduled = false;
    if (opened) return;
    // Keep the arrival screen clear, including on a short page or tall screen.
    if (forced || (scrollY > 0 && scrollY + innerHeight >= document.documentElement.scrollHeight / 3)) open();
  }
  function schedule() {
    if (opened || scheduled) return;
    scheduled = true;
    requestAnimationFrame(check);
  }
  events.forEach(event => addEventListener(event, schedule, {passive: true}));
  if (document.body) schedule();
  else addEventListener('DOMContentLoaded', schedule, {once: true});
})();
