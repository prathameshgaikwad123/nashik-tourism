# NashikTourism.com reel: "The Dot"

30 s, 1080x1920, 30 fps, 100 BPM: one beat is exactly 18 frames, so every landing sits on a frame and on a drum. One shape, four colours, words that act. No screen recordings.
**Idea:** the dot of "कुठे?" (where?) becomes the dot of ".com". The question every family asks on Sunday, answered by the website.

Rules: orange belongs to the dot (and the sun in the logo). Purple, marigold and cream do everything else. Full colour appears only when the dot opens onto the site's own map.
Things arrive on the beat, they do not start on it. The dot follows gravity and never stalls. The map is one unbroken camera move. Frames are averaged from several moments (motion blur).

| Beats | Time | The dot is | Text |
|---|---|---|---|
| 0-4 | 0-2.4 | the dot of the question mark | रविवारी कुठे जायचं? |
| 4-6 | 2.4-3.6 | tarri in a misal bowl | झणझणीत / Misal |
| 6-8 | 3.6-4.8 | one grape, then a bunch | द्राक्षं / Vineyards |
| 8-10 | 4.8-6 | climbs the letters | TREK |
| 10-12 | 6-7.2 | floats on the river | गोदावरी |
| 12-16 | 7.2-9.6 | swallows every word, lands in the address | सगळं एका ठिकाणी / NashikTourism.com |
| 16-20 | 9.6-12 | a pin and a window onto the map; the music drops | हा घ्या रस्ता! |
| 20-24 | 12-14.4 | the traveller on the route | स्टेशन ते रामकुंड / Follow the line. |
| 24-28 | 14.4-16.8 | waits at Ramkund | Tap a place. / आता मराठीतही! |
| 28-32 | 16.8-19.2 | hops 1, 2, 3 | किती दिवस? |
| 32-36 | 19.2-21.6 | the sun over the ghat | 2 ऑगस्ट 2027 / First Amrut Snan |
| 36-40 | 21.6-24 | the dot of "!"; the music stops too | थांबा! / Check before you go. |
| 40-44 | 24-26.4 | bounces to the sun of the logo, then to .com | logo / NashikTourism.com / Plan your Nashik trip |
| 44-50 | 26.4-30 | still | |

Map data: "© OpenStreetMap contributors" stays on screen in the map scene. The Marathi needs a native reader's check.

## Sound
The owner turned down the first ElevenLabs track and a dhol-tasha score. `dot/styles.py` writes three modern candidates for the same film: `funk`, `afro`, `hiphop` (original, synthesised, no samples).
Marks every score must hit: drop at beat 16, silence at 36, last hit at 44. The owner's ElevenLabs bounce, pop and whoosh sit low on the dot's landings; those files are kept out of this public
repository (`audio/`: 48 kHz stereo WAV).

## Run
From the repository root: `python3 -m http.server 8123`, then in `reel/`: `npm install`, `python3 dot/styles.py funk` (numpy, scipy), `node dot/render.js 0 900 1 renders/film-silent.mp4 8`
(size, then blur samples), `python3 dot/mix.py funk`, loudness with FFmpeg `loudnorm`, then join picture and sound. `node dot/at.js out.png 0 100 ...` shows single frames.
Font: Poppins, SIL Open Font License.
