"""Compare quote scopes without implying live prices or inventory."""
from .render import esc

CARDS = [
    ('stay', 'Stay only', 'You have your tickets.', 'Ask for the total room cost, taxes, extra beds and early check-in.', 'Check the minimum stay.'),
    ('cab_return', 'Return cab', 'You have a room.', 'Ask for both journeys, tolls, parking and driver allowance.', 'Check the extra day charge.'),
    ('package', 'Stay + transport', 'You want one itinerary.', 'Ask for a room and travel breakdown, meals and local transfers.', 'Check pickup points and cancellation terms.'),
]


def panel():
    cards = ''.join(f"""<article><h3>{esc(title)}</h3><p>{esc(fit)}</p>
<p>{esc(scope)}</p><p>{esc(check)}</p>
<a href="#trip-fields" data-quote="{key}">Choose this option</a></article>"""
                    for key, title, fit, scope, check in CARDS)
    return f"""<div class="pkg" id="trip-enquiry">
<div class="pkg-top"><span>Nashik Kumbh 2027</span>
<div role="group" aria-label="Language" hidden id="pkg-lang">
<button type="button" lang="en">English</button>
<button type="button" lang="hi">हिन्दी</button>
<button type="button" lang="mr">मराठी</button></div></div>
<h2>Which trip option fits your plans?</h2>
<p>Compare what to ask for. Prices and availability need confirmation from the operator.</p>
<div class="pkg-grid">{cards}</div>
<p class="pkg-tip">Compare totals for the same dates and group size. Ask how far you may need to walk from the last permitted drop.</p>
<a href="#trip-fields">See all options and enquire</a> · <a href="#trip-budget">Estimate costs (English)</a>
</div>"""
