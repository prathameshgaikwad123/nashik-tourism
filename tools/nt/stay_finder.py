"""Independent comparison records, separate from paid directory inventory."""
from datetime import date
from html import escape
from . import store


def render():
    data = store.load("stay-finder")
    rows = data["stays"]
    checked = date.fromisoformat(data["checked"]).strftime("%d %B %Y")
    cards = []
    seen = set()
    for row in sorted(rows, key=lambda r: r["name"]):
        name, area, kind, note = [escape(row[k]) for k in ("name", "area", "type", "note")]
        source = data["sources"][row["source"]]
        if not source.startswith("https://") or name in seen or not name:
            raise ValueError("Invalid stay record: " + name)
        seen.add(name)
        label = "YatraDham area directory" if source.startswith("https://yatradham.org/") else "Hotel website"
        features = row["features"]
        if not set(features) <= {"Parking", "Food", "Lift"}:
            raise ValueError("Invalid facility for " + name)
        tags = "".join(f"<span>{item}</span>" for item in features)
        cards.append(f'''<div class="sf-row" data-area="{area}" data-kind="{kind}" data-tags="{' '.join(features)}">
<div><small>{area} · {kind}</small><strong>{name}</strong><div>{note}</div></div>
<div class="sf-tags">{tags or 'Ask about facilities'}</div>
<a href="{escape(source)}" target="_blank" rel="noopener" data-stay-source aria-label="{name} — {label} (opens new tab)">{label} ↗</a>
<label hidden><input type="checkbox" aria-label="Shortlist {name}"> Save</label></div>''')
    return f'''<section id="stay-finder" aria-labelledby="sf-title">
<h2 id="sf-title">Compare stays for Nashik Kumbh</h2>
<p>For Ramkund, start with Panchavati. For Kushavarta, choose Trimbakeshwar.</p>
<div hidden id="sf-controls">
<div class="sf-fields">
<label>Area<select id="sf-area"><option value="">All areas</option><option>Panchavati</option><option>Trimbakeshwar</option><option>Nashik city</option></select></label>
<label>Stay type<select id="sf-kind"><option value="">All stays</option><option>Hotel</option><option>Pilgrim stay</option></select></label>
<label>Property or locality<input type="search" id="sf-search" placeholder="Search by name"></label>
</div>
<div class="sf-actions">{''.join(f'<label><input type="checkbox" value="{f}"> {f}</label>' for f in ('Parking','Food','Lift'))}
<button type="button" id="sf-reset">Clear filters</button></div>
<div class="sf-actions"><strong id="sf-count" role="status"></strong><button type="button" id="sf-saved" aria-pressed="false">Saved (0)</button></div>
</div>
<small>Finder sources checked {checked} (separate from the article update date). These are online listings, not directly contacted properties. Area directory links are not individual property pages. Confirm room rates, availability, eligibility, distance and access directly for your dates. Facilities are as listed online; a lift alone does not confirm step-free access.</small>
<details id="sf-list"><summary>Browse {len(rows)} stays</summary>
{''.join(cards)}
</details>
<button type="button" hidden id="sf-more">Show more stays</button>
<div class="sf-foot"><a href="/kumbh-mela-2027/plan-my-trip/#trip-budget">Estimate your trip budget →</a><br>
<a href="/kumbh-mela-2027/plan-my-trip/#trip-enquiry">Enquire about a Kumbh stay →</a>
<small id="sf-local" hidden>Your shortlist clears on reload. Enquiries do not include saved stays.</small></div>
</section>'''
