#!/usr/bin/env python3
"""
Build /godavari/home-lang.json: the Hindi and Marathi the homepage language buttons switch to (loaded only when one is pressed).

The English homepage is read as it was just built, and every piece of text on it is looked up in data/home-translations.json by its
exact English wording. So a translation can never outlive its source: edit a notice or a fact and the old row stops matching, and the
page shows the current English until the new wording is translated. Dates, statuses, "Last checked ..." and countdown sentences are
translated by rule from the same vocabulary the /hi/ and /mr/ pages use (nt/i18n.py), so a label never says more than the English one.

Links go to the Hindi or Marathi page where one exists (nt/i18n.py CLUSTERS); every other link stays on the English page.
"""
import datetime as dt
import json
import os
import re
import sys
from html.parser import HTMLParser

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from nt import i18n, store  # noqa: E402
from nt.paths import ROOT  # noqa: E402

LANGS = ("hi", "mr")
OUT = os.path.join(ROOT, "godavari", "home-lang.json")
ATTRS = ("aria-label", "placeholder", "alt")
# home.js translates the hero, the explorer and the header link itself; the countdown number and data-t blocks have their own rules.
SKIP_IDS = {"nt-river", "nt-controls"}
VOID = {"img", "input", "br", "source", "link", "meta", "hr"}
# Containers whose text comes and goes with data: English is shown there until a translation row exists.
CHANGING = {"update-list", "blog-grid", "lb-text", "home-now-side"}
LATIN = re.compile(r"[A-Za-z]")

EN_MONTHS = {m: i for i, m in enumerate("January February March April May June July August September October November December".split(), 1)}
EN_MONTHS.update({m[:3]: i for m, i in list(EN_MONTHS.items())})
DATE = re.compile(r"^(?:(?P<wd>[A-Z][a-z]+day) )?(?P<d>\d{1,2}) (?P<m>[A-Z][a-z]+) (?P<y>\d{4})(?:, (?P<h>\d{1,2}):(?P<mi>\d\d) (?P<ap>[AaPp][Mm])(?P<ist> IST)?)?(?: \((?P<t>[^)]+)\))?$")
TITHI = {"Somvati Amavasya": {"hi": "सोमवती अमावस्या", "mr": "सोमवती अमावस्या"},
         "Shravan Amavasya": {"hi": "श्रावण अमावस्या", "mr": "श्रावण अमावस्या"}}
SUBMENU = {"hi": "%s: उपमेन्यू", "mr": "%s: उपमेनू"}
MIN_READ = {"hi": "पढ़ने में %s मिनट", "mr": "%s मिनिटांचे वाचन"}
ALL_VERIFIED = {"hi": "ये तिथियाँ सत्यापित हैं: %s को प्राधिकरण के आधिकारिक प्रश्नोत्तर से मिलाकर देखी गईं।",
                "mr": "या तारखा पडताळलेल्या आहेत: %s रोजी प्राधिकरणाच्या अधिकृत प्रश्नोत्तरांशी ताडून पाहिल्या."}
SOME_VERIFIED = {"hi": "इन %(m)s तिथियों में से %(n)s पर “सत्यापित” लिखा है; बाकी के साथ लिखा है कि वे कितनी पक्की हैं।",
                 "mr": "या %(m)s तारखांपैकी %(n)s पडताळलेल्या आहेत; उरलेल्यांसोबत त्या किती पक्क्या आहेत ते दिले आहे."}


def norm(s):
    return re.sub(r"\s+", " ", s).strip()


def load():
    d = store.load("home-translations")
    d["_index"] = {r["en"]: r for r in d["text"] + d["notices"]}
    return d


def time_text(h, mi, ap, lang):
    h24 = int(h) % 12 + (12 if ap.lower() == "pm" else 0)
    part = {"hi": ("सुबह", "दोपहर", "शाम", "रात", "तड़के"), "mr": ("सकाळी", "दुपारी", "सायंकाळी", "रात्री", "पहाटे")}[lang]
    p = part[4] if 3 <= h24 < 6 else part[0] if 6 <= h24 < 12 else part[1] if 12 <= h24 < 16 else part[2] if 16 <= h24 < 20 else part[3]
    return "%s %d:%s %s" % (p, int(h), mi, {"hi": "बजे", "mr": "वाजता"}[lang])


def date_text(s, lang):
    m = DATE.match(s)
    if not m or m.group("m") not in EN_MONTHS or (m.group("t") and m.group("t") not in TITHI):
        return None
    iso = dt.date(int(m.group("y")), EN_MONTHS[m.group("m")], int(m.group("d"))).isoformat()
    out = {"hi": i18n.hi_date, "mr": i18n.mr_date}[lang](iso, weekday=bool(m.group("wd")))
    if m.group("h"):
        out += ", " + time_text(m.group("h"), m.group("mi"), m.group("ap"), lang) + (" (IST)" if m.group("ist") else "")
    return out + (" (%s)" % TITHI[m.group("t")][lang] if m.group("t") else "")


