"""Browsers may keep a file only as long as it cannot go stale: a year for stylesheets and scripts, whose address changes with their content."""
import hashlib
import importlib
import os
import re
import sys
import unittest
from unittest import mock

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(HERE, ".."))
ROOT = os.path.normpath(os.path.join(HERE, "..", "..", "nashiktourism"))
VA = importlib.import_module("version-assets")
import indexnow  # noqa: E402


def read(rel):
    with open(os.path.join(ROOT, rel), encoding="utf-8") as fh:
        return fh.read()


def rules():
    """{path pattern: Cache-Control} from _headers"""
    out, path = {}, None
    for line in read("_headers").splitlines():
        if line and not line.startswith((" ", "#")):
            path = line
        m = re.match(r"\s+Cache-Control: (.+)", line)
        if m:
            out[path] = m.group(1)
    return out


class Versions(unittest.TestCase):
    def test_every_reference_carries_the_hash_of_the_file(self):
        n = 0
        for page in VA.pages():
            with open(page, encoding="utf-8") as fh:
                html = fh.read()
            for ref, version in re.findall(r'<(?:link|script)\b[^>]*?\s(?:href|src)="([^"?:]+\.(?:css|js))(\?[^"]*)?"', html):
                path = VA.asset_path(page, ref)
                with open(os.path.join(ROOT, path.lstrip("/")), "rb") as fh:
                    self.assertEqual(version, "?v=" + hashlib.sha256(fh.read()).hexdigest()[:10], (page, ref))
                n += 1
        self.assertGreater(n, 400)

    def test_a_year_only_for_versioned_files(self):
        year = {p for p, v in rules().items() if "immutable" in v}
        self.assertEqual(year, set(VA.versioned()))
        self.assertIn("/style.css", year)
        self.assertNotIn("/search.js", year)

    def test_no_script_loads_a_year_long_file_by_its_plain_address(self):
        for folder, _dirs, files in os.walk(ROOT):
            for name in files:
                if name.endswith(".js"):
                    with open(os.path.join(folder, name), encoding="utf-8") as fh:
                        for path in re.findall(r"""(?:src|href)\s*=\s*['"](/[^'"]+\.(?:css|js))['"]""", fh.read()):
                            self.assertIn(path, VA.UNVERSIONED, name)

    def test_pages_and_data_are_always_checked_again(self):
        for path in rules():
            self.assertNotRegex(path, r"\.(html|json|xml|txt)$|/\*$")

    def test_no_css_rule_needs_an_exact_stylesheet_address(self):
        for folder, _dirs, files in os.walk(ROOT):
            for name in files:
                if name.endswith((".css", ".html")):
                    with open(os.path.join(folder, name), encoding="utf-8") as fh:
                        self.assertNotRegex(fh.read(), r'link\[href="[^"]+\.css"\]', name)


class IndexNow(unittest.TestCase):
    def changed(self, before, after):
        shown = {"old": before, "new": after}
        with mock.patch.object(indexnow, "show", lambda c, f: shown[c]), mock.patch.object(indexnow.subprocess, "run") as run:
            run.return_value.stdout = "nashiktourism/about/index.html\n"
            return indexnow.changed_urls("old", "new")

    def test_a_new_stylesheet_version_is_not_a_page_change(self):
        page = '<link rel="stylesheet" href="/style.css?v=%s" /><p>%s</p>'
        self.assertEqual(self.changed(page % ("a" * 10, "x"), page % ("b" * 10, "x")), [])
        self.assertEqual(self.changed(page % ("a" * 10, "x"), page % ("b" * 10, "y")), ["/about/"])
        self.assertEqual(self.changed(None, page % ("b" * 10, "y")), ["/about/"])


if __name__ == "__main__":
    unittest.main()
