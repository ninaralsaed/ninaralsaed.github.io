(() => {
  const de = document.documentElement.lang === 'de';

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
