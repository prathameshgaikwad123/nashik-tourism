"""Put the road lines into page.html and write site/index.html."""
import json
from pathlib import Path

here = Path(__file__).parent
lines = json.dumps(json.loads((here / "lines.json").read_text()), separators=(",", ":"))
(here / "site/index.html").write_text((here / "page.html").read_text().replace("@@LINES@@", lines))
