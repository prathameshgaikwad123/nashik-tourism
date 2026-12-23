"""Turn lang/text.txt into the files the page loads. Each entry: English, Marathi, Hindi on three lines, then a blank line.
Edit text.txt, then run: python3 lang/make.py"""
import json
from pathlib import Path
here = Path(__file__).parent
mr, hi = {}, {}
for n, block in enumerate((here / "text.txt").read_text().strip().split("\n\n")):
    rows = [r for r in block.split("\n") if not r.startswith("#")]
    if not rows:
        continue
    assert len(rows) == 3, "entry needs three lines: " + block[:80]
    en, a, b = rows
    assert en not in mr, "twice: " + en
    for k in range(3):
        assert ("{%d}" % k in en) == ("{%d}" % k in a) == ("{%d}" % k in b), "number place lost: " + en
    mr[en], hi[en] = a, b
out = here.parent / "site/lang"
out.mkdir(exist_ok=True)
for name, d in (("mr", mr), ("hi", hi)):
    (out / (name + ".json")).write_text(json.dumps(d, ensure_ascii=False, separators=(",", ":")))
print(len(mr), "entries")
