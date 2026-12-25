"""Build a print version of the portfolio (_print.html) and render it to a PDF with Brave.

Run from the site folder:  python3 _build/pdf.py .        (English)
                           python3 _build/pdf.py . de     (German, from de/ built by i18n.py)
Output: Ninar-Alsaed-Portfolio.pdf / Ninar-Alsaed-Portfolio-DE.pdf in the site folder.
"""
import os, re, subprocess, sys

ROOT = os.path.abspath(sys.argv[1] if len(sys.argv) > 1 else '.')
LANG = sys.argv[2] if len(sys.argv) > 2 else 'en'
OUT = os.path.join(ROOT, 'Ninar-Alsaed-Portfolio-DE.pdf' if LANG == 'de' else 'Ninar-Alsaed-Portfolio.pdf')
SRC = 'de/' if LANG == 'de' else ''
T = {
    'en': dict(titles=['Safe Motion VR', 'Night pharmacy', 'Shelter project', 'Agentic AI at work'],
               line='Curious about people,<br>handy with tech.', about='About', contact='Contact',
               talk="Let's talk.", cl="I'd love to hear about your team and the people you design for.", email='Email'),
    'de': dict(titles=['Safe Motion VR', 'Nachtapotheke', 'Projekt Notunterkunft', 'Agentische KI im Beruf'],
               line='Neugierig auf Menschen,<br>zu Hause in der Technik.', about='Über mich', contact='Kontakt',
               talk='Lassen Sie uns sprechen.', cl='Ich freue mich, von Ihrem Team und den Menschen zu hören, für die Sie gestalten.', email='E-Mail'),
}[LANG]
BRAVE = '/Applications/Brave Browser.app/Contents/MacOS/Brave Browser'
SITE = 'ninaralsaed.github.io'
EMAIL = 'ninaralsayed03@gmail.com'
LINKEDIN = 'linkedin.com/in/ninar-alsaed'

PROJECTS = list(zip(['digital-twin', 'night-pharmacy', 'shelter', 'agentic-ai'], T['titles']))


def read(p):
    return open(os.path.join(ROOT, p), encoding='utf-8').read()


def clean(html):
    while 'src="../' in html or 'href="../' in html:
        html = html.replace('src="../', 'src="').replace('href="../', 'href="')
    html = html.replace(' loading="lazy"', '')
    html = re.sub(r'(<img[^>]*?) width="\d+" height="\d+"', r'\1', html)
    html = re.sub(r'<details class="more-art">.*?</details>', '', html, flags=re.S)
    html = re.sub(r'<a class="back"[^>]*>.*?</a>', '', html, flags=re.S)
    return html


def project_parts(slug):
    h = clean(read(f'{SRC}projects/{slug}.html'))
    hero = re.search(r'<section class="cs-hero wrap">(.*?)</section>', h, re.S).group(1)
    stages = re.findall(r'(<section class="stage[^"]*" id="[^"]+">.*?</section>)', h, re.S)
    return hero, stages


about = clean(read(SRC + 'about.html'))
about_inner = re.search(r'<div class="about">.*</div>\s*</main>', about, re.S).group(0)
about_inner = about_inner[:about_inner.rindex('</main>')]

css_v = re.search(r'css/site\.css\?v=([a-f0-9]+)', read('about.html')).group(1)

cards = ''.join(
    f'<div class="pc" style="--r:{r}deg;--c:{c}"><img src="img/{img}.svg?v=3" alt=""></div>'
    for img, r, c in [('twin', -7, '#a5bcd6'), ('pharmacy', -2, '#4d0e12'), ('shelter', 4, '#e3a597'), ('agentic', 8, '#4f6e96')])

contents = ''.join(f'<li><span>{i:02d}</span>{t}</li>' for i, (_, t) in enumerate(PROJECTS, 1))

sheets = [f'''
<section class="sheet cover" data-label="Portfolio">
  <div class="cv-top"><span>Portfolio</span></div>
  <div class="cv-main">
    <div>
      <h1 class="cv-name">Ninar<br>Alsaed</h1>
      <p class="cv-line">{T['line']}</p>
    </div>
    <div class="cv-cards">{cards}</div>
  </div>
  <div class="cv-bottom">
    <ol class="cv-list">{contents}</ol>
    <div class="cv-contact"><span>{SITE}</span></div>
  </div>
</section>
<section class="sheet about-sheet" data-label="{T['about']}"><div class="content">{about_inner}</div></section>
''']

pools = []
for i, (slug, title) in enumerate(PROJECTS, 1):
    hero, stages = project_parts(slug)
    sheets.append(f'<section class="sheet opener" data-label="{title}"><div class="content"><div class="cs-hero"><p class="num">{i:02d}</p>{hero}</div></div></section>')
    sheets.append(f'<div class="pool" data-label="{title}">{"".join(stages)}</div>')

