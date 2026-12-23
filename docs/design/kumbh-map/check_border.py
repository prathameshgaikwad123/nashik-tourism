"""Compare the drawn border in geo.js with the marks in nmc-outline.svg (the traced municipal limit)."""
import json, re
from pathlib import Path
import numpy as np

here = Path(__file__).parent
city = np.array(json.loads(re.search(r"const CITY=(\[.*?\]);", (here / "geo.js").read_text()).group(1)))
n = list(map(int, re.findall(r"-?\d+", re.search(r'd="(M[^"]+)"', (here / "nmc-outline.svg").read_text()).group(1))))
marks = np.cumsum(np.array(n, float).reshape(-1, 2), axis=0)
assert len(city) == len(marks) == 1640
# best rotation + one uniform scale + shift; anything left over is distortion
a, b = (p[:, 0] + 1j * p[:, 1] for p in (marks, city))
a0, b0 = a - a.mean(), b - b.mean()
k = (np.conj(a0) @ b0) / (np.conj(a0) @ a0)
off = abs(a0 * k - b0) / 92 * 1000
print(f"1640 marks, turned {np.degrees(np.angle(k)):.2f} degrees to north up; largest difference {off.max():.1f} m, average {off.mean():.1f} m")
assert off.max() < 1
