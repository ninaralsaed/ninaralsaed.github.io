import hashlib
import sys, os
root = sys.argv[1]
CSSV = hashlib.md5(open(os.path.join(root, 'css/site.css'), 'rb').read()).hexdigest()[:8]

HEAD = '''<!DOCTYPE html>
<html lang="en">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>{title}</title>
<meta name="claude:search" content="{search}">
<link rel="preconnect" href="https://fonts.googleapis.com">
<link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
<link rel="stylesheet" href="https://fonts.googleapis.com/css2?family=DM+Sans:opsz,wght@9..40,400;9..40,500&family=Yeseva+One&display=swap">
<link rel="stylesheet" href="{up}css/site.css?v={CSSV}">
<link rel="icon" type="image/png" sizes="32x32" href="{up}img/favicon-32.png?v=2">
<link rel="icon" type="image/png" sizes="192x192" href="{up}img/icon-192.png?v=2">
<link rel="apple-touch-icon" href="{up}img/apple-touch-icon.png?v=2">
</head>
<body>
<header class="top"><div class="wrap">
  <a class="brand" href="{up}index.html">Ninar Alsaed</a>
  <nav class="nav" aria-label="Main">
    <a href="{up}index.html"{cw}>Home</a>
    <a href="{up}about.html"{ca}>About</a>
    <a href="{up}contact.html"{cc}>Contact</a>
  </nav>
</div></header>
'''

FOOT = '''
<footer class="foot"><div class="wrap">
  <h2>Have a project or question? Let's talk.</h2>
  <div class="links">
    <a href="mailto:ninaralsayed03@gmail.com">ninaralsayed03@gmail.com</a>
    <a href="https://www.linkedin.com/in/ninar-alsaed" target="_blank" rel="noopener">LinkedIn</a>
    <a href="{up}Ninar-Alsaed-Portfolio.pdf" download>Portfolio (PDF)</a>
    <a href="{up}index.html">All work</a>
  </div>
  <div class="fine"><span>© 2026 Ninar Alsaed</span></div>
</div></footer>
<script src="{up}js/site.js?v=2" defer></script>
</body>
</html>
'''

def head(title, search, up, cur):
    a = ' aria-current="page"'
    return HEAD.format(title=title, search=search, up=up, CSSV=CSSV,
                       cw=a if cur == 'w' else '', ca=a if cur == 'a' else '', cc=a if cur == 'c' else '')

def slots(items):
    out = []
    for i, it in enumerate(items):
        if it[0] == 'html':
            out.append(it[1])
            continue
        if len(it) == 3:
            name, note, img = it
            out.append(f'<figure class="shot"><img src="../img/{img}" alt="{name}" loading="lazy"><figcaption><b>{name}.</b> {note}</figcaption></figure>')
            continue
        name, note = it
        big = ' big' if i == 0 and len(items) % 2 == 1 else ''
        out.append(f'<div class="slot{big}"><b>{name}</b><span>{note}</span></div>')
    return '\n        '.join(out)

def track(n, total):
    return '<div class="track" aria-hidden="true">' + ''.join(
        f'<i class="{"on" if i <= n else ""}"></i>' for i in range(total)) + '</div>'

DT = ['Empathise', 'Define', 'Ideate', 'Prototype', 'Test']

def stage(sid, n, total, title, question, todo, artefacts):
    return f'''
    <section class="stage{' solo' if not artefacts else ''}" id="{sid}">
      <div>
        {track(n, total)}
        <h2>{title}</h2>
        <p class="q">{question}</p>
        {todo if todo.lstrip().startswith('<') else f'<p class="todo">{todo}</p>'}
      </div>
      {'<div class="slots">' + slots(artefacts) + '</div>' if artefacts else ''}
    </section>'''

