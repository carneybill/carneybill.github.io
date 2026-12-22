#!/usr/bin/env python3
"""Check the built site's search metadata and the AI marketing content paths."""
import json
import sys
from html.parser import HTMLParser
from pathlib import Path
from urllib.parse import unquote, urlparse
import xml.etree.ElementTree as ET

root = Path(sys.argv[1] if len(sys.argv) > 1 else 'public')

class Page(HTMLParser):
    def __init__(self, html):
        super().__init__()
        self.meta, self.links, self.schemas = {}, [], []
        self.in_schema = False
        self.schema = ''
        self.feed(html)

    def handle_starttag(self, tag, attrs):
        attrs = dict(attrs)
        if tag == 'meta':
            self.meta[attrs.get('name', attrs.get('property'))] = attrs.get('content')
        if tag in ('a', 'link'):
            self.links.append(attrs)
        if tag == 'script' and attrs.get('type') == 'application/ld+json':
            self.in_schema = True
            self.schema = ''

    def handle_data(self, data):
        if self.in_schema:
            self.schema += data

    def handle_endtag(self, tag):
        if tag == 'script' and self.in_schema:
            self.schemas.append(json.loads(self.schema))
            self.in_schema = False

def path_for(url):
    path = unquote(urlparse(url).path).lstrip('/')
    return root / path / 'index.html' if urlparse(url).path.endswith('/') or not Path(path).suffix else root / path

urls = [e.text for e in ET.parse(root / 'sitemap.xml').iter('{http://www.sitemaps.org/schemas/sitemap/0.9}loc')]
assert 'https://carney.wiki/ai-in-marketing/' in urls
assert 'https://carney.wiki/thank-you/' not in urls
count = 0
for url in urls:
    path = path_for(url)
    assert path.exists(), f'Missing sitemap target: {url}'
    page = Page(path.read_text())
    assert page.meta.get('description'), f'Missing description: {url}'
    assert page.meta.get('og:description') == page.meta['description'], url
    assert page.meta.get('twitter:description') == page.meta['description'], url
    assert any(x.get('rel') == 'canonical' and x.get('href') == url for x in page.links), url
    assert len(page.schemas) == 1, f'Expected one schema graph: {url}'
    graph = page.schemas[0]['@graph']
    assert any(x.get('@type') == 'Person' and x.get('name') == 'Bill Carney' for x in graph), url
    assert 'noindex' not in page.meta.get('robots', ''), url
    count += 1

hub = Page(path_for('/ai-in-marketing/').read_text())
for link in hub.links:
    href = link.get('href', '')
    if href.startswith('/') and not href.startswith('//'):
        assert path_for(href).exists(), f'Broken guide link: {href}'
for slug in ('choose-first-ai-marketing-workflow', 'review-ai-marketing-content-before-publishing', 'measure-ai-marketing-roi'):
    source = Path('content/blog') / f'{slug}.md'
    if 'draft: true' in source.read_text().split('---', 2)[1]:
        assert not path_for(f'/blog/{slug}/').exists(), f'Draft leaked into production: {slug}'
assert 'Sitemap: https://carney.wiki/sitemap.xml' in (root / 'robots.txt').read_text()
assert 'noindex' in Page(path_for('/thank-you/').read_text()).meta['robots']
print(f'PASS: {count} sitemap pages have canonical URLs, consistent descriptions, and valid schema graphs.')
print('PASS: Guide links resolve, crawler sitemap is present, and drafts and thank-you remain out of the sitemap.')
