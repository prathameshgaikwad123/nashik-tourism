"""Generate the public question directory and a single answer on each assigned guide."""
import json
import re
from collections import defaultdict
from html import escape as esc
from pathlib import Path
from nt import pagekit
from nt.paths import ROOT, DATA

HUB = '/questions/'
TITLE = 'Nashik travel and Kumbh Mela questions'
DESCRIPTION = 'Find answers about Nashik, Trimbakeshwar and Kumbh Mela 2027. Browse visitor questions in English, Hindi and Marathi by topic.'
ASSETS = '<link rel="stylesheet" href="/visitor-questions.css" />\n<script src="/visitor-questions.js" defer></script>\n'
START = '<!-- visitor-questions:start -->'
END = '<!-- visitor-questions:end -->'
LANGS = {'en': 'English', 'hi': 'हिन्दी', 'mr': 'मराठी', 'hi-Latn': 'Hinglish', 'mr-Latn': 'Roman Marathi'}
LABELS = {
    'en': ('Visitor questions', 'Browse all questions', 'Check today’s notice', 'Confirm with the provider'),
    'hi': ('यात्रियों के सवाल', 'सभी सवाल देखें', 'आज की सूचना देखें', 'सेवा देने वाले से पुष्टि करें'),
    'mr': ('प्रवाशांचे प्रश्न', 'सर्व प्रश्न पाहा', 'आजची सूचना तपासा', 'सेवा देणाऱ्याकडे तपासा'),
}


def clean():
    # Restore hand-authored articles before calculating reading time and running earlier passes.
    for file in Path(ROOT).rglob('index.html'):
        h = file.read_text(encoding='utf-8')
        if START not in h:
            continue
        if h.count(START) != 1 or h.count(END) != 1 or ASSETS not in h:
            raise ValueError('Broken question markers ' + str(file))
        before, tail = h.split(START)
        file.write_text(before.replace(ASSETS, '') + tail.split(END)[1], encoding='utf-8')


def load_bank():
    bank = json.loads((Path(DATA) / 'visitor-questions.json').read_text(encoding='utf-8'))
    ids, prompts = set(), set()
    for q in bank['records']:
        key = q['id']
        prompt = ' '.join(q['question'].casefold().split())
        if (key in ids or prompt in prompts or not prompt or q['lang'] not in LANGS
                or not re.fullmatch('[A-Z]+-[0-9]{2}', key) or key.split('-')[0] not in bank['topics']):
            raise ValueError('Invalid or duplicate question ' + key)
        if not re.fullmatch('/(?:[a-z0-9-]+/)+', q['page']) or q['page'] == HUB:
            raise ValueError('Bad page for ' + key)
        if bool(q['answer'] and q['answer'].strip()) == (q['review'] == 'After event'):
            raise ValueError('Review answer and release status for ' + key)
        ids.add(key)
        prompts.add(prompt)
    return bank


def anchor(q):
    return 'ask-' + q['id'].lower()


def guide(url, rows, topics):
    file = Path(ROOT) / url.strip('/') / 'index.html'
    h = file.read_text(encoding='utf-8')
    if START in h or h.count('</main>') != 1 or h.count('</head>') != 1:
        raise ValueError('Unexpected guide structure ' + url)
    heading, link, _, _ = LABELS.get(url.split('/')[1], LABELS['en'])
    local = url.startswith(('/hi/', '/mr/'))
    directory_link = '' if local else f'<a href="{HUB}">{link} →</a>'
    if 'data-sponsored-disclosure' in h:
        raise ValueError('Sponsored page ' + url)
    out = [START, '<section class="vq" aria-labelledby="vq-heading"><div class="vq-top">',
           f'<h2 id="vq-heading">{heading}</h2>{directory_link}</div>']
    for q in rows:
        lang = q['lang']
        labels = LABELS.get(lang, LABELS['en'])
        ref = topics[q['id'].split('-')[0]][2]
        out.append(f'<details lang="{lang}" id="{anchor(q)}"><summary>{esc(q["question"])}</summary>')
        if q['review'] in ('Same day', 'Check provider'):
            out.append('<small>' + labels[2 if q['review'] == 'Same day' else 3] + '</small>')
        out.append(f'<p>{esc(q["answer"])}</p>')
        if ref and not local:
            out.append(f'<a class="vq-ref" lang="en" href="{esc(ref[1])}">{esc(ref[0])} ↗</a>')
        out.append('</details>')
    out.extend(['</section>', END])
    file.write_text(h.replace('</head>', ASSETS + '</head>').replace('</main>', '\n'.join(out) + '</main>'), encoding='utf-8')


def directory(topics, groups):
    crumbs = [('Home', '/'), ('Questions', HUB)]
    out = [pagekit.page_head(TITLE, 'Choose a question to open the answer in its guide. Check current local notices for changing services and access.', crumbs=crumbs, eyebrow='Visitor guide'),
           '<section class="vq vq-directory" aria-label="Question directory">',
           '<form id="vq-filter" hidden role="search">',
           '<label>Find a question<input type="search" id="vq-query" placeholder="Try Ramkund, बस or सिंहस्थ" /></label>',
           '<label>Language<select id="vq-language"><option value="">All languages</option>']
    for lang, label in LANGS.items():
        out.append(f'<option value="{lang}">{label}</option>')
    out.append('</select></label><label>Topic<select id="vq-topic"><option value="">All topics</option>')
    for code in sorted(groups, key=lambda c: topics[c][1]):
        out.append(f'<option value="{code}">{esc(topics[code][1])}</option>')
    out.append('</select></label><button type="reset">Clear</button></form><p id="vq-total" role="status"></p>')
    for section in dict.fromkeys(t[0] for t in topics.values()):
        out.append(f'<section class="vq-group"><h2>{esc(section)}</h2>')
        for code, rows in groups.items():
            if topics[code][0] != section:
                continue
            out.append(f'<details data-topic="{code}"><summary>{esc(topics[code][1])} <span>{len(rows)}</span></summary><ul>')
            for q in rows:
                out.append(f'<li lang="{q["lang"]}"><a href="{q["page"]}#{anchor(q)}">{esc(q["question"])}</a></li>')
            out.append('</ul></details>')
        out.append('</section>')
    out.append('</section>')
    pagekit.write(HUB, pagekit.render(HUB, TITLE, DESCRIPTION, '\n'.join(out), crumbs=crumbs,
                  raw_title=True, page_type='CollectionPage', extra_head=ASSETS.strip()))


def build():
    clean()
    bank = load_bank()
    by_page, groups = defaultdict(list), defaultdict(list)
    for q in bank['records']:
        if q['answer']:
            by_page[q['page']].append(q)
            groups[q['id'].split('-')[0]].append(q)
    for url, rows in by_page.items():
        guide(url, rows, bank['topics'])
    directory(bank['topics'], groups)
    print('Visitor questions:', sum(map(len, groups.values())), 'across', len(by_page), 'pages')


if __name__ == '__main__':
    build()
