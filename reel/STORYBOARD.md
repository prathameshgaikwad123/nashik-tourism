# एका टिंबाची गोष्ट (the story of a little dot)

NashikTourism.com reel, 22 s, 1080x1920, 30 fps, 120 BPM (one beat = 15 frames). Status: style frames approved; first 8 seconds approved; **full 22 s animated (silent), waiting for the owner's approval.** Music and sound come next.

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

## Sound
Marimba, plucked strings, wood, soft bass and silence. No dholki, tabla or bansuri: the owner turned down traditional music. Must hit: silence 12-12.5, payoff 12.5, last landing 19-20, a small open ending that loops.

## Run
From the repository root: `python3 -m http.server 8123`. In `reel/`: `npm install`, `node dot2/shot.js renders/v3 1` (all frames; add numbers for single ones), `dot2/board.html` is the overview.
Film: `node dot2/render.js 1 <frames dir>` then `python3 dot2/join.py <frames dir> out.mp4` (numpy, Pillow, FFmpeg). `node dot2/at.js out.jpg .2 12 60 62 200-220/11` shows single moments,
`node dot2/check.js` lists every moment where the dot jumps or leaves the frame (only the squashes at contact should appear).

## How the scenes connect (no cuts)
Push into the "?" -> the dot leaves, then falls through its own empty hole -> misal; steam becomes the vineyard sky -> falls from the grapes past the hill crest -> TREK; close-ups and the full mountain are one drawing.
Contacts (frame): message 12, pop 53, splash 75, eruption 104, grapes 120, falls 150, T 165, R 176, E 191, hits K 208, back on E 217, crumb 223, leap 232, summit 240.
The rings round the dot on the peak turn into the dusk sky, the town rises -> the sun sinks, its reflection gathers into the dot -> dark water becomes the lanes -> freeze -> it slams down and the paper map unfolds
-> the map folds away -> the address -> the address shrinks into the chat reply -> next chat -> the dot lands in the new question mark. Frame 659 and frame 0 are identical, pixel for pixel.
Contacts: lifts off 254, stillness 284-316, crossing 335, wrong turns 340 and 350, sign 346, **freeze 355-367**, lands on the map 375, tap 425, stops 440 / 455 / 470 / 484 / 498, address landing 535, peek 550, its place 570,
Marathi line 577, reply 618, swipe 637, new question mark 655. `part2.js` holds everything after 8.4 s.
`dot/` is the earlier 30 s version, kept until this one replaces it. Font: Poppins, SIL Open Font License.
