"""/blog/deolali-doolally-history-nashik/: Deolali and the word 'doolally'. Dictionary and museum sources only; no cantonment access claims."""
from . import kit
from .b03 import CHECKED, REP, NV, NTKMA_FAQ, OALD, NAM_DEOLALEE, NAM_1921

PATH = "/blog/deolali-doolally-history-nashik/"


def body(fig):
    src = kit.table("What each source says about Deolali and the word", ["Source", "What it says"], [
        ["Oxford Advanced Learner's Dictionary", "&ldquo;Doolally&rdquo; is a British informal word for crazy. Word origin: early 20th century, originally <em>doolally tap</em>, Indian army slang, from Deolali (&ldquo;the name of a town near Bombay&rdquo;) plus Urdu <em>tap</em>, &ldquo;fever&rdquo;"],
        ["National Army Museum, watercolour &ldquo;Deolalee&rdquo;", "Deolali, Maharashtra, was a transit camp for British troops, later a military prison and sanatorium; it was an unpopular destination, and &ldquo;doolally&rdquo; derives from the town&rsquo;s name"],
        ["National Army Museum, 1921 photograph", "Describes a transit camp roughly 100 miles north-east of Bombay and an &ldquo;unpopular and boring posting&rdquo; said to drive soldiers mad, which the museum calls the origin of the phrase &ldquo;gone doolally&rdquo;"],
    ])
    return """
    %(fig)s
    <h2 id="the-word">Where does the word &ldquo;doolally&rdquo; come from?</h2>
    <p>British English has a slang word, <em>doolally</em>, meaning crazy. The Oxford Advanced Learner&rsquo;s Dictionary traces it to the early twentieth century, as <em>doolally tap</em> in Indian army slang, from Deolali plus the Urdu word <em>tap</em>, meaning fever %(rep)s. So the word is a nickname for a place, and the place is in Nashik district.</p>
    %(src)s
    <p>The museum&rsquo;s accounts agree on the link between the town and the word, and that the story is told about the camp&rsquo;s reputation among soldiers. The explanation for <em>why</em> a posting there was said to unsettle people is repeated as a tale (&ldquo;it was said to&hellip;&rdquo;), not shown by a source we read, so we repeat the claim only as reported, and we do not give figures for troops, deaths or patients %(nv)s.</p>

    <h2 id="deolali-today">Where is Deolali and why does it matter to a traveller?</h2>
    <p>Deolali is near Nashik city. The Kumbh Mela Authority&rsquo;s FAQ lists Deolali, Odha, Kherwadi and Kasbe Sukene among the railway stations that are also near Nashik %(rep)s, so the name will turn up on timetables and tickets during the Mela. Check which station your ticket names before you set out, because a similar-sounding stop is not the same as the main Nashik Road station.</p>

    <h2 id="visiting">What can you see, and what should you check first?</h2>
    <p>We have not confirmed which parts of the Deolali area are open to the public, nor whether any former military or camp site can be entered. Some land around Deolali may be restricted, so do not photograph or enter a military area without clear permission, and follow any signs or instructions you meet %(nv)s. If you are interested in the history rather than a visit, the two National Army Museum records and the dictionary entry are the most direct reading, and the museum&rsquo;s online collection can show other items from the period.</p>
    <p>A note on the word itself: it is an informal British term for mental unwellness, and many people find casual use of such words unkind. It is worth knowing the history without adopting the habit. For other history in the district, see <a href="/blog/pandavleni-caves-history-nashik/">Pandavleni Caves history</a> and <a href="/blog/kalaram-temple-satyagraha-nashik-1930/">the Kalaram Temple Satyagraha</a>.</p>
    """ % {"fig": fig, "src": src, "rep": REP, "nv": NV}


SPEC = {
    "path": PATH, "parent": ("Guides", "/blog/"), "label": "History", "published": CHECKED,
    "title": "Deolali and 'Doolally': The Nashik Town Behind the Word",
    "h1": "Deolali and the Word 'Doolally': The Nashik Town Behind a British Slang Term",
    "lede": "What a dictionary and the National Army Museum say about Deolali's transit camp and the slang it gave English, and what remains unconfirmed for visitors.",
    "desc": "Deolali near Nashik and the British slang word doolally: what the Oxford dictionary and the National Army Museum say about the transit camp.",
    "quick": "Doolally, British slang for crazy, comes from Deolali, a town near Nashik. Oxford's dictionary traces it to Indian army slang, doolally tap, early in the 20th century, and the National Army Museum describes Deolali as a transit camp for British troops. We could not confirm which areas visitors may enter.",
    "hero": ("/img/blog/deolali-doolally-history-nashik-hero.webp",
             "Illustration of a colonial-style bungalow with an arched veranda and potted plants, shaded by large trees beside a road.",
             "Illustration: AI-generated artwork, not a historical photograph and not a depiction of a specific building. It was enlarged from a smaller original."),
    "body": body,
    "faq": [
        ("Where does the word doolally come from?", "The Oxford Advanced Learner's Dictionary traces it to doolally tap, Indian army slang, from Deolali plus the Urdu word tap, meaning fever."),
        ("Is Deolali near Nashik?", "Yes. Deolali is a town near Nashik, and the Kumbh Mela Authority's FAQ lists the Deolali railway station among those also near Nashik."),
        ("What was Deolali used for?", "The National Army Museum describes a transit camp for British troops, later a military prison and sanatorium."),
        ("Can tourists visit the old camp?", "We could not confirm which areas are open. Do not enter or photograph a restricted area without clear permission."),
        ("Is it fine to use the word doolally?", "It is an informal term for being crazy, and some people find it unkind. Knowing its history does not require using it."),
        ("Is the story that the camp drove soldiers mad true?", "The museum records repeat it as a tale. We found no source that proves it, so we report it only as said."),
    ],
    "sources": [
        ("The meaning and word origin of doolally", [OALD]),
        ("Deolali as a transit camp, military prison and sanatorium; the link between the town and the word", [NAM_DEOLALEE]),
        ("The 1921 description of the camp and the phrase 'gone doolally'", [NAM_1921]),
        ("Deolali among the railway stations also near Nashik", [NTKMA_FAQ]),
    ],
    "related": [("/blog/pandavleni-caves-history-nashik/", "Pandavleni Caves history"), ("/blog/kalaram-temple-satyagraha-nashik-1930/", "Kalaram Temple Satyagraha"),
                ("/blog/mumbai-to-nashik-train-guide/", "Mumbai to Nashik by train"), ("/discover-nashik/", "Discover Nashik")],
}