sheets.append(f'''
<section class="sheet closing" data-label="{T['contact']}">
  <div class="cl-wrap"><div class="cl-main">
    <h1>{T['talk']}</h1>
    <p class="cl-line">{T['cl']}</p>
    <div class="cl-contact">
      <p><span>{T['email']}</span>{EMAIL}</p>
      <p><span>Portfolio</span>{SITE}</p>
      <p><span>LinkedIn</span>{LINKEDIN}</p>
    </div>
  </div><div class="cv-cards">{cards}</div></div>
</section>''')

PRINT_CSS = '''
@page { size: 297mm 210mm; margin: 0; }
html, body { margin: 0; background: var(--bg); -webkit-print-color-adjust: exact; print-color-adjust: exact; }
body { overflow: visible; }
.sheet { width: 297mm; height: 210mm; box-sizing: border-box; padding: 15mm 18mm 19mm; position: relative; overflow: hidden; break-after: page; display: flex; flex-direction: column; background: var(--bg); }
.sheet:last-child { break-after: auto; }
.sheet .content { flex: 1; min-height: 0; overflow: hidden; zoom: .74; }
.pf { position: absolute; left: 18mm; right: 18mm; bottom: 8.5mm; display: flex; justify-content: space-between; font: 400 9.5px/1 var(--sans); color: var(--soft); letter-spacing: .04em; }
.pool { display: none; }
.wrap { max-width: none; padding-inline: 0; }

/* keep the desktop layout: print widths can trip the narrow-screen breakpoints */
.content .stage { grid-template-columns: minmax(0, .9fr) minmax(0, 1.1fr) !important; }
.content .stage.solo { grid-template-columns: minmax(0, 1fr) !important; }
.content .about { grid-template-columns: minmax(0, .8fr) minmax(0, 1.2fr) !important; }
.content .slots { grid-template-columns: repeat(2, minmax(0, 1fr)) !important; }
.content .kit { grid-template-columns: repeat(2, minmax(0, 1fr)) !important; }
.content .portrait { aspect-ratio: 4 / 5 !important; }
.content .emap { grid-template-columns: repeat(6, minmax(0, 1fr)) !important; }

/* stages */
.content .stage { padding-block: 0 26px; margin-bottom: 26px; border-bottom: 1px solid var(--line); break-inside: avoid; }
.content .stage:last-child { border-bottom: 0; margin-bottom: 0; padding-bottom: 0; }
.content .stage h2 { font-size: 38px; }
.content .slots > figure.shot { grid-column: auto; }
.content .slots > figure.shot:only-child { grid-column: 1 / -1; }
.shot img, .slots img { max-height: 330px; object-fit: contain; }
.shot .pair img { max-height: 260px; object-fit: cover; }

/* opener */
.opener .content { zoom: .8; display: flex; flex-direction: column; }
.opener .num { font-family: var(--serif); font-size: 26px; color: var(--blue); margin: 0 0 6px; }
.opener .cs-hero { padding: 0; display: grid; grid-template-columns: minmax(0, 1fr) minmax(0, 1fr); column-gap: 56px; align-items: start; }
.opener .cs-hero > :not(.cover) { grid-column: 1; }
.opener .cs-hero .cover { grid-column: 2; grid-row: 1 / span 4; align-self: center; aspect-ratio: 4 / 3; height: auto; border-radius: 18px; }
.opener .cs-hero .cover img { object-fit: cover; }
.opener .content { justify-content: center; }
.opener h1 { font-size: 64px; }
.opener .meta { margin: 24px 0; }

/* about */
.about-sheet .content { zoom: .7; }
.about-sheet .portrait { position: static; max-width: 340px; }
.about-sheet h1 { font-size: 56px; }

/* cover */
.cover-sheet, .cover { }
.cover { padding-top: 13mm; }
.cv-top { display: flex; justify-content: space-between; font: 500 11px/1 var(--sans); letter-spacing: .16em; text-transform: uppercase; color: var(--soft); border-bottom: 1px solid var(--line); padding-bottom: 10px; }
.cv-main { flex: 1; display: grid; grid-template-columns: 1.1fr .9fr; align-items: center; gap: 10mm; }
.cv-name { font-size: 118px; line-height: .92; color: var(--ink); }
.cv-line { font-family: var(--serif); font-size: 34px; line-height: 1.05; color: #4f6e96; margin: 22px 0 0; }
.cv-cards { display: grid; grid-template-columns: repeat(2, 1fr); gap: 14px; padding: 6mm; }
.pc { aspect-ratio: 1; border-radius: 18px; background: var(--c); transform: rotate(var(--r)); overflow: hidden; display: flex; align-items: center; }
.pc img { width: 100%; display: block; }
.cv-bottom { display: flex; justify-content: space-between; align-items: end; gap: 12mm; border-top: 1px solid var(--line); padding-top: 12px; }
.cv-list { list-style: none; margin: 0; padding: 0; display: flex; gap: 26px; font-size: 13px; white-space: nowrap; }
.cv-list span { font-family: var(--serif); color: var(--blue); margin-right: 6px; }
.cv-contact { font-size: 13px; color: var(--soft); white-space: nowrap; }

/* closing */
.closing { justify-content: center; }
.cl-wrap { display: grid; grid-template-columns: 1.15fr .85fr; gap: 12mm; align-items: center; }
.cl-main h1 { font-size: 120px; line-height: .95; }
.cl-line { font-family: var(--serif); font-size: 30px; color: var(--blue); margin: 18px 0 40px; max-width: 22ch; line-height: 1.15; }
.cl-contact p { margin: 0 0 10px; font-size: 18px; }
.cl-contact span { display: inline-block; width: 120px; font-size: 12px; letter-spacing: .14em; text-transform: uppercase; color: var(--soft); }
'''

