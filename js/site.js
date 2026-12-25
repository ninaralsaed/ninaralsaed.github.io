(() => {
  const de = document.documentElement.lang === 'de';

  // Menu: one underline that glides to the link you point at, then returns to the current page.
  const nav = document.querySelector('.nav');
  if (nav) {
    const line = document.createElement('span');
    line.className = 'nav-line';
    nav.append(line);
    nav.classList.add('glide');
    const current = nav.querySelector('[aria-current=page]');
    let target = current;
    const place = (a, animate = true) => {
      target = a;
      if (!a) { line.classList.remove('on'); return; }
      // Coming from nothing: appear in place instead of flying in.
      if (!animate || !line.classList.contains('on')) line.classList.remove('move');
      line.style.width = a.offsetWidth + 'px';
      line.style.transform = `translate(${a.offsetLeft}px, ${a.offsetTop + a.offsetHeight - 7}px)`;
      line.offsetWidth;
      line.classList.add('move', 'on');
    };
    place(current, false);
    if (matchMedia('(hover: hover)').matches) {
      nav.querySelectorAll('a').forEach(a => a.addEventListener('pointerenter', () => place(a)));
      nav.addEventListener('pointerleave', () => place(current));
    }
    nav.addEventListener('focusin', e => { if (e.target.matches(':focus-visible')) place(e.target); });
    nav.addEventListener('focusout', e => { if (!nav.contains(e.relatedTarget)) place(current); });
    addEventListener('resize', () => place(target, false));
    if (document.fonts) document.fonts.ready.then(() => place(target, false));
  }

  // Switching language keeps you at the same section.
  document.querySelectorAll('.langs a:not([aria-current])').forEach(a => a.addEventListener('click', () => {
    let id = '';
    document.querySelectorAll('main [id]').forEach(el => { if (el.getBoundingClientRect().top < 160) id = el.id; });
    a.href = a.href.split('#')[0] + (id && scrollY > 80 ? '#' + id : '');
  }));

  // Tap an artefact to see it full size.
  const imgs = [...document.querySelectorAll('.shot img')].filter(i => !i.closest('a'));
  if (!imgs.length) return;
  const d = document.createElement('dialog');
  d.className = 'zoom';
  d.innerHTML = `<button type="button" class="zoom-x" aria-label="${de ? 'Schließen' : 'Close'}">×</button><img alt=""><p></p>`;
  document.body.append(d);
  const big = d.querySelector('img'), cap = d.querySelector('p');
  imgs.forEach(i => {
    i.classList.add('zoomable');
    i.tabIndex = 0;
    i.setAttribute('role', 'button');
    i.setAttribute('aria-label', (de ? 'Vergrößern: ' : 'Enlarge: ') + i.alt);
    const open = () => {
      big.src = i.currentSrc || i.src;
      big.alt = i.alt;
      const fc = i.closest('figure') && i.closest('figure').querySelector('figcaption');
      cap.textContent = fc ? fc.textContent : '';
      d.showModal();
    };
    i.addEventListener('click', open);
    i.addEventListener('keydown', e => { if (e.key === 'Enter' || e.key === ' ') { e.preventDefault(); open(); } });
  });
  d.addEventListener('click', () => d.close());
})();
