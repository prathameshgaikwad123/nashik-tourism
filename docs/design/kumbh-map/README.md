# Illustrated Kumbh map: design preview

Not part of the site build and not served. Awaiting the owner's approval of the look before it becomes `/kumbh-mela-2027/map/`.

Open `site/index.html` in a browser to see it. `site/img/` holds the finished painting; the page needs nothing else except web fonts.

- `scene.js`, `layout.js`: the scene, modelled in three.js from a fixed seed. Positions are pictorial, not to scale.
- To redraw, from this folder: `npm install`, `node render.js 2`, `python3 post.py`, `python3 slice.py`, `python3 build.py`.
  Needs Playwright, numpy, scipy and Pillow. These are design tools only; the site build stays standard library.
- `page.html`: controls and copy. `node check.js` tests every road, date, route and place at four screen sizes.
- Parking rows, dates and the temple closure are typed in for the preview. Before launch they must come from `data/`
  so they expire and update with the rest of the site.
- Lettering font: Patrick Hand SC (SIL Open Font License), `ph.woff2`.