def page(p, prev, nxt):
    total = len(p['stages'])
    toc = ''.join(f'<a href="#{s[0]}">{s[1]}</a>' for s in p['stages'])
    body = ''.join(stage(s[0], i, total, s[1], s[2], s[3], s[4]) for i, s in enumerate(p['stages']))
    meta = ''.join(f'<div><dt>{k}</dt><dd>{v}</dd></div>' for k, v in p['meta'])
    html = head(p['title'] + ' – Ninar Alsaed', p['search'], '../', '') + f'''
<main>
  <section class="cs-hero wrap">
    <a class="back" href="../index.html#{p['section']}">← All work</a>
    <h1>{p['title']}</h1>
    <p class="lede">{p['lede']}</p>
    <dl class="meta">{meta}</dl>
    <div class="cover"><img src="../img/{p['img']}" alt="{p['alt']}"></div>
  </section>

  <nav class="toc" aria-label="Process stages"><div class="wrap">{toc}</div></nav>

  <div class="wrap">{body}
  </div>

  <section class="band wrap">
    <div class="next">
      <a href="{prev[0]}"><small>Previous</small><strong>{prev[1]}</strong></a>
      <a href="{nxt[0]}"><small>Next</small><strong>{nxt[1]}</strong></a>
    </div>
  </section>
</main>
''' + FOOT.format(up='../')
    open(os.path.join(root, 'projects', p['file']), 'w').write(html)

def dt_stages(ctx):
    return [
        ('overview', 'Overview', 'What was the brief, and why did it matter?',
         f'Add: the starting brief, the context ({ctx}), your role in the team, and the final outcome in two or three sentences.',
         [('Final prototype', 'Hero shot or short video of the working result'), ('Brief', 'Original task or challenge'), ('Team & roles', 'Who did what')]),
        ('empathise', 'Empathise', 'Who are we designing for, and what do they actually experience?',
         'Add: research methods used (interviews, observation, surveys), who you spoke to, and the two or three insights that changed your direction.',
         [('Research synthesis', 'Affinity map or interview clustering'), ('Persona', 'Primary persona'), ('Field notes / photos', 'Observation material')]),
        ('define', 'Define', 'What is the real problem?',
         'Add: your point-of-view statement and "How might we…" questions, and how you narrowed down from research to one problem.',
         [('Problem statement', 'POV or HMW questions'), ('Journey map', 'Current experience and pain points'), ('Requirements', 'What the solution must do')]),
        ('ideate', 'Ideate', 'What could the solution be?',
         'Add: how you generated ideas, which directions you explored, and how and why you chose one.',
         [('Moodboard', 'Visual direction'), ('Storyboard', 'The solution in a user\'s day'), ('Sketches', 'Early concepts'), ('Idea selection', 'Matrix, voting or criteria')]),
        ('prototype', 'Prototype', 'How did the idea become real?',
         'Add: the prototype iterations from low to high fidelity, the tools and technology, and the decisions made along the way.',
         [('Final build', 'Screens, renders or photos of the working prototype'), ('Low-fi prototype', 'Paper, cardboard or wireframe'), ('Technical setup', 'Architecture, tools and pipeline')]),
        ('test', 'Test', 'Did it work for the people it was for?',
         'Add: how you tested (who, what tasks, which measures), what you found, and what you changed or would change next.',
         [('Test findings', 'Key results, quotes or metrics'), ('Testing session', 'Photos of the setup'), ('Iterations', 'Before and after a change')]),
        ('reflection', 'Reflection & documentation', 'What did I learn, and where can you read more?',
         'Add: your personal takeaways, what you would do differently, and links to the process documentation or extended abstract.',
         [('Process documentation', 'Link or PDF preview'), ('Extended abstract', 'If applicable'), ('Poster / presentation', 'Final presentation material')]),
    ]

