# The painted Kumbh map: workshop

The map is a page of the website, `/kumbh-mela-2027/map/`. This folder holds what paints it and what tests it.

| What | Where |
|---|---|
| The page (controls, texts, places) | `tools/kumbh-map/page.html` |
| Marathi and Hindi | `tools/kumbh-map/text.txt` |
| Dates, helplines, parking, temple notice | `data/facts.json`, `data/kumbh-map.json`, `data/updates.json` |
| The builder | `tools/build-kumbh-map.py` (run by `tools/build-all.py`) |
| The pictures | `nashiktourism/kumbh-mela-2027/map/img/`; `site/img` here is a link to that folder, so the scripts below write straight into it |
| Tests run by CI | `tools/tests/test_kumbh_map.py`, `tools/qa/kumbh-map.js` |

After changing the page or the painting: `python3 tools/build-all.py`, then serve the page's folder and run the check scripts here:
`python3 -m http.server 8123 -d nashiktourism/kumbh-mela-2027/map`, then `node check.js` and the other `check-*.js`.

**The paid print files are not on the website.** They sit in `page.html` between `//#if sales` and `//#endif`, and only the private preview has them:
`python3 build.py` writes it to `site/` (git ignores it; who is paid goes in `site/private/`, never in git). `node pay/check-pay.mjs` tests that part.
To open sales later: set up `pay/` on the host, then let the builder keep those parts for the website too.

What the page still says by hand and must be changed when the Authority announces it: shuttle times, special trains, toilets, water and first aid,
and the closures of Dugarwadi, Phalke Smarak, Rang Mahal and Sundar Narayan Temple (`page.html`). Marathi and Hindi have not been read by a native reader.

- `geo.js`: the real geography, north up. The city border is the Nashik Municipal Corporation limit: 1,640 marks from its
  modified draft plan of November 2015 (`nmc-outline.svg`, via nashikdp.com). It is not a statement of today's legal limit.
  `python3 check_border.py` proves the drawn border matches those marks. The Trimbakeshwar taluka outline is OpenStreetMap
  relation 10345697 in its true shape, at 40 px to the km against the city's 92, and moved closer. River lines: © OpenStreetMap contributors, ODbL 1.0.
- `scene.js`, `layout.js`: the scene, modelled in three.js from a fixed seed. Inside the city, rivers, ghats, parking and main
  roads follow real positions; landmarks are enlarged. Trimbakeshwar and other places outside are moved closer.
- To redraw, from this folder: `npm install`, `node render.js 2`, `python3 post.py`, `python3 slice.py`, `python3 tools/build-all.py` from the top folder.
  Needs Playwright, numpy, scipy and Pillow. These are design tools only; the site build stays standard library.
- `page.html`: controls and copy. `node check.js` tests every road, date,
  route, place, city sign and the family card at four screen sizes. `node shots.js <folder>` takes review screenshots.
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

## Evening

- `night.js` lights the same 3D scene after dark: about 4,200 lamps in the city painting and 8,400 in the district one. `render-night.js` saves
  moonlight, colour, glow, height and direction as layers; `night.py` lights every wall, step and stretch of water from those lamps by true distance.
  Build: `node render-night.js 1.5 && node render-night.js 1.5 district`, then `python3 night.py`, `python3 night.py district`, `python3 slice-night.py`.
- The browser fades to these tiles and draws only what moves: flickering diyas, floating lamps and the aarti (`sparkle` in `page.html`).
  Nothing for the evening is downloaded until a visitor asks for it. Reduced motion shows it still.

## Sound

- Bells, river, birds, crickets and the aarti are made in the browser with Web Audio. There are no recordings, so no rights to clear.
  Silent until asked for, stops when the tab is hidden, and follows what is in view. Tapping a temple rings its own bell.

## Languages

- The English sentence is the key. `tools/kumbh-map/text.txt` holds English, Marathi and Hindi on three lines each; edit it, then `python3 tools/build-kumbh-map.py`.
  A native reader must check it before launch, above all the parking and ghat names, which are transliterated and shown with the English below them.
