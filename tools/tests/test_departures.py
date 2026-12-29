"""The three hubs must agree on the routes the enquiry form can accept."""
import json
import re
import unittest
from html import unescape
from pathlib import Path

SITE = Path(__file__).resolve().parents[2] / 'nashiktourism'
FORM = '/kumbh-mela-2027/plan-my-trip/'


def page(path):
    return (SITE / path.strip('/') / 'index.html').read_text(encoding='utf-8')


class DepartureTests(unittest.TestCase):
    def test_route_links(self):
        form = page(FORM)
        origins = json.loads(unescape(re.search(r'data-origins="([^"]+)"', form)[1]))
        self.assertEqual(set(origins), {'delhi', 'surat', 'indore', 'ahmedabad', 'bengaluru', 'hyderabad'})
        self.assertIn('name="quote_for"', form)
        self.assertIn('No accommodation needed', form)
        for path, dest in [
            ('kumbh-mela-2027', FORM),
            ('hi/kumbh-mela-2027', '/hi/kumbh-mela-mein-rehne-ki-vyavastha/'),
            ('mr/kumbhmela-2027', '/mr/kumbhmela-nivas-vyavastha/'),
        ]:
            hub = page(path)
            target = page(dest)
            self.assertIn('id="trip-enquiry"', target)
            self.assertIn('/trip-origin.js', target)
            self.assertIn('href="#from-your-city"', hub)
            for key in origins:
                with self.subTest(path=path, origin=key):
                    self.assertEqual(hub.count(f'id="from-{key}"'), 1)
                    card = hub.split(f'id="from-{key}"')[1].split('</details>')[0]
                    self.assertIn(f'href="{dest}?origin={key}#trip-enquiry"', card)
                    self.assertIn('₹', card)
                    if dest == FORM:
                        self.assertIn('www.redbus.in/bus-tickets/', card)
                    else:
                        self.assertIn(f'/kumbh-mela-2027/#from-{key}', card)
