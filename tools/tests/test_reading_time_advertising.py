"""Advertising chrome must not inflate article reading-time estimates."""
import importlib.util
import os
import sys
import tempfile
import unittest
from unittest.mock import patch

TOOLS = os.path.normpath(os.path.join(os.path.dirname(__file__), ".."))
sys.path.insert(0, TOOLS)
import posts

spec = importlib.util.spec_from_file_location("home_guides", os.path.join(TOOLS, "build-home-guides.py"))
home_guides = importlib.util.module_from_spec(spec)
spec.loader.exec_module(home_guides)


class ReadingTimeAdvertising(unittest.TestCase):
    def test_new_advertising_links_do_not_change_reading_time(self):
        # 325 words is just below the 330-word boundary for two minutes.
        article = "<main>" + "word " * 325 + "</main>"
        links = ('<header><a class="ks-advertise" href="/advertise/">Advertise with us</a>'
                 '<a class="mm-tile mm-advertise" href="/advertise/" aria-current="page">'
                 '<span>Advertise with us</span><span>Advertising &amp; brand partnerships</span>'
                 '<span>&rarr;</span></a></header>')
        with tempfile.TemporaryDirectory() as root:
            folder = os.path.join(root, "blog", "fixture")
            os.makedirs(folder)
            path = os.path.join(folder, "index.html")
            for module in (posts, home_guides):
                with self.subTest(module=module.__name__), patch.object(module, "ROOT", root):
                    with open(path, "w", encoding="utf-8") as fh:
                        fh.write(article)
                    self.assertEqual(module.reading_time("fixture"), 1)
                    with open(path, "w", encoding="utf-8") as fh:
                        fh.write(links + article)
                    self.assertEqual(module.reading_time("fixture"), 1)
