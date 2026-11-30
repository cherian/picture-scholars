#!/usr/bin/env python3
"""Small real-build fixtures for check-web.py's publishing guards."""
import html
import json
from pathlib import Path
import subprocess
import sys
import tempfile
import unittest


HERE = Path(__file__).resolve().parent
CHECK = HERE / 'check-web.py'
SITE = 'https://picturescholars.com'
UNIT = 'grade-4/science/example-book'
CHAPTERS = [f'{UNIT}/ch01-first', f'{UNIT}/ch02-second']
CONFIG = {'site_url': SITE, 'coffee_url': 'https://buymeacoffee.com/', 'ga_id': 'G-XXXXXXXXXX'}
GUIDE_PAGES = ['make-your-own/index.html', 'make-your-own/setup/index.html', 'make-your-own/first-chapter/index.html', 'make-your-own/contribute/index.html', 'takedown/index.html']
ANALYTICS = '''<script>window.PS={"coffee":"https://buymeacoffee.com/","ga":"G-XXXXXXXXXX"}</script>
<script id="ps-analytics">
if(location.hostname === "picturescholars.com" || new URLSearchParams(location.search).has("ga_debug")) {
var s=document.createElement('script'); s.src='https://www.googletagmanager.com/gtag/js?id='+window.PS.ga;
document.head.appendChild(s); window.dataLayer=[]; window.gtag=function(){dataLayer.push(arguments)};
gtag('js',new Date()); gtag('config',window.PS.ga,{allow_google_signals:false,allow_ad_personalization_signals:false});
}</script>'''


