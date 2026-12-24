# NashikTourism.com reel: storyboard, version 2

30 s, 1080x1920, 30 fps, 96 BPM (one bar = 2.5 s, cuts on bar lines). Flat 2D only: no 3D, no gradients, no AI pictures.
Idea: "one place", shown literally. A poster of Nashik shrinks into a phone, and the phone is NashikTourism.com.
Look: real photographs cut out on flat brand colours, very large Poppins, and the site's own painted map kept flat as on the site.

| Time | Picture | On-screen text |
|---|---|---|
| 0-2.2 | Tight on the carved stone of Kalaram Temple, snaps back, the word rises behind the spire | नाशिक / एका ठिकाणी. |
| 2.2-7.5 | The poster shrinks into a phone. Name lands line by line, Pandavleni hill rises, homepage scrolls in | Nashik Tourism .com / Independent guide to Nashik |
| 7.5-15 | The map fills the screen under a marigold toran. Pins drop, a marigold line runs from the station to Ramkund, the pilgrim follows, the Ramkund card opens, pins turn to Marathi | स्टेशन ते रामकुंड? / Follow the line. / आता मराठीतही. |
| 15-17.5 | Weekend: full-frame real photos, one per beat | या वीकेंडला कुठे? |
| 17.5-20 | 1, 2, 3 tapped on the beat, the day fills in, the real cave front below | How many days? / Day 1. The sacred city |
| 20-22.5 | Kumbh hub: the date as the whole picture | First Amrut Snan / 2 August 2027 |
| 22.5-25 | A real update card with its Confirmed mark | निघण्याआधी पाहा. / Check before you go. |
| 25-30 | Logo, address, the temple under the toran. Still for more than 3 s | logo / NashikTourism.com / Plan your Nashik trip |

## Photos (credit lines go in the caption)
| File | Source | Licence |
|---|---|---|
| `photos/kalaram-cut.png` | "Kalaram Temple (Back side view), Panchavati, Nashik", K. Venkataramana, Wikimedia Commons | CC0 |
| `photos/pandavleni-cut.png` | "Pandavleni Cave Nashik 07", Surajpanad, https://commons.wikimedia.org/wiki/File:Pandavleni_Cave_Nashik_07.jpg | CC BY 3.0, credit needed |
| `photos/pandavleni-hill-cut.png` | "Pandav Gufa, Nashik - panoramio (92)", Udaykumar PR, https://commons.wikimedia.org/wiki/File:Pandav_Gufa,_Nashik_-_panoramio_(92).jpg | CC BY 3.0, credit needed |

All three were cut out and colour-corrected. Bystanders were cropped out. Map: "© OpenStreetMap contributors" stays on screen.
Not used, rights unclear: the two `steptodown.com` photos and the two Unsplash photos of the site.

## Run
From the repository root: `python3 -m http.server 8123`, then in `reel/`: `npm install`, `node shot.js 1 2 3 4 5` (frames), `node render.js 0 150 0.667 renders/motion-test.mp4` (motion).
Fonts: Poppins for all film text; the phone homepage keeps the site's Montserrat and Lato. SIL Open Font License.