projects = [
    dict(file='digital-twin.html', section='design-thinking', title='Safe Motion VR', img='twin.svg?v=2',
         alt='A VR headset beside a window showing a person and their dashed digital twin',
         search='Case study page for a VR trainer, a virtual reality safety training concept for retail workers, focused on the designer\'s own UX work: research approach, empathy map, personas, ideation, storyboard and user flow.',
         lede='VR safety training for retail workers, where an avatar shows a movement and a digital twin of you practises it.',
         meta=[('Timeline', '6 weeks'), ('Methods', 'Interviews, empathy map, personas, storyboard, user flow')],
         stages=[
            ('overview', 'Overview', 'What was the problem?',
             '''<p>Retail workers do heavy, repetitive work with little training. Our answer was a VR trainer that teaches safe movement by showing, not telling.</p>''',
             [('The working proof of concept', '', 'twin-demo.jpg')]),
            ('empathise', 'Empathise', 'How did I approach the research?',
             '''<p>I pushed for <strong>ethics first</strong>: protect workers, don't monitor them. Our interviews showed pain had become normal to them, and training was inconsistent.</p>''',
             [('html', '''<div class="emap" aria-label="Empathy map of a retail worker">
          <div class="who"><span>Retail worker</span></div>
          <div class="cell q-think"><b>Thinks &amp; feels</b><p>"I'm falling behind in my day-to-day tasks. I wish I were set up better for this."</p></div>
          <div class="cell q-says"><b>Says &amp; does</b><p>"That's physically exhausting work." "I can't do this work forever."</p></div>
          <div class="cell q-hear"><b>Hears</b><p>Miscommunication caused by stress and lack of time.</p></div>
          <div class="cell q-see"><b>Sees</b><p>Alarms to speed up work, and "rewards" for whoever is fastest.</p></div>
          <div class="cell pain"><b>Pain</b><p>Aches during and after work. Inconsistent training.</p></div>
          <div class="cell gain"><b>Gain</b><p>A safe, ergonomic workspace. Fair training for all.</p></div>
        </div>
        <details class="more-art"><summary>See the interview guide</summary>
          <ol class="guide">
            <li>Can you walk me through a full day at your work?</li>
            <li>Tell me about the physical space you work in.</li>
            <li>What part of your work do you do the most?</li>
            <li>Is there any recurring physical discomfort you face?</li>
            <li>Do you receive any training from your supervisor or coworkers? How often?</li>
            <li>Which of these potential dangers apply to you? (heavy loads, repetitive movements, tiring postures, noise, heat, cold, slips and falls…)</li>
            <li>Is there a task that's more stressful or complicated than it looks?</li>
            <li>Is there a problem or injury you've just learned to "deal with"?</li>
            <li>What's your take on technology like VR or sensors?</li>
          </ol>
        </details>''')]),
            ('define', 'Define', 'Who were we designing for?',
             '''<p>Both personas pointed to one gap: <strong>training that depends on words</strong>. That backed my idea of instructions that work without them.</p>''',
             [('html', '''<div class="personas">
          <div class="persona"><div class="p-top"><b>Pam, 34</b><span>Retail sales associate</span></div><p>New to Austria, working shifts while raising two kids.</p><p class="pp">Still learning German</p></div>
          <div class="persona"><div class="p-top"><b>Emilia, 23</b><span>Student, part-time fast food</span></div><p>Works 20 hours a week to fund her law degree.</p><p class="pp">Lip-reads in a noisy workplace</p></div>
        </div>''')]),
            ('ideate', 'Ideate', 'What did the ideas lead to?',
             '''<p>So I designed a core interaction that needs no words: <strong>watch, then copy</strong>, while a twin mirrors your movement. I also drew the storyboard.</p>''',
             [('Storyboard, by me', '', 'twin-storyboard.jpg')]),
            ('prototype', 'Prototype', 'How did I shape the experience?',
             '''<p>I set the UX principles: <strong>easy to explain</strong>, engaging, and tutorial first. The user flow lets you retry until you get it right.</p>''',
             [('User flow', '', 'twin-workflow.jpg')]),
            ('test', 'Test', 'What did testing show?',
             '''<p>The concept worked in the headset. Next: a practice mode, more environments and heart-rate alerts.</p>''',
             []),
         ]),
    dict(file='night-pharmacy.html', section='design-thinking', title='Night pharmacy', img='pharmacy.svg?v=2',
         alt='A robotic arm handing over a medicine box under a crescent moon',
         search='Case study page for a night pharmacy robot that dispenses medicine through a pass-through window, focused on the designer\'s own UX work: stakeholder map, empathy map, personas, problem statement and concept sketches.',
         lede='A robot that hands out medicine through a pass-through window at night, so one pharmacist isn\'t doing everything alone.',
         meta=[('Timeline', '6 weeks'), ('Methods', 'Stakeholder map, empathy map, personas, problem statement, sketching')],
         stages=[
            ('overview', 'Overview', 'What was the problem?',
             '''<p>At night, one pharmacist often runs the whole pharmacy. Our answer was a robot at the pass-through window that hands out the medicine.</p>''',
             [('The working prototype', '', 'pharm-demo.jpg')]),
            ('empathise', 'Empathise', 'Who does a night pharmacy affect?',
             '''<p>I mapped the stakeholders, then the pharmacist's night. The problem wasn't any one task but the <strong>constant switching</strong>.</p>''',
             [('html', '''<div class="smap" aria-label="Stakeholder map">
          <div class="cell"><b>Keep satisfied</b><p>Local jurisdictions, pharmaceutical companies</p></div>
          <div class="cell key"><b>Manage closely</b><p>Pharmacists, customers</p></div>
          <div class="cell"><b>Monitor</b><p>Technicians</p></div>
          <div class="cell"><b>Keep informed</b><p>Technology provider</p></div>
          <p class="ax">Rows: high to low power; columns: low to high interest</p>
        </div>
        <div class="emap" aria-label="Empathy map of a night-shift pharmacist">
          <div class="who"><span>Night-shift pharmacist</span></div>
          <div class="cell q-think"><b>Thinks &amp; feels</b><p>"This is unsustainable." Anxious about who is liable when a machine is involved.</p></div>
          <div class="cell q-says"><b>Says &amp; does</b><p>"Let me manually verify the substance." Rushes between the counting tray and the computer.</p></div>
          <div class="cell q-hear"><b>Hears</b><p>The phone ringing endlessly. Impatient, sleepy customers.</p></div>
          <div class="cell q-see"><b>Sees</b><p>A messy counting station and paperwork piling up.</p></div>
          <div class="cell pain"><b>Pain</b><p>Error-prone repetition. Task-switching overload. No time for care.</p></div>
          <div class="cell gain"><b>Gain</b><p>Accuracy, speed, and time back for clinical work.</p></div>
        </div>''')]),
            ('define', 'Define', 'Who were we designing for?',
             '''<p>I wrote a persona for each side of the window, and a problem statement framing the night shift as <strong>context-switching that leads to burnout</strong>.</p>''',
             [('html', '''<div class="personas">
          <div class="persona"><div class="p-top"><b>Creed, 62</b><span>Pharmacist, Linz</span></div><p>Works past retirement because his pharmacy is understaffed.</p><p class="pp">Night-shift fatigue</p></div>
          <div class="persona"><div class="p-top"><b>Phyllis, 68</b><span>Retired archivist, Linz</span></div><p>Limited fine motor control after a stroke, and fiercely independent.</p><p class="pp">Needs an easy handover</p></div>
        </div>''')]),
            ('ideate', 'Ideate', 'What did the ideas lead to?',
             '''<p>Creed needed fewer tasks, so the robot takes over dispensing. Phyllis needed an easy handover, so the box comes straight to her through the window. I sketched how the boxes are stored and picked up.</p>''',
             [('Storage concepts, by me', '', 'pharm-sketch-storage.jpg'),
              ('Handling concepts, by me', '', 'pharm-sketch-handling.jpg')]),
            ('prototype', 'Prototype', 'What did we build?',
             '''<p>We built a working version: the customer chooses a medicine, and the arm brings it to the window.</p>''',
             []),
            ('test', 'Test', 'What was missing?',
             '''<p>Next: an ordering screen for customers and a way to keep the pharmacist in the loop.</p>''',
             []),
            ('screens', 'Concept', 'What could the ordering screen look like?',
             '''<p>A concept for that missing piece, built on the personas: <strong>one decision per screen</strong> and large touch targets for Phyllis, and a single approval step for Creed, so every order still passes through him. A button to talk to the pharmacist stays on every screen.</p><p><a href="../prototype/pharmacy/" target="_blank" rel="noopener">Try the clickable prototype</a></p>''',
             [('html', '''<ul class="chips flow"><li>Start</li><li>Prescription or not</li><li>Choose</li><li>Pay</li><li>Pharmacist check</li><li>Handover</li></ul>'''),
              ('Prescription or not', 'One question, two large buttons.', 'pharm-ui-type-en.png'),
              ('Prescriptions ready', 'Read from the e-card, so nothing needs typing.', 'pharm-ui-rx-en.png'),
              ('Pharmacist check', 'Every order passes Creed once, in one step.', 'pharm-ui-check-en.png'),
              ('Handover', 'The screen points to the window where the box arrives.', 'pharm-ui-ready-en.png')]),
         ]),
    dict(file='shelter.html', section='design-thinking', title='Shelter project', img='shelter.svg?v=2',
         alt='Two small houses with a key and a heart',
         search='Case study page for a modular transitional shelter for homeless youth in Toronto, focused on the designer\'s own UX work: personas, problem statement, moodboard direction, sketches and a 3D-modelled, laser-cut prototype.',
         lede='A modular shelter for homeless youth in Toronto that gives residents privacy without isolating them.',
         meta=[('Timeline', '6 weeks'), ('Methods', 'Personas, problem statement, moodboards, sketching, 3D modelling')],
         stages=[
            ('overview', 'Overview', 'What was the problem?',
             '''<p>Toronto's youth shelters are crowded dorms with little privacy. We designed a modular shelter inside an abandoned building around one goal: <strong>community without surveillance, privacy without isolation</strong>.</p>''',
             [('html', '''<figure class="shot"><div class="pair"><img src="../img/shelter-lobby-front.jpg" alt="Lobby model from the front: a revolving door between two locker blocks" loading="lazy"><img src="../img/shelter-lobby-top.jpg" alt="Lobby model from above, with the 3D-printed arch and motor over the revolving door" loading="lazy"></div><figcaption><b>The lobby.</b> One person at a time, with lockers on both sides.</figcaption></figure>''')]),
            ('empathise', 'Empathise', 'Who were we designing for?',
             '''<p>I wrote two personas grounded in the city's data. Both had found a bed, but not a place of their own.</p>''',
             [('html', '''<div class="personas">
          <div class="persona"><div class="p-top"><b>Mikayla, 19</b><span>Part-time barista</span></div><p>Couch-surfed for months before finding a shelter bed.</p><p class="pp">Looking for community</p></div>
          <div class="persona"><div class="p-top"><b>Grant, 20</b><span>Part-time grocery worker</span></div><p>Aged out of foster care with no family to fall back on.</p><p class="pp">Needs a space of his own</p></div>
        </div>''')]),
            ('define', 'Define', 'What was the real problem?',
             '''<p>I wrote our problem statement: dorm shelters leave young people without <strong>privacy, safety or community</strong>. I also led the moodboards, setting the cold of homelessness against the warmth of community.</p>''',
             [('The human side', '', 'shelter-mood-human.jpg'),
              ('The living system', '', 'shelter-mood-living.jpg'),
              ('html', '''<details class="more-art"><summary>Image sources (Unsplash, Pinterest)</summary>
          <div class="sources"><div><b>The human side</b><ul><li><a href="https://unsplash.com/photos/a-group-of-people-standing-in-front-of-a-building-zo2EgxE0KnI" target="_blank" rel="noopener">unsplash.com</a></li><li><a href="https://at.pinterest.com/pin/953003971152725319/" target="_blank" rel="noopener">at.pinterest.com</a></li><li><a href="https://kolektifbilinc.wordpress.com/wp-content/uploads/2010/03/hands.jpg" target="_blank" rel="noopener">kolektifbilinc.wordpress.com</a></li><li><a href="https://unsplash.com/photos/man-going-subway-8DLIq_2ydfg" target="_blank" rel="noopener">unsplash.com</a></li><li><a href="https://in.pinterest.com/pin/195273333838389403/" target="_blank" rel="noopener">in.pinterest.com</a></li><li><a href="https://unsplash.com/photos/a-city-with-a-tower-in-the-middle-Bs18flFSVoA" target="_blank" rel="noopener">unsplash.com</a></li><li><a href="https://in.pinterest.com/pin/13721973861200604/" target="_blank" rel="noopener">in.pinterest.com</a></li><li><a href="https://at.pinterest.com/pin/1477812374968580/" target="_blank" rel="noopener">at.pinterest.com</a></li><li><a href="https://at.pinterest.com/pin/8655424281591718/" target="_blank" rel="noopener">at.pinterest.com</a></li><li><a href="https://unsplash.com/photos/woman-in-black-jacket-carrying-girl-in-orange-jacket-Kp3eW5A0idw" target="_blank" rel="noopener">unsplash.com</a></li><li><a href="https://at.pinterest.com/pin/1007328641646690084/" target="_blank" rel="noopener">at.pinterest.com</a></li><li><a href="https://unsplash.com/photos/view-of-two-persons-hands-lyiKExA4zQA" target="_blank" rel="noopener">unsplash.com</a></li></ul></div><div><b>The living system</b><ul><li><a href="https://www.pinterest.com/pin/559783428694778697/" target="_blank" rel="noopener">pinterest.com</a></li><li><a href="https://blog.zencare.co/therapist-office-roundup/" target="_blank" rel="noopener">blog.zencare.co</a></li><li><a href="https://i.pinimg.com/736x/6a/a6/15/6aa615f43e118e2205f2af27ed638282.jpg" target="_blank" rel="noopener">i.pinimg.com</a></li><li><a href="https://www.foolscap.com.au/projects/the-commons-qv" target="_blank" rel="noopener">foolscap.com.au</a></li><li><a href="https://www.urbanpeak.org/services" target="_blank" rel="noopener">urbanpeak.org</a></li><li><a href="https://unsplash.com/photos/concrete-brutalist-building-against-a-clear-blue-sky-WCarQs0cg7I" target="_blank" rel="noopener">unsplash.com</a></li><li><a href="https://openstudiostockholm.com/hm-group-office/" target="_blank" rel="noopener">openstudiostockholm.com</a></li><li><a href="https://unsplash.com/photos/a-city-with-a-tower-in-the-middle-Bs18flFSVoA" target="_blank" rel="noopener">unsplash.com</a></li><li><a href="https://www.dwell.com/article/adirondack-house-gray-organschi-architecture-8d52082f/cover" target="_blank" rel="noopener">dwell.com</a></li><li><a href="https://todaybangladate.com/farmhouse_kitchen_flooring_ideas_for_a_rustic_look/" target="_blank" rel="noopener">todaybangladate.com</a></li><li><a href="https://www.archdaily.com.br/br/907397/escola-de-arquitetura-da-universidade-de-miami-arquitectonica" target="_blank" rel="noopener">archdaily.com.br</a></li><li><a href="https://www.gaithersburgmd.gov/about-us/city-facilities/olde-towne-youth-center" target="_blank" rel="noopener">gaithersburgmd.gov</a></li></ul></div></div>
        </details>''')]),
            ('ideate', 'Ideate', 'What did the ideas lead to?',
             '''<p>Our first ideas went nowhere, so we started over with that one goal. I sketched the second round.</p>''',
             [('Second-round sketches, by me', '', 'shelter-sketches.jpg')]),
            ('prototype', 'Prototype', 'How did I build it?',
             '''<p>Rooms and lockers are private, opened by key or NFC; the lobby and kitchen stay shared. I modelled the pieces in <strong>Autodesk Fusion</strong>, then 3D printed and laser cut a 1:20 model.</p>''',
             [('Bedroom', '', 'shelter-bedroom.jpg'),
              ('Bathroom', '', 'shelter-bathroom.jpg')]),
            ('test', 'Test', 'What was missing?',
             '''<p>Next: a buddy alert, more room types, and a pilot in two Toronto shelters.</p>''',
             []),
         ]),
    dict(file='agentic-ai.html', section='research', title='Agentic AI at work', img='agentic.svg?v=2',
         alt='Two chat bubbles beside a friendly robot face',
         search='Research page for a team exploratory study on how people adopt, describe and trust agentic AI, with the designer\'s own work: literature review, research questions, interviews, coding and theme refinement, plus findings with participant quotes.',
         lede='An interview study on how people adopt, describe and trust AI agents that act on their own.',
         meta=[('Timeline', '6 weeks'), ('Methods', 'Literature review, semi-structured interviews, thematic analysis'), ('Participants', '9 (6 professionals, 3 students)')],
         stages=[
            ('overview', 'Overview', 'What did we want to know?',
             '''<p>Agentic AI plans and acts with little supervision, yet almost no research asks how people actually live with it. We asked them.</p>''',
             []),
            ('question', 'Define', 'What shaped our questions?',
             '''<p>I reviewed how agentic AI is defined and why trusting it is fragile: the more it acts like a peer, the more its mistakes feel personal. I helped turn that gap into our research questions.</p>''',
             [('html', '''<ol class="rqs">
          <li><b>Adoption</b>What makes people start, and keep, using agentic AI?</li>
          <li><b>Relationship</b>How do they describe it, and what do they hand over?</li>
          <li><b>Ethics</b>How does trust shape oversight, and who is accountable?</li>
        </ol>''')]),
            ('method', 'Interviews', 'How did we ask?',
             '''<p>I ran semi-structured interviews and coded transcripts in QualCoder. Every interview was coded by at least two of us.</p>''',
             [('html', '''<ul class="chips flow"><li>Warm-up</li><li>Adoption journey</li><li>Interaction &amp; delegation</li><li>Trust &amp; accountability</li></ul>''')]),
            ('findings', 'Findings', 'What did people tell us?',
             '''<p>I refined our clusters into themes that interpret, not just summarise.</p>''',
             [('html', '''<div class="finds">
          <figure><b>Tool or partner?</b><blockquote>"I started using it like a tool, but these days it's like my lucky employee."</blockquote></figure>
          <figure><b>Folk engineering</b><blockquote>"When it forgets to call me 'dear husband', I know it's lost the context window."</blockquote></figure>
          <figure><b>Trust is conditional</b><blockquote>"I trusted it 70%, so I have a 30% distrust."</blockquote></figure>
          <figure><b>From doing to supervising</b><blockquote>"My role is reading, reading, reading, supervising."</blockquote></figure>
        </div>''')]),
            ('implications', 'Outcome', 'What does it mean for design?',
             '''<p>Agents need <strong>adjustable autonomy</strong> and output that is <strong>easy to check</strong>. We turned the findings into a <a href="https://github.com/pedrosekine/designing-interactions-pre-specialization-project-humans-in-context" target="_blank" rel="noopener">Skill.md playbook</a> for working with agents.</p>''',
             []),
            ('takeaway', 'Takeaway', 'What I took from it',
             '''<p>Interviewing taught me to ask about real moments, not opinions. Refining the themes taught me that insights are built, not found: our first clusters only described, and turning them into themes meant committing to an interpretation and backing it up. I now make that same move in design work, from what people say to what a design should do.</p>''',
             []),
         ]),
]

