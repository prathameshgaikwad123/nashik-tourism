"""Page 6: /kumbh-mela-2027/elderly-children-wheelchair-guide/ — built on the Authority's accessibility, safety and health pages and /accessible-nashik/."""
from . import kit
from .kit import chip, table

PATH = "/kumbh-mela-2027/elderly-children-wheelchair-guide/"

CSS = """    .print-checklist ul { list-style: none; padding-left: 0; }
    .print-checklist li { padding: 6px 0 6px 2rem; position: relative; }
    .print-checklist li::before { content: ""; position: absolute; left: 0; top: 0.55em; width: 1rem; height: 1rem; border: 2px solid currentColor; border-radius: 3px; }
    .print-note { font-size: 0.9rem; }
    @media print {
      body > header, body > footer, .skip-link, .page-head, .sidebar, .kumbh-strip, .breadcrumb, .byline, .quick-answer, .status-notice,
      .verify-block, .source-list, .trip-cta, .print-note, .article-nav, .reading-progress, [data-reading-progress] { display: none !important; }
      .article-body > *:not(.print-checklist) { display: none !important; }
      .print-checklist { display: block !important; }
      .print-checklist h2 { font-size: 18pt; margin-bottom: 8pt; }
      .print-checklist li { font-size: 12pt; }
      .article-wrap { display: block; padding: 0; }
    }"""

CHECKLIST = [
    "Photo ID for every adult (original)",
    "Regular medicines for the whole stay plus about two weeks extra, and a copy of the prescription",
    "Ayushman Bharat or MJPJAY card, if you have one",
    "A card in the pocket of each child and elderly member: name, a relative's mobile number, and where you are staying",
    "A wristband or tag with the same details, for children and anyone who may become confused",
    "Meeting point for each stage of the day, agreed and written down",
    "Raincoat (better than an umbrella in a crowd), light torch, water bottle, dry change of clothes",
    "ORS packets, hand sanitiser, a face mask",
    "Walking stick, wheelchair, hearing aid or other aids you rely on, with spare batteries",
    "For infants: feeds, nappies, a change of clothes, and a sling or carrier rather than a pram",
    "Name of the outer parking and the inner parking you used, so you can find your way back",
    "Helpline numbers written on paper: 112, 108, 104, 1098, 181",
]