- Lettering on the painting is drawn by the page (`LET`), so it changes language too, also on posters.
- Yatra One does not join Marathi letters when the page is marked as Marathi. Marathi therefore uses Baloo 2.
- `node check-lang.js` walks every screen in both languages for missing text, leftover English and overflow, and tests the evening and the sound.

## Panchavati map and the official list of places

- `panchavati.js`, `geo-pan.js`, `panchavati.html`: Panchavati and the old city at one true scale (2.4 px to the metre). River, lanes, bridges and most
  houses are OpenStreetMap data (ODbL 1.0, December 2026); houses in the gaps are filling. Build it like the others with `pan` as the argument:
  `node render.js 2 pan`, `python3 post.py pan`, `python3 slice.py pan`; `node render-night.js 1.5 pan`, `python3 night.py pan`, `python3 slice-night.py`.
- `node check-places.js`: every place on the owner's list from https://simhasthamahakumbh.maharashtra.gov.in/nearby-tourist-locations (read 23 December 2026)
  can be found, has directions, and has a distance or a note.
- Positions: OpenStreetMap; Talkuteshwar from the official Ghat Register. Approximate, and said so: Dutondya Maruti, All Religion Temple, Coin Museum, Dugarwadi.
- No reliable position found, so listed without a pin: Vitthal, Nilkantheshwar, Murlidhar, Tilbhandeshwar, Katya Maruti, Panchmukhi Hanuman, Kapurthala
  monuments (`PU` in `page.html`). Sources disagree about Nilkantheshwar. OpenStreetMap has a second "Sundar Narayan" and a second "Goraram"; confirm ours locally.

## First screen, My snan day, search and help

- One question on the first screen, four signboards (Snan day, Temples, Parking, Help) and a search. No tabs. Phone and desktop use the same screens;
  on a phone they sit in a sheet over the map (low, middle, high) and the map choices, sound, evening and zoom are behind one button.
- `mh()` is the height of the map that can be seen above the sheet. Use it, not `map.clientHeight`, to place anything on the map.
- My snan day asks for a day, a bathing place and a way to come, then builds `stages()`: the page, the WhatsApp message and the picture all read from it.
  Anything the Authority has not announced is drawn with a dashed ring. The plan is kept in the browser as `nk-plan`; a day that has passed is not offered.
- Toilets, water and first aid are not shown because the Authority has not published where they will be. Do not add guessed points.
- `node check-plan.js` tests all of this, also before, on and after each date. `check-lib.js` holds what the check scripts share.
- Outline check, 23 December 2026: our district and all 15 taluka borders were laid over the district map the owner downloaded from the Nashik government site.
  The district overlaps by 98% and the taluka lines follow each other; the small differences are about as wide as the lines on that map.

## Old Nashik, villages, farms and the small scenes

- `town.js`: every building, tree, farm and person between the landmarks, shared by the three maps. `TOWN` sets the mix. A wada has a black stone base,
  timber gallery, clay tiles and four wings round an open court, after published descriptions of Sarkarwada and other Nashik wadas
  (Sahapedia; Free Press Journal, "Sarkar Wada"; "Adaptive reuse of heritage structures: exploring wadas of Nashik city"). None is a portrait of one building.
- `scenes.js`: 20 small scenes on the city map. `node render.js 2` writes their places to `finds.json`; `slice.py` cuts their pictures (`f-*.webp`).
  A tap on the bare map finds one (`catch_` in `page.html`); found scenes are kept in the browser as `nk-find`. They show ordinary life, not real spots, and the page says so.
- After a change to `town.js`, repaint all three maps, day and night. `node check-find.js` tests the scenes.

## Gandhi Talav, Ramkund Chakri, Dutondya Maruti and the Gandhi memorial

