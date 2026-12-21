import json
import unittest
from pathlib import Path

BASE = Path(__file__).resolve().parents[2]
SITE = BASE / 'nashiktourism'


class VisitorQuestions(unittest.TestCase):
    def test_directory_matches_released_answers(self):
        bank = json.loads((BASE / 'data/visitor-questions.json').read_text(encoding='utf-8'))
        hub = (SITE / 'questions/index.html').read_text(encoding='utf-8')
        self.assertEqual(len({q['id'] for q in bank['records']}), 600)
        self.assertEqual(len(bank['topics']), 60)
        self.assertEqual(sum(q['benchmark'] for q in bank['records']), 52)
        for q in bank['records']:
            key = 'ask-' + q['id'].lower()
            link = 'href="' + q['page'] + '#' + key + '"'
            if q['review'] == 'After event':
                self.assertIsNone(q['answer'])
                self.assertNotIn(link, hub)
                continue
            self.assertTrue(q['answer'].strip())
            self.assertEqual(hub.count(link), 1, key)
            page = SITE / q['page'].strip('/') / 'index.html'
            self.assertEqual(page.read_text(encoding='utf-8').count('id="' + key + '"'), 1, key)
