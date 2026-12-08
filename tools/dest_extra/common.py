"""PR G shared blocks for the rebuilt destination pages: the answer box and the facts table (Fact / Value / Source / Checked on).

Every row carries its own status chip. Nothing here is marked Verified: rows are 'reported' (read on a named page on a named date) or 'not_verified'.
"""
from nt import aeo
from nt.render import esc, ext_link, fmt_date


def answer_box(items, label="Quick answers"):
    """items: [(html text, status, checked date)] -> a short bullet list directly under the H1. Each bullet shows its status and date."""
    lis = "".join('<li>%s %s</li>' % (t, aeo.claim(st, None, None, d, short=False)) for t, st, d in items)
    return ('<aside class="quick-answer answer-box" aria-label="%s"><p class="qa-label">%s</p><ul class="answer-list">%s</ul></aside>'
            % (esc(label), esc(label), lis))


def facts_table(rows, caption):
    """rows: [(fact, value html, status, (source name, url|None), checked date|None)]"""
    body = []
    for fact, val, st, src, d in rows:
        n, u = src
        s = ext_link(u, esc(n), item="keyfact") if u else esc(n)
        body.append('<tr><th scope="row">%s</th><td>%s %s</td><td>%s</td><td>%s</td></tr>' % (
            esc(fact), val, aeo.claim(st, short=True), s, esc(fmt_date(d, short=True)) if d else '<span class="muted">Not checked</span>'))
    return ('<div class="table-scroll" tabindex="0" role="region" aria-label="%s"><table class="key-facts wrap-text"><caption>%s</caption>'
            '<thead><tr><th scope="col">Fact</th><th scope="col">Value</th><th scope="col">Source</th><th scope="col">Checked on</th></tr></thead>'
            '<tbody>%s</tbody></table></div>' % (esc("Table: " + caption), esc(caption), "".join(body)))
