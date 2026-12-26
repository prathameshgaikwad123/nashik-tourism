"""Independent comparison records, separate from paid directory inventory."""
from collections import Counter
from datetime import date
from html import escape
from . import store


AREAS = ("Panchavati", "Trimbakeshwar", "Nashik city", "Nashik Road", "Gangapur Road", "Igatpuri")
KINDS = ("Hotel", "Pilgrim stay", "Resort")
SOURCE_LABELS = {
    "provider": "Property/operator website",
    "listing": "YatraDham property listing",
    "directory": "YatraDham area directory",
}


def source_kind(url):
    if url.startswith("https://yatradham.org/yatradham-destinations/"):
        return "directory"
    if url.startswith("https://yatradham.org/"):
        return "listing"
    return "provider"


def options(values, all_label):
    return f'<option value="">{all_label}</option>' + "".join(
        f"<option>{escape(value)}</option>" for value in values)


def render():
    data = store.load("stay-finder")
    rows = data["stays"]
    checked = date.fromisoformat(data["checked"]).strftime("%d %B %Y")
    area_counts = Counter(row["area"] for row in rows)
    source_counts = Counter()
    cards = []
    seen = set()
    for row in sorted(rows, key=lambda r: r["name"]):
        name, area, kind, note = [escape(row[k]) for k in ("name", "area", "type", "note")]
        source = data["sources"][row["source"]]
        if not source.startswith("https://") or name in seen or not name:
            raise ValueError("Invalid stay record: " + name)
        seen.add(name)
        if row["area"] not in AREAS or row["type"] not in KINDS:
            raise ValueError("Invalid area or stay type for " + name)
        skind = source_kind(source)
        source_counts[skind] += 1
        label = SOURCE_LABELS[skind]
        features = row["features"]
        if not set(features) <= {"Parking", "Food", "Lift"}:
            raise ValueError("Invalid facility for " + name)
        tags = "".join(f"<span>{item}</span>" for item in features)
        cards.append(f'''<div class="sf-row" data-area="{area}" data-kind="{kind}" data-source="{skind}" data-tags="{' '.join(features)}">
<div><small>{area} · {kind}</small><strong>{name}</strong><div>{note}</div></div>
<div class="sf-tags">{tags or 'Ask about facilities'}</div>
<a href="{escape(source)}" target="_blank" rel="noopener" data-stay-source data-editorial-source aria-label="{name} — {label} (opens new tab)">{label} ↗</a>
<label hidden><input type="checkbox" aria-label="Shortlist {name}"> Save</label></div>''')
    area_summary = ", ".join(f"{area} ({area_counts[area]})" for area in AREAS if area_counts[area])
    source_options = '<option value="">All sources</option>' + "".join(
        f'<option value="{k}">{v}</option>' for k, v in SOURCE_LABELS.items())
    return f'''<section id="stay-finder" aria-labelledby="sf-title">
<h2 id="sf-title">Compare {len(rows)} hotels, dharamshalas and resorts for Nashik Kumbh 2027</h2>
<p>For Ramkund, start with Panchavati. For Kushavarta, choose Trimbakeshwar. Consider Nashik Road if arriving by train, or Gangapur Road and Igatpuri only if you can arrange onward transport. Igatpuri is an overflow option, not a ghat-side stay.</p>
<p class="sf-summary"><strong>Stays by area:</strong> {area_summary}. <strong>{source_counts["provider"]} with property/operator websites</strong>, {source_counts["listing"]} with individual booking listings and {source_counts["directory"]} with area-directory sources.</p>
<div hidden id="sf-controls">
<div class="sf-fields">
<label>Area<select id="sf-area">{options(AREAS, "All areas")}</select></label>
<label>Stay type<select id="sf-kind">{options(KINDS, "All stays")}</select></label>
<label>Information source<select id="sf-source">{source_options}</select></label>
<label>Property or locality<input type="search" id="sf-search" placeholder="Search by name"></label>
</div>
<div class="sf-actions">{''.join(f'<label><input type="checkbox" value="{f}"> {f}</label>' for f in ('Parking','Food','Lift'))}
<button type="button" id="sf-reset">Clear filters</button></div>
<a hidden id="sf-ask" href="/kumbh-mela-2027/plan-my-trip/#trip-enquiry">Enquire about saved stays →</a>
<div class="sf-actions"><strong id="sf-count" role="status"></strong><button type="button" id="sf-saved" aria-pressed="false">Saved (0)</button></div>
</div>
<small>Online sources checked {checked} (separate from the article update date). These are online listings, not directly contacted properties or confirmed Kumbh bookings. Listing links are third-party booking pages; area-directory links are not individual property pages. Facilities are as listed online, not guaranteed on Snan days; a lift alone does not confirm step-free access. This comparison is independent of our paid listings.</small>
<details id="sf-list"><summary>Browse {len(rows)} stays</summary>
{''.join(cards)}
</details>
<button type="button" hidden id="sf-more">Show more stays</button>
<div class="sf-foot"><p>Comparing a particular hotel for temple darshan? See our <a href="/blog/hotels-near-trimbakeshwar/#hotel-to-temple-distances">hotel-to-Trimbakeshwar distance and directions table</a>.</p>
<p><strong>Before paying:</strong> Get a written quote for your exact dates and group size, confirm taxes, cancellation, guest eligibility, walking access and parking restrictions. Verify payment details through the provider’s own contact channel.</p>
<a href="/blog/nashik-kumbh-mela-2027-parking-shuttle-bus/#parking-route-finder">Check official-source parking and approach routes →</a><br>
<a href="/kumbh-mela-2027/plan-my-trip/#trip-budget">Estimate your trip budget →</a><br>
<a href="/kumbh-mela-2027/plan-my-trip/#trip-enquiry">Enquire about a Kumbh stay →</a>
<small id="sf-local" hidden>Saved stays remain in this tab. Choose which to include on the enquiry form.</small></div>
</section>'''