order = [(p['file'], p['title']) for p in projects]
for i, p in enumerate(projects):
    page(p, order[i - 1], order[(i + 1) % len(order)])

# about
about = head('About – Ninar Alsaed', 'About page with a short biography of a Designing Interactions student, a toolkit split into design and research skills and making and building skills, and education.', '', 'a') + '''
<main class="band wrap">
  <div class="about">
    <div class="portrait"><img src="img/portrait.jpg" alt="Ninar Alsaed, smiling, arms crossed, in a floral blouse"></div>
    <div>
      <h1>About me</h1>
      <div class="bio" style="margin-top:28px">
        <p>I'm drawn to the space where technology and design meet, and I like working on both sides of it.</p>
        <p>I study Interdisciplinary Computing, specialising in Designing Interactions. In my projects I apply user research, usability testing, wireframing, prototyping and design systems inside a design thinking process, on real projects with interdisciplinary teams.</p>
        <p>My specialisation is grounded in both quantitative and qualitative analysis, including ethnographic methods, so I'm as comfortable with a dataset as with a page of field notes.</p>
        <p>Before this, I spent a lot of time building interfaces in frontend development. That hands-on experience made UI and UX processes feel familiar early on, and it means I understand how ideas get made. What I enjoy most is the translation: turning what people need into something that can be built.</p>
      </div>
      <div class="kit">
        <section>
          <h3>Design & research</h3>
          <ul><li>Design thinking</li><li>User research and usability testing</li><li>Wireframing and prototyping</li><li>Design systems</li><li>Quantitative and qualitative analysis</li><li>Ethnographic methods</li></ul>
        </section>
        <section>
          <h3>Making & building</h3>
          <ul><li>Frontend development</li><li>XR and Unity prototyping</li><li>3D modelling and digital fabrication</li><li>Data science foundations</li></ul>
        </section>
      </div>
      <dl class="edu">
        <dt>IT:U Interdisciplinary Transformation University Austria</dt>
        <dd>Interdisciplinary Computing, Designing Interactions specialisation</dd>
      </dl>
    </div>
  </div>
</main>
''' + FOOT.format(up='').replace('<a href="index.html">All work</a>', '<a href="index.html">See my work</a>')
open(os.path.join(root, 'about.html'), 'w').write(about)

