#!/usr/bin/env python3
"""
Make the smaller copies of the homepage pictures and the logos that `srcset` offers to small screens.

    python3 tools/make-image-sizes.py            # make only what is missing
    python3 tools/make-image-sizes.py --force    # remake everything (after replacing an original)

Run by hand, then commit the files: it is not a build step, because the build uses the standard library only and this needs
the Pillow pinned in requirements-test.txt. Run it when a new guide becomes one of the homepage's three latest guides, or when
the "Explore Nashik" cards change; tests/test_responsive_images.py fails until the copies exist.
The originals are never changed and stay on offer, so a sharp or large screen gets what it always got.
"""
import json
import os
import re
import sys

from PIL import Image

ROOT = os.path.normpath(os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "nashiktourism"))
CARD_WIDTHS = (400, 540, 700)   # beside the 960px card
GRID_WIDTHS = (400, 540)        # beside the 640px place picture
PHOTO = {"quality": 78, "method": 6}
LOGO = {"quality": 90, "method": 6}
FLAT = {"lossless": True, "method": 6}


def jobs():
    """(original, copy, width, save options)"""
    js = open(os.path.join(ROOT, "godavari", "home.js"), encoding="utf-8").read()
    slugs = re.findall(r'"([a-z0-9-]+)"', re.search(r"const cards = \[(.*?)\];", js, re.S).group(1))
    posts = json.load(open(os.path.join(ROOT, "posts.json"), encoding="utf-8"))
    latest = sorted(posts, key=lambda p: p.get("date", ""), reverse=True)[:3]
    cards = ["img/blog/%s-card.webp" % s for s in slugs]
    cards += [p["image"].lstrip("/") for p in latest if p["image"].endswith("-card.webp")]
    for c in dict.fromkeys(cards):
        for w in CARD_WIDTHS:
            yield c, c.replace("-card.webp", "-card-%d.webp" % w), w, PHOTO
    for place in ("sula-vineyards", "igatpuri"):
        for w in GRID_WIDTHS:
            yield "img/hero/%s-grid-640.webp" % place, "img/hero/%s-grid-%d.webp" % (place, w), w, PHOTO
    for w in (440, 620):
        yield "godavari/ghats-phone.webp", "godavari/ghats-phone-%d.webp" % w, w, PHOTO
    yield "godavari/ghats.webp", "godavari/ghats-1600.webp", 1600, {"quality": 82, "method": 6}
    yield "logo-nav-320.webp", "logo-nav-80.webp", 95, LOGO
    yield "logo-nav-320.webp", "logo-nav-120.webp", 142, LOGO
    for w in (112, 224, 336):
        yield "logo-white.png", "logo-white-%d.webp" % w, w, FLAT


def main():
    force = "--force" in sys.argv[1:]
    for src, out, width, opts in jobs():
        path = os.path.join(ROOT, out)
        if os.path.isfile(path) and not force:
            continue
        with Image.open(os.path.join(ROOT, src)) as im:
            size = (width, round(im.height * width / im.width))
            im.resize(size, Image.LANCZOS).save(path, "WEBP", **opts)
        print("%s  %dx%d  %d KB" % (out, size[0], size[1], os.path.getsize(path) // 1024))


if __name__ == "__main__":
    main()
