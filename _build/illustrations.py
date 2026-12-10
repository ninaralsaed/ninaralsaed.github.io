import sys, os
out = sys.argv[1]
C,M,B,DB,P = '#f5efc6','#4d0e12','#a5bcd6','#5f7fa8','#e3a597'
DEFS = '''<defs>
<filter id="cut" x="-5%" y="-5%" width="110%" height="110%"><feTurbulence type="fractalNoise" baseFrequency=".035" numOctaves="2" seed="7" result="w"/><feDisplacementMap in="SourceGraphic" in2="w" scale="5"/></filter>
<filter id="grain" x="0" y="0" width="100%" height="100%"><feTurbulence type="fractalNoise" baseFrequency=".9" numOctaves="2" seed="2" result="n"/><feColorMatrix in="n" values="0 0 0 0 .18  0 0 0 0 .03  0 0 0 0 .04  0 0 0 -1.6 .62" result="dark"/><feColorMatrix in="n" values="0 0 0 0 1  0 0 0 0 .98  0 0 0 0 .9  0 0 0 1.6 -.98" result="light"/><feComposite in="dark" in2="SourceGraphic" operator="in" result="d"/><feComposite in="light" in2="SourceGraphic" operator="in" result="l"/><feMerge><feMergeNode in="SourceGraphic"/><feMergeNode in="d"/><feMergeNode in="l"/></feMerge></filter>
</defs>'''
def svg(bg, body, title):
    return f'''<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 400 300" role="img"><title>{title}</title>{DEFS}
<g filter="url(#grain)"><rect width="400" height="300" fill="{bg}"/><g filter="url(#cut)">{body}</g></g></svg>'''

twin = f'''
<path d="M292 54c18-14 44-4 46 18 22 0 32 26 16 40 12 18-6 40-26 32-8 20-36 20-42 0-20 6-36-14-24-30-16-14-6-40 16-40 2-8 6-14 14-20z" fill="{P}"/>
<g transform="rotate(-6 170 140)">
  <rect x="88" y="66" width="190" height="150" rx="16" fill="{C}"/>
  <circle cx="110" cy="88" r="6" fill="{M}"/><circle cx="128" cy="88" r="6" fill="{M}"/><circle cx="146" cy="88" r="6" fill="{M}"/>
  <circle cx="160" cy="128" r="15" fill="{M}"/><path d="M134 200c0-30 12-50 26-50s26 20 26 50z" fill="{M}"/>
  <circle cx="214" cy="128" r="15" fill="none" stroke="{DB}" stroke-width="4" stroke-dasharray="6 5"/>
  <path d="M188 200c0-30 12-50 26-50s26 20 26 50" fill="none" stroke="{DB}" stroke-width="4" stroke-dasharray="6 5"/>
</g>
<g transform="rotate(9 262 222)">
  <rect x="196" y="190" width="132" height="62" rx="26" fill="{DB}"/>
  <circle cx="236" cy="221" r="17" fill="{C}"/><circle cx="288" cy="221" r="17" fill="{C}"/>
  <rect x="256" y="214" width="12" height="8" rx="3" fill="{M}"/>
</g>
<path d="M52 214q16-14 32 0M60 232q16-14 32 0" fill="none" stroke="{C}" stroke-width="5" stroke-linecap="round"/>
<path d="M330 150l6 14 14 6-14 6-6 14-6-14-14-6 14-6z" fill="{C}"/>'''

pharm = f'''
<circle cx="318" cy="70" r="34" fill="{C}"/><circle cx="334" cy="60" r="30" fill="{M}"/>
<circle cx="96" cy="58" r="3" fill="{C}"/><circle cx="250" cy="40" r="2.5" fill="{C}"/><circle cx="60" cy="120" r="2" fill="{C}"/>
<g transform="rotate(4 210 150)">
  <rect x="140" y="84" width="150" height="132" rx="10" fill="{B}"/>
  <path d="M140 117h150M140 150h150M140 183h150M177 84v132M215 84v132M252 84v132" stroke="{DB}" stroke-width="3"/>
</g>
<g transform="rotate(-28 120 116)"><rect x="70" y="100" width="100" height="34" rx="17" fill="{C}"/><path d="M120 100h33a17 17 0 0 1 0 34h-33z" fill="{P}"/></g>
<rect x="56" y="246" width="88" height="22" rx="8" fill="{C}"/>
<rect x="88" y="168" width="24" height="86" rx="12" fill="{C}" transform="rotate(14 100 250)"/>
<rect x="108" y="156" width="104" height="24" rx="12" fill="{C}" transform="rotate(-20 112 170)"/>
<circle cx="112" cy="172" r="15" fill="{DB}"/><circle cx="206" cy="136" r="12" fill="{DB}"/>
<path d="M214 140l22 6M212 130l20-10" stroke="{C}" stroke-width="8" stroke-linecap="round"/>
<rect x="238" y="118" width="46" height="36" rx="5" fill="{P}" transform="rotate(10 260 136)"/>
<rect x="250" y="130" width="22" height="6" rx="3" fill="{C}" transform="rotate(10 260 136)"/>'''

