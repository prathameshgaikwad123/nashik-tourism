# नदी एक, गोष्टी अनेक (reel 2, 30 s, 1080x1920, 30 fps)

The Godavari draws itself across a satellite map, from Brahmagiri to Nandur Madhyameshwar, and ends at the 2027 Kumbh. Not part of the website; nothing here is published by the host.

- `script.txt` the 13 spoken phrases. `voice.py` puts each on a fixed slot, so **a new voice never needs a new render**: `bash build.sh voice take.json`.
  `take.json` is the answer of ElevenLabs `/v1/text-to-speech/{voice}/with-timestamps` for that text (dates written as words).
- `film.js` the whole picture as a function of time. `render.js` adds true motion blur. `at.js` shows any moments side by side; `speed.js` finds camera jerks.
- `sound.py` original music (MuseScore General, MIT), synthesised effects, mix at -14 LUFS. No dhol or tabla.
- `final/` cover and caption. Videos and map pictures are not in git.

## Voice
The owner chose **Sampat** (ElevenLabs library voice). The API refuses library voices on the free plan (402), so the first cut has a temporary premade voice. Do not publish free-plan audio: it has no commercial licence.

## Map: sources and licences (keep the credit on screen)
- Copernicus Sentinel-2, 9 November 2026 (gaps: 7 November), free for commercial use with credit. NASA Blue Marble, public domain.
- River, lake, places, Maharashtra and Nashik outlines: OpenStreetMap (ODbL). India and states: DataMeet (CC BY 4.0), the official outline of India. Do not swap it for another.
- `bake/`: `bake_s2.py` (mosaic), `grade.py` (colours), `geo.py` (lines -> `data/geo.json`). They read downloads kept outside git: a scene list from Earth Search (`scenes.json`), GIBS tiles (`bm/`), Overpass and Nominatim answers, DataMeet `Country/` and `States/`.

## Facts
2015 to 2027 is the last Simhastha to this one; first Amrut Snan 2 August 2027 (`data/kumbh-calendar.json`). The reel shows years, not days left, so it does not go stale before the snan.
Fonts: Poppins; Marathi numerals from Noto Sans Devanagari (both SIL OFL).
