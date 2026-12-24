# एका टिंबाची गोष्ट (the story of a little dot)

NashikTourism.com reel, 22 s, 1080x1920, 30 fps, 120 BPM (one beat = 15 frames). Status: **style frames, waiting for the owner's approval. No animation yet.**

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
`dot/` is the earlier 30 s version, kept until this one replaces it. Font: Poppins, SIL Open Font License.
