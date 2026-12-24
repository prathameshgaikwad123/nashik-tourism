#!/usr/bin/env python3
"""
"Check before you go": the plain-words treatment of an unconfirmed detail (status `not_verified` in the data).

The grey "Not yet verified" pill read as a warning about the whole page. This pass, run last over the built pages:

  1. IN PROSE (a <p> or <li>): when the sentence in front of a chip already says the detail is unconfirmed ("we found no ...",
     "we have not verified ...", "ask locally"), the chip repeats it, so it is dropped and the sentence stands alone.
     A chip that is the only signal (a leading chip, a card tag, a table or quick-facts cell, a sentence with no caveat) is kept;
     the stylesheet shows it as plain amber words, "Check before you go", with no pill.
  2. ONE "Check before you go" note on each guide that has any such detail, before the sources, listing the sentences that
     carried a caveat so a reader sees them in one place.

Status stays `not_verified` in the data, in class names and in tests; only the wording and the look change.
Idempotent: a page with no chips left keeps whatever note it already has.

Usage:  python3 tools/apply-check-notes.py [--check]
"""
import html as htmllib
import os
import re
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from nt.paths import ROOT  # noqa: E402

BEGIN, END = "<!-- BEGIN:NT-CHECK-GO -->", "<!-- END:NT-CHECK-GO -->"
BLOCK_RE = re.compile(r"[ \t]*" + re.escape(BEGIN) + r".*?" + re.escape(END) + r"\n?", re.S)
CHIP_RE = re.compile(r'(\s*)<span class="st st-fact st-not_verified">(?:<span class="st-i"[^>]*>[^<]*</span>)?[^<]*</span>')
BLOCK_ELEM_RE = re.compile(r"<(p|li)\b[^>]*>(.*?)</\1>", re.S)
CAVEAT_RE = re.compile(r"\b(not|no|cannot|could not|couldn&rsquo;t|unconfirmed|unknown|unclear|without|nothing|none|never|unverified|only reported|differs?|varies|vary|has not|have not)\b|n&rsquo;t|\bnot\b", re.I)
FAQ_H2_RE = re.compile(r"<h2[^>]*>[^<]*(?:Frequently asked|FAQ|Common questions)[^<]*</h2>", re.I)
SENT_SPLIT = re.compile(r"(?<=[.!?])\s+(?=[A-Z<&])")
INLINE_CLOSE = ("</a>", "</strong>", "</em>", "</span>")
TEXT = {
    "en": ("Check before you go", "Some details on this page are unconfirmed, because we could not find or read a source for them. Ask the operator, venue or authority before you travel."),
    "mr": ("जाण्यापूर्वी तपासा", "या पानावरील काही तपशील अद्याप निश्चित झालेले नाहीत, कारण त्यासाठी आम्हाला स्रोत मिळाला नाही. प्रवासापूर्वी संबंधित संस्था, ठिकाण किंवा प्राधिकरणाकडे खात्री करा."),
    "hi": ("जाने से पहले जाँच लें", "इस पृष्ठ की कुछ जानकारी की पुष्टि नहीं हो सकी, क्योंकि हमें उसके लिए कोई स्रोत नहीं मिला। यात्रा से पहले संचालक, स्थल या प्राधिकरण से पूछ लें।"),
}
MAX_BULLETS = 4


def plain(h):
    return re.sub(r"\s+", " ", htmllib.unescape(re.sub(r"<[^>]+>", "", h))).strip()


def tidy_block(inner, lang, notes):
    """Drop chips that only repeat a caveat the sentence already states (English prose only)."""
    if lang != "en":
        return inner
    out, pos = [], 0
    for m in CHIP_RE.finditer(inner):
        before = inner[pos:m.start()]
        head = inner[:m.start()]
        stripped = head.rstrip()
        ok = bool(stripped) and (not stripped.endswith(">") or stripped.endswith(INLINE_CLOSE))
        if ok:
            sentence = SENT_SPLIT.split(plain(head).strip())[-1]
            ok = len(sentence.split()) >= 4 and bool(CAVEAT_RE.search(sentence))
        if ok:
            out.append(before)
            notes.append(sentence)
        else:
            out.append(before + m.group(0))
        pos = m.end()
    out.append(inner[pos:])
    return "".join(out)


def apply(html):
    m = re.search(r'<html[^>]*\blang="(\w+)"', html)
    lang = m.group(1) if m else "en"
    if lang not in TEXT:
        lang = "en"
    if "st-not_verified" not in html or "data-status-box" in html:   # the Kumbh hub lists its unconfirmed items in its own box
        return html
    notes = []
    def one(b):
        if "st-not_verified" not in b.group(2):
            return b.group(0)
        return b.group(0)[:b.start(2) - b.start()] + tidy_block(b.group(2), lang, notes) + b.group(0)[b.end(2) - b.start():]
    html = BLOCK_ELEM_RE.sub(one, html)
    if "st-not_verified" not in html and not notes:
        return html
    existing = BLOCK_RE.search(html) if BEGIN in html else None
    if existing and not notes:   # already processed: the chips that carried the sentences are gone, so keep the note as written (and re-place it)
        box = existing.group(0).strip("\n") + "\n"
        return place(BLOCK_RE.sub("", html), box)
    if existing:
        html = BLOCK_RE.sub("", html)
    seen, bullets = set(), []
    for s in notes:
        k = s.lower()
        if k not in seen:
            seen.add(k)
            bullets.append(s)
    title, text = TEXT[lang]
    bullets = [b for b in bullets if len(b.split()) <= 26]     # a long sentence reads badly as a bullet; the box text still covers it
    lis = "".join("<li>%s</li>" % htmllib.escape(b if b[-1] in ".!?" else b + ".", quote=False) for b in bullets[:MAX_BULLETS])
    box = '%s\n<aside class="check-go" role="note" aria-label="%s"><p class="cg-title">%s</p><p>%s</p>%s</aside>\n%s\n' % (
        BEGIN, title, title, text, ("<ul>%s</ul>" % lis) if lis else "", END)
    return place(html, box)


def place(html, box):
    """Put the note at the earliest of: the sources list, the FAQ heading, the verification block. Never inside the FAQ,
    whose text is read back out of the page to build the FAQ schema."""
    cands = [html.find(a) for a in ('<section class="source-list"', "<!-- BEGIN:NT-VERIFY", '<aside class="verify-block"')]
    fm = FAQ_H2_RE.search(html)
    if fm:
        cands.append(fm.start())
    cands = [i for i in cands if i != -1]
    if cands:
        i = min(cands)
        return html[:i] + box + html[i:]
    return html


def main():
    check = "--check" in sys.argv
    changed = 0
    for dp, _d, files in os.walk(ROOT):
        for f in files:
            if not f.endswith(".html"):
                continue
            p = os.path.join(dp, f)
            with open(p, encoding="utf-8") as fh:
                before = fh.read()
            after = apply(before)
            if after != before:
                changed += 1
                if not check:
                    with open(p, "w", encoding="utf-8") as fh:
                        fh.write(after)
    print("check-notes: %d page(s) %s" % (changed, "would change" if check else "updated"))
    return 1 if (check and changed) else 0


if __name__ == "__main__":
    sys.exit(main())
