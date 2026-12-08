#!/usr/bin/env python3
"""
Kumbh 2027 articles batch (PR E): five new pages and an area-by-area table on the existing where-to-stay guide.

    /blog/dharamshalas-ashrams-nashik-kumbh-2027/
    /blog/hotels-near-trimbakeshwar/
    /kumbh-mela-2027/ramkund-or-trimbakeshwar-snan/
    /discover-nashik/kushavarta-kund/
    /kumbh-mela-2027/elderly-children-wheelchair-guide/
    + a marked block on /blog/where-to-stay-nashik-kumbh-mela/ (URL unchanged, existing text kept)

Every status chip is read from data/facts.json. Hero images are wired in when the file exists under nashiktourism/img/;
a missing file is listed at the end of the run, never linked.
"""
import os
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from articles import kit, p1_dharamshalas, p2_hotels_trimbak, p3_where_to_stay, p4_ramkund_or_trimbak, p5_kushavarta, p6_elderly, p7_things_to_do_trimbak  # noqa: E402

PAGES = [p1_dharamshalas, p2_hotels_trimbak, p4_ramkund_or_trimbak, p5_kushavarta, p6_elderly, p7_things_to_do_trimbak]


def main():
    for m in PAGES:
        kit.build(m.SPEC)
        print("  built " + m.SPEC["path"])
    p3_where_to_stay.run()
    print("  updated " + p3_where_to_stay.PATH)
    for path, img in kit.MISSING:
        print("  MISSING IMAGE %s -> %s (page renders without a hero until the file is added)" % (path, img))


if __name__ == "__main__":
    main()
