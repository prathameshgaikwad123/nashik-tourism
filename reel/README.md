# Reels for NashikTourism.com: start here

Everything needed to rebuild the first reel, **एका टिंबाची गोष्ट** (28 s, December 2026), and to make the next one. Written for a new session that knows nothing about the first.

- **`STORYBOARD.md`**: the first film, scene by scene, with every timing. **`final/`**: its caption and cover. The videos are not in git; `build.sh` makes them again.
- Nothing here is part of the website. Never touch the site, its data or its build from a reel task. This repository is public: no private names, keys or unlicensed audio.

## Rebuild
```bash
bash reel/build.sh preview   # half size with sound, about 6 minutes
bash reel/build.sh           # final 30 and 60 fps, sound, cover, about 30 minutes
```
Run it in the background. The result is in `reel/renders/` (ignored by git). It ends with `qa.py`; still look at the `-sheet.jpg` it writes.

## What the owner wants (learned the hard way)
**The film**
- A story with acting, not a product demo or an ad. The website is the answer, not the subject. One audience, one feeling, one action (for the first film: *send it to the friend who keeps asking*).
- It must only be possible in Nashik: real lanes, real stops, ghats, misal, wadas, Pandavleni.
- Flat, screen-printed look. Poppins for Marathi and English. The same few inks. One hero shape. Words live inside the scene. No two scenes with the same layout. It must work with the sound off, and loop.
- **Smooth above everything.** Fast hops need about 10 frames, shapes ease into a landing, the camera glides and never stops and starts, fast movement gets real blur (never visible stacked copies).
- An effect needs a reason in the story and a build-up. "4D" means something comes out of the screen at the viewer (black bars snap in, the thing covers them). Once per film, earned, never sudden.
- Honest: show only what the site really does. Tap through the live page first and write down what happens.

**Turned down, do not offer again**
- 3D of any kind; gradients and glow; phone mockups; photo collage; anything that looks like a template ("AI slop").
- Dhol, tasha, tabla or any "typical Maharashtrian" music; the first ElevenLabs track; purely synthesised music.
- A 4D hit out of nowhere (the misal punch); seated figures that look like chess pieces; the couple on the ghat.

**How to work together**
1. Idea in plain words, with a recommendation. 2. Still frames on one board. Wait for a yes. 3. Animate one part and send the clip. Wait. 4. The rest. 5. Sound. 6. Final files: Instagram video, 60 fps version, cover, caption, music and effects separately.
- Show, do not describe. Send short clips early. Look at the finished frames yourself before sending; fix what you see first.
- Simple English, short messages, end with one clear question. Say openly what you could not check: nobody here can hear, and the Marathi needs a native reader.
- When something is rejected, find the reason and change the idea, not the decoration.

## How it is made
Plain SVG and Canvas drawn by JavaScript, one function of time, photographed frame by frame. No video AI, no libraries.

| File in `dot2/` | Job |
|---|---|
| `art.js` | Drawing kit: inks, shapes, temples, wadas, leaves, boat, pigeons, lamps, text, grain filter. **Reuse this.** |
| `film.js` | Helpers (easing, springs, keys), time curve `WARP`, scenes until 8.4 s, `seek(frame)`, dot smoothing, blur amount |
| `part2.js` | Ghat, lanes and the break (`T8`, `THUD`, `SHARD`), paper map, address, chat |
| `bake.py` | Eases the hero's path into `track.json`. **Run after every change to the two files above** |
| `render.js`, `join.py` | Frames with true motion blur, then the video |
| `at.js`, `check.js` | Any moments side by side; list of the fastest moments |
| `cues.py` | Every sound's time -> `data/cues.json` |
| `score.py`, `sfx.py`, `master.py` | Music, effects, mix at -14 LUFS |
| `notes.py`, `qa.py` | Wrong notes; final checks |
| `stills.js`, `shot.js`, `board.html` | The style frames of step 2 (older drawings, kept as a pattern for the next board) |
| `cover.html`, `cover.js` | Cover |

The painted map is read from `nashiktourism/kumbh-mela-2027/map/img/`. `data/lanes.js` holds Panchavati's real streets: keep "© OpenStreetMap contributors" on screen whenever lanes or map show.

## Making the next reel
1. New folder next to `dot2/` (for example `reel/02-name/`): copy `art.js`, `grain.png`, the tools (`at`, `bake`, `check`, `render`, `join`, `cues`, `master`, `notes`, `qa`) and replace `reel/dot2/` in their addresses. Start a new `film.js` with the helpers at the top of the old one. New story, new hero, new music.
2. 30 film frames a second, 120 BPM: a beat is 15 frames. Put hits on beats from the start; `WARP` moves them later without redrawing.
3. Text stays inside x 72-1008, y 272-1248 (Instagram covers the rest). Cover: the title must survive the centre square.
4. Deliver H.264, yuv420p, 1080x1920, AAC 48 kHz. Instagram gets the 30 fps file.

## Traps
- Render with two jobs at most, or memory runs out. Textured layers are drawn once as pictures (`RES` in `film.js`); without that a frame takes ten times longer.
- The local web server must run from the repository root on port 8123. Background commands stop after two hours.
- ElevenLabs cannot be signed in from a cloud session. Instruments: MuseScore General (MIT). Drums and textures: Sonic Pi samples (CC0). Both are free for commercial use; never use `loop_*` or `tabla_*`.
- Facts go stale. In December 2026 Trimbakeshwar Temple was closed to devotees until 31 January 2027, and the first Amrut Snan is on 2 August 2027. Check the site's data again, and never suggest the site is official.
- Before every push: `python3 tools/preflight.py` must pass (see `CLAUDE.md`). Prefix reel commits with `[CF-Pages-Skip]`.
