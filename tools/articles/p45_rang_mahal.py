"""/blog/chandwad-rang-mahal-ahilyabai-holkar/: Rang Mahal. The 2026 tender listing was not read and is not cited; access status is stated as unknown."""
from . import kit
from .b06 import CHECKED, REP, NV, CINEHUB, DIST_POI, PUDHARI_RANGMAHAL

PATH = "/blog/chandwad-rang-mahal-ahilyabai-holkar/"


def body(fig):
    t = kit.table("Visitor questions", ["Question", "Current position"], [
        ["Admission and opening hours", "Check before you go"],
        ["Is the palace open?", "A March 2025 press report said the entrance was closed for repair work; the current position is not verified"],
        ["Restoration status", "Structural restoration by the State Archaeology Department is described; completion is not verified"],
        ["Interior photography", "Check before you go: ask for permission"],
    ])
    return """
    %(fig)s
    <h2 id="what">What is Rang Mahal?</h2>
    <p>India Cine Hub, a government film-locations directory, says the palace in Chandwad taluka was built by Maharani Ahilyabai Holkar in the 18th century and is surrounded by mountains. It says the premises hold two stepwells of about 20 by 20 metres, one north and one south of the wada, and a large old grain warehouse, and that the palace is known for wood-carved pillars and a decorative facade %(rep)s. The Nashik district page calls the Holkar-built Rangmahal a must-visit place in Chandwad and says the Renuka Mata Temple on the Nashik&ndash;Dhule road, also built by Ahilyabai Holkar, stands on the town&rsquo;s outskirts %(rep)s.</p>

    <h2 id="tunnels">What about the underground passages?</h2>
    <p>India Cine Hub describes a network of subways from the palace to places such as the Renuka Devi temple and to a well near Vinchur, built as a safe passage from enemies. A Pudhari report also says a passage to the Renuka Mata temple survives %(rep)s. These are published accounts, not an invitation to enter. We have not established the extent, dates, condition or accessibility of any passage. Do not follow unofficial directions into sealed or unstable areas.</p>

    <h2 id="open">Is Rang Mahal open to visitors?</h2>
    <p>Pudhari reported on 25 March 2025 (in Marathi) that restoration work under the Archaeology Department had dragged on for about ten years, that the site was dusty and overgrown, and that the entrance appeared closed, so visitors were turning back %(rep)s. India Cine Hub describes the palace as being restored structurally by the State Archaeology Department. We could not confirm whether it has since reopened or what visitors may enter %(nv)s. Ask the Archaeology Department or the local custodian before you make a special trip.</p>
    %(t)s

    <h2 id="visit">A responsible heritage visit</h2>
    <p>If interiors are closed, respect the restriction and enjoy the exterior where it is permitted. Never touch painted walls, climb old timber structures or enter cordoned areas. Allow time to hear local guides, but separate oral tradition from dated evidence. Pair Chandwad&rsquo;s architecture with other permitted stops such as the Renuka Mata Temple, and see our <a href="/blog/heritage-day-trips-near-nashik/">heritage day trips</a> and the <a href="/discover-nashik/">destination guide</a> for other places. India Cine Hub lists Nashik as the nearest railway station, 65 km away.</p>
    """ % {"fig": fig, "t": t, "rep": REP, "nv": NV}


SPEC = {
    "path": PATH, "parent": ("Guides", "/blog/"), "label": "Heritage", "published": CHECKED,
    "title": "Rang Mahal Chandwad: Ahilyabai Holkar's Palace",
    "h1": "Rang Mahal in Chandwad: The Holkar Palace and the Art of a Historic Wada",
    "lede": "An 18th-century palace in Chandwad taluka: what government and press sources say, and why you should confirm access before going.",
    "desc": "Rang Mahal in Chandwad, built by Ahilyabai Holkar in the 18th century, with stepwells and carved pillars. Access is unverified after a 2025 closure report.",
    "quick": "Rang Mahal is a Holkar-era palace in Chandwad taluka, Nashik district. India Cine Hub says Ahilyabai Holkar built it in the 18th century and that the State Archaeology Department is restoring it. A March 2025 report said the entrance was closed for repairs. Current access and hours are not verified, so ask locally.",
    "hero": ("/img/blog/chandwad-rang-mahal-ahilyabai-holkar-hero.webp",
             "AI-generated image of a traditional wooden Maratha-era palace courtyard with carved pillars and painted walls.",
             "Illustration: AI-generated image, not a photograph and not an exact depiction of the Rang Mahal."),
    "body": body,
    "faq": [
        ("Who built Rang Mahal?", "India Cine Hub attributes it to Maharani Ahilyabai Holkar in the 18th century."),
        ("Is Rang Mahal open to the public?", "Not verified. A March 2025 Pudhari report said the entrance appeared closed for repair work. Ask before travelling."),
        ("Can visitors explore the tunnels?", "No public tunnel access has been verified. Do not enter restricted passages."),
        ("What else is in Chandwad?", "The district page names the Renuka Mata Temple, also built by Ahilyabai Holkar, on the outskirts of town."),
        ("How far is it from Nashik?", "India Cine Hub lists Nashik as the nearest railway station, 65 km away. That is a directory figure, not a live route."),
        ("Is this the Rang Mahal in Indore?", "No. This page is about Chandwad taluka, Nashik district."),
    ],
    "sources": [
        ("Builder, century, stepwells, grain warehouse, subways, restoration and the 65 km figure", [CINEHUB]),
        ("The Holkar-built Rangmahal and the Renuka Mata Temple at Chandwad", [DIST_POI]),
        ("The 2025 report on the closed entrance and slow restoration (in Marathi)", [PUDHARI_RANGMAHAL]),
    ],
    "related": [("/blog/heritage-day-trips-near-nashik/", "Heritage day trips near Nashik"), ("/discover-nashik/", "Discover Nashik"),
                ("/blog/yeola-paithani-weaving-nashik-guide/", "Yeola Paithani guide"), ("/blog/is-nashik-worth-visiting/", "Is Nashik worth visiting?")],
}
