# Illustrated Kumbh map: design preview

Not part of the site build and not served. Awaiting the owner's approval of the look before it becomes `/kumbh-mela-2027/map/`.

Serve `site/` (`python3 -m http.server 8123 -d site`) and open it. `site/img/` holds the finished painting; the page needs nothing else except web fonts.

- `geo.js`: the real geography, north up. The city border is the Nashik Municipal Corporation limit: 1,640 marks from its
  modified draft plan of November 2015 (`nmc-outline.svg`, via nashikdp.com). It is not a statement of today's legal limit.
  `python3 check_border.py` proves the drawn border matches those marks. The Trimbakeshwar taluka outline is OpenStreetMap
  relation 10345697 in its true shape, at 40 px to the km against the city's 92, and moved closer. River lines: © OpenStreetMap contributors, ODbL 1.0.
- `scene.js`, `layout.js`: the scene, modelled in three.js from a fixed seed. Inside the city, rivers, ghats, parking and main
  roads follow real positions; landmarks are enlarged. Trimbakeshwar and other places outside are moved closer.
- To redraw, from this folder: `npm install`, `node render.js 2`, `python3 post.py`, `python3 slice.py`, `python3 build.py`.
  Needs Playwright, numpy, scipy and Pillow. These are design tools only; the site build stays standard library.
- `page.html`: controls and copy. serve `site/` on port 8123, then `node check.js` tests every road, date,
  route, place, city sign and the family card at four screen sizes. `node shots.js <folder>` takes review screenshots.
- Parking rows, dates and the temple closure are typed in for the preview. Before launch they must come from `data/`
  so they expire and update with the rest of the site.
- The family card is drawn in the visitor's browser. Phone numbers are kept only in that browser and never sent.
  Its Marathi and Hindi lines need a native reader's check before launch.
- Lettering font: Patrick Hand SC (SIL Open Font License), `ph.woff2`.

## The district map and the walker

- `geo-district.js`, `district.js`, `district.html`: the whole Nashik district at one true scale (18 px to the km). The district,
  its 15 talukas, rivers, lakes and roads are OpenStreetMap data (ODbL 1.0). The Godavari east of 74.07E is Natural Earth
  (public domain) and coarser. Landmark models are enlarged but stand on their real positions.
  Build: `node render.js 2 district && python3 post.py district && python3 slice.py district`.
- `ground.js`: brushes and the renderer, shared by both paintings.
- `walker.js`: draws the pilgrim who shows where the visitor is (`site/img/walker.webp`): walk and run in eight directions, and a wave.
- The live location uses the browser's own location service, only after the visitor asks. It is never stored or sent. City positions
  are pulled towards the enlarged landmarks (`warp` in `page.html`); the text and distances always use the real coordinates.
  It needs HTTPS and does not work inside the preview frame, which offers a demo walk instead.
- `node check-walk.js`: tests the district map, zooming between the maps, and the walker with pretend phone positions.
