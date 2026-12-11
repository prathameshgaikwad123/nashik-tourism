"""/blog/trimbakeshwar-genealogy-family-records/: the pilgrim genealogy registers kept by priest families. One 2015 press report and the district page; no keeper is named."""
from . import kit
from .b04 import CHECKED, REP, NV, DIST_HIST, TOI_GENEALOGY

PATH = "/blog/trimbakeshwar-genealogy-family-records/"


def body(fig):
    bring = kit.table("What to gather before you ask", ["Information", "Why it helps"], [
        ["Your native village (and its old spelling)", "The 2015 report quotes a priest saying visitors need only give their native village and surname"],
        ["Surname, caste or community, and parents' and grandparents' names", "The report says records are allotted to priest families by community and village, so these narrow the search"],
        ["Approximate years of past family visits or ceremonies", "Helps you recognise a matching entry"],
        ["Old receipts, letters or a family priest's contact", "May lead you to the right keeper"],
    ])
    return """
    %(fig)s
    <h2 id="what-are-they">What are the Trimbakeshwar genealogy registers?</h2>
    <p>The Nashik district administration&rsquo;s history page says the Trimbakeshwar Shiva temple is the place &ldquo;where the Hindu genealogy registers at Trimbakeshwar, Maharashtra are kept&rdquo; %(rep)s. A Times of India report of 13 December 2015 gives more detail: it says Nashik has hundreds of Brahmin priest families assigned to keep genealogy registers of families from Sindh, Maharashtra, Karnataka and Gujarat, that the registers are known locally as <em>namavali</em> or <em>chopdi</em>, and that one priest&rsquo;s family had kept them for more than 300 years %(rep)s. These are the report&rsquo;s statements and a priest&rsquo;s own account. We have not seen a register, and the report is now more than ten years old.</p>
    <p>The same report says the older records are in Modi script and newer ones in Devanagari, and that a few young priests had begun digitising their own records on laptops. A register is a family or priest&rsquo;s private record, kept for religious and social purposes, not a government database, so spelling, language and organisation will differ from one keeper to another %(rep)s.</p>

    <h2 id="before-you-go">How do you start a search?</h2>
    %(bring)s
    <p>Ask older relatives first: a remembered village name or an old receipt can be worth more than a long list of recent relatives. Then try your family&rsquo;s own priest if there is one. The report quotes a priest saying visitors simply give a native village and surname, and the priest then looks for the entry; whether that still works for you depends on whether your ancestors&rsquo; visit was ever recorded, and with which family. We could not find a central office, directory or booking service, so there is no single place to ask %(nv)s.</p>

    <h2 id="cost-and-care">What about cost, privacy and proof?</h2>
    <p>The 2015 report quotes one priest saying the priests do not charge visitors for the records. We cannot say whether that is true of every keeper today, so ask about any charge for time, copying or transcription before you agree, and be wary of anyone who offers a guaranteed result for a fee %(nv)s. Do not send identity documents to an intermediary you do not know.</p>
    <p>A register can contain other families&rsquo; details, so ask before photographing a page, and do not assume you may copy a whole volume. If an entry seems to match, ask which names, places and dates support the match, write down what you were told and note any doubt rather than filling gaps. The report also quotes a priest who says courts accepted register entries in two property disputes in the 1990s; we have not checked that, and a register is not a replacement for the civil documents any authority requires.</p>

    <h2 id="online">Can you search the registers online?</h2>
    <p>We could not establish that any Trimbakeshwar register is searchable online. The 2015 report mentions only that individual priests had digitised their own records, which is not a public database. We could not read the FamilySearch collection page that a draft of this guide pointed to, so we do not describe its coverage %(nv)s. Make your first enquiry directly.</p>
    <p>This is a research visit, not a ritual booking. For ancestor rites at Trimbakeshwar and Ramkund, see our <a href="/blog/pind-daan-nashik-kumbh-mela-2027/">Pind Daan guide</a>; for the town itself, see the <a href="/discover-nashik/trimbakeshwar/">Trimbakeshwar page</a> and the <a href="/blog/trimbakeshwar-to-nashik-distance-route/">Nashik to Trimbakeshwar guide</a>. Plan a research visit outside peak Kumbh days if you can, and confirm access with your keeper before you travel.</p>
    """ % {"fig": fig, "bring": bring, "rep": REP, "nv": NV}


SPEC = {
    "path": PATH, "parent": ("Guides", "/blog/"), "label": "Heritage", "published": CHECKED,
    "title": "Trimbakeshwar Genealogy Records: Tracing Your Family",
    "h1": "Can You Trace Your Family Tree in Trimbakeshwar? A Guide to the Pilgrimage Genealogy Registers",
    "lede": "What the district page and a 2015 press report say about the priest-kept registers, how to prepare a search and what remains unconfirmed.",
    "desc": "Trimbakeshwar genealogy registers (namavali): what a 2015 report and the district page say, what to bring and what is unconfirmed.",
    "quick": "Some priest families at Nashik and Trimbakeshwar keep hereditary genealogy registers, called namavali or chopdi. A 2015 Times of India report quotes a priest saying visitors need only give a native village and surname. There is no central office, so ask a keeper directly before travelling, and treat any match as evidence to interpret.",
    "hero": ("/img/blog/trimbakeshwar-genealogy-family-records-hero.webp",
             "AI-generated image of a priest in a white dhoti writing in a large old ledger among stacks of bound red registers, with a stone temple behind.",
             "Illustration: AI-generated image, not a photograph of a real priest, register or temple."),
    "body": body,
    "faq": [
        ("Are there genealogy registers at Trimbakeshwar?", "The Nashik district page says Hindu genealogy registers are kept at Trimbakeshwar, and a 2015 Times of India report describes priest families who keep them."),
        ("What do I need to start a search?", "Your native village, surname, community and the names of parents and grandparents, plus any old receipts. The report quotes a priest saying a village and surname are the starting point."),
        ("Will I find my family?", "Not necessarily. Whether an ancestor's visit was recorded, and which priest family holds it, decides what exists. No result can be promised."),
        ("Is there a fee?", "One priest quoted in 2015 said priests do not charge visitors. We have not confirmed current practice, so ask first."),
        ("Can I photograph the register?", "Ask the keeper first. Pages can hold other families' details, and permission for one entry is not permission to copy a volume."),
        ("Are the registers legal proof?", "Treat them as historical and religious records, not a substitute for the civil documents an authority requires."),
    ],
    "sources": [
        ("The Trimbakeshwar temple as the place where the Hindu genealogy registers are kept", [DIST_HIST]),
        ("Priest families keeping namavali or chopdi registers, the village-and-surname search, the scripts, digitisation and the priest's remarks on fees and courts", [TOI_GENEALOGY]),
    ],
    "related": [("/blog/pind-daan-nashik-kumbh-mela-2027/", "Pind Daan in Nashik"), ("/discover-nashik/trimbakeshwar/", "Trimbakeshwar"),
                ("/blog/trimbakeshwar-to-nashik-distance-route/", "Nashik to Trimbakeshwar"), ("/kumbh-mela-2027/", "Kumbh Mela 2027 hub")],
}
