if (matchMedia('(hover: hover) and (pointer: fine)').matches)
document.querySelectorAll('.tile').forEach(t => {
  let sx, sy, ox, oy, moved = false, z = 10;
  t.addEventListener('pointerdown', e => {
    t.setPointerCapture(e.pointerId);
    const m = new DOMMatrix(getComputedStyle(t).transform);
    ox = m.e; oy = m.f; sx = e.clientX; sy = e.clientY; moved = false;
    t.dataset.rot = t.dataset.rot || (Math.atan2(m.b, m.a) * 180 / Math.PI);
    t.classList.add('dragging');
  });
  t.addEventListener('pointermove', e => {
    if (!t.classList.contains('dragging')) return;
    const dx = e.clientX - sx, dy = e.clientY - sy;
    if (Math.abs(dx) + Math.abs(dy) > 5) moved = true;
    if (!moved) return;
    t.classList.add('moved');
    t.style.transform = `translate(${ox + dx}px, ${oy + dy}px) rotate(${+t.dataset.rot + dx / 40}deg)`;
  });
  t.addEventListener('pointerup', e => {
    t.classList.remove('dragging');
    t.style.zIndex = ++window.__z || (window.__z = 11);
    if (moved) { const m = new DOMMatrix(getComputedStyle(t).transform); t.dataset.rot = Math.atan2(m.b, m.a) * 180 / Math.PI; }
  });
  t.addEventListener('click', e => { if (moved) { e.preventDefault(); moved = false; } });
});
