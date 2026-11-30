#!/usr/bin/env python3
"""Focused checks for shared ready selection and the kid build's public-script guard."""
import json
from pathlib import Path
import subprocess
import sys
import tempfile
import unittest

import kidlib

HERE = Path(__file__).resolve().parent


class CollectorTests(unittest.TestCase):
    def test_collects_only_ready_chapters_and_keeps_book_identity(self):
        self.assertTrue(callable(getattr(kidlib, 'collect_ready_units', None)),
                        'the shared ready-chapter collector is missing')
        with tempfile.TemporaryDirectory(prefix='.test-collector-', dir=HERE) as tmp:
            root = Path(tmp)
            unit = root / 'grade-4/reading/robin-hood'
            chapter = unit / 'ch01-test'
            chapter.mkdir(parents=True)
            (chapter / 'index.html').write_text(
                '<html><head><title>Chapter 1: Test</title></head><body>'
                '<nav><span class="here" aria-current="page">Chapter 1</span></nav>'
                '</body></html>', encoding='utf-8')
            (chapter / 'data.js').write_text(
                'window.LESSON = {"panels":[{"img":"01-panel.png"}]};', encoding='utf-8')
            (chapter / '01-panel.png').write_bytes(b'fixture')
            (unit / 'unit.json').write_text(json.dumps({
                'unit': 'Robin Hood', 'subject': 'Reading', 'chapters': [
                    {'n': 1, 'slug': 'ch01-test', 'title': 'Test', 'status': 'ready',
                     'cover': '01-panel.png'},
                    {'n': 2, 'slug': 'ch02-draft', 'title': 'Draft', 'status': 'draft'},
                ]}), encoding='utf-8')

            units, problems = kidlib.collect_ready_units(root)

            self.assertEqual(problems, [])
            self.assertEqual(len(units), 1)
            self.assertEqual(units[0]['_rel'], 'grade-4/reading/robin-hood')
            self.assertEqual([c['slug'] for c in units[0]['_ready']], ['ch01-test'])
            self.assertIn('🏹 ROBIN HOOD · Chapter 1', units[0]['_ready'][0]['_html'])
            self.assertIn('<title>Robin Hood · Chapter 1: Test</title>',
                          units[0]['_ready'][0]['_html'])

            (chapter / '01-panel.png').unlink()
            _, problems = kidlib.collect_ready_units(str(root))
            self.assertIn('grade-4/reading/robin-hood/ch01-test: missing image 01-panel.png', problems)


class KidIsolationTests(unittest.TestCase):
    def check(self, root):
        return subprocess.run([sys.executable, str(HERE / 'check-out.py'), str(root)],
                              text=True, capture_output=True)

    def test_rejects_public_gate_and_analytics_in_otherwise_valid_output(self):
        with tempfile.TemporaryDirectory(prefix='.test-kid-isolation-', dir=HERE) as tmp:
            root = Path(tmp)
            chapter = root / 'grade-4/science/waves/ch01-test'
            chapter.mkdir(parents=True)
            (root / 'index.html').write_text('<html><body>School</body></html>', encoding='utf-8')
            page = chapter / 'index.html'
            clean = '<html><head><title>Test</title></head><body>Chapter</body></html>'
            page.write_text(clean, encoding='utf-8')
            data = chapter / 'data.js'
            data.write_text('window.LESSON = {"panels":[]};', encoding='utf-8')
            result = self.check(root)
            self.assertEqual(result.returncode, 0, result.stdout + result.stderr)

            for snippet in (
                '<script src="https://www.googletagmanager.com/gtag/js?id=G-TEST"></script>',
                '<script>function gtag(){dataLayer.push(arguments)}</script>',
                '<script>window.gtag = function () {};</script>',
                '<script src="https://picturescholars.com/gate.js"></script>',
                '<link rel="stylesheet" href="https://picturescholars.com/gate.css">',
            ):
                with self.subTest(snippet=snippet):
                    page.write_text(clean.replace('</head>', snippet + '</head>'), encoding='utf-8')
                    result = self.check(root)
                    self.assertNotEqual(result.returncode, 0, 'checker accepted public script: ' + snippet)

            page.write_text(clean, encoding='utf-8')
            data.write_text('window.LESSON = {"panels":[]}; gtag("config", "G-TEST");', encoding='utf-8')
            result = self.check(root)
            self.assertNotEqual(result.returncode, 0, 'checker accepted analytics in data.js')


if __name__ == '__main__':
    unittest.main()
