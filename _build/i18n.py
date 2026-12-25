"""Build the German site in de/ from the English pages, and add the EN/DE switch.

Run from the site folder after gen.py:  python3 _build/i18n.py .
Translations live in _build/de_strings.py. Any English text without a
translation is listed at the end so nothing slips through.
"""
import os, sys, re, html
from html.parser import HTMLParser
from PIL import Image

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from de_strings import DE, KEEP

ROOT = os.path.abspath(sys.argv[1] if len(sys.argv) > 1 else '.')
SITE = 'https://ninaralsaed.github.io/'
PDF_EN, PDF_DE = 'Ninar-Alsaed-Portfolio.pdf', 'Ninar-Alsaed-Portfolio-DE.pdf'
PAGES = ['index.html', 'about.html', 'contact.html'] + \
        ['projects/' + f for f in sorted(os.listdir(os.path.join(ROOT, 'projects'))) if f.endswith('.html')]
TATTR = {'alt', 'aria-label', 'title', 'placeholder'}
missing = set()


def is_asset(v):
    if not v or v.startswith(('#', 'http:', 'https:', 'mailto:', 'tel:', 'data:', '//')):
        return False
    return not re.sub(r'[?#].*$', '', v).endswith('.html')


def tr(text):
    core = text.strip()
    if not core or not any(c.isalpha() for c in core):
        return text
    if core in DE:
        lead = text[:len(text) - len(text.lstrip())]
        trail = text[len(text.rstrip()):]
        return lead + DE[core] + trail
    if core not in KEEP and not re.fullmatch(r'[\w.-]+\.[a-z]{2,}', core):
        missing.add(core)
    return text


class Translate(HTMLParser):
    def __init__(self):
        super().__init__(convert_charrefs=True)
        self.out, self.raw = [], 0

    def tag(self, t, attrs, close):
        changed = False
        new = []
        d = dict(attrs)
        for k, v in attrs:
            nv = v
            if t == 'html' and k == 'lang':
                nv = 'de'
            elif k in TATTR and v:
                nv = tr(v)
            elif t == 'meta' and k == 'content' and d.get('name') in ('description', 'claude:search'):
                nv = tr(v)
            elif k in ('href', 'src') and is_asset(v) and 'lang' not in (d.get('class') or ''):
                nv = '../' + v.replace(PDF_EN, PDF_DE).replace('-en.png', '-de.png')
                if 'prototype/' in v:
                    nv += '?lang=de'
            if nv != v:
                changed = True
            new.append((k, nv))
        if not changed:
            return self.get_starttag_text()
        a = ''.join(f' {k}' if v is None else f' {k}="{html.escape(v, quote=True)}"' for k, v in new)
        return f'<{t}{a}{" /" if close else ""}>'

    def handle_starttag(self, t, attrs):
        if t in ('script', 'style'):
            self.raw += 1
        self.out.append(self.tag(t, attrs, False))

    def handle_startendtag(self, t, attrs):
        self.out.append(self.tag(t, attrs, True))

    def handle_endtag(self, t):
        if t in ('script', 'style'):
            self.raw -= 1
        self.out.append(f'</{t}>')

    def handle_data(self, d):
        if self.raw:
            d = d.replace("'Select and copy'", "'Bitte markieren und kopieren'").replace("'Copied'", "'Kopiert'").replace("'Copy'", "'Kopieren'")
            self.out.append(d)
        else:
            self.out.append(html.escape(tr(d), quote=False))

    def handle_comment(self, d):
        self.out.append(f'<!--{d}-->')

    def handle_decl(self, d):
        self.out.append(f'<!{d}>')


