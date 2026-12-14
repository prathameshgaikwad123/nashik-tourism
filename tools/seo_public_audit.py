#!/usr/bin/env python3
"""Bounded, read-only public HTML audit. Python 3.10+, no dependencies.
Not a renderer, ranking tool, policy emulator or search-index verification tool.
"""
import argparse
import csv
import json
import re
import time
import urllib.error
import urllib.request
import xml.etree.ElementTree as ET
from collections import Counter, deque
from html.parser import HTMLParser
from pathlib import Path
from urllib.parse import urljoin, urlsplit, urlunsplit

MAX_BYTES = 5_000_000
SEEDS = ('/', '/blog/', '/kumbh-mela-2027/', '/updates/', '/sources/',
         '/editorial-policy/', '/about/', '/press/', '/advertise/', '/contact/',
         '/kumbh-mela-2027/plan-my-trip/')
SKIP_SEGMENTS = {'api', 'admin', 'wp-admin', 'login', 'logout', 'account',
                 'preview', 'draft', 'checkout', 'cart', 'auth', 'private'}


def tidy(s):
    return ' '.join(s.split())


class Page(HTMLParser):
    def __init__(self):
        super().__init__(convert_charrefs=True)
        self.title, self.h1, self.links, self.canonicals = [], [], [], []
        self.descriptions, self.robots, self.schema, self.schema_errors = [], [], [], []
        self.lang, self.og_image, self.body_chars = '', '', 0
        self.image_count, self.images_missing_alt = 0, 0
        self.in_title = self.in_h1 = self.in_body = self.in_script = self.in_style = False
        self.ld = None

    def handle_starttag(self, tag, attrs):
        a = dict(attrs)
        if tag == 'html': self.lang = a.get('lang') or ''
        if tag == 'body': self.in_body = True
        if tag == 'title': self.in_title = True
        if tag == 'h1': self.in_h1 = True; self.h1.append('')
        if tag == 'style': self.in_style = True
        if tag == 'script':
            self.in_script = True
            if (a.get('type') or '').lower().strip() == 'application/ld+json': self.ld = []
        if tag == 'a' and a.get('href'): self.links.append(a['href'])
        if tag == 'link' and 'canonical' in (a.get('rel') or '').lower().split():
            self.canonicals.append(a.get('href') or '')
        if tag == 'meta':
            name, value = (a.get('name') or '').lower(), a.get('content') or ''
            if name == 'description': self.descriptions.append(value)
            if name in ('robots', 'googlebot', 'bingbot', 'oai-searchbot'): self.robots.append(f'{name}: {value}')
            if (a.get('property') or '').lower() == 'og:image': self.og_image = value
        if tag == 'img':
            self.image_count += 1
            if 'alt' not in a: self.images_missing_alt += 1

    def handle_data(self, data):
        if self.in_title: self.title.append(data)
        if self.in_h1: self.h1[-1] += data
        if self.ld is not None: self.ld.append(data)
        if self.in_body and not self.in_script and not self.in_style: self.body_chars += len(tidy(data))

    def handle_endtag(self, tag):
        if tag == 'title': self.in_title = False
        if tag == 'h1': self.in_h1 = False
        if tag == 'body': self.in_body = False
        if tag == 'style': self.in_style = False
        if tag == 'script':
            self.in_script = False
            if self.ld is not None:
                try: self.schema.append(json.loads(''.join(self.ld)))
                except (ValueError, TypeError) as e: self.schema_errors.append(str(e))
                self.ld = None


def schema_types(obj):
    if isinstance(obj, list):
        for x in obj: yield from schema_types(x)
    if isinstance(obj, dict):
        t = obj.get('@type', [])
        if isinstance(t, str): yield t
        elif isinstance(t, list): yield from (x for x in t if isinstance(x, str))
        for v in obj.values():
            if isinstance(v, (dict, list)): yield from schema_types(v)