PAGINATE = '''
(async () => {
  await document.fonts.ready;
  await Promise.all([...document.images].map(i => i.complete ? 0 : new Promise(r => { i.onload = i.onerror = r; })));
  const mk = (label) => {
    const s = document.createElement('section'); s.className = 'sheet'; s.dataset.label = label;
    const c = document.createElement('div'); c.className = 'content'; s.appendChild(c); return s;
  };
  for (const pool of [...document.querySelectorAll('.pool')]) {
    const label = pool.dataset.label; let sheet = mk(label); pool.before(sheet);
    let box = sheet.firstChild;
    for (const st of [...pool.children]) {
      box.appendChild(st);
      if (box.scrollHeight > box.clientHeight + 2) {
        if (box.children.length > 1) {
          const nxt = mk(label); sheet.after(nxt); sheet = nxt; box = sheet.firstChild; box.appendChild(st);
        }
        let z = 1;
        while (box.scrollHeight > box.clientHeight + 2 && z > .5) { z -= .04; st.style.zoom = z; }
      }
    }
    pool.remove();
  }
  const all = [...document.querySelectorAll('.sheet')];
  all.forEach((s, i) => {
    if (i === 0) return;
    const f = document.createElement('div'); f.className = 'pf';
    f.innerHTML = `<span>Ninar Alsaed</span><span>${s.dataset.label}&nbsp;&nbsp;&nbsp;${i + 1} / ${all.length}</span>`;
    s.appendChild(f);
  });
  document.body.dataset.ready = '1';
})();
'''

doc = f'''<!DOCTYPE html>
<html lang="{LANG}"><head><meta charset="utf-8"><title>Ninar Alsaed, Portfolio</title>
<link rel="stylesheet" href="https://fonts.googleapis.com/css2?family=DM+Sans:opsz,wght@9..40,400;9..40,500&family=Yeseva+One&display=swap">
<link rel="stylesheet" href="css/site.css?v={css_v}">
<style>{PRINT_CSS}</style></head>
<body>{"".join(sheets)}
<script>{PAGINATE}</script>
</body></html>'''

# Pre-render the grainy SVG illustrations to compact JPEGs; printed SVG filters bloat the PDF.
RAST = os.path.join(ROOT, '_print_img')
os.makedirs(RAST, exist_ok=True)
if '--html-only' not in sys.argv:
    from PIL import Image
    for name in ['twin', 'pharmacy', 'shelter', 'agentic']:
        png = os.path.join(RAST, name + '.png')
        subprocess.run([BRAVE, '--headless=new', '--disable-gpu', '--hide-scrollbars', '--window-size=1200,900',
                        '--force-device-scale-factor=1', f'--screenshot={png}', 'file://' + os.path.join(ROOT, 'img', name + '.svg')],
                       check=True, stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL, timeout=60)
        Image.open(png).convert('RGB').save(os.path.join(RAST, name + '.jpg'), quality=86, optimize=True)
        os.remove(png)
doc = re.sub(r'img/(twin|pharmacy|shelter|agentic)\.svg\?v=3', r'_print_img/\1.jpg', doc)

src = os.path.join(ROOT, '_print.html')
open(src, 'w', encoding='utf-8').write(doc)
print('wrote', src)

if '--html-only' in sys.argv:
    sys.exit()
subprocess.run([BRAVE, '--headless=new', '--disable-gpu', '--no-pdf-header-footer', '--hide-scrollbars',
                '--run-all-compositor-stages-before-draw', '--virtual-time-budget=25000', '--window-size=1123,794',
                f'--print-to-pdf={OUT}', 'file://' + src], check=True,
               stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL, timeout=180)
print('pdf', OUT, os.path.getsize(OUT) // 1024, 'KB')
