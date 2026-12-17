#!/usr/bin/env python3
"""Parse every built HTML page's JSON-LD and check every Event node.

    python3 tools/check-event-jsonld.py
    python3 tools/check-event-jsonld.py --page /events/

This verifies schema structure and matching editorial records, not eligibility
for Google's event rich results (which requires dedicated single-event pages).
"""
import json
import os
import sys
from html.parser import HTMLParser
from pathlib import Path

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from nt import event_schema  # noqa: E402
from nt.paths import ROOT, SITE  # noqa: E402


class Page(HTMLParser):
    def __init__(self):
        super().__init__()
        self.blocks = []
        self.current = None
        self.canonical = None

    def handle_starttag(self, tag, attrs):
        a = dict(attrs)
        if tag == "link" and "canonical" in (a.get("rel") or "").split():
            self.canonical = a.get("href")
        if tag == "script" and (a.get("type") or "").lower() == "application/ld+json":
            self.current = []

    def handle_data(self, data):
        if self.current is not None:
            self.current.append(data)

    def handle_endtag(self, tag):
        if tag == "script" and self.current is not None:
            self.blocks.append("".join(self.current))
            self.current = None


def nodes(value):
    if isinstance(value, dict):
        yield value
        for child in value.values():
            yield from nodes(child)
    elif isinstance(value, list):
        for child in value:
            yield from nodes(child)


def main():
    only = sys.argv[sys.argv.index("--page") + 1] if "--page" in sys.argv else None
    errors, pages, blocks, events = [], 0, 0, 0
    records = event_schema.source_events()
    for file in sorted(Path(ROOT).rglob("*.html")):
        relative = file.relative_to(ROOT).as_posix()
        path = "/" + (relative[:-len("index.html")] if file.name == "index.html" else relative)
        if only and path != only:
            continue
        pages += 1
        page = Page()
        page.feed(file.read_text(encoding="utf-8"))
        page.close()
        if page.current is not None:
            errors.append("%s: unclosed JSON-LD script" % path)
        for raw in page.blocks:
            blocks += 1
            try:
                data = json.loads(raw)
            except ValueError as exc:
                errors.append("%s: JSON-LD does not parse: %s" % (path, exc))
                continue
            for node in nodes(data):
                typ = node.get("@type")
                if typ != "Event" and not (isinstance(typ, list) and "Event" in typ):
                    continue
                events += 1
                label = "%s Event %r" % (path, node.get("name"))
                problems = event_schema.problems(node, page.canonical or SITE + path, records)
                if not page.canonical:
                    problems.append("missing canonical URL")
                print("%-4s %s: %s" % ("FAIL" if problems else "ok", label,
                                          "; ".join(problems) if problems else "required fields valid; " +
                                          ("verified free offer" if "offers" in node else "offers omitted")))
                errors.extend("%s: %s" % (label, p) for p in problems)
    if only and not pages:
        errors.append("page not found: " + only)
    print("\n%d HTML file(s) checked, %d JSON-LD block(s) parsed, %d Event item(s), %d problem(s)" %
          (pages, blocks, events, len(errors)))
    for error in errors:
        print("  " + error)
    return 1 if errors else 0


if __name__ == "__main__":
    sys.exit(main())
