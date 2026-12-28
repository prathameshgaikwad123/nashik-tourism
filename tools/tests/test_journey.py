"""Check the generated planning pages, including their translated shortcuts."""
import re
import sys
import unittest
from pathlib import Path

TOOLS = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(TOOLS))
from nt import journey  # noqa: E402

ROOT = TOOLS.parent / 'nashiktourism'


def page(path):
    return (ROOT / path.strip('/') / 'index.html').read_text(encoding='utf-8')


class Journey(unittest.TestCase):
    def test_shortcuts_resolve_and_rebuilding_does_not_duplicate_content(self):
        for path, links in journey.LINKS.items():
            with self.subTest(path=path):
                html = page(path)
                self.assertEqual(html.count('<link rel="stylesheet" href="/godavari/journey.css?v='), 1)
                self.assertEqual(html.count('class="river-links"'), 1)
                self.assertEqual(journey.apply(html, path), html)
                for href, _ in links:
                    target, _, section = href.partition('#')
                    dest = page(target or path)
                    if section:
                        self.assertIn('id="%s"' % section, dest)

    def test_local_calendars_match_english(self):
        def calendar(path, marker):
            body = page(path).split(marker, 1)[1].split('</ol>', 1)[0]
            return re.findall(r'<time datetime="([^"]+)"', body)
        expected = calendar('/kumbh-mela-2027/', 'class="bath-days"')
        for path in (journey.HI, journey.MR):
            self.assertEqual(calendar(path, 'class="river-days"'), expected)
