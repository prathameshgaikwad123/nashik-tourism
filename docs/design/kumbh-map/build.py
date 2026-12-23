"""Put the road lines into page.html and write site/index.html."""
import json
import re
from pathlib import Path

here = Path(__file__).parent
lines = json.dumps(json.loads((here / "lines.json").read_text()), separators=(",", ":"))


def ring(file, name, step):
    """A lighter copy of a border, only for asking whether a visitor is inside it."""
    text = (here / file).read_text()
    points = json.loads(re.search(r"const " + name + r"=(\[.*?\]);", text).group(1))
    return json.dumps([[round(x), round(y)] for x, y in points[::step]], separators=(",", ":"))


page = (here / "page.html").read_text().replace("@@LINES@@", lines)
page = page.replace("@@FIND@@", json.dumps({k: [x, y] for k, x, y in json.loads((here / "finds.json").read_text())}, separators=(",", ":")))
page = page.replace("@@RIV@@", ring("geo.js", "GODAVARI", 9))
page = page.replace("@@TRI@@", ring("geo.js", "TRIMBAK", 5)).replace("@@DIS@@", ring("geo-district.js", "DISTRICT", 6))
(here / "site/index.html").write_text(page)
