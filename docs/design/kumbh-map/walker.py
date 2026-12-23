"""Ink the pilgrims' frames (an outline, and the lines where one thing passes before another) and lay them on one sheet each."""
import sys
import numpy as np
from PIL import Image
from scipy.ndimage import gaussian_filter as gf, maximum_filter as mx, minimum_filter as mi, shift

INK = np.array([58, 30, 34.0])


def ink(name, k):
    a = np.asarray(Image.open(f"tw/{name}-0.png")).astype(float)
    d = np.asarray(Image.open(f"tw/{name}-1.png")).astype(float)
    al = a[..., 3] > 0
    m = np.round(d[..., 0] / 16)
    z = np.where(al, d[..., 2] / 255 * 4, 4)
    w = max(1, round(k * 0.28))
    edge = (mx(m, 2 * w + 1) != mi(m, 2 * w + 1)) & al
    # a jump in depth, not a slope: compare each point with both of its neighbours
    bend = np.maximum(*[shift(z, v, order=0, mode="nearest") + shift(z, [-q for q in v], order=0, mode="nearest") - 2 * z for v in ((w, 0), (0, w))])
    deep = (bend > 0.06) & al
    line = gf((edge & ~deep).astype(float), k * 0.11) * 0.45 + gf(mx(deep, w).astype(float), k * 0.11) * 0.8
    out = gf(mx(al.astype(float), size=2 * round(k * 0.45) + 1), k * 0.12)
    line = np.clip(line, 0, 0.88)[..., None]
    c = np.where(al[..., None], a[..., :3], INK)
    c = c * (1 - line) + INK * line
    soft = np.clip(gf(al.astype(float), k * 0.09), 0, 1)[..., None]
    c = c * soft + INK * (1 - soft)
    alpha = np.clip(np.maximum(al, out), 0, 1)
    return np.dstack([c * alpha[..., None], alpha * 255])


def small(p, size):
    q = np.dstack([np.asarray(Image.fromarray(p[..., i].astype(np.float32), "F").resize(size, Image.LANCZOS)) for i in range(4)])
    alpha = np.clip(q[..., 3:], 0, 255)
    c = np.clip(q[..., :3] / np.maximum(alpha / 255, 1e-3), 0, 255)
    return Image.fromarray(np.dstack([c, alpha]).astype(np.uint8), "RGBA")


def cell(x):
    return small(ink("%s-%d-%d" % x, 4), (144, 192))


if __name__ == "__main__":
    if sys.argv[1:] == ["test"]:
        o = Image.new("RGBA", (1620, 1560), (186, 203, 112, 255))
        for j, n in enumerate("mw"):
            for i, x in enumerate("abcdef"):
                o.alpha_composite(small(ink(f"{n}-test-{x}", 4), (270, 360)), (i * 270, j * 340))
            o.alpha_composite(small(ink(f"{n}-big", 10), (660, 880)), (j * 800 + 40, 680))
        o.convert("RGB").save("tw/test.png")
    else:
        from concurrent.futures import ProcessPoolExecutor

        for n, sheet, big in (("m", "walker", "pilgrim"), ("w", "walker-w", "pilgrim-w")):
            o = Image.new("RGBA", (24 * 144, 9 * 192))
            cells = [(n, r, c) for r in range(9) for c in range(24)]
            with ProcessPoolExecutor(4) as e:
                for (_, r, c), q in zip(cells, e.map(cell, cells)):
                    o.paste(q, (c * 144, r * 192))
            o.save(f"site/img/{sheet}.webp", quality=70, alpha_quality=70, method=6)
            b = small(ink(n + "-big", 16), (768, 1024))
            b.save(f"site/img/{big}.webp", quality=86, method=6)
            x, y, h = (394, 318, 150) if n == "m" else (394, 352, 142)
            b.crop((x - h, y - h, x + h, y + h)).resize((120, 120), Image.LANCZOS).save(f"site/img/face-{n}.webp", quality=88)
