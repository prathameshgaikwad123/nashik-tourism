"""The site loads its own font and nothing from Google Fonts, and every page carries the brand theme-color.

The page checks read the BUILT pages (run `python3 tools/build-all.py` first, as CI does). The painted map (paths.STANDALONE)
is a separate app with its own fonts and colours; /embed/ cards carry no site stylesheet, so they need no preload or theme-color."""
import importlib.util
import json
import os
import re
import sys
import unittest

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
import themefonts  # noqa: E402
from nt import pagekit  # noqa: E402
from nt.paths import ROOT, STANDALONE, TOOLS  # noqa: E402

GOOGLE_FONTS = re.compile(r"fonts\.(?:googleapis|gstatic)\.com")


def load(name):
    spec = importlib.util.spec_from_file_location(name.replace("-", "_"), os.path.join(TOOLS, name + ".py"))
    m = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(m)
    return m


CHROME = load("apply-chrome")


def pages():
    """(site path, html) of every page except the standalone ones and the developer reference."""
    for folder, _dirs, files in os.walk(ROOT):
        for name in sorted(files):
            path = CHROME.page_path(os.path.join(folder, name))
            if name.endswith(".html") and name not in CHROME.SKIP and path not in STANDALONE:
                with open(os.path.join(folder, name), encoding="utf-8") as fh:
                    yield path, fh.read()


class BuiltPages(unittest.TestCase):
    def test_no_page_loads_google_fonts(self):
        seen = 0
        for path, html in pages():
            seen += 1
            self.assertIsNone(GOOGLE_FONTS.search(html), path)
        self.assertGreater(seen, 50)

    def test_no_stylesheet_or_script_loads_google_fonts(self):
        standalone = tuple(os.path.join(ROOT, p.strip("/")) for p in STANDALONE)
        for folder, _dirs, files in os.walk(ROOT):
            if folder.startswith(standalone):
                continue
            for name in files:
                if name.endswith((".css", ".js")):
                    with open(os.path.join(folder, name), encoding="utf-8") as fh:
                        self.assertIsNone(GOOGLE_FONTS.search(fh.read()), os.path.join(folder, name))

    def test_every_page_preloads_its_font_once_and_sets_the_theme_colour(self):
        for path, html in pages():
            if path.startswith("/embed/"):
                continue
            head = html[:html.index("</head>")]
            lang = re.search(r'<html lang="([a-z]+)', html).group(1)
            self.assertEqual(re.findall(r'<link rel="preload" as="font"[^>]*>', head), pagekit.font_preloads(lang), path)
            self.assertLess(head.index(pagekit.FONT_PRELOAD), re.search(r'href="[^"]*style\.css\?v=' if path != "/" else r'<style data-from="/style\.css\?v=', head).start(), path)
            self.assertEqual(re.findall(r'<meta name="theme-color" content="([^"]*)"', head), ["#4D1E57"], path)

    def test_theme_colour_is_the_brand_colour_everywhere(self):
        self.assertEqual(re.search(r"--primary:\s*([^;]+);", themefonts.stylesheet()).group(1), pagekit.THEME_COLOR)
        with open(os.path.join(ROOT, "site.webmanifest"), encoding="utf-8") as fh:
            self.assertEqual(json.load(fh)["theme_color"], pagekit.THEME_COLOR)

    def test_every_preloaded_font_exists_and_is_declared(self):
        declared = {url for _family, url, _cover in themefonts.faces(themefonts.stylesheet())}
        for tag in pagekit.font_preloads("mr"):
            href = re.search(r'href="([^"]+)"', tag).group(1)
            themefonts.assert_font_file(self, href)
            self.assertIn(href, declared)


class HeadNormaliser(unittest.TestCase):
    """tools/apply-chrome.py keeps hand-written heads in step."""
    OLD = """<!DOCTYPE html>
<html lang="%s">
<head>
  <title>T</title>
  <meta name="theme-color" content="#2D1B69" />

  <link rel="preconnect" href="https://fonts.googleapis.com" />
  <link rel="preconnect" href="https://fonts.gstatic.com" crossorigin />
  <link rel="preconnect" href="https://res.cloudinary.com" />
  <link rel="stylesheet" href="https://fonts.googleapis.com/css2?family=Lato&display=swap" media="print" onload="this.media='all'" />
  <noscript><link rel="stylesheet" href="https://fonts.googleapis.com/css2?family=Lato&display=swap" /></noscript>
  <link rel="stylesheet" href="/style.css" />
</head>
<body>fonts.googleapis.com is mentioned here</body>
</html>
"""

    def test_old_head_is_converted_and_the_rest_is_untouched(self):
        for lang in ("en", "mr", "hi"):
            out = CHROME.normalise_head(self.OLD % lang)
            tags = "".join("  %s\n" % t for t in pagekit.font_preloads(lang))
            self.assertEqual(out, """<!DOCTYPE html>
<html lang="%s">
<head>
  <title>T</title>
  <meta name="theme-color" content="#4D1E57" />

  <link rel="preconnect" href="https://res.cloudinary.com" />
%s  <link rel="stylesheet" href="/style.css" />
</head>
<body>fonts.googleapis.com is mentioned here</body>
</html>
""" % (lang, tags))
            self.assertEqual(CHROME.normalise_head(out), out, "must be idempotent")

    def test_tags_go_before_a_relative_stylesheet_link(self):
        """Two guides link ../../style.css; appending at the end of the head instead moved the tags on every other build."""
        out = CHROME.normalise_head('<html lang="en"><head>\n  <link rel="stylesheet" href="../../style.css" />\n</head>')
        self.assertLess(out.index(pagekit.FONT_PRELOAD), out.index("../../style.css"))

    def test_missing_theme_colour_is_added_and_duplicate_preloads_collapse(self):
        out = CHROME.normalise_head('<html lang="en"><head>\n  %s\n  %s\n</head>' % (pagekit.FONT_PRELOAD, pagekit.FONT_PRELOAD))
        self.assertEqual(out.count(pagekit.FONT_PRELOAD), 1)
        self.assertEqual(out.count(pagekit.THEME_META), 1)
        self.assertEqual(CHROME.normalise_head(out), out)

    def test_a_pagekit_head_is_left_alone(self):
        for lang in ("en", "mr", "hi"):
            html = pagekit.render("/x/", "T", "D", "<h1>T</h1>", lang=lang)
            self.assertEqual(CHROME.normalise_head(html), html)


if __name__ == "__main__":
    unittest.main()