class CheckerTests(unittest.TestCase):
    def setUp(self):
        self.temp = tempfile.TemporaryDirectory(prefix='.test-check-web-', dir=HERE)
        self.addCleanup(self.temp.cleanup)
        self.root = Path(self.temp.name) / 'source'
        self.out = Path(self.temp.name) / 'site'
        self.write(self.root, 'landing/site.json', json.dumps(CONFIG))
        manifest = {'grade': 4, 'subject': 'science', 'unit': 'Example Book', 'chapters': [],
                    'license': {'name': 'CC BY 4.0', 'noticeHtml': 'Example Book is shared under CC BY 4.0.', 'extraHtml': 'Guide excerpts keep their original notice.'}}
        for n, rel in enumerate(CHAPTERS, 1):
            chapter = {'n': n, 'slug': rel.rsplit('/', 1)[1], 'status': 'ready', 'title': f'Chapter {n}', 'cover': 'panel.png'}
            manifest['chapters'].append(chapter)
            data = {'panels': [{'n': 1, 'img': 'panel.png', 'caption': f'A <b>caption</b> for chapter {n}.',
                                'bubbles': [{'who': 'Reader', 'text': f'This is bubble {n}.'}]}]}
            self.write(self.root, rel + '/index.html', '<html><head><title>Chapter</title></head><body></body></html>')
            self.write(self.root, rel + '/data.js', 'window.LESSON = ' + json.dumps(data) + ';')
            self.write(self.root, rel + '/panel.png', b'PNG fixture')
            self.write(self.out, rel + '/data.js', 'window.LESSON = ' + json.dumps(data).replace('panel.png', 'panel.webp') + ';')
            self.write(self.out, rel + '/panel.webp', b'WebP fixture')
            self.write(self.out, rel + '/social.jpg', b'JPG fixture')
            ld = {'@context': 'https://schema.org', '@type': 'LearningResource', 'name': f'Chapter {n}',
                  'educationalLevel': 'Grade 4', 'isAccessibleForFree': True,
                  'isPartOf': {'@type': 'Book', 'name': 'Example Book'}, 'image': SITE + '/' + rel + '/social.jpg'}
            head = (f'<meta name="description" content="Example Book, chapter {n}: its first caption.">'
                    f'<link rel="canonical" href="{SITE}/{rel}/">'
                    f'<meta property="og:image" content="{SITE}/{rel}/social.jpg">'
                    f'<meta property="og:title" content="Example Book, Chapter {n}">'
                    f'<meta name="twitter:image" content="{SITE}/{rel}/social.jpg">'
                    '<link rel="stylesheet" href="/gate.css"><script src="/gate.js" defer></script>'
                    f'<script type="application/ld+json">{json.dumps(ld)}</script>')
            body = (f'<main id="main"><section id="chapter-text"><p>A caption for chapter {n}.</p>'
                    f'<p>Reader: This is bubble {n}.</p></section></main>'
                    '<a href="#p1">Panel 1</a><script src="data.js"></script>'
                    '<script>document.getElementById("chapter-text").remove();</script>')
            self.write(self.out, rel + '/index.html', self.page(body, head, f'Example Book, Chapter {n}'))
        self.write(self.root, UNIT + '/unit.json', json.dumps(manifest))
        chapter_links = ''.join(f'<a href="/{rel}/">Read</a>' for rel in CHAPTERS)
        for rel, body in [('index.html', '<main id="support">Home</main>'),
                          ('chapters/index.html', '<main id="example-book">' + chapter_links + '</main>'),
                          (UNIT + '/index.html', chapter_links),
                          ('privacy/index.html', '<main>Privacy</main>'),
                          ('404.html', '<main>Not found</main>')]:
            if rel in ('index.html', 'chapters/index.html'):
                body = '<header><a href="https://github.com/cherian/picture-scholars">GitHub</a></header>' + body
            self.write(self.out, rel, self.page(body))
        for rel in GUIDE_PAGES:
            self.write(self.out, rel, self.page('<main>Make a chapter<a href="mailto:hello@picturescholars.com">Contact</a></main>'))
        self.write(self.out, 'thanks/index.html', self.page('<main>Thanks</main>', '<meta name="robots" content="noindex">'))
        self.write(self.out, 'gate.js', '/* fixture gate */')
        self.write(self.out, 'gate.css', 'body {color: black}')
        self.write(self.out, '.web-build', 'web build\n')
        self.write(self.out, 'llms.txt', '# Picture Scholars\nExample Book is shared under CC BY 4.0.\nGuide excerpts keep their original notice.\n')
        self.write_sitemap()

    @staticmethod
    def write(base, rel, value):
        path = base / rel
        path.parent.mkdir(parents=True, exist_ok=True)
        if isinstance(value, bytes):
            path.write_bytes(value)
        else:
            path.write_text(value, encoding='utf-8')

    @staticmethod
    def page(body, head=None, title='Picture Scholars'):
        if head is None:
            head = ('<meta name="description" content="A fixture page.">'
                    '<meta property="og:title" content="Picture Scholars">'
                    f'<meta property="og:image" content="{SITE}/{CHAPTERS[0]}/social.jpg">')
        return ('<!doctype html><html><head><title>' + html.escape(title) + '</title>' + head + ANALYTICS +
                '</head><body>' + body + '<footer><a href="/privacy/">Privacy</a>'
                '<a href="https://github.com/cherian/picture-scholars">GitHub</a>'
                '<a href="/make-your-own/">Make your own</a><a href="/takedown/">Content concerns</a>'
                '<p>Example Book is shared under CC BY 4.0.</p><p>Guide excerpts keep their original notice.</p></footer></body></html>')

    def write_sitemap(self, extra=''):
        urls = [SITE + '/', SITE + '/chapters/', SITE + '/privacy/', SITE + '/' + UNIT + '/']
        urls += [SITE + '/' + rel + '/' for rel in CHAPTERS]
        urls += [SITE + '/' + rel.removesuffix('index.html') for rel in GUIDE_PAGES]
        text = '<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">'
        text += ''.join(f'<url><loc>{url}</loc><lastmod>2026-11-23</lastmod></url>' for url in urls)
        self.write(self.out, 'sitemap.xml', text + extra + '</urlset>')

    def replace(self, rel, before, after):
        path = self.out / rel
        text = path.read_text(encoding='utf-8')
        self.assertIn(before, text)
        path.write_text(text.replace(before, after), encoding='utf-8')

    def check(self):
        return subprocess.run([sys.executable, str(CHECK), str(self.out), '--root', str(self.root)],
                              capture_output=True, text=True)

    def assert_rejected(self, expected):
        result = self.check()
        self.assertEqual(result.returncode, 1, result.stdout + result.stderr)
        self.assertIn(expected, result.stdout + result.stderr)

    def test_valid_fixture_with_real_and_dynamic_fragments_passes(self):
        result = self.check()
        self.assertEqual(result.returncode, 0, result.stdout + result.stderr)
        self.assertIn('2 chapters', result.stdout)
        self.assertIn('files', result.stdout)
        self.assertIn('bytes', result.stdout)

    def test_learning_resource_grade_follows_manifest(self):
        path = self.root / UNIT / 'unit.json'
        manifest = json.loads(path.read_text())
        manifest['grade'] = 5
        path.write_text(json.dumps(manifest))
        for rel in CHAPTERS:
            self.replace(rel + '/index.html', '"educationalLevel": "Grade 4"', '"educationalLevel": "Grade 5"')
        result = self.check()
        self.assertEqual(result.returncode, 0, result.stdout + result.stderr)

    def test_github_header_and_chapter_footer_placement_are_required(self):
        self.replace('index.html', '<header><a href="https://github.com/cherian/picture-scholars">GitHub</a></header>', '')
        self.assert_rejected('index.html: missing GitHub header link')
        self.replace(CHAPTERS[0] + '/index.html', '<main id="main">', '<header><a href="https://github.com/cherian/picture-scholars">GitHub</a></header><main id="main">')
        self.assert_rejected('GitHub link must appear only in the chapter footer')
        self.replace(CHAPTERS[1] + '/index.html', '<a href="https://github.com/cherian/picture-scholars">GitHub</a>', '')
        self.assert_rejected('missing GitHub footer link')

    def test_guide_routes_and_takedown_contact_are_required(self):
        (self.out / 'make-your-own/setup/index.html').unlink()
        self.assert_rejected('missing required page: make-your-own/setup/index.html')
        self.replace('takedown/index.html', 'mailto:hello@picturescholars.com', 'mailto:missing@example.org')
        self.assert_rejected('takedown/index.html: missing public contact')

    def test_manifest_license_exclusions_must_reach_shared_credits(self):
        self.replace('index.html', 'Guide excerpts keep their original notice.', '')
        self.assert_rejected('index.html: missing manifest credit for Example Book')
        self.replace('llms.txt', 'Guide excerpts keep their original notice.', '')
        self.assert_rejected('llms.txt: missing manifest credit for Example Book')

    def test_inline_markup_in_credits_preserves_punctuation(self):
        for rel in ['index.html', 'chapters/index.html', 'privacy/index.html', 'thanks/index.html', *GUIDE_PAGES]:
            self.replace(rel, 'CC BY 4.0.', '<a href="https://creativecommons.org/licenses/by/4.0/">CC BY 4.0</a>.')
        result = self.check()
        self.assertEqual(result.returncode, 0, result.stdout + result.stderr)

    def test_broken_links_css_urls_and_fragments_stop_publication(self):
        self.replace('index.html', '<main id="support">', '<img src="/missing.webp"><a href="/chapters/#absent">Bad fragment</a><main id="support">')
        self.write(self.out, 'gate.css', 'body { background: url("/missing-background.webp") }')
        self.assert_rejected('missing.webp')
        self.assert_rejected('missing-background.webp')
        self.assert_rejected('#absent')

    def test_nonexistent_dynamic_panel_fragment_is_rejected(self):
        self.replace(CHAPTERS[0] + '/index.html', 'href="#p1"', 'href="#p999"')
        self.assert_rejected('#p999')

    def test_teacher_link_and_nested_answer_key_are_rejected(self):
        self.replace('index.html', '<main id="support">', '<a href="/teacher.html">Answers</a><main id="support">')
        self.replace(CHAPTERS[0] + '/data.js', '"panels":', '"nested":{"listenFor":"secret"},"panels":')
        self.assert_rejected('teacher.html')
        self.assert_rejected('teacher-only')

    def test_chapter_png_reference_is_rejected_even_when_image_exists(self):
        self.write(self.out, CHAPTERS[0] + '/panel.png', b'PNG fixture')
        self.replace(CHAPTERS[0] + '/data.js', 'panel.webp', 'panel.png')
        self.assert_rejected('PNG')

    def test_library_omission_and_unexpected_chapter_are_rejected(self):
        self.replace('chapters/index.html', f'<a href="/{CHAPTERS[1]}/">Read</a>', '')
        self.assert_rejected('ready chapter')
        self.replace('chapters/index.html', '</main>', '<a href="/grade-4/science/example-book/ch03-draft/">Draft</a></main>')
        self.assert_rejected('unexpected chapter')

    def test_book_page_needs_description_and_social_card(self):
        self.replace(UNIT + '/index.html', '<meta name="description" content="A fixture page.">', '')
        self.replace(UNIT + '/index.html', '<meta property="og:title" content="Picture Scholars">', '')
        self.assert_rejected(UNIT + '/index.html: expected one non-empty meta description')
        self.assert_rejected(UNIT + '/index.html: missing Open Graph')

    def test_missing_llms_txt_is_rejected(self):
        (self.out / 'llms.txt').unlink()
        self.assert_rejected('llms.txt: missing')

    def test_duplicate_description_is_rejected(self):
        self.replace(CHAPTERS[1] + '/index.html', 'chapter 2: its first caption.', 'chapter 1: its first caption.')
        self.assert_rejected('duplicate description')

    def test_chapter_metadata_and_gate_are_required(self):
        self.replace(CHAPTERS[0] + '/index.html', 'LearningResource', 'Article')
        self.replace(CHAPTERS[0] + '/index.html', '<script src="/gate.js" defer></script>', '')
        self.replace(CHAPTERS[0] + '/index.html', f'{SITE}/{CHAPTERS[0]}/"', f'{SITE}/wrong/"')
        self.assert_rejected('LearningResource')
        self.assert_rejected('gate.js')
        self.assert_rejected('canonical')

    def test_every_page_needs_analytics_configuration_and_privacy(self):
        self.replace('404.html', 'id="ps-analytics"', 'id="missing-analytics"')
        self.replace('privacy/index.html', '"ga":"G-XXXXXXXXXX"', '"ga":"wrong"')
        self.replace(UNIT + '/index.html', '<a href="/privacy/">Privacy</a>', '')
        self.assert_rejected('ps-analytics')
        self.assert_rejected('window.PS')
        self.assert_rejected('privacy link')

    def test_crawlable_block_must_contain_caption_and_bubble_inside_main(self):
        self.replace(CHAPTERS[0] + '/index.html', 'A caption for chapter 1.', 'Omitted caption.')
        self.replace(CHAPTERS[1] + '/index.html', '<main id="main"><section', '<main id="main"></main><section')
        self.assert_rejected('crawlable text')
        self.assert_rejected('inside main')

    def test_crawlable_inline_markup_preserves_adjacent_punctuation(self):
        self.replace(CHAPTERS[0] + '/data.js', '<b>caption</b> for', '<b>caption</b>, for')
        self.replace(CHAPTERS[0] + '/index.html', 'A caption for chapter 1.', 'A caption, for chapter 1.')
        result = self.check()
        self.assertEqual(result.returncode, 0, result.stdout + result.stderr)

    def test_gate_reference_must_load_a_script_and_stylesheet(self):
        self.replace(CHAPTERS[0] + '/index.html', '<script src="/gate.js" defer></script>', '<a href="/gate.js">Gate</a>')
        self.replace(CHAPTERS[0] + '/index.html', '<link rel="stylesheet" href="/gate.css">', '<a href="/gate.css">Gate style</a>')
        self.assert_rejected('gate.js')
        self.assert_rejected('gate.css')

    def test_sitemap_must_match_pages_and_have_lastmod(self):
        self.write_sitemap('<url><loc>https://picturescholars.com/thanks/</loc></url>')
        self.replace('sitemap.xml', '<lastmod>2026-11-23</lastmod>', '')
        self.assert_rejected('sitemap')
        self.assert_rejected('lastmod')

    def test_thanks_requires_noindex(self):
        self.replace('thanks/index.html', '<meta name="robots" content="noindex">', '')
        self.assert_rejected('noindex')

    def test_landing_test_script_stops_publication(self):
        self.write(self.out, 'test-gate.cjs', '// test-only script')
        self.assert_rejected('forbidden file: test-gate.cjs')

    def test_oversized_file_stops_publication(self):
        with (self.out / 'too-big.webp').open('wb') as stream:
            stream.truncate(25 * 1024 * 1024 + 1)
        self.assert_rejected('25 MiB')

    def test_local_link_cannot_escape_build(self):
        self.replace('index.html', '<main id="support">', '<a href="../../source/landing/site.json">Outside</a><main id="support">')
        self.assert_rejected('escapes')


if __name__ == '__main__':
    unittest.main()
