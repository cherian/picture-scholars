#!/usr/bin/env python3
"""Public-build integration tests. All generated fixtures stay inside publish/."""
import json
import os
import re
from pathlib import Path
import shutil
import subprocess
import sys
import tempfile
import unittest
from PIL import Image

HERE = Path(__file__).resolve().parent
SKILL = Path(os.environ.get('LESSON_COMIC_SKILL', Path.home() / '.claude/skills/lesson-comic')).expanduser()
UNIT = 'grade-4/science/investigating-waves'


def fixture(root):
    landing = root / 'landing'
    landing.mkdir(parents=True)
    (landing / 'assets').mkdir()
    Image.new('RGB', (64, 40), 'navy').save(landing / 'assets/book.png')
    (landing / 'site.json').write_text(json.dumps(dict(site_url='https://picturescholars.com',
        coffee_url='https://buymeacoffee.com/example', ga_id='G-XXXXXXXXXX')))
    head = '<!doctype html><html lang="en"><head><title>Fixture</title><link rel="stylesheet" href="landing.css"></head><body>'
    head += '<header><a href="https://github.com/cherian/picture-scholars">GitHub</a><a href="/make-your-own/">Make your own</a></header>'
    foot = '<footer><!-- UNIT_CREDITS --><a href="/takedown/">Content concerns</a><a href="privacy.html">Privacy</a></footer></body></html>'
    (landing / 'index.html').write_text(head + '<main id="support"><h1><span data-count="chapters">69</span> chapters</h1><span data-count="investigating-waves">6</span><a href="library.html">Read</a><a href="https://buymeacoffee.com/" data-coffee="home">Coffee</a><img src="assets/book.png"></main>' + foot)
    (landing / 'library.html').write_text(head + '<main id="main"><span data-count="chapters">69</span><nav class="jump"><a href="#investigating-waves">Waves</a></nav><section class="shelfbook" id="investigating-waves"><div class="cover"><img src="assets/book.png"><span class="cm">Science · <span data-count="investigating-waves">6</span> chapters</span></div><div class="chapters"><h2 id="h-investigating-waves">Investigating Waves</h2><p class="fine">Science</p><ol><li>stale chapter</li></ol></div></section></main>' + foot)
    for name in ('privacy', 'thanks'):
        (landing / (name + '.html')).write_text(head + '<main><a href="index.html#support">Support</a></main>' + foot)
    for route in ('make-your-own', 'make-your-own/setup', 'make-your-own/first-chapter', 'make-your-own/contribute', 'takedown'):
        page = landing / route / 'index.html'
        page.parent.mkdir(parents=True, exist_ok=True)
        page.write_text(head.replace('href="landing.css"', 'href="/landing.css"') +
                        '<main><h1>Make a chapter</h1><a href="mailto:hello@picturescholars.com">Contact</a></main>' +
                        foot.replace('href="privacy.html"', 'href="/privacy/"'))
    (landing / 'landing.css').write_text('body{background:url(assets/book.png)}')
    (landing / 'landing.js').write_text('/* fixture */')
    (landing / 'gate.js').write_text('/* contract fixture */')
    (landing / 'gate.css').write_text('/* contract fixture */')
    unit = root / UNIT
    unit.mkdir(parents=True)
    chapters = [dict(n=1, slug='ch01-water', title='Water Waves', cover='cover.svg', status='ready')]
    (unit / 'unit.json').write_text(json.dumps(dict(grade=4, subject='science', unit='Investigating Waves', series='Core Knowledge Science', chapters=chapters, license=dict(noticeHtml='Fixture license'))))
    (unit / 'index.html').write_text(head.replace('href="landing.css"', 'href="/landing.css"') + '<nav><a href="../../../index.html#science">My School</a></nav><main><div class="cards"><a href="ch01-water/index.html"><img src="ch01-water/cover.svg">Water Waves</a></div><h2 class="s">For the grown-up</h2><div class="unit"><div class="grownup"><b>Quiz page</b><a href="teacher.html">Quiz</a></div></div></main></body></html>')
    chapter = unit / 'ch01-water'
    chapter.mkdir()
    # Source template rendering is deliberately small, but appends like the real lesson.
    (chapter / 'index.html').write_text('<!doctype html><html><head><title>Old title</title></head><body><nav><a href="../../../../index.html">My School</a><a href="../index.html">Book</a></nav><main id="main"></main><footer><a href="../../../../landing/index.html#support">Coffee</a></footer><script src="data.js"></script><script>for(const p of window.LESSON.panels){const s=document.createElement("section");s.className="panel";s.innerHTML=p.caption;document.getElementById("main").append(s);}</script></body></html>')
    data = dict(meta={}, panels=[dict(n=1, img='panel.png', caption='A <b>wave</b> carries energy across still water.', bubbles=[dict(who='Mia', text='Watch the ripples spread!')])], probes=[dict(listenFor='teacher secret')])
    (chapter / 'data.js').write_text('window.LESSON = ' + json.dumps(data) + ';')
    (chapter / 'cover.svg').write_text('<svg xmlns="http://www.w3.org/2000/svg" width="100" height="60"><rect width="100" height="60" fill="blue"/></svg>')
    Image.new('RGB', (1376, 768), 'teal').save(chapter / 'panel.png')
    (chapter / 'teacher.html').write_text('private')
    return chapter