- Models follow the owner's photographs. Places come from the owner's Google Earth picture (north at 47 degrees left of up, 8.7 px to the metre),
  lined up on the 16 m round building (way 361247845) and checked against the corner of the pool (relation "Ram Kund", way 55800189) in OpenStreetMap: they agree within about a metre.
- Ramkund: the Authority's Ghat Register (Ramtirth, 20.008059, 73.792475, left bank) and the label in the owner's picture agree within about 20 m. The
  OpenStreetMap point named "Ramkund" (node 4115262090) lies about 88 m further south and is wrong; do not use it. The marble tower stands on the bank just below the pool.
- Seven temples of the official list have no pin (`PU` in `page.html`). Best leads, December 2026: Nilkantheshwar near 20.0065, 73.7922 (at least two temples
  have this name) and Katya Maruti near 20.00855, 73.80107 (two listings that may copy each other). Someone with a phone at the spot should confirm.
- Sources for the text: Free Press Journal ("Demand To Rename Gandhi Lake Sparks Controversy In Nashik") and Navbharat Live (ashes immersed at Ramkund, 12 February 1948).
  There is a public debate about renaming Gandhi Talav; check the name before launch.

## Direction beam and "this way" arrow (`ways/`)
`ways/index.html` compares the painted versions of the beam (which way the phone faces) and the arrow (towards the chosen place). The owner chose
version C (small pilgrim, plain beam, small pointer), which is now in `page.html`; the folder is kept only as the comparison. The map itself stays north up. Angles are drawn without the ground's flattening,
so that the beam and the arrow stay true. The first set (diya, marigold, flag, rangoli) was turned down as too much.
The plain set stands on the true-scale Panchavati map: distance and direction to Kalaram Temple agree with its coordinates to 0.1 m and 0.2 degrees. Only the
visitor's own position is an example.

In `page.html`: purple (cream in the evening) is the visitor, orange is the place. A place's "Point me there" button, or the family meeting spot under
"Where am I?", sets `dest`; the card on the map says it in words. `compass()` reads `webkitCompassHeading` on iPhones and
`deviceorientationabsolute` elsewhere, and ignores readings that are not measured from north. The beam widens and the card says "roughly" when the phone
reports a poor compass. Without a compass there is no beam and no turning arrow, only the pointer and "140 m to the south-east". On the city painting,
which is stretched around Ramkund, the beam keeps its true angle to the pointer; pointing prefers the true-scale Panchavati map.
`check-way.js` tests all of it with a pretend position and compass. Not tested: a real phone.
Before launch: the site's headers must not switch off `geolocation`, `accelerometer`, `gyroscope` or `magnetometer` for this page.

## The ways in
`AIR` in `layout.js` is the airport's own road: gate, about 5 km south to the Mumbai-Agra highway (NH 60), which is the painted road from Dhule. It follows
OpenStreetMap (gate at 20.1104, 73.8916; meets NH 60 at 20.0724, 73.9040). It is kept out of `RD` and `FL` so that nothing else in the painting moved.
`WAY` in `page.html` draws the routes from the airport, the station and the bus stand to Ramkund along the painted roads; `check-ways-in.js` tests them.

## One landscape
The city painting (`layout.js`, 5000 x 3000 from -1200, -300) shows the country between Trimbakeshwar and Ozar at its true place, 92 px to the kilometre, with roads,
rivers, lakes, taluka borders and railway taken from the district data (`FD` turns a district point into a city point). On the page the district lies under it
all the time (`#wn` holds both, `SCX` and the others tie them): the city comes up out of the district as one zooms in (`layers`) and nothing goes away.
`post.py` paints the country round the places paler; the edges of the pictures fade out (`soft` in `slice.py`). `night.py` works the large picture at 1.4.
Only Ramkund and the temples round it are drawn larger than life. Panchavati is still a separate map that fades in, tied by Ramkund, Kalaram Temple and Sita Gufa.
The mouse wheel glides (`glideZoom`). `check-zoom.js` films the change and fails if anything jumps or the district goes away.
