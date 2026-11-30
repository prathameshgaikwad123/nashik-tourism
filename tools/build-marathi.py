#!/usr/bin/env python3
"""Generate the five Marathi pages under /mr/ (original Marathi, English twins listed in tools/nt/i18n.py).

    python3 tools/build-marathi.py
"""
import importlib
import os
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))

MODULES = ["p_distance", "p_hub", "p_dates", "p_epass", "p_stay"]

if __name__ == "__main__":
    for name in MODULES:
        try:
            m = importlib.import_module("marathi." + name)
        except ModuleNotFoundError as exc:
            if exc.name == "marathi." + name:
                print("skipped %s (not written yet)" % name)
                continue
            raise
        m.build()
        print("built %s" % m.PATH)