shelter = f'''
<path d="M-12 236c62-20 142-16 212-6s150 12 212-6v80H-12z" fill="{DB}"/>
<path d="M60 96c6-14 26-16 34-4 14-6 28 6 22 18H54c-4-6 0-12 6-14z" fill="{C}"/>
<g transform="rotate(-4 260 180)">
  <path d="M222 120l52-40 52 40v120H222z" fill="{B}"/>
  <rect x="242" y="134" width="22" height="22" rx="3" fill="{C}"/><rect x="284" y="134" width="22" height="22" rx="3" fill="{C}"/>
</g>
<g transform="rotate(3 170 170)">
  <path d="M96 142l78-62 78 62v92H96z" fill="{C}"/>
  <path d="M84 148l90-74 90 74" fill="none" stroke="{M}" stroke-width="14" stroke-linejoin="round" stroke-linecap="round"/>
  <rect x="118" y="160" width="28" height="28" rx="4" fill="{B}"/><rect x="202" y="160" width="28" height="28" rx="4" fill="{B}"/>
  <path d="M132 160v28M118 174h28M216 160v28M202 174h28" stroke="{DB}" stroke-width="3"/>
  <path d="M158 234v-36a16 16 0 0 1 32 0v36z" fill="{M}"/>
</g>
<g transform="rotate(-24 310 250)"><circle cx="276" cy="250" r="16" fill="none" stroke="{C}" stroke-width="9"/><path d="M292 250h54M330 250v14M342 250v10" stroke="{C}" stroke-width="9" stroke-linecap="round"/></g>
<path d="M330 70c-8-12-26-4-18 10l18 16 18-16c8-14-10-22-18-10z" fill="{M}"/>'''

agentic = f'''
<g transform="rotate(6 270 110)"><path d="M214 60h112a18 18 0 0 1 18 18v52a18 18 0 0 1-18 18h-58l-30 24 6-24h-30a18 18 0 0 1-18-18V78a18 18 0 0 1 18-18z" fill="{P}"/></g>
<g transform="rotate(-5 160 140)">
  <path d="M78 90h168a20 20 0 0 1 20 20v76a20 20 0 0 1-20 20H136l-40 30 8-30H78a20 20 0 0 1-20-20v-76a20 20 0 0 1 20-20z" fill="{C}"/>
  <circle cx="122" cy="148" r="12" fill="{M}"/><circle cx="162" cy="148" r="12" fill="{M}"/><circle cx="202" cy="148" r="12" fill="{M}"/>
</g>
<g transform="rotate(8 300 220)">
  <rect x="262" y="186" width="80" height="70" rx="14" fill="{B}"/>
  <circle cx="288" cy="216" r="8" fill="{M}"/><circle cx="316" cy="216" r="8" fill="{M}"/>
  <path d="M290 236q12 8 24 0" fill="none" stroke="{M}" stroke-width="4" stroke-linecap="round"/>
  <path d="M302 186v-18" stroke="{C}" stroke-width="5" stroke-linecap="round"/><circle cx="302" cy="164" r="7" fill="{C}"/>
</g>
<path d="M66 56l7 16 16 7-16 7-7 16-7-16-16-7 16-7z" fill="{C}"/>
<path d="M352 50l4 10 10 4-10 4-4 10-4-10-10-4 10-4z" fill="{C}"/>
<path d="M214 236l30 12-12 4-4 12z" fill="{M}" stroke="{C}" stroke-width="3" stroke-linejoin="round"/>'''

files = {
 'twin.svg': (B, twin, 'A VR headset beside a window showing a person and their dashed digital twin'),
 'pharmacy.svg': (M, pharm, 'A robotic arm handing a medicine box past a capsule, under a crescent moon'),
 'shelter.svg': (P, shelter, 'Two small houses, a key and a heart, in paper-cut style'),
 'agentic.svg': (DB, agentic, 'Two chat bubbles and a friendly robot face with sparkles'),
}
for name,(bg,body,t) in files.items():
    open(os.path.join(out,name),'w').write(svg(bg,body,t))
print('ok')
