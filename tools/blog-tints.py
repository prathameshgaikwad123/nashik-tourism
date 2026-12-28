#!/usr/bin/env python3
"""
Pick the dark colour behind each card title on /blog/ from the card's own picture, so a pink dusk fades to wine and a hill fort to deep green.

    python3 tools/blog-tints.py        # rewrites data/blog-tints.json

Not part of the build: it needs Pillow (requirements-test.txt) and downloads the few pictures hosted on Cloudinary. Run it after adding guides or
changing their pictures. A guide without a colour uses the page's plum, so forgetting to run it breaks nothing. Every colour is dark enough for
white text (test_blog_index.py checks 7:1 or better).
"""
import colorsys
import importlib.util
import io
import os
import sys
import urllib.request

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
import posts as P  # noqa: E402
from nt import store  # noqa: E402


# Raw averages of warm paintings all come out brown, so the picture chooses among six deep colours instead.
JEWELS = {"rust": "82,28,14", "wine": "78,16,44", "plum": "56,16,64", "indigo": "30,28,82", "lake": "8,50,66", "forest": "14,56,40"}
HUES = [(0, "wine"), (12, "rust"), (42, "rust"), (58, "forest"), (165, "lake"), (215, "indigo"), (255, "plum"), (300, "wine"), (361, None)]


def tint(im):
    """The jewel for the most telling hue in the picture. Orange-brown is in every one of them (wood, stone, skin, dusk), so it counts for less."""
    im = im.convert("RGB").resize((60, 40))
    score = dict.fromkeys(JEWELS, 0.0)
    raw = im.tobytes()
    for i in range(0, len(raw), 3):
        h, l, s = colorsys.rgb_to_hls(raw[i] / 255, raw[i + 1] / 255, raw[i + 2] / 255)
        name = [n for start, n in HUES if h * 360 >= start][-1]
        weight = s * (1 - abs(2 * l - 1))
        score[name] += weight * {"rust": 0.33, "forest": 1.0}.get(name, 1.5)
    return JEWELS[max(sorted(score), key=score.get)]


def main():
    from PIL import Image
    spec = importlib.util.spec_from_file_location("build_blog", os.path.join(HERE, "build-blog.py"))
    blog = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(blog)
    out = {}
    for post in sorted(P.load(), key=lambda p: p["slug"]):
        url = P.cloudinary(blog.art(post), "f_jpg,q_auto,c_fill,g_auto,ar_3:2,w_600")
        if url.startswith("http"):
            with urllib.request.urlopen(url, timeout=30) as r:
                im = Image.open(io.BytesIO(r.read()))
        else:
            im = Image.open(os.path.join(P.ROOT, url.lstrip("/")))
        out[post["slug"]] = tint(im)
    store.dump("blog-tints", {"_about": "Card title colours on /blog/, one r,g,b per guide, written by tools/blog-tints.py. Decoration only.", "tints": out})
    print("%d colours" % len(out))


if __name__ == "__main__":
    main()
