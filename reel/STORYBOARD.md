# NashikTourism.com reel: storyboard, version 3, "The Dot"

30 s, 1080x1920, 30 fps, 96 BPM. One shape, four colours, words that act. No screen recordings.
**Idea:** the dot of "कुठे?" (where?) becomes the dot of ".com". The question every family asks on Sunday, answered by the website.

Rules: orange belongs to the dot alone. Purple, marigold and cream do everything else. Full colour appears only inside the dot, when it opens onto the site's own map.
Lettering: Poppins Black, three offset layers. Every scene opens as a circle from where the dot lands.

| Time | The dot is | The word acts | Text |
|---|---|---|---|
| 0-2.5 | the dot of the question mark, then it falls off | leans and looks around | रविवारी कुठे जायचं? |
| 2.5-3.75 | tarri in a misal bowl | shivers with heat | झणझणीत / Misal |
| 3.75-5 | one grape, then a bunch | sways | द्राक्षं / Vineyards |
| 5-6.25 | a ball hopping up the letters | is the staircase | TREK |
| 6.25-7.5 | floats on the river | is the wave | गोदावरी |
| 7.5-10 | swallows every word, lands as the dot of .com | shrinks into one place | सगळं एका ठिकाणी / NashikTourism.com |
| 10-17.5 | a map pin, then a window onto the real map, then the traveller on the route | draws itself along the road | हा घ्या रस्ता! / Station to Ramkund |
| 17.5-20 | hops 1, 2, 3 | numbers bounce, the day fills in | किती दिवस? |
| 20-22.5 | the sun over the ghat | drops in like a splash | 2 ऑगस्ट 2027 / First Amrut Snan |
| 22.5-25 | a stop light | slams to a halt | थांबा! / Check before you go. |
| 25-30 | the dot of .com again, then still | holds | logo / NashikTourism.com / Plan your Nashik trip |

Map data: "© OpenStreetMap contributors" stays on screen in the map scene. The Marathi needs a native reader's check.

## Sound
Music and four effects were made by the owner in ElevenLabs. They are kept out of this public repository (`audio/` is ignored): put `music`, `bounce`, `pop`, `whoosh`, `bell` as 48 kHz stereo WAV in `audio/`.
The track is exactly 96 BPM. Started from its first downbeat, its lift falls on 10.0 s (the map opens) and its last hit on 26.875 s (the dot lands in .com).

## Run
From the repository root: `python3 -m http.server 8123`, then in `reel/`: `npm install`, `node dot/render.js 0 900 0.5 renders/film-silent.mp4` (use 1 for full size),
`python3 dot/mix.py`, loudness to -14 LUFS with FFmpeg `loudnorm`, then join picture and sound. `node dot/at.js out.png 0 100 ...` shows single frames.
Font: Poppins, SIL Open Font License.
