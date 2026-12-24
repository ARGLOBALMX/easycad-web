// Same language choice as the rest of the site ("easycad-lang").
(() => {
  const root = document.documentElement;
  let saved = null;
  try { saved = localStorage.getItem('easycad-lang'); } catch (e) {}
  const fromHash = location.hash === '#espanol' ? 'es' : location.hash === '#english' ? 'en' : null;
  const first = fromHash || saved || ((navigator.language || '').toLowerCase().startsWith('es') ? 'es' : 'en');
  const paint = (l) => { root.dataset.lang = l; root.lang = l; document.title = l === 'es' ? root.dataset.tes : root.dataset.ten; };
  paint(first);     // before the page shows, so it doesn't flash in the other language
  const set = (l) => {
    paint(l);
    document.getElementById('b-en').setAttribute('aria-pressed', l === 'en');
    document.getElementById('b-es').setAttribute('aria-pressed', l === 'es');
    const q = document.getElementById('q');
    if (q) q.placeholder = q.dataset[l];
    try { localStorage.setItem('easycad-lang', l); } catch (e) {}
  };
  document.addEventListener('DOMContentLoaded', () => {
    set(first);
    document.getElementById('b-en').onclick = () => set('en');
    document.getElementById('b-es').onclick = () => set('es');
    if (!/Mac|iPhone|iPad/.test(navigator.platform || navigator.userAgent)) document.querySelectorAll('kbd.cmd').forEach((k) => { k.textContent = 'Ctrl'; });
    if (matchMedia('(max-width:900px)').matches) document.querySelector('.toc .all').open = false;
    const q = document.getElementById('q');
    if (!q) return;
    const simple = (s) => s.toLowerCase().normalize('NFD').replace(/[\u0300-\u036f]/g, '');
    const items = [...document.querySelectorAll('.arts li')].map((li) => [li, simple(li.dataset.k)]);
    q.addEventListener('input', () => {
      const words = simple(q.value).split(/\s+/).filter(Boolean);
      let n = 0;
      items.forEach(([li, k]) => { const ok = words.every((w) => k.includes(w)); li.hidden = !ok; if (ok) n++; });
      document.querySelectorAll('main section').forEach((s) => { s.hidden = !s.querySelector('.arts li:not([hidden])'); });
      document.getElementById('none').hidden = n > 0;
    });
  });
})();
