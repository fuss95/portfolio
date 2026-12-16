(() => {
  document.documentElement.classList.add('js');

  // mobile menu
  const toggle = document.querySelector('.nav__toggle');
  const menu = document.getElementById('nav-menu');
  const setMenu = (open) => {
    menu.classList.toggle('is-open', open);
    toggle.setAttribute('aria-expanded', String(open));
    const en = document.documentElement.lang === 'en';
    toggle.setAttribute('aria-label', open ? (en ? 'Close menu' : '메뉴 닫기') : (en ? 'Open menu' : '메뉴 열기'));
  };
  toggle.addEventListener('click', () => setMenu(!menu.classList.contains('is-open')));
  menu.addEventListener('click', (e) => { if (e.target.closest('a')) setMenu(false); });

  // active section in nav
  const links = [...menu.querySelectorAll('a')];
  const byId = new Map(links.map((a) => [a.getAttribute('href').slice(1), a]));
  const spy = new IntersectionObserver((entries) => {
    entries.forEach((en) => {
      if (!en.isIntersecting) return;
      links.forEach((a) => a.classList.remove('is-active'));
      byId.get(en.target.id)?.classList.add('is-active');
    });
  }, { rootMargin: '-35% 0px -60% 0px' });
  document.querySelectorAll('main section[id]').forEach((s) => byId.has(s.id) && spy.observe(s));

  // reveal on scroll
  const panels = document.querySelectorAll('.panel, .section__head');
  if ('IntersectionObserver' in window) {
    const io = new IntersectionObserver((entries) => {
      entries.forEach((en) => {
        if (en.isIntersecting) { en.target.classList.add('is-in'); io.unobserve(en.target); }
      });
    }, { rootMargin: '0px 0px -8% 0px' });
    panels.forEach((p) => { p.classList.add('reveal'); io.observe(p); });
  }

  // lightbox
  const box = document.getElementById('lightbox');
  if (box && typeof box.showModal === 'function') {
    const big = box.querySelector('img');
    const cap = box.querySelector('p');
    document.querySelectorAll('main figure img').forEach((img) => {
      if (img.closest('.hero__photo') || img.closest('a')) return;
      img.tabIndex = 0;
      img.setAttribute('role', 'button');
      const open = () => {
        big.src = img.currentSrc || img.src;
        big.alt = img.alt;
        cap.textContent = img.closest('figure').querySelector('figcaption')?.innerText || img.alt;
        box.showModal();
      };
      img.addEventListener('click', open);
      img.addEventListener('keydown', (e) => { if (e.key === 'Enter' || e.key === ' ') { e.preventDefault(); open(); } });
    });
    box.addEventListener('click', (e) => { if (e.target !== cap) box.close(); });
  }

  document.getElementById('year').textContent = new Date().getFullYear();
})();
