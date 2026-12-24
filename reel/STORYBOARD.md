# एका टिंबाची गोष्ट (the story of a little dot)

NashikTourism.com reel, 28 s, 1080x1920, rendered at 60 fps, 120 BPM (56 beats). Status: picture approved; final build with new music and effects.

- **Goal:** share it. A Nashikkar sends it to the friend who keeps asking where to go in Nashik.
- **Audience:** the Nashikkar everyone asks. **Metaphor:** the dot that began the question becomes part of the answer.
- **Rules:** orange belongs to the dot. Flat inks, screen-print grain, no glow, no 3D. Words live in the scene (menu card, crate, step, street sign). Poppins for both scripts, always crisp.
  Movement needs a reason; no repeated bounce; blur only on fast movement (at least 16 samples).

| Frame | Time | What happens | Words |
|---|---|---|---|
| 1 | 0-1 | Empty cream. A friend's message, then a second one | भाऊ, नाशिकमध्ये कुठे फिरायचं? / आणि Google कर म्हणू नकोस |
| 2 | 1-2 | Close-up: the dot looks around and escapes the question mark | |
| 3 | 2-3.8 | Sinks into the misal, pause, shoots out | मिसळ पाव |
| 4 | 3.8-5.5 | Hides among the grapes, a grape moves, caught | नाशिकची द्राक्षं |
| 5 | 5.5-7.5 | T easy, R higher, E barely, misses K, pause | TREK |
| 6 | 7.5-8 | Dramatic leap; the camera pulls back to the Pandavleni hill | TREK |
| 7 | 8-10 | The dot is the sun over the ghats; almost still | गोदाघाट |
| 8 | 10-12.5 | Lost in the lanes; left, back, right; freeze and silence from 12 s | पण जायचं कसं? |
| 9 | 12.5-14 | Lands on Ramkund; the paper map unfolds | |
| 10 | 14-17.5 | One tap on the site's real walk, five stops | पंचवटी पायी |
| 11 | 17.5-20 | Becomes the dot of the address | NashikTourism.com / चला, नाशिक फिरूया! |
| 12 | 20-22 | The address is the chat reply; the next friend asks; the dot jumps to the new question | loop to frame 1 |

## Checked on the live map (24 December 2026)
- "पंचवटी पायी" (Temples tab) shows five numbered stops: Ramkund, Kapaleshwar, Kalaram, Sita Gufa, Naroshankar. Label names, order and line match the site. The film button is a larger drawing of that list entry.
- Not shown, because the site does not offer it or it would mislead: parking at Ramkund (parking covers Kumbh arrival roads only) and walking times or distances (the site gives only a straight-line total).
- Trimbakeshwar's closure and the snan date go in the caption.
- "© OpenStreetMap contributors" stays on frames 8 to 10 (`data/lanes.js` holds the real lanes).

## Sound (all new for this film)
- **Music** `dot2/score.py`: 120 BPM, G major, written for the picture. Recorded instruments from MuseScore General (MIT); drums from the Sonic Pi sample pack (CC0). No loops, nothing traditional, nothing from earlier attempts.
  Curious opening, groove from the grapes on, trips when the dot hits the K, warm sunset, a ticking clock when it is lost, **digital silence** 14.9-15.4 s, the break at 16.25 s, chorus when the pin stabs the map (17.25 s), home at 24.5 s.
- **Effects** `dot2/sfx.py`: own synthesis plus CC0 recordings. Times come from `data/cues.json`. The dot's signature is D then G.
- **Mix** `dot2/master.py`: -14 LUFS, true peak under -1 dBTP. Needs `apt-get install fluidsynth musescore-general-soundfont sonic-pi-samples` and `pip install mido pyloudnorm scipy numpy`.
- Order: `score.py`, `sfx.py`, `master.py`. ElevenLabs is not used: its account cannot be reached from here and the owner turned down that track.

## Run
From the repository root: `python3 -m http.server 8123`. In `reel/`: `npm install`, `node dot2/shot.js renders/v3 1` (all frames; add numbers for single ones), `dot2/board.html` is the overview.
Film: `python3 dot2/bake.py` (after any change to `film.js` or `part2.js`), `node dot2/render.js 1 <frames dir>`, `python3 dot2/join.py <frames dir> out.mp4` (numpy, scipy, Pillow, FFmpeg). `node dot2/at.js out.jpg .2 12 60 62 200-220/11`
shows single moments, `node dot2/check.js` lists the fastest moments; stretch and size must change gradually there.

## Smoothness
- The table above and the contact list below use the scene clock of the 22 s version. `WARP` in `film.js` says when each moment really happens; fast hops get about 1.5 times more frames, so with the longer lanes scene the film is 28 s.
- `bake.py` eases the dot's contact point, size and shape over time, so it swells into a landing and never snaps. The TREK camera follows a time-averaged path and does not stop between hops.

## The one "4D" moment (idea approved, animated)
Something comes out of the screen at the viewer. It must be earned, so there is only one, and the story causes it. The misal punch was tried and dropped: it came from nowhere.
**The map breaks the screen open** (`dot2/idea.js` draws the stills, `dot2/idea.html` is the board): the dot is lost; with every dead end pure black closes in from top and bottom; every way fails; the dot is crushed flat in total silence;
it pushes back, the black bends and cracks; it breaks out at the viewer as the location pin; the map pours out through the broken screen. It replaces the bordered card in the lanes scene.
Film frames (30 a second): lost 353.5, question 367.5, thuds 397.5 / 412.5 / 420 / 427.5 / 431.25 / 435 / 438.75, **crushed 442.5**, silence, failed push 463-472.5, second push 474, **break 487.5**, held to 505.5, the pin stabs the map 517.5.
All in `part2.js`: `T8`, `THUD`, `RUN`, `CRK`, `SHARD`. The black is cut into pieces that fit exactly, so it is whole until the break and then really flies apart.

## How the scenes connect (no cuts)
Push into the "?" -> the dot leaves, then falls through its own empty hole -> misal; steam becomes the vineyard sky -> falls from the grapes past the hill crest -> TREK; close-ups and the full mountain are one drawing.
Contacts (frame): message 12, pop 53, splash 75, eruption 104, grapes 120, falls 150, T 165, R 176, E 191, hits K 208, back on E 217, crumb 223, leap 232, summit 240.
The rings round the dot on the peak turn into the dusk sky, the town rises -> the sun sinks, its reflection gathers into the dot -> dark water becomes the lanes -> freeze -> it slams down and the paper map unfolds
-> the map folds away -> the address -> the address shrinks into the chat reply -> next chat -> the dot lands in the new question mark. Frame 659 and frame 0 are identical, pixel for pixel.
Contacts: lifts off 254, stillness 284-316, crossing 335, wrong turns 340 and 350, sign 346, **freeze 355-367**, lands on the map 375, tap 425, stops 440 / 455 / 470 / 484 / 498, address landing 535, peek 550, its place 570,
Marathi line 577, reply 618, swipe 637, new question mark 655. `part2.js` holds everything after 8.4 s.