def translate(s, lang, data):
    """The Hindi or Marathi for one piece of English text, or None. Never a partial translation."""
    row = data["_index"].get(s)
    if row:
        return row[lang]
    d = date_text(s, lang)
    if d:
        return d
    m = re.match(r"^(Verified|Last checked) (.+)$", s)
    if m and date_text(m.group(2), lang):
        return "%s %s" % (data["_index"][m.group(1)][lang], date_text(m.group(2), lang))
    m = re.match(r"^(\d+) min read$", s)
    if m:
        return MIN_READ[lang] % m.group(1)
    m = re.match(r"^(.+) submenu$", s)
    if m and m.group(1) in data["_index"]:
        return SUBMENU[lang] % data["_index"][m.group(1)][lang]
    m = re.match(r"^These dates are marked Verified: checked on (.+?) against the Authority’s official FAQ\.$", s)
    if m and date_text(m.group(1), lang):
        return ALL_VERIFIED[lang] % date_text(m.group(1), lang)
    m = re.match(r"^(\d+) of these (\d+) dates are marked Verified; the others show how sure we are\.$", s)
    if m:
        return SOME_VERIFIED[lang] % {"n": m.group(1), "m": m.group(2)}
    if " · " in s:
        parts = [translate(p, lang, data) for p in s.split(" · ")]
        return " · ".join(parts) if all(parts) else None
    m = re.match(r"^([^:]+): (.+?)\.$", s)          # "Parking plan: Reported by sources."
    if m:
        a, b = translate(m.group(1), lang, data), translate(m.group(2), lang, data)
        if a and b:
            return "%s: %s%s" % (a, b, "।" if lang == "hi" else ".")
    parts = re.split(r"(?<=\.) (?=[A-Z])", s)
    if len(parts) > 1:
        out = [translate(p, lang, data) for p in parts]
        return " ".join(out) if all(out) else None
    return None


class Page(HTMLParser):
    """Every translatable text and attribute of the page, with whether it sits in a container whose content changes with data."""

    def __init__(self):
        super().__init__(convert_charrefs=True)
        self.stack, self.texts, self.attrs, self.blocks, self.hrefs = [], [], [], [], []

    def _skipped(self):
        return any(f["skip"] for f in self.stack)

    def _changing(self):
        return any(f["changing"] for f in self.stack)

    def handle_starttag(self, tag, attrs):
        a = dict(attrs)
        cls = set((a.get("class") or "").split())
        if tag == "a" and a.get("href") and not a.get("href").startswith("http"):
            self.hrefs.append(a["href"])
        if a.get("data-t"):
            self.blocks.append(a["data-t"])
        if not self._skipped() and a.get("id") not in SKIP_IDS and any(f["tag"] == "body" for f in self.stack):
            for k in ATTRS:
                if a.get(k) and LATIN.search(a[k]):
                    self.attrs.append((norm(a[k]), self._changing()))
        if tag not in VOID:
            self.stack.append({"tag": tag, "changing": bool(cls & CHANGING), "skip": tag in ("script", "style", "svg", "head", "noscript")
                               or a.get("id") in SKIP_IDS or "nav-cta" in cls or "data-t" in a or "data-countdown" in a})

    def handle_endtag(self, tag):
        if tag in VOID or not any(f["tag"] == tag for f in self.stack):
            return                  # "<img />" reports an end tag too; it must not empty the stack
        while self.stack and self.stack.pop()["tag"] != tag:
            pass

    def handle_data(self, s):
        s = norm(s)
        if LATIN.search(s) and not self._skipped():
            self.texts.append((s, self._changing()))


def read_page():
    p = Page()
    with open(os.path.join(ROOT, "index.html"), encoding="utf-8") as fh:
        h = fh.read()
    p.feed(h)
    p.title = norm(re.search(r"<title>(.*?)</title>", h, re.S).group(1))
    return p


def twin_links(hrefs, lang, data):
    """{English href: Hindi or Marathi href} for the links on the page whose target has a page (and, for #anchors, a section) in `lang`."""
    if lang == "hi" and not i18n.hindi_live():
        return {}
    twins = i18n.EN_TO_HI if lang == "hi" else i18n.EN_TO_MR
    out = {}
    for href in sorted(set(hrefs) | {"/kumbh-mela-2027/"}):
        base, _, frag = href.partition("#")
        if base not in twins:
            continue
        if not frag:
            out[href] = twins[base]
            continue
        to = data["anchors"].get(base, {}).get(frag, {}).get(lang)
        if to:
            with open(os.path.join(ROOT, twins[base].strip("/"), "index.html"), encoding="utf-8") as fh:
                if 'id="%s"' % to not in fh.read():
                    raise SystemExit("ERROR: data/home-translations.json sends %s to %s#%s, which does not exist" % (href, twins[base], to))
            out[href] = "%s#%s" % (twins[base], to)
    return out


def build(page=None, data=None):
    """(payload, missing): missing = [(text, changing)] with no translation in either language."""
    page, data = page or read_page(), data or load()
    payload, missing = {}, []
    wanted = list(dict.fromkeys(page.texts + page.attrs + [(page.title, False)]))
    for lang in LANGS:
        text = {}
        for s, changing in wanted:
            t = translate(s, lang, data)
            if t:
                text[s] = t
            elif (s, changing) not in missing:
                missing.append((s, changing))
        w = data["weather"]
        payload[lang] = {
            "text": text, "links": twin_links(page.hrefs, lang, data), "note": data["note"][lang],
            "menu": {"open": data["_index"]["Open menu"][lang], "close": data["_index"]["Close menu"][lang]},
            "blocks": {b: data["blocks"][b][lang] for b in page.blocks if b in data["blocks"]},
            "weather": dict({k: w[k][lang] for k in ("feels", "model", "updated", "fail", "imd")}, codes={c: v[lang] for c, v in w["codes"].items()})}
    return payload, missing


def main():
    payload, missing = build()
    with open(OUT, "w", encoding="utf-8") as fh:
        json.dump(payload, fh, ensure_ascii=False, sort_keys=True, separators=(",", ":"))
        fh.write("\n")
    names = [s for s, _c in missing if s not in ("IMD",)]
    print("home-lang.json: %d Hindi and %d Marathi strings; %d shown in English" % (len(payload["hi"]["text"]), len(payload["mr"]["text"]), len(names)))
    for s in names:
        print("   in English for now: %s" % s[:110])


if __name__ == "__main__":
    main()
