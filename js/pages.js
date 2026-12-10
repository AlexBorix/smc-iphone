(() => {
  const navDropdown = document.querySelector('.nav-dropdown');
  if (navDropdown) {
    document.addEventListener('click', event => {
      if (!navDropdown.contains(event.target)) navDropdown.removeAttribute('open');
    });
    navDropdown.querySelectorAll('a').forEach(link => {
      link.addEventListener('click', () => navDropdown.removeAttribute('open'));
    });
    addEventListener('keydown', event => {
      if (event.key === 'Escape') navDropdown.removeAttribute('open');
    });
  }

  const toggle = document.querySelector('.menu-toggle');
  const menu = document.getElementById('mobileMenu');
  if (!toggle || !menu) return;

  const close = menu.querySelector('[data-menu-close]');
  const setMenu = open => {
    menu.classList.toggle('is-open', open);
    menu.setAttribute('aria-hidden', String(!open));
    toggle.setAttribute('aria-expanded', String(open));
    toggle.setAttribute('aria-label', open ? 'Fermer le menu' : 'Ouvrir le menu');
    document.body.style.overflow = open ? 'hidden' : '';
  };

  toggle.addEventListener('click', () => setMenu(!menu.classList.contains('is-open')));
  if (close) close.addEventListener('click', () => setMenu(false));
  menu.querySelectorAll('[data-menu-link]').forEach(link => {
    link.addEventListener('click', () => setMenu(false));
  });
  addEventListener('keydown', event => {
    if (event.key === 'Escape' && menu.classList.contains('is-open')) setMenu(false);
  });
})();
