"""Build the preview page: python3 build.py [output.html]"""
import json, pathlib, re, subprocess, sys
here = pathlib.Path(__file__).resolve().parent
subprocess.run([sys.executable, 'art.py'], cwd=here, check=True)
svg = re.sub(r'(id="|href="#)(?!bub)', r'\1a-', (here/'art.svg').read_text())
i = svg.index('<g id="bub">')
svg = (svg[:i] + '<path id="routeb"/><path id="route"/>' + svg[i:]).replace('<svg ', '<svg width="2400" height="1500" aria-hidden="true" ', 1)
paths = json.dumps(json.loads((here/'paths.json').read_text()))
out = pathlib.Path(sys.argv[1]) if len(sys.argv) > 1 else here/'index.html'
out.write_text((here/'page.html').read_text().replace('@@SVG@@', svg).replace('@@PATHS@@', paths))
