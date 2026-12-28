"""Shared checks on the self-hosted theme font (used by test_theme_fonts.py, test_marathi.py and test_hindi.py)."""
import os
import re
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
TOOLS = os.path.normpath(os.path.join(HERE, ".."))
ROOT = os.path.join(TOOLS, "..", "nashiktourism")
sys.path.insert(0, TOOLS)

from nt import pagekit  # noqa: E402

DEVANAGARI_BLOCK = range(0x0900, 0x0980)


def stylesheet():
    with open(os.path.join(ROOT, "style.css"), encoding="utf-8") as fh:
        return re.sub(r"/\*.*?\*/", "", fh.read(), flags=re.S)


def codepoints(unicode_range):
    """'U+0900-097F, U+20B9' -> {0x900, ..., 0x20B9}"""
    out = set()
    for part in unicode_range.split(","):
        lo, _, hi = part.strip().upper().replace("U+", "").partition("-")
        out.update(range(int(lo, 16), int(hi or lo, 16) + 1))
    return out


def faces(css):
    """[(family, url, covered code points or None for all)] for every @font-face with a url() source."""
    out = []
    for body in re.findall(r"@font-face\s*\{(.*?)\}", css, re.S):
        url = re.search(r"url\(\s*['\"]?([^'\")]+)", body)
        if url:
            rng = re.search(r"unicode-range:\s*([^;}]+)", body)
            out.append((re.search(r"font-family:\s*['\"]?([^'\";]+)", body).group(1).strip(), url.group(1),
                        codepoints(rng.group(1)) if rng else None))
    return out


def assert_font_file(case, href):
    path = os.path.join(ROOT, href.strip("/"))
    case.assertTrue(os.path.isfile(path), "font file missing: " + href)
    with open(path, "rb") as fh:
        case.assertEqual(fh.read(4), b"wOF2", "not a woff2 file: " + href)


def assert_devanagari_ready(case, html, page):
    """A Devanagari-capable font loads on this page: the file exists, the head preloads it once, style.css declares it for
    the whole Devanagari block, and the first family of the Marathi/Hindi stacks is that declared family."""
    head = html[:html.index("</head>")]
    case.assertEqual(head.count(pagekit.DEVANAGARI_PRELOAD), 1, "Devanagari-capable font must load on " + page)
    case.assertIn('<link rel="stylesheet" href="/style.css?v=', head, page)
    href = re.search(r'href="([^"]+)"', pagekit.DEVANAGARI_PRELOAD).group(1)
    assert_font_file(case, href)
    css = stylesheet()
    declared = [(family, cover) for family, url, cover in faces(css) if url == href]
    case.assertEqual(len(declared), 1, "style.css must declare %s once" % href)
    family, cover = declared[0]
    case.assertTrue(cover is None or cover.issuperset(DEVANAGARI_BLOCK), "unicode-range must cover U+0900-097F")
    for prop in ("--font-display", "--font-body"):
        for stack in re.findall(re.escape(prop) + r":\s*([^;}]+)", css):
            case.assertEqual(stack.split(",")[0].strip(" '\""), family, "%s must start with the declared family everywhere" % prop)