contact = head('Contact – Ninar Alsaed', 'Contact page with an email address, a copy button and a LinkedIn link, on pale rose panels.', '', 'c') + '''
<main class="band wrap">
  <div class="contact">
    <div>
      <h1>Let's talk.</h1>
      <p class="muted" style="margin-top:24px;font-size:19px">Whether it's a project, a research collaboration or a question about my work, I'd be glad to hear from you. Email is the quickest way to reach me.</p>
    </div>
    <div class="ways">
      <div class="way">
        <div><small>Email</small><a href="mailto:ninaralsayed03@gmail.com">ninaralsayed03@gmail.com</a></div>
        <button class="btn" type="button" id="copy">Copy</button>
      </div>
      <div class="way blue">
        <div><small>LinkedIn</small><a href="https://www.linkedin.com/in/ninar-alsaed" target="_blank" rel="noopener">in/ninar-alsaed</a></div>
        <span aria-hidden="true">↗</span>
      </div>
    </div>
  </div>
</main>
<script>
{
  const b = document.getElementById('copy');
  b.addEventListener('click', async () => {
    try { await navigator.clipboard.writeText('ninaralsayed03@gmail.com'); b.textContent = 'Copied'; }
    catch (e) { b.textContent = 'Select and copy'; }
    setTimeout(() => { b.textContent = 'Copy'; }, 2000);
  });
}
</script>
''' + FOOT.format(up='').replace('<h2>Have a project or question? Let\'s talk.</h2>', '<h2>Thanks for stopping by.</h2>')
open(os.path.join(root, 'contact.html'), 'w').write(contact)
print('ok')
