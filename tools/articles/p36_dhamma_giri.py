"""/blog/dhamma-giri-igatpuri-vipassana-guide/: Dhamma Giri access and courses. Eligibility text not quoted (Covid-era, inconsistent)."""
from . import kit
from .b05 import CHECKED, REP, NV, VRIDHAMMA, DHAMMA_SCHEDULE, DIST_DHAMMA

PATH = "/blog/dhamma-giri-igatpuri-vipassana-guide/"


def body(fig):
    t = kit.table("What the academy publishes about visiting", ["Question", "What we read on the official site"], [
        ["Entry to the centre premises", "Only confirmed students and servers are permitted; visitors are not allowed inside"],
        ["Visiting hours", "The footer lists 10:00 a.m. to 5:00 p.m., which sits uneasily with the entry notice"],
        ["Walk-in retreat", "Not offered as far as we can tell. Courses are applied for in advance"],
        ["Cost", "Donation basis, with donations accepted only from people who have completed a course"],
    ])
    return """
    %(fig)s
    <h2 id="not-attraction">Is Dhamma Giri a tourist attraction?</h2>
    <p>No. The Vipassana International Academy at Igatpuri teaches residential ten-day Vipassana courses in the tradition of S. N. Goenka and Sayagyi U Ba Khin %(rep)s. The aim is disciplined meditation practice, not sightseeing, and the academy&rsquo;s own homepage says visitors are not allowed inside the centre premises. Plan around that: do not make a special trip only to see the grounds.</p>

    <h2 id="access">Visitor hours versus actual admission</h2>
    %(t)s
    <p>The homepage notice carries older public-health wording, and its age-eligibility lines are inconsistent, so we do not quote them. We could not confirm whether any separate visitor area is open %(nv)s. Until the academy says otherwise, treat the entry restriction as the rule and contact the centre through the details on its official site before any visit.</p>

    <h2 id="apply">How to apply for a course</h2>
    <ol>
      <li>Read the eligibility conditions and course instructions on the academy&rsquo;s website.</li>
      <li>Browse dates on the official course schedule.</li>
      <li>Choose a course you are eligible for and submit the application.</li>
      <li>Wait for actual confirmation before booking non-refundable transport.</li>
      <li>Read the arrival instructions and the rules on belongings, communication and accommodation.</li>
    </ol>
    <p>Use only the official links. No payment should be assumed necessary to secure a place, and agents promising guaranteed admission should be avoided. A ten-day residential course is not suitable for everyone automatically: check the eligibility rules and talk to a health professional and the centre if you have a medical concern. Meditation is not a replacement for medical treatment.</p>

    <h2 id="reach">Getting to Igatpuri</h2>
    <p>The academy gives its own approximate distances as 45 km from Nashik and 136 km from Mumbai on the Mumbai&ndash;Agra Highway, and describes the area as well connected by the Central Railway line %(rep)s. The district page also places the Igatpuri railway station about 4 km from Dhammagiri %(rep)s. These are approximations, not measured routes. If you are not enrolled, choose the public attractions of Igatpuri instead: see our <a href="/blog/igatpuri-vs-bhandardara/">Igatpuri vs Bhandardara</a> comparison and the <a href="/discover-nashik/igatpuri/">Igatpuri guide</a>. Do not disturb students or photograph restricted areas.</p>
    """ % {"fig": fig, "t": t, "rep": REP, "nv": NV}


SPEC = {
    "path": PATH, "parent": ("Guides", "/blog/"), "label": "Igatpuri", "published": CHECKED,
    "title": "Dhamma Giri Igatpuri: Visitor Rules and Vipassana Courses",
    "h1": "Dhamma Giri Igatpuri: Can You Visit the Vipassana Meditation Centre?",
    "lede": "The academy's own homepage says visitors are not allowed inside. Here is what it publishes, how courses are applied for, and how to reach Igatpuri.",
    "desc": "Dhamma Giri, Igatpuri: the academy says visitors are not allowed inside. How ten-day Vipassana courses work, how to apply and how to reach Igatpuri.",
    "quick": "Dhamma Giri in Igatpuri is the Vipassana International Academy, teaching residential ten-day courses. Its official homepage says only confirmed students and servers may enter and visitors are not allowed inside, although the footer lists 10 am to 5 pm. Do not assume sightseeing access. Apply through the official schedule.",
    "hero": ("/img/blog/dhamma-giri-igatpuri-vipassana-guide-hero.webp",
             "AI-generated painting of a golden meditation pagoda in a garden with green hills and mist behind.",
             "Illustration: AI-generated image, upscaled and soft. Not a photograph and not the actual academy building."),
    "body": body,
    "faq": [
        ("Can I visit Dhamma Giri just to see the pagoda?", "The academy's homepage says visitors are not allowed inside the centre premises. Ask the centre before planning a trip."),
        ("Is this the Global Vipassana Pagoda in Mumbai?", "No. Dhamma Giri is in Igatpuri. The Global Vipassana Pagoda is a different site in Mumbai."),
        ("How do I join a course?", "Read the official eligibility conditions, choose a date on the official schedule and apply. Wait for confirmation before booking travel."),
        ("Do courses cost money?", "The academy describes a donation-based tradition, with donations accepted only from people who have completed a course."),
        ("Is a ten-day course suitable for everyone?", "Not automatically. Check the eligibility rules and talk to a health professional and the centre if you have a concern."),
        ("How far is Dhamma Giri from Nashik?", "The academy gives about 45 km from Nashik and 136 km from Mumbai. These are approximations, not measured routes."),
    ],
    "sources": [
        ("Teaching tradition, entry notice, visiting hours, donations and distances", [VRIDHAMMA]),
        ("How to apply and course availability", [DHAMMA_SCHEDULE]),
        ("Igatpuri station about 4 km from Dhammagiri", [DIST_DHAMMA]),
    ],
    "related": [("/blog/igatpuri-vs-bhandardara/", "Igatpuri vs Bhandardara"), ("/discover-nashik/igatpuri/", "Igatpuri guide"),
                ("/blog/mumbai-to-nashik-train-guide/", "Mumbai to Nashik by train"), ("/discover-nashik/", "Discover Nashik")],
}
