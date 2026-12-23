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
- `walker.js`, `walker.py`: two pilgrims, one in a turban and one in a Paithani sari. They are sculpted from distance fields, posed with
  jointed legs, then inked (`site/img/walker.webp`, `walker-w.webp`): 12 walking and 12 running frames in eight directions, 24 standing.
  `node walker.js test && python3 walker.py test` draws samples to `tw/test.png`; `node walker.js new && python3 walker.py` makes everything (about 5 minutes).
- Evening lights (`lamps` in `page.html`) are drawn by the browser over the same painting. They respect reduced motion.
- The live location uses the browser's own location service, only after the visitor asks. It is never stored or sent. City positions
  are pulled towards the enlarged landmarks (`warp` in `page.html`); the text and distances always use the real coordinates.
  It needs HTTPS and does not work inside the preview frame, which offers a demo walk instead.
- `node check-walk.js`: tests the district map, zooming between the maps, and the walker with pretend phone positions.

## Posters, places and full screen

- The Poster tab draws an A4 poster (2480 x 3508) in the visitor's browser: Nashik, Trimbakeshwar, the district, or one place.
  The name typed in stays on the device. OpenStreetMap credit is printed on every poster and must stay on anything that is sold.
- Every taluka has at least one place. Harangaon, Bhivtas, Nastanpur and Malegaon Fort have approximate positions and say so.
  Sources: Peth Panchayat Samiti page (Harangaon), Deshdoot 16 July 2025 (Bhivtas), OpenStreetMap (Hatgad, Kanchana, Galna).
  Harangaon, Bhivtas, Nastanpur, Hatgad, Kanchana, Galna and Malegaon Fort have no guide on the site yet; verify them before launch.
- Road distances (`KM` in `page.html`) are the ones the site's own guides give. All others are straight lines and say so.
- `node check-more.js`: tests the snan dates, full screen, distances, every taluka and the posters.

## Passport and downloads

- The passport has 26 stamps. A stamp comes by itself when the live location is close to a place (`NEARM` in `page.html`), or by hand
  for a past visit, without a date. Stamps are kept in localStorage (`nk-pass`), never sent. The demo walk never writes to it.
  The arrival date uses the visitor's own clock; follow the site's rules for time when this becomes a real page.
- Harangaon, Malegaon Fort and Nastanpur have no exact position, so they can only be stamped by hand.
- The download window offers a free phone picture (1080 px wide) and, for Rs 99, an HD image (3300 x 4668 JPG) and a PDF. Digital files only.
  There is no follow step: Meta's spam
  policy does not allow asking for follows in return for content. https://transparency.meta.com/policies/community-standards/spam/

## The payment lock (`pay/`)

- The buyer pays Rs 99 to the owner's own UPI QR and types the 12-digit UPI transaction ID. The files open at once, for that browser, for 30 days.
  The owner chose this over checking first: nobody who paid should wait. So a made-up number also opens them. Each number works once.
- The owner compares numbers with Google Pay later on `/api/poster/desk` and closes the ones that never came. That browser must then wait
  for the owner next time. `pay/server.js` sends the print-quality art; a missing setting or an error keeps it closed.
- `site/img/h??.webp` and `d??.webp` are half-size copies for the screen. `slice.py` writes the full-quality ones to `print/`, which git ignores.
  Never commit `print/`: this repository is public.
- `node --no-warnings pay/check-pay.mjs` tests all of this, with one purchase in a real browser. Needs Node 22.
- Launch (owner): D1 database bound as `DB` with `pay/schema.sql`; private R2 bucket bound as `PRINTS` with the 32 files of `print/`;
  secrets `DESK_KEY` (24+ random characters, the desk password), `SITE_ORIGIN`, `UPI_ID` and `UPI_NAME`; the QR as `upi-qr.webp` in the bucket; a rate limit on `/api/poster/*`;
  `pay/functions/` moved to `/functions/` at the project root. Then one real Rs 99 test. None of this is active now.
- The UPI ID holds a personal name, so it and the QR never go into this repository (`test_no_personal_name_in_source_or_data`).
- Known limits: a buyer can pass on a file they bought, and anyone can take a screenshot of the map. Older commits of this branch still
  hold the full-quality art and the source that paints it, so the art must be moved out of this public repository before selling.