class WebBuildTests(unittest.TestCase):
    def setUp(self):
        self.tmp = tempfile.TemporaryDirectory(prefix='.test-web-', dir=HERE)
        self.root = Path(self.tmp.name)
        self.chapter = fixture(self.root)
        self.out = self.root / 'output'
        self.cache = self.root / 'cache'

    def tearDown(self):
        self.tmp.cleanup()

    def build(self, expected=0, out=None):
        result = subprocess.run([sys.executable, str(HERE / 'build-web.py'), '--root', str(self.root), '--out', str(out or self.out), '--cache', str(self.cache)], text=True, capture_output=True)
        self.assertEqual(result.returncode, expected, result.stdout + result.stderr)
        return result

    def test_public_output_and_cache_and_added_chapter(self):
        self.build()
        built = self.out / UNIT / 'ch01-water'
        page = (built / 'index.html').read_text()
        self.assertIn('Investigating Waves, Chapter 1: Water Waves', page)
        self.assertIn('id="chapter-text"', page)
        self.assertIn('Watch the ripples spread!', page)
        self.assertIn('/chapters/#investigating-waves', page)
        self.assertIn('href="/#support"', page)
        self.assertIn('src="/gate.js"', page)
        self.assertNotIn('probes', (built / 'data.js').read_text())
        self.assertIn('panel.webp', (built / 'data.js').read_text())
        self.assertFalse((built / 'panel.png').exists())
        self.assertFalse((built / 'teacher.html').exists())
        with Image.open(built / 'social.jpg') as social_image:
            self.assertEqual(social_image.size, (1200, 630))
        self.assertNotIn('teacher.html', (self.out / UNIT / 'index.html').read_text())
        home = (self.out / 'index.html').read_text()
        self.assertIn('data-count="chapters">1</span>', home)
        self.assertIn('https://buymeacoffee.com/example', home)
        self.assertIn('src="/assets/book.webp"', home)
        self.assertIn('url(/assets/book.webp)', (self.out / 'landing.css').read_text())
        sitemap = (self.out / 'sitemap.xml').read_text()
        self.assertIn('/privacy/', sitemap)
        self.assertNotIn('/thanks/', sitemap)
        self.assertIn('noindex', (self.out / 'thanks/index.html').read_text())
        before = {p.name: p.stat().st_mtime_ns for p in self.cache.glob('*.webp')}
        self.build()
        self.assertEqual(before, {p.name: p.stat().st_mtime_ns for p in self.cache.glob('*.webp')})
        unit = self.chapter.parent
        second = unit / 'ch02-more-waves'
        shutil.copytree(self.chapter, second)
        manifest = json.loads((unit / 'unit.json').read_text())
        manifest['chapters'].append(dict(n=2, slug=second.name, title='More Waves', cover='panel.png', status='ready'))
        (unit / 'unit.json').write_text(json.dumps(manifest))
        generator = SKILL / 'tools/build-index.py'
        self.assertTrue(generator.is_file(), 'approved ready-workflow unit generator unavailable')
        result = subprocess.run([sys.executable, str(generator), str(self.root)], capture_output=True, text=True)
        self.assertEqual(result.returncode, 0, result.stdout + result.stderr)
        self.build()
        route = '/' + UNIT + '/ch02-more-waves/'
        self.assertIn(route, (self.out / 'chapters/index.html').read_text())
        self.assertIn(route, (self.out / UNIT / 'index.html').read_text())
        self.assertIn(route, (self.out / 'sitemap.xml').read_text())
        self.assertIn('data-count="chapters">2</span>', (self.out / 'index.html').read_text())

    def test_landing_plates_fit_two_times_display_width_without_resizing_chapters(self):
        plates = self.root / 'landing/assets/plates'
        plates.mkdir()
        Image.new('RGB', (756, 846), 'maroon').save(plates / 'book-waves.png')
        self.build()
        with Image.open(self.out / 'assets/plates/book-waves.webp') as plate:
            self.assertEqual(plate.size, (504, 564))
        with Image.open(self.out / UNIT / 'ch01-water/panel.webp') as panel:
            self.assertEqual(panel.size, (1376, 768))

    def test_landing_page_styles_publish_without_test_or_preview_assets(self):
        landing = self.root / 'landing'
        (landing / 'pages.css').write_text('.page-copy { color: navy; }')
        (landing / 'test-gate.cjs').write_text('throw new Error("test only");')
        (landing / 'gate-preview.html').write_text('<p>Preview only</p>')
        self.build()
        self.assertEqual((self.out / 'pages.css').read_text(), '.page-copy { color: navy; }')
        self.assertFalse((self.out / 'test-gate.cjs').exists())
        self.assertFalse((self.out / 'gate-preview.html').exists())

    def test_svg_cover_uses_accepted_webp_panel_for_social_card(self):
        with Image.open(self.chapter / 'panel.png') as panel:
            panel.save(self.chapter / 'panel.webp')
        (self.chapter / 'panel.png').unlink()
        data = self.chapter / 'data.js'
        data.write_text(data.read_text().replace('panel.png', 'panel.webp'))
        self.build()
        with Image.open(self.out / UNIT / 'ch01-water/social.jpg') as card:
            self.assertEqual(card.size, (1200, 630))

    def test_grade_and_source_license_follow_manifest_through_build_and_check(self):
        # A contributed book must not inherit another book's grade or license.
        (self.root / 'grade-4').rename(self.root / 'grade-5')
        rel = 'grade-5/science/investigating-waves'
        manifest_path = self.root / rel / 'unit.json'
        manifest = json.loads(manifest_path.read_text())
        manifest.update(grade=5, publisher='Example Learning Press', license={
            'name': 'CC BY 4.0', 'url': 'https://creativecommons.org/licenses/by/4.0/',
            'noticeHtml': 'Adapted from an Example Learning Press book under CC BY 4.0.',
            'extraHtml': 'The accompanying guide keeps its original publisher notice.'})
        manifest_path.write_text(json.dumps(manifest))
        self.build()
        chapter = (self.out / rel / 'ch01-water/index.html').read_text()
        metadata = [json.loads(value) for value in re.findall(r'<script type="application/ld\+json">(.*?)</script>', chapter)]
        self.assertEqual(next(value['educationalLevel'] for value in metadata if value.get('@type') == 'LearningResource'), 'Grade 5')
        self.assertNotIn('Grade 4', chapter)
        self.assertIn('Grade 5 science book', (self.out / rel / 'index.html').read_text())
        for route in ('index.html', 'chapters/index.html', 'make-your-own/index.html'):
            page = (self.out / route).read_text()
            self.assertIn('Example Learning Press', page)
            self.assertIn('CC BY 4.0', page)
            self.assertIn('guide keeps its original publisher notice', page)
            self.assertNotIn('CC BY-NC-SA', page)
        llms = (self.out / 'llms.txt').read_text()
        self.assertIn('Grade 5 science', llms)
        self.assertIn('Example Learning Press', llms)
        self.assertIn('CC BY 4.0', llms)
        self.assertNotIn('Grade 4', llms)
        self.assertNotIn('CC BY-NC-SA', llms)
        result = subprocess.run([sys.executable, str(HERE / 'check-web.py'), str(self.out), '--root', str(self.root)], capture_output=True, text=True)
        self.assertEqual(result.returncode, 0, result.stdout + result.stderr)

    def test_maker_pages_publish_with_sitemap_and_chapter_footer_link(self):
        self.build()
        for route in ('make-your-own', 'make-your-own/setup', 'make-your-own/first-chapter', 'make-your-own/contribute', 'takedown'):
            self.assertTrue((self.out / route / 'index.html').is_file(), route)
            self.assertIn('https://picturescholars.com/' + route + '/', (self.out / 'sitemap.xml').read_text())
        page = (self.out / UNIT / 'ch01-water/index.html').read_text()
        self.assertEqual(page.count('https://github.com/cherian/picture-scholars'), 1)
        footer = page.split('<footer', 1)[1].split('</footer>', 1)[0]
        self.assertIn('https://github.com/cherian/picture-scholars', footer)
        row = re.search(r'<nav\b[^>]*aria-label="Site"[^>]*>(.*?)</nav>', footer, re.S)
        self.assertIsNotNone(row, 'chapter site links must share one footer navigation row')
        self.assertEqual(re.findall(r'<a href="([^"]+)">([^<]+)</a>', row[1]), [
            ('/make-your-own/', 'Make your own'),
            ('https://github.com/cherian/picture-scholars', 'GitHub'),
            ('/takedown/', 'Report a concern'),
            ('/privacy/', 'Privacy'),
        ])
        self.assertEqual(footer.count('href="/privacy/"'), 1, 'Privacy must not get a separate footer row')

    def test_missing_source_does_not_wipe_previous_output(self):
        self.out.mkdir()
        (self.out / '.web-build').write_text('web build\n')
        (self.out / 'keep.txt').write_text('previous build')
        (self.chapter / 'panel.png').unlink()
        self.build(expected=1)
        self.assertEqual((self.out / 'keep.txt').read_text(), 'previous build')

    def test_refuses_unmarked_output_and_source_or_symlink_wipe(self):
        self.out.mkdir()
        (self.out / 'keep.txt').write_text('not ours')
        self.build(expected=1)
        self.assertTrue((self.out / 'keep.txt').exists())
        self.build(expected=1, out=self.root)
        self.assertTrue((self.chapter / 'data.js').is_file())
        link = self.root / 'alias'
        link.symlink_to(self.chapter, target_is_directory=True)
        self.build(expected=1, out=link)
        self.assertTrue((self.chapter / 'data.js').is_file())


if __name__ == '__main__':
    unittest.main()
