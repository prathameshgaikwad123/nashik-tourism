"""/blog/nashik-kumbh-dhwajarohan-dhwajavatarana/: the opening and closing flag ceremonies. Dates are the Authority's; the opening has already happened."""
from . import kit
from .b06 import CHECKED, REP, NV, DIS, NTKMA_OPEN, NTKMA_CLOSE, NTKMA_CAL, NTKMA_LIVE

PATH = "/blog/nashik-kumbh-dhwajarohan-dhwajavatarana/"


def body(fig):
    t = kit.table("The three ceremonies, from the Authority's Snan calendar", ["Ceremony", "Date and muhurat", "Status on 11 December 2026"], [
        ["Dhwajarohan (flag hoisting)", "31 October 2026, 12:02 PM", "Held. The Authority's live-stream page lists streams of the day"],
        ["Nagar Pradakshina (procession around Nashik)", "29 July 2027, time to be notified", "Upcoming. A separate procession, not a flag ceremony"],
        ["Dhwajavatarana (flag lowering)", "24 July 2028, 3:36 PM", "Upcoming. Programme to be published closer to the date"],
    ])
    return """
    %(fig)s
    <h2 id="meaning">What does the flag mean?</h2>
    <p>A <em>dhwaja</em> is a flag. The Kumbh Authority says that in Hindu tradition a sacred flag is raised to mark a festival or holy occasion, and that hoisting it at the Simhastha announces that the sacred period has begun %(rep)s. The Authority ties the Dhwajarohan to the day Jupiter (Guru) enters Simha (Leo), the alignment that gives the Simhastha its name. That is a religious and calendrical account, not a scientific claim about the river. The Authority&rsquo;s calendar also lists the hoisting as a <em>parva</em> in its own right, the Dhwaj Parv, with a muhurat.</p>

    <h2 id="dates">When do the ceremonies fall?</h2>
    %(t)s
    <p>The Dhwajarohan opened the sacred period on 31 October 2026, and the Dhwajavatarana will close it on 24 July 2028 %(rep)s. The major Mela period, with the Amrut Snans, falls between them, from 15 June to 30 September 2027, and the Authority says Parva Snan days continue after that into 2028. So the Simhastha begins in one year, peaks in the next and ends in a third. For the bathing dates themselves see <a href="/blog/kumbh-mela-2027-all-snan-dates/">the snan dates guide</a>; the flag ceremony is not an Amrut Snan.</p>

    <h2 id="sites">Where are the ceremonies held?</h2>
    <p>The Authority says each ceremony is held at the two sacred sites, Ramtirth in Nashik and Kushavarta Tirth in Trimbakeshwar, about 28 km apart, with prayers and rituals in the presence of saints, priests and devotees %(rep)s. Its live-stream listing for 31 October 2026 labels the Trimbakeshwar stream &ldquo;New Godaghat&rdquo; instead of Kushavarta Tirth %(dis)s. We have not reconciled the two labels, so check the Authority&rsquo;s notices for the exact place if you plan to attend the closing ceremony. Do not assume you can attend both sites in quick succession.</p>

    <h2 id="closing">Planning for the closing ceremony in 2028</h2>
    <p>The Authority says it will publish the programme and timings for both places closer to the date, and that official streaming, if any, will be linked on its live-streams page %(rep)s. A listing of expected broadcasts is not a guarantee of coverage. The closing falls in the monsoon, so the Authority advises rain protection, care on wet ghat steps and attention to river-level advisories. It also advises arriving early, expecting crowds and traffic restrictions, keeping children and older relatives close, agreeing a meeting point and calling 112 in an emergency. Do not book non-refundable travel on the assumption that normal access will apply %(nv)s. For the 2027 processions see our <a href="/blog/nashik-kumbh-nagar-pradakshina-2027/">Nagar Pradakshina guide</a> and the <a href="/kumbh-mela-2027/">Kumbh 2027 hub</a>.</p>
    """ % {"fig": fig, "t": t, "rep": REP, "nv": NV, "dis": DIS}


SPEC = {
    "path": PATH, "parent": ("Guides", "/blog/"), "label": "Kumbh Mela", "published": CHECKED,
    "title": "Dhwajarohan and Dhwajavatarana: Kumbh Flag Ceremonies",
    "h1": "Why Does Nashik Kumbh Mela Begin and End With a Sacred Flag?",
    "lede": "The flag hoisting on 31 October 2026 and the flag lowering on 24 July 2028: what each ceremony means, where it is held and what is still to come.",
    "desc": "Dhwajarohan opened the Nashik Simhastha on 31 October 2026; Dhwajavatarana closes it on 24 July 2028. What the flag means and where it is raised.",
    "quick": "Dhwajarohan is the sacred flag hoisting that opened the Simhastha on 31 October 2026. Dhwajavatarana is the flag lowering that closes it on 24 July 2028. The Kumbh Authority says both are held at Ramtirth in Nashik and Kushavarta Tirth in Trimbakeshwar. The Amrut Snans fall between them, in 2027.",
    "hero": ("/img/blog/nashik-kumbh-dhwajarohan-dhwajavatarana-hero.webp",
             "AI-generated image of devotees and priests raising a saffron flag beside a river ghat with temples at sunset.",
             "Illustration: AI-generated image, a representative scene only. Not a photograph, not the actual ceremony and not a depiction of any real person."),
    "body": body,
    "faq": [
        ("What is Dhwajarohan?", "The hoisting of a sacred flag that opens the Simhastha. The Authority held it on 31 October 2026, at 12:02 PM per its calendar."),
        ("What is Dhwajavatarana?", "The lowering of that flag, which closes the Simhastha. The Authority lists 24 July 2028 at 3:36 PM."),
        ("Is Dhwajarohan the first Amrut Snan?", "No. The first Amrut Snan is on 2 August 2027. The flag ceremony is a separate event."),
        ("Where are the ceremonies held?", "At Ramtirth in Nashik and Kushavarta Tirth in Trimbakeshwar, about 28 km apart, according to the Authority."),
        ("Has the opening ceremony already happened?", "Yes. It was scheduled for 31 October 2026, and the Authority's live-stream page lists streams of that day."),
        ("Can I watch the closing ceremony online?", "The Authority says official streaming, if any, will be linked on its live-streams page. Coverage is not guaranteed."),
    ],
    "sources": [
        ("The meaning of the flag, the Jupiter-in-Leo link, the two sites, 28 km, and what to expect", [NTKMA_OPEN, NTKMA_CLOSE]),
        ("Dates and muhurats for the hoisting, the Nagar Pradakshina and the lowering", [NTKMA_CAL]),
        ("The 31 October 2026 live streams and the 'New Godaghat' label", [NTKMA_LIVE]),
    ],
    "related": [("/kumbh-mela-2027/", "Kumbh Mela 2027 hub"), ("/blog/kumbh-mela-2027-all-snan-dates/", "All snan dates"),
                ("/blog/nashik-kumbh-nagar-pradakshina-2027/", "Nagar Pradakshina 2027"), ("/kumbh-mela-2027/ramkund-or-trimbakeshwar-snan/", "Ramkund or Trimbakeshwar snan")],
}
