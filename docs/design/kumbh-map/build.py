"""The private design preview: the page as on the website, with links to the live site and the paid parts left in.
Writes site/index.html and site/lang/ (git ignores both). The website itself is built by tools/build-kumbh-map.py."""
import subprocess
import sys
from pathlib import Path

here = Path(__file__).parent
sys.exit(subprocess.call([sys.executable, here / "../../../tools/build-kumbh-map.py", "--preview", here / "site"]))
