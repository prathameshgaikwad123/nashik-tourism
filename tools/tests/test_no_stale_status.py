"""A status label must come from the data, never from text typed into a template.

The failure this guards against: one page called the Kumbh dates "Mela Dates (reported)" in its sidebar and
Verified in its body, which tells a careful reader the labels are decorative."""
import ast
import glob
import json
import os
import re
import sys
import unittest

HERE = os.path.dirname(os.path.abspath(__file__))
TOOLS = os.path.normpath(os.path.join(HERE, ".."))
REPO = os.path.normpath(os.path.join(TOOLS, ".."))
ROOT = os.path.join(REPO, "nashiktourism")
sys.path.insert(0, TOOLS)

STATUS_WORDS = re.compile(r"verified|reported|sources differ|unconfirmed|official|वृत्तानुसार|पडताळ|स्रोतांत मतभेद|अधिकृत", re.I)
SIDEBAR_CALLS = {"side_card", "side_links", "side_list", "sidebar", "side_facts"}
SIDEBAR_NAMES = {"side", "side_extra", "key", "key_facts_html"}


DATA_CALLS = {"chip", "fchip", "claim", "status_chip", "fdate", "mr_date", "fmt_date"}   # these turn data into text; their arguments are keys, not prose


def strings_in(node):
    if isinstance(node, ast.Call):
        name = node.func.attr if isinstance(node.func, ast.Attribute) else getattr(node.func, "id", "")
        if name in DATA_CALLS:
            return
    if isinstance(node, ast.Constant) and isinstance(node.value, str):
        yield node.value
    for child in ast.iter_child_nodes(node):
        yield from strings_in(child)


def sidebar_literals(tree):
    """String literals that are written straight into a sidebar: arguments of side_card()/side_links()/..., values
    assigned to side / side_extra / key, or any literal that contains the sidebar-card markup itself."""
    out = []
    for n in ast.walk(tree):
        if isinstance(n, ast.Call):
            name = n.func.attr if isinstance(n.func, ast.Attribute) else getattr(n.func, "id", "")
            if name in SIDEBAR_CALLS:
                out += list(strings_in(n))
        elif isinstance(n, ast.Assign) and any(isinstance(t, ast.Name) and t.id in SIDEBAR_NAMES for t in n.targets):
            out += list(strings_in(n.value))
        elif isinstance(n, ast.Dict):
            for k, v in zip(n.keys, n.values):
                if isinstance(k, ast.Constant) and k.value in SIDEBAR_NAMES:
                    out += list(strings_in(v))
    out += [s for t in [tree] for s in strings_in(t) if 'class="sidebar-card"' in s]
    return out


class Templates(unittest.TestCase):
    def test_no_status_word_is_typed_into_a_sidebar_in_any_generator(self):
        offenders = []
        files = glob.glob(os.path.join(TOOLS, "*.py")) + glob.glob(os.path.join(TOOLS, "guides", "*.py")) + glob.glob(os.path.join(TOOLS, "marathi", "*.py"))
        for f in files:
            tree = ast.parse(open(f, encoding="utf-8").read())
            for lit in sidebar_literals(tree):
                if STATUS_WORDS.search(re.sub(r"<[^>]+>", " ", lit)):
                    offenders.append("%s: %r" % (os.path.relpath(f, REPO), lit[:90]))
        self.assertEqual(offenders, [], "status text must come from the data (chips), not from a template:\n" + "\n".join(offenders))


class BuiltPages(unittest.TestCase):
    LEGACY = ("Amrut Snan Dates (official)", "Mela Dates (reported)", "Kumbh Mela 2027 (official dates)", "Kumbh 2027 Dates (reported)", "Reported Dates")

    def pages(self):
        for dp, _d, files in os.walk(ROOT):
            if "index.html" in files:
                yield os.path.join(dp, "index.html")

    def test_no_hand_typed_dates_card_survives(self):
        for f in self.pages():
            h = open(f, encoding="utf-8").read()
            for legacy in self.LEGACY:
                self.assertNotIn("<h3>%s</h3>" % legacy, h, "%s still has a hand-typed card %r" % (f, legacy))

    def test_every_dates_card_matches_the_fact_file(self):
        facts = {x["id"]: x for x in json.load(open(os.path.join(REPO, "data", "facts.json"), encoding="utf-8"))["facts"]}
        seen = 0
        for f in self.pages():
            h = open(f, encoding="utf-8").read()
            m = re.search(r"<!-- BEGIN:NT-FACT-CARD -->(.*?)<!-- END:NT-FACT-CARD -->", h, re.S)
            if not m:
                continue
            seen += 1
            for fid in ("kumbh.snan.1", "kumbh.snan.2", "kumbh.snan.3.nashik", "kumbh.snan.3.trimbak", "kumbh.mela.opening", "kumbh.mela.closing"):
                st = facts[fid]["status"]
                self.assertIn("st-%s" % st, m.group(1))
            chips = re.findall(r"st-(verified|reported|disputed|not_verified)", m.group(1))
            self.assertEqual(len(chips), 6)
            self.assertEqual(chips, [facts[i]["status"] for i in ("kumbh.mela.opening", "kumbh.snan.1", "kumbh.snan.2", "kumbh.snan.3.nashik", "kumbh.snan.3.trimbak", "kumbh.mela.closing")], f)
        self.assertGreaterEqual(seen, 12)

    def test_flipping_a_fact_changes_every_card(self):
        sys.path.insert(0, TOOLS)
        import importlib.util
        spec = importlib.util.spec_from_file_location("afc", os.path.join(TOOLS, "apply-fact-cards.py"))
        mod = importlib.util.module_from_spec(spec)
        spec.loader.exec_module(mod)
        from unittest import mock
        from nt import store
        data = json.load(open(os.path.join(REPO, "data", "facts.json"), encoding="utf-8"))
        for fct in data["facts"]:
            if fct["id"] == "kumbh.snan.1":
                fct["status"] = "reported"
        real = store.load
        with mock.patch.object(store, "load", lambda n: data if n == "facts" else real(n)):
            html = mod.card()
        self.assertIn("st-reported", html)


if __name__ == "__main__":
    unittest.main()
