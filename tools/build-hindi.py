#!/usr/bin/env python3
"""Generate the five Hindi pages under /hi/ (original Hindi; English twins listed in tools/nt/i18n.py).

The pages are noindex until data/site-config.json > i18n.hindiIndexable is set after a native-speaker proofread.

    python3 tools/build-hindi.py
"""
import importlib
import os
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))

MODULES = ["p_distance", "p_hub", "p_dates", "p_epass", "p_stay"]

if __name__ == "__main__":
    for name in MODULES:
        m = importlib.import_module("hindi." + name)
        m.build()
        print("built %s" % m.PATH)
