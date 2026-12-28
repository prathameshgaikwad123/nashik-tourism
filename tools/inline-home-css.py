#!/usr/bin/env python3
"""
Put the homepage's CSS inside the page, so its first paint waits for no stylesheet.

The homepage uses about a fifth of /style.css, which every page shares, but a browser shows nothing until a linked stylesheet has
fully arrived. This step, one of the last in build-all.py, replaces the two stylesheet links in index.html with <style> blocks in the
same places (so the cascade is unchanged): /style.css without the rules this page can never use, and /godavari/home.css whole.
/style.css and home.css stay the only sources: edit those, never the blocks.

A rule is dropped only if every selector in it needs a class, id or tag name that appears nowhere in the page, in the scripts it runs
or in the text those scripts load. Names a script assembles ("cat-" + x) count by their prefix. Anything uncertain is kept.
Other pages keep the shared file; home.js fetches it once this page has finished loading, ready for the visitor's next page.
"""
import os
import re
import sys

ROOT = os.path.normpath(os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "nashiktourism"))
SCRIPTS = ("site.js", "now.js", "analytics.js", "search.js", "godavari/home.js", "godavari/home-lang.json")
LINKS = ('<link rel="stylesheet" href="/style.css" />', '<link rel="stylesheet" href="/godavari/home.css" />')
NAME = re.compile(r"[A-Za-z_][\w-]*")


def read(rel):
    with open(os.path.join(ROOT, rel), encoding="utf-8") as fh:
        return fh.read()


def squeeze(css):
    """Comments out, runs of white space to one space; quoted strings untouched."""
    def one(m):
        return m.group(0) if m.group(0)[0] in "\"'" else " "
    return re.sub(r"\"(?:\\.|[^\"\\])*\"|'(?:\\.|[^'\\])*'|(?:/\*.*?\*/|\s)+", one, css, flags=re.S).strip()


def skip_string(css, i):
    end = css[i]
    i += 1
    while css[i] != end:
        i += 2 if css[i] == "\\" else 1
    return i


def blocks(css):
    """(prelude, body) for each rule at this level; body is None for a statement such as @import."""
    out, start, i = [], 0, 0
    while i < len(css):
        c = css[i]
        if c in "\"'":
            i = skip_string(css, i)
        elif c == ";":
            out.append((css[start:i].strip(), None))
            start = i + 1
        elif c == "{":
            depth, j = 1, i + 1
            while depth:
                if css[j] in "\"'":
                    j = skip_string(css, j)
                depth += {"{": 1, "}": -1}.get(css[j], 0)
                j += 1
            out.append((css[start:i].strip(), css[i + 1:j - 1].strip()))
            start = j
            i = j - 1
        i += 1
    if css[start:].strip():
        raise ValueError("unparsed CSS: %r" % css[start:start + 80])
    return out


def split_selectors(text):
    out, depth, cur = [], 0, ""
    for c in text:
        depth += {"(": 1, "[": 1, ")": -1, "]": -1}.get(c, 0)
        if c == "," and not depth:
            out.append(cur)
            cur = ""
        else:
            cur += c
    return out + [cur]


class Page:
    def __init__(self, html, scripts):
        self.names = set(NAME.findall(html)) | set(NAME.findall(scripts))
        self.prefixes = tuple(sorted(n for n in set(NAME.findall(scripts)) if n.endswith("-") and len(n) > 2))

    def has(self, name):
        return name in self.names or name.startswith(self.prefixes)

    def can_match(self, selector):
        """False only when the selector needs a name this page does not have. :is, :where and :has need one of their alternatives; :not and the
        numeric ones need nothing. What is inside [...] is not looked at."""
        rest, i = "", 0
        while i < len(selector):
            c = selector[i]
            if c == "[":
                i = selector.index("]", i)
            elif c == "(":
                depth, j = 1, i + 1
                while depth:
                    depth += {"(": 1, ")": -1}.get(selector[j], 0)
                    j += 1
                if rest.endswith((":is", ":where", ":has")) and not any(self.can_match(x) for x in split_selectors(selector[i + 1:j - 1])):
                    return False
                i = j - 1
            else:
                rest += c
            i += 1
        return all(self.has(n) for n in NAME.findall(re.sub(r"::?[\w-]+", "", rest)))

    def keep(self, css):
        out = []
        for head, body in blocks(css):
            if body is None:
                out.append(head + ";")
            elif head.startswith(("@media", "@supports")):
                inner = self.keep(body)
                if inner:
                    out.append("%s{%s}" % (head, inner))
            elif head.startswith("@") or any(self.can_match(s) for s in split_selectors(head)):
                out.append("%s{%s}" % (head, body))
        return "\n".join(out)


def main():
    html = read("index.html")
    for link in LINKS:
        if html.count(link) != 1:
            sys.exit("ERROR: expected exactly one %s in index.html; nothing written." % link)
    page = Page(html, "\n".join(read(s) for s in SCRIPTS))
    site = page.keep(squeeze(read("style.css")))
    # home.css sits in /godavari/, so its relative urls need the folder once the rules live in the page.
    home = re.sub(r"url\((?![/'\"]|data:|https?:)", "url(/godavari/", squeeze(read("godavari/home.css")))
    for css in (site, home):
        if "</" in css:
            sys.exit("ERROR: '</' in the CSS would end the <style> block early; nothing written.")
    # The hero's preload goes above the CSS, so the browser asks for the picture before it has read the rules.
    hero = re.search(r'\n *<link rel="preload" as="image"[^>]*>', html)
    if not hero:
        sys.exit("ERROR: no hero preload in index.html; nothing written.")
    html = html.replace(hero.group(0), "", 1).replace(LINKS[0], hero.group(0).strip() + "\n  " + LINKS[0])
    html = html.replace(LINKS[0], '<style data-from="/style.css">%s</style>' % site)
    html = html.replace(LINKS[1], '<style data-from="/godavari/home.css">%s</style>' % home)
    with open(os.path.join(ROOT, "index.html"), "w", encoding="utf-8") as fh:
        fh.write(html)
    print("homepage CSS inlined: %d of %d KB of style.css, plus home.css (%d KB)"
          % (len(site) // 1024, os.path.getsize(os.path.join(ROOT, "style.css")) // 1024, len(home) // 1024))


if __name__ == "__main__":
    main()