def main():
    p = argparse.ArgumentParser(description=__doc__)
    p.add_argument('--base', default='https://nashiktourism.com')
    p.add_argument('--out', required=True, type=Path)
    p.add_argument('--sitemap', default='/sitemap.xml')
    p.add_argument('--url-file', type=Path)
    p.add_argument('--max-pages', type=int, default=200)
    p.add_argument('--delay', type=float, default=0.5)
    args = p.parse_args()
    base = args.base.rstrip('/') + '/'
    b = urlsplit(base)
    if b.scheme not in ('http', 'https') or not b.hostname or b.username or b.password or b.path != '/':
        p.error('--base must be an HTTP(S) site origin')
    if not 1 <= args.max_pages <= 1000 or not 0.25 <= args.delay <= 60:
        p.error('Use 1–1000 pages and a 0.25–60 second request delay')
    hosts = {b.hostname}
    if b.hostname == 'nashiktourism.com' or b.hostname == 'www.nashiktourism.com':
        hosts |= {'nashiktourism.com', 'www.nashiktourism.com'}
    allowed_port = b.port

    def allowed(url):
        try:
            u = urlsplit(url)
            return (u.scheme in ('http', 'https') and u.hostname in hosts and not u.username
                    and not u.password and (u.port in (None, 80, 443) if allowed_port is None else u.port == allowed_port))
        except ValueError: return False

    def normalize(url, parent=base):
        try:
            u = urlsplit(urljoin(parent, url))
            if not allowed(u.geturl()) or u.query: return None
            path = u.path or '/'
            if any(s.lower() in SKIP_SEGMENTS for s in path.split('/')): return None
            if re.search(r'\.(?:png|jpe?g|webp|avif|gif|svg|pdf|zip|css|js|mp4|xml|txt|woff2?)$', path, re.I): return None
            return urlunsplit((u.scheme, u.netloc, path, '', ''))
        except ValueError: return None

    class Redirects(urllib.request.HTTPRedirectHandler):
        def __init__(self): self.chain = []
        def redirect_request(self, req, fp, code, msg, headers, newurl):
            self.chain.append({'status': code, 'from': req.full_url, 'to': newurl})
            if not allowed(newurl):
                raise urllib.error.HTTPError(req.full_url, code, 'Redirect outside audit scope', headers, None)
            time.sleep(args.delay)
            return super().redirect_request(req, fp, code, msg, headers, newurl)

    def fetch(url):
        time.sleep(args.delay)
        red = Redirects()
        result = {'url': url, 'status': None, 'final_url': url, 'redirects': red.chain, 'headers': {}, 'error': ''}
        if not allowed(url):
            result['error'] = 'Outside site scope'; return result, ''
        try:
            req = urllib.request.Request(url, headers={'User-Agent': 'NashikTourismOwnerSEOAudit/1.0', 'Accept': '*/*'})
            with urllib.request.build_opener(red).open(req, timeout=20) as r:
                result.update(status=r.status, final_url=r.geturl(), headers=dict(r.headers.items()))
                raw = r.read(MAX_BYTES + 1)
                if len(raw) > MAX_BYTES: result['error'] = 'Response exceeds 5 MB limit'; return result, ''
                return result, raw.decode(r.headers.get_content_charset() or 'utf-8', errors='replace')
        except urllib.error.HTTPError as e:
            result.update(status=e.code, final_url=e.geturl(), headers=dict(e.headers.items()) if e.headers else {}, error=str(e))
            e.close()
        except (OSError, ValueError) as e: result['error'] = str(e)
        return result, ''

    args.out.mkdir(parents=True, exist_ok=True)
    robots, rules = fetch(urljoin(base, '/robots.txt'))
    (args.out / 'robots.txt').write_text(rules, encoding='utf-8')
    sitemap_queue = deque([urljoin(base, args.sitemap)])
    if robots['status'] == 200:
        for line in rules.splitlines():
            if line.lower().startswith('sitemap:'):
                sitemap_queue.append(line.split(':', 1)[1].strip())
    sitemap_seen, sitemap_urls, sitemap_reports, rejected_entries = set(), set(), [], []
    while sitemap_queue and len(sitemap_seen) < 25:
        url = sitemap_queue.popleft()
        if url in sitemap_seen: continue
        sitemap_seen.add(url)
        meta, xml = fetch(url)
        try:
            root = ET.fromstring(xml)
            kind = root.tag.split('}')[-1]
            locs = [tidy(x.text or '') for x in root.findall('./*/{*}loc')]
            if kind not in ('sitemapindex', 'urlset'): raise ValueError('Unexpected XML root: ' + kind)
            if kind == 'sitemapindex': sitemap_queue.extend(u for u in locs if allowed(u))
            else:
                for loc in locs:
                    n = normalize(loc)
                    if n and allowed(loc): sitemap_urls.add(n)
                    else: rejected_entries.append(loc)
            meta.update(kind=kind, entries=len(locs))
        except (ET.ParseError, ValueError) as e: meta['xml_error'] = str(e)
        sitemap_reports.append(meta)
    seed = list(SEEDS)
    if args.url_file: seed += args.url_file.read_text(encoding='utf-8-sig').splitlines()
    intended = {n for x in seed if x.strip() and not x.lstrip().startswith('#') if (n := normalize(x.strip()))}
    queue = deque(dict.fromkeys([*(normalize(x) for x in SEEDS), *sorted(intended), *sorted(sitemap_urls)]))
    queued = set(queue)
    rows, seen = [], set()
    while queue and len(rows) < args.max_pages:
        url = queue.popleft()
        if not url or url in seen: continue
        seen.add(url)
        m, html = fetch(url)
        h = {k.lower(): v for k, v in m.pop('headers').items()}
        row = dict(m, in_sitemap=url in sitemap_urls, in_seed_inventory=url in intended,
                   content_type=h.get('content-type', ''), x_robots=h.get('x-robots-tag', ''),
                   title='', descriptions=[], canonicals=[], robots_meta=[], h1=[], lang='',
                   og_image='', body_chars=0, schema_types=[], schema_errors=[], links=[],
                   image_count=0, images_missing_alt=0, flags=[])
        flags = row['flags']
        if row['status'] != 200: flags.append('non_200_or_unavailable')
        if row['redirects']: flags.append('redirect')
        if row['in_sitemap'] and row['redirects']: flags.append('sitemap_redirect')
        if html and 'html' in row['content_type'].lower():
            page = Page(); page.feed(html); page.close()
            links = sorted({n for x in page.links if (n := normalize(x, row['final_url']))})
            row.update(title=tidy(''.join(page.title)), descriptions=page.descriptions,
                       canonicals=page.canonicals, robots_meta=page.robots, h1=[tidy(x) for x in page.h1],
                       lang=page.lang, og_image=page.og_image, body_chars=page.body_chars,
                       schema_types=sorted(set(schema_types(page.schema))), schema_errors=page.schema_errors,
                       links=links, image_count=page.image_count, images_missing_alt=page.images_missing_alt)
            if not row['title']: flags.append('missing_title')
            if len(page.descriptions) != 1 or not any(page.descriptions): flags.append('description_missing_or_multiple')
            if len(page.canonicals) != 1 or not any(page.canonicals): flags.append('canonical_missing_or_multiple')
            elif urljoin(row['final_url'], page.canonicals[0]) != row['final_url']: flags.append('canonical_differs_review')
            if re.search(r'\b(?:noindex|none)\b', ' '.join(page.robots + [row['x_robots']]), re.I): flags.append('noindex_or_none_review')
            if not any(row['h1']): flags.append('no_h1_in_raw_html')
            if page.schema_errors: flags.append('jsonld_parse_error')
            if not page.lang: flags.append('missing_html_lang')
            if page.body_chars < 200: flags.append('low_raw_body_text_review')
            for link in links:
                if link not in queued:
                    queue.append(link); queued.add(link)
        elif row['status'] == 200: flags.append('not_parsed_as_html')
        rows.append(row)
        print(f"{len(rows):3} {row['status']} {url}", flush=True)
    titles = Counter(r['title'].casefold() for r in rows if r['title'] and not r['redirects'])
    descriptions = Counter(tidy(r['descriptions'][0]).casefold() for r in rows if len(r['descriptions']) == 1 and r['descriptions'][0] and not r['redirects'])
    incoming = Counter(x for r in rows for x in r['links'])
    status = {r['url']:r['status'] for r in rows}
    for r in rows:
        if r['title'] and titles[r['title'].casefold()] > 1: r['flags'].append('duplicate_title_review')
        if len(r['descriptions']) == 1 and descriptions[tidy(r['descriptions'][0]).casefold()] > 1: r['flags'].append('duplicate_description_review')
        r['incoming_observed'] = incoming[r['url']]
        r['broken_links_observed'] = [x for x in r['links'] if status.get(x) in (404, 410)]
        if r['in_sitemap'] and not r['incoming_observed'] and r['url'] != base: r['flags'].append('orphan_candidate_partial_crawl')
        if r['broken_links_observed']: r['flags'].append('broken_internal_link')
    report = {'base':base, 'utc':time.strftime('%Y-%m-%dT%H:%M:%SZ', time.gmtime()), 'robots':robots,
              'sitemaps':sitemap_reports, 'sitemap_entries_in_scope':len(sitemap_urls), 'sitemap_rejected_entries':rejected_entries,
              'sitemap_queue_remaining':len(sitemap_queue), 'pages_audited':len(rows), 'pages_queued_not_audited':len(queue),
              'flags':dict(Counter(x for r in rows for x in r['flags'])), 'pages':rows,
              'limitations':'Raw HTML only; no robots matching, authentication, JS rendering, schema semantic validation, index status, rank or performance metrics. Candidate flags need review. Seed URLs are suggestions, not proof of intended route policy. Links with queries and sensitive route names are excluded.'}
    (args.out/'audit.json').write_text(json.dumps(report, ensure_ascii=False, indent=2), encoding='utf-8')
    if rows:
        with (args.out/'url-inventory.csv').open('w', newline='', encoding='utf-8-sig') as f:
            w = csv.DictWriter(f, fieldnames=list(rows[0])); w.writeheader()
            for r in rows: w.writerow({k:json.dumps(v, ensure_ascii=False) if isinstance(v, (list,dict)) else v for k,v in r.items()})
    print(json.dumps({k:report[k] for k in ('pages_audited','sitemap_entries_in_scope','pages_queued_not_audited','flags')}, indent=2))
    print(f'Reports: {args.out.resolve()}')


if __name__ == '__main__': main()