def add_switch(doc, page, lang):
    """Insert the EN/DE toggle into the header and hreflang links into the head."""
    doc = re.sub(r'\s*<a class="lang"[^>]*>[^<]*</a>', '', doc)
    doc = re.sub(r'\s*<div class="langs".*?</div>', '', doc, flags=re.S)
    doc = re.sub(r'\s*<link rel="alternate" hreflang[^>]*>', '', doc)
    depth = page.count('/')
    if lang == 'en':
        en, de = page.rsplit('/', 1)[-1], '../' * depth + 'de/' + page
    else:
        en, de = '../' * (depth + 1) + page, page.rsplit('/', 1)[-1]
    def item(code, href, name):
        on = ' aria-current="true"' if code == lang else ''
        return f'<a href="{href}" hreflang="{code}" lang="{code}" aria-label="{name}"{on}>{code.upper()}</a>'
    label = 'Sprache' if lang == 'de' else 'Language'
    toggle = (f'\n  <div class="langs" role="group" aria-label="{label}">'
              f'{item("en", en, "English")}{item("de", de, "Deutsch")}</div>')
    doc = re.sub(r'(<nav class="nav"[^>]*>.*?</nav>)', lambda m: m.group(1) + toggle, doc, count=1, flags=re.S)
    path = '' if page == 'index.html' else page
    alts = (f'\n<link rel="alternate" hreflang="en" href="{SITE}{path}">'
            f'\n<link rel="alternate" hreflang="de" href="{SITE}de/{path}">')
    return doc.replace('</head>', alts + '\n</head>', 1)


def prepare(doc, page):
    """Skip link, and width/height on images so text doesn't jump while they load."""
    doc = re.sub(r'\n<meta property="og:[^>]*>|\n<meta name="twitter:card"[^>]*>', '', doc)
    doc = re.sub(r'\n<a class="skip".*?</a>', '', doc)
    doc = doc.replace('<body>', '<body>\n<a class="skip" href="#main">Skip to content</a>', 1)
    doc = re.sub(r'<main(?![^>]*\bid=)', '<main id="main" tabindex="-1"', doc, count=1)

    def dims(m):
        t = re.sub(r' (width|height)="\d+"', '', m.group(0))
        f = os.path.normpath(os.path.join(ROOT, os.path.dirname(page), re.search(r'src="([^"?]+)', t).group(1)))
        if f.endswith('.svg'):
            w, h = re.search(r'viewBox="0 0 ([\d.]+) ([\d.]+)"', open(f, encoding='utf-8').read()).groups()
        else:
            w, h = Image.open(f).size
        return t[:-1] + f' width="{w}" height="{h}">'
    return re.sub(r'<img[^>]*>', dims, doc)


def share_tags(doc, page, lang):
    """Description and link preview, taken from the page's own title and first paragraph."""
    doc = re.sub(r'\n<meta property="og:[^>]*>|\n<meta name="twitter:card"[^>]*>', '', doc)
    own = re.search(r'<meta name="description" content="([^"]*)"', doc) if page == 'index.html' else None
    if own:
        desc = html.unescape(own.group(1))
    else:
        m = re.search(r'<p class="lede">(.*?)</p>', doc, re.S) or re.search(r'<main.*?<p[^>]*>(.*?)</p>', doc, re.S)
        desc = html.unescape(re.sub(r'<[^>]+>', '', m.group(1))).strip()
    e = lambda s: html.escape(s, quote=True)
    title = html.unescape(re.search(r'<title>(.*?)</title>', doc).group(1))
    url = SITE + ('de/' if lang == 'de' else '') + ('' if page == 'index.html' else page)
    tags = '' if own else f'\n<meta name="description" content="{e(desc)}">'
    for k, v in [('type', 'website'), ('title', title), ('description', desc), ('url', url),
                 ('image', SITE + 'img/share.png'), ('image:width', '1200'), ('image:height', '630'),
                 ('locale', 'de_DE' if lang == 'de' else 'en_GB')]:
        tags += f'\n<meta property="og:{k}" content="{e(v)}">'
    return doc.replace('</title>', '</title>' + tags + '\n<meta name="twitter:card" content="summary_large_image">', 1)


for page in PAGES:
    src = os.path.join(ROOT, page)
    en = add_switch(prepare(open(src, encoding='utf-8').read(), page), page, 'en')
    open(src, 'w', encoding='utf-8').write(share_tags(en, page, 'en'))

    p = Translate()
    p.feed(en)
    p.close()
    de = share_tags(add_switch(''.join(p.out), page, 'de'), page, 'de')
    out = os.path.join(ROOT, 'de', page)
    os.makedirs(os.path.dirname(out), exist_ok=True)
    open(out, 'w', encoding='utf-8').write(de)
    print('de/' + page)

if missing:
    print('\nNOT TRANSLATED:')
    for m in sorted(missing):
        print('  ', repr(m))
