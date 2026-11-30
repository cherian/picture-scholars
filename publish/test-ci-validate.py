#!/usr/bin/env python3
"""Static content checks must reject payloads before any JavaScript runs."""
import json
from pathlib import Path
import subprocess
import sys
import tempfile
import unittest

HERE = Path(__file__).resolve().parent
CHECK = HERE / 'ci_validate.py'


class ContentSafetyTests(unittest.TestCase):
    def setUp(self):
        self.temp = tempfile.TemporaryDirectory(prefix='.ci-test-', dir=HERE)
        self.addCleanup(self.temp.cleanup)
        self.root = Path(self.temp.name)
        self.unit = self.root / 'grade-5/science/example'
        self.chapter = self.unit / 'ch01-first'
        self.chapter.mkdir(parents=True)
        self.manifest = {
            'grade': 5, 'subject': 'science', 'unit': 'Example', 'source': 'Example book',
            'license': {'name': 'CC BY 4.0', 'url': 'https://creativecommons.org/licenses/by/4.0/'},
            'chapters': [{'n': 1, 'slug': 'ch01-first', 'status': 'ready', 'title': 'First'}],
        }
        self.lesson = {'meta': {'creditExtra': 'Words &rsquo; <b>matter</b>.'}, 'panels': [{'n': 1, 'img': 'panel.svg', 'book': 'A book.'}]}
        self.write_content()
        self.svg('<svg xmlns="http://www.w3.org/2000/svg"><path d="M0 0"/><text>One</text></svg>')

    def write_content(self):
        (self.unit / 'unit.json').write_text(json.dumps(self.manifest))
        (self.chapter / 'data.js').write_text('window.LESSON = ' + json.dumps(self.lesson) + ';\n')

    def svg(self, value):
        (self.chapter / 'panel.svg').write_text(value)

    def check(self, ok, message=''):
        result = subprocess.run([sys.executable, str(CHECK), str(self.root)], capture_output=True, text=True)
        output = result.stdout + result.stderr
        self.assertEqual(result.returncode == 0, ok, output)
        if message:
            self.assertIn(message, output)

    def test_safe_content_and_entities_pass(self):
        self.check(True)

    def test_script_in_credit_extra_fails(self):
        self.lesson['meta']['creditExtra'] = '<script>alert(1)</script>'
        self.write_content()
        self.check(False, 'script')

    def test_encoded_javascript_link_fails(self):
        self.lesson['meta']['creditExtra'] = '<a href="java&#x73;cript:alert(1)">go</a>'
        self.write_content()
        self.check(False, 'URL')

    def test_unfinished_tag_fails(self):
        self.lesson['meta']['creditExtra'] = '<svg onload=alert(1)'
        self.write_content()
        self.check(False, 'unfinished')

    def test_attribute_injection_fails(self):
        self.lesson['meta']['creditExtra'] = '<span class="x" onfocus="alert(1)">hi</span>'
        self.write_content()
        self.check(False, 'attribute')

    def test_parser_recovery_is_not_accepted(self):
        self.lesson['meta']['creditExtra'] = '<b broken=>hi</b>'
        self.write_content()
        self.check(False, 'attribute')

    def test_noncanonical_reserialization_fails(self):
        self.lesson['meta']['creditExtra'] = '<B>hi</B>'
        self.write_content()
        self.check(False, 're-serialization')

    def test_map_title_and_pin_label_are_checked(self):
        work = self.unit / 'work/ch01'
        work.mkdir(parents=True)
        for value in ({'map': {'title': '<img src=x onerror=alert(1)>'}},
                      {'map': {'pins': [{'label': '<iframe src="https://example.test">'}]}}):
            with self.subTest(value=value):
                (work / 'maps.pins.json').write_text(json.dumps(value))
                self.check(False, 'maps.pins.json')

    def test_unit_strings_are_checked(self):
        self.manifest['license']['noticeHtml'] = '<img src=x onerror=alert(1)>'
        self.write_content()
        self.check(False, 'unit.json')

    def test_executable_javascript_and_comments_are_rejected(self):
        for text in ('window.LESSON = {"panels": []}; process.exit(0);',
                     '/* leading comment */ window.LESSON = {"panels": []};',
                     'window.LESSON = (() => ({"panels": []}))();'):
            with self.subTest(text=text):
                (self.chapter / 'data.js').write_text(text)
                self.check(False, 'strict JSON')

    def test_duplicate_json_keys_are_rejected(self):
        (self.chapter / 'data.js').write_text('window.LESSON = {"panels":[],"panels":[]};')
        self.check(False, 'duplicate')

    def test_non_object_lesson_fails_shape_check(self):
        (self.chapter / 'data.js').write_text('window.LESSON = [];')
        self.check(False, 'object')

    def test_namespaced_script_and_event_handler_fail(self):
        for element in ('<s:script xmlns:s="http://www.w3.org/2000/svg">alert(1)</s:script>',
                        '<path d="M0 0" onload="alert(1)"/>'):
            with self.subTest(element=element):
                self.svg('<svg xmlns="http://www.w3.org/2000/svg">' + element + '</svg>')
                self.check(False, 'SVG')

    def test_uppercase_svg_extension_cannot_hide_script(self):
        self.svg('<svg xmlns="http://www.w3.org/2000/svg"><script>alert(1)</script></svg>')
        (self.chapter / 'panel.svg').rename(self.chapter / 'panel.SVG')
        self.lesson['panels'][0]['img'] = 'panel.SVG'
        self.write_content()
        self.check(False, 'SVG element')

    def test_unit_named_work_does_not_skip_published_svgs(self):
        self.svg('<svg xmlns="http://www.w3.org/2000/svg"><script>alert(1)</script></svg>')
        self.unit.rename(self.unit.with_name('work'))
        self.check(False, 'SVG element')

    def test_svg_external_links_fail_but_embedded_images_pass(self):
        self.svg('<svg xmlns="http://www.w3.org/2000/svg"><image href="https://example.test/a.png"/></svg>')
        self.check(False, 'SVG link')
        for href in ('#shape', 'data:image/png;base64,aGVsbG8=', 'data:image/webp;base64,aGVsbG8='):
            with self.subTest(href=href):
                self.svg('<svg xmlns="http://www.w3.org/2000/svg"><image href="' + href + '"/></svg>')
                self.check(True)

    def test_svg_css_urls_and_xml_entities_fail(self):
        for content in ('<style>.x{fill:url(https://example.test/a)}</style>',
                        '<style>@import "https://example.test/a";</style>',
                        '<path style="fill:u\\72l(https://example.test/a)"/>'):
            with self.subTest(content=content):
                self.svg('<svg xmlns="http://www.w3.org/2000/svg">' + content + '</svg>')
                self.check(False, 'SVG')
        self.svg('<!DOCTYPE svg [<!ENTITY x "hello">]><svg xmlns="http://www.w3.org/2000/svg"><text>&x;</text></svg>')
        self.check(False, 'declaration')

    def test_existing_diagram_motion_css_passes(self):
        self.svg('<svg xmlns="http://www.w3.org/2000/svg"><style>@keyframes flow{to{offset-distance:100%}}.x{offset-path:path("M0 0L10 10");--L:20;stroke-dashoffset:var(--L)}</style><path d="M0 0"/></svg>')
        self.check(True)

    def test_symlinked_content_is_rejected(self):
        target = self.chapter / 'panel.svg'
        target.unlink()
        target.symlink_to(self.unit / 'unit.json')
        self.check(False, 'symlink')


if __name__ == '__main__':
    unittest.main()