def body(fig):
    dates = table("Dates to avoid if you are elderly, unwell, pregnant or with small children", ["Amrut Snan", "Date"], [
        ["First", "%s %s" % (kit.snan_date("kumbh.snan.1"), chip("kumbh.snan.1"))],
        ["Second", "%s %s" % (kit.snan_date("kumbh.snan.2"), chip("kumbh.snan.2"))],
        ["Third, Nashik (Ramtirth)", "%s %s" % (kit.snan_date("kumbh.snan.3.nashik"), chip("kumbh.snan.3.nashik"))],
        ["Third, Trimbakeshwar (Kushavarta)", "%s %s" % (kit.snan_date("kumbh.snan.3.trimbak"), chip("kumbh.snan.3.trimbak"))],
    ])
    access = table("What is announced for wheelchair users, older pilgrims and families", ["Need", "What we know", "Status"], [
        ["Wheelchairs at the Mela", "Not yet announced. The Authority says arrangements will be announced as confirmed and shown on its facilities map.", chip("kumbh.accessibility.arrangements")],
        ["Accessible toilets", "Not yet announced.", chip("kumbh.accessibility.arrangements")],
        ["Help desks", "Not yet announced by location. The Authority says police, volunteers and help desks will be there to help.", chip("kumbh.accessibility.arrangements")],
        ["Step-free route to the ghats", "Not yet announced. Ramkund is a working ghat reached by steps, and the steps can be wet and slippery. Our <a href=\"/accessible-nashik/\">accessibility page</a> lists each place's status.", chip("kumbh.accessibility.arrangements")],
        ["Lost and Found", "The Authority says Lost and Found services will be added to its portal. None is published yet.", chip("kumbh.accessibility.arrangements")],
    ])
    items = "".join("<li>%s</li>" % x for x in CHECKLIST)
    return """
    %(fig)s
    <p><strong>Which guide?</strong> This page is the checklist for elderly pilgrims, families with children and wheelchair users, built on the Authority&rsquo;s accessibility, safety and health pages: which day to avoid, what is announced, what to carry. For a longer planning guide written for older pilgrims and the relatives who plan for them (health preparation, choosing accommodation, mobility), read <a href="/blog/nashik-kumbh-mela-for-senior-citizens-2027/">Kumbh Mela for senior citizens</a>.</p>
    <h2 id="day">Which day is best for elderly pilgrims and families with children?</h2>
    <p>Not an Amrut Snan day. The Authority advises that if you are elderly, specially abled, unwell, pregnant or travelling with small children you avoid the Amrut Snan days, which bring the heaviest crowds in the peak monsoon %(c_adv)s. It says the Simhastha has many other auspicious bathing days, and that coming on a quieter day means a calmer darshan and a safer snan. It also suggests avoiding the busiest hours and the hottest part of the day, and allowing time to rest.</p>
    %(dates)s
    <p>The Simhastha runs from 31 October 2026 to 24 July 2028, so there is a wide choice of other dates. The Authority&rsquo;s Snan Calendar (updated 11 December 2026) now also has per-site Parvakal Muhurat lists; see our <a href="/blog/kumbh-mela-2027-all-snan-dates/#authority-parvakal-muhurat-dates">snan dates guide</a> (Reported, with no times or crowd arrangements).</p>

    <h2 id="stay">Where should you stay to walk less?</h2>
    <p>On snan days and other busy days the Authority says vehicles are kept away from the ghats: you park at the outer parking, take the official shuttle to the inner parking, and walk the rest %(c_park)s. So the aim is a room that cuts the road part of the journey, and a night spent before the snan day, because the Authority advises arriving the day before at the latest. Choose one bathing site and stay near it, as the Authority advises. Read <a href="/kumbh-mela-2027/ramkund-or-trimbakeshwar-snan/">Ramkund or Trimbakeshwar</a>, <a href="/blog/where-to-stay-nashik-kumbh-mela/">where to stay in Nashik</a> and <a href="/blog/hotels-near-trimbakeshwar/">hotels near Trimbakeshwar</a>. When you book, ask about ground-floor rooms and lifts, and get the answer in writing.</p>

    <h2 id="id">How do you keep elderly relatives and children identifiable?</h2>
    <p>The Authority recommends a card with name, phone number and address in the pocket of every child and elderly family member, and says that everyone should carry an identity card. <strong>Our own tip, which is not an official rule:</strong> add a wristband or tag with the same details, because a card in a pocket can be lost in a crowd.</p>

    <h2 id="meeting">What is a good meeting-point plan?</h2>
    <p>The Authority advises agreeing a meeting point for each stage of the journey before you set out, and noting the emergency exits as you go in. Write the meeting points down; do not rely on phones, which may not work in a large crowd. Teach children to stay where they are and go to a police officer if they are separated. Travel with a companion who can stay with an older person throughout, and do not let an elderly relative go to the ghats alone on a busy day.</p>

    <h2 id="medicine">What about medicines, heat and rain?</h2>
    <p>The Mela falls in the monsoon. The Authority's advice includes: see your doctor before the journey if you have diabetes, high blood pressure, heart, lung or kidney disease, or are pregnant or elderly; carry enough medicines for the whole stay with prescriptions; carry a raincoat, a water bottle and ORS; drink safe water and eat freshly cooked hot food; and move to shade if you feel dizzy. Go to the nearest medical post at once for chest pain, difficulty breathing, collapse, confusion or severe dehydration. The Godavari can rise within hours in heavy rain and ghats may close at short notice, so do not enter the river if a ghat is closed.</p>

    <h2 id="access">What is announced for wheelchair and toilet access?</h2>
    <p>Nothing specific yet. We state no wheelchair, ramp or toilet arrangement because the Authority has not published one.</p>
    %(access)s
    <p>Until arrangements are published, treat every ghat as reached by steps, bring your own mobility aids, and ask the Authority's help desks and police for help on the day. Our <a href="/accessible-nashik/">accessibility page</a> shows what we have and have not been able to confirm.</p>

    <h2 id="separated">What should you do if someone is separated from the group?</h2>
    <p>Tell the nearest help desk, police officer or volunteer at once, or go to the nearest police booth, and call 112. Women and children in difficulty can approach any police booth or call 181 or 1098. For an ambulance call 108, and for health advice 104 %(c_help)s. These numbers are from the Authority's FAQ; use them rather than numbers from other websites.</p>
    <p>If you would like help planning dates and where to stay, our <a href="/kumbh-mela-2027/plan-my-trip/">trip enquiry form</a> is open. It is an enquiry, not a booking.</p>

    <section class="print-checklist" id="checklist" aria-labelledby="checklist-h">
      <h2 id="checklist-h">Printable checklist</h2>
      <p class="print-note">Use your browser's print command (Ctrl or Cmd + P). Only this checklist prints.</p>
      <ul>%(items)s</ul>
      <p>Prepared from the Authority's published advice, with our own tips marked. Check <a href="/kumbh-mela-2027/live-updates/">live updates</a> before you set out.</p>
    </section>
    """ % {"fig": fig, "dates": dates, "access": access, "items": items, "c_adv": chip("kumbh.crowd.advice"), "c_park": chip("kumbh.parking.official"), "c_help": chip("safety.helplines.official")}


