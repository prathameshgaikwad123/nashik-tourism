# NashikTourism.com reel: storyboard

30 s, 1080x1920, 30 fps. 96 BPM, so one bar is 2.5 s (75 frames) and every cut lands on a bar line.
Idea: one day in Nashik, inside the site's own painted map. It opens at night, dawn breaks, and it ends when the lamps are lit again.

| Time | Picture | On-screen text |
|---|---|---|
| 0-2.5 | Ramkund at night, lamps flickering, slow push in. Text is there from the first frame. | नाशिक, एका ठिकाणी. / All of Nashik. One place. |
| 2.5-7.5 | Dawn sweeps across the city. Camera pulls back and a phone rises with the homepage building itself. A tap opens the map. | NashikTourism.com / Nashik's independent travel guide |
| 7.5-10 | The phone opens out into the full-screen map. Camera glides, pins drop on the beat. | One map. The whole city. |
| 10-12.5 | The route draws from Nashik Road Station to Ramkund; the map's pilgrim walks it. | Station to Ramkund? / Follow the line. |
| 12.5-15 | Dive into the close-up Panchavati map. The Ramkund card opens and every pin turns to Marathi. | Tap a place. / आता मराठीतही. |
| 15-17.5 | Layered cards: Sula, Igatpuri, misal (site illustrations, labelled "Illustration" as on the site). | या वीकेंडला कुठे? / Vineyards. Waterfalls. Misal. |
| 17.5-20 | Planner card: 1, 2, 3 days tapped on the beat, the day fills in. | 1, 2 or 3 days? / Your plan is ready. |
| 20-22.5 | Kumbh hub dates card with its Verified mark. | Kumbh Mela 2027 / First Amrut Snan: 2 August 2027 |
| 22.5-25 | An update card arrives with its Confirmed mark. | निघण्याआधी पाहा. / Check before you go. |
| 25-30 | Dusk, lamps come on, camera rises. Still from about 26.2 s. | logo / NashikTourism.com / Plan your Nashik trip |

## Images
Used: the painted map (day, night, Panchavati), its pins and pilgrim; Sula, Igatpuri and misal illustrations listed as owned in `docs/IMAGE-REGISTER.md`.
Map data needs "© OpenStreetMap contributors" on screen (ODbL).
Left out because the rights are unclear: `steptodown.com803697` (Panchavati), `steptodown.com223977` (Trimbakeshwar), homepage hero `rishu-bhosale-LO0KOsgTEA0-unsplash`,
`dhanashree-chavan-UY0FS2_ehh4-unsplash` (Pandavleni). The two Unsplash licences could not be checked from here.

## Run
From the repository root: `python3 -m http.server 8123`, then in `reel/`: `node shot.js 1 2 3 4 5`. Needs Playwright. Reads the site's images in place; changes nothing in the site.
Fonts: all film text, Marathi and English, is Poppins. The homepage on the phone and the map pins keep the lettering the site really uses (Montserrat, Lato, Patrick Hand SC, Baloo 2). All SIL Open Font License.