SPEC = {
    "path": PATH, "parent": ("Kumbh Mela 2027", "/kumbh-mela-2027/"), "label": "Kumbh Mela 2027",
    "title": "Kumbh Mela With Elderly Parents, Kids & Wheelchairs",
    "h1": "Kumbh Mela 2027 With Elderly Parents, Children or a Wheelchair",
    "lede": "How to plan Nashik Kumbh Mela 2027 if you travel with older relatives, small children or a wheelchair: which days, where to stay, what to carry, and a printable checklist.",
    "desc": "Nashik Kumbh Mela 2027 with elderly parents, kids or a wheelchair: which days to choose, where to stay, what is announced, plus a printable checklist.",
    "quick": "If you travel with elderly parents, young children or a wheelchair user, the Authority advises avoiding the Amrut Snan days and choosing a quieter day. Wheelchair, toilet and help-desk arrangements are not yet announced. Carry identity cards, medicines and a contact card for everyone, and agree meeting points.",
    "hero": ("/img/kumbh/elderly-children-guide-hero.webp", "Illustration of a family walking along a wide riverside path at dawn, a woman pushing an elderly man in a wheelchair and an elderly woman holding a child's hand", "Illustration: a stylised family scene, not a photograph."),
    "body": body, "css": CSS,
    "faq": [
        ("Is Kumbh Mela safe for elderly parents?", "The Authority advises that elderly visitors avoid the Amrut Snan days, travel with a companion, choose quieter days and hours, and talk to a doctor first. We cannot give a safety guarantee."),
        ("Can I take a wheelchair to the ghats at Nashik Kumbh?", "Not yet announced. The Authority says arrangements for wheelchairs, accessible toilets and help desks will be announced as confirmed. Ramkund is reached by steps, and steps can be wet and slippery."),
        ("Which days are best for families with young children?", "Quieter days, not the Amrut Snan days of 2 August, 31 August, 11 September and 12 September 2027. The Authority says the Simhastha has many other bathing days."),
        ("What should I do if my child gets lost?", "Tell the nearest help desk, police officer or volunteer, go to the nearest police booth, and call 112. The Child Helpline is 1098. Before you set out, put a card with name, phone and address in each child's pocket."),
        ("What medicines should I carry?", "Enough of your regular medicines for the whole stay and about two weeks extra, a copy of the prescription, and ORS. The Authority also suggests carrying your Ayushman Bharat or MJPJAY card if you have one."),
        ("Are there accessible toilets at the Kumbh?", "Not yet announced. The Authority says accessible toilets will be announced as confirmed and shown on its facilities map. We state none until it does."),
    ],
    "sources": [
        ("Avoid Amrut Snan days; travel with a companion; carry medicines, ID and a contact card; steps are slippery; arrangements to be announced", [kit.NTKMA_ACCESS]),
        ("Emergency numbers; separation advice; what to carry; health and river-safety advice; Lost and Found to be added", [kit.NTKMA_FAQ]),
        ("Park-and-ride and the walk from the inner parking; keep elderly members and children close", [kit.NTKMA_PARKING]),
        ("Amrut Snan dates; plan your visit", [kit.NTKMA_SNAN]),
        ("Crowd and ghat safety", [kit.NTKMA_SAFETY]),
    ],
    "related": [("/accessible-nashik/", "Accessible Nashik: what we can and cannot confirm"), ("/blog/nashik-kumbh-mela-for-senior-citizens-2027/", "Kumbh Mela for senior citizens"),
                ("/kumbh-mela-2027/ramkund-or-trimbakeshwar-snan/", "Ramkund or Trimbakeshwar"), ("/blog/where-to-stay-nashik-kumbh-mela/", "Where to stay in Nashik"), ("/blog/dharamshalas-ashrams-nashik-kumbh-2027/", "Dharamshalas and ashrams")],
    "dates_card": True,
}
