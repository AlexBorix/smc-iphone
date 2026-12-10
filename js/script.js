(() => {
  const $ = (selector, root = document) => root.querySelector(selector);
  const $$ = (selector, root = document) => [...root.querySelectorAll(selector)];
  const reduceMotion = matchMedia('(prefers-reduced-motion: reduce)').matches;

  const WA = '971568403468';
  const waLink = message => `https://wa.me/${WA}?text=${encodeURIComponent(message)}`;
  const esc = value => String(value).replace(/[&<>"']/g, char => ({
    '&': '&amp;', '<': '&lt;', '>': '&gt;', '"': '&quot;', "'": '&#39;'
  }[char]));

  const COLORS = {
    Rose: '#E8B4BC', Bleu: '#2F5D8C', Noir: '#14181B', Blanc: '#F4F4F2',
    Gris: '#8A8D91', Argent: '#C7C9CC', Or: '#D4AF37', Rouge: '#C0392B',
    Lavande: '#C9B8D8', Sauge: '#B7C9B1', 'Bleu brume': '#A8C3D9',
    'Bleu profond': '#243B5A', 'Orange cosmique': '#E86A33', Bordeaux: '#6E1F2A',
    'Titane naturel': '#C2BCB2', 'Titane bleu': '#5B6E7A', 'Titane noir': '#3C3C3E',
    'Titane blanc': '#E8E6E1', 'Titane désert': '#C9A77C', Platine: '#D8D5CE',
    "Vert d'eau": '#A8C6C0'
  };

  const BASE = 'assets/boutique/';
  const PRODUCTS = [
    { n: 'iPhone 18 Pro', c: 'iphone', t: 'Nouveauté', i: BASE + 'iphone18pro.webp', o: ['256GB', '512GB', '1TB'], k: ['Bordeaux', 'Noir', 'Argent'] },
    { n: 'iPhone 18', c: 'iphone', t: 'Nouveau', i: BASE + 'iphone18.png', o: ['128GB', '256GB', '512GB'], k: ['Bleu', 'Lavande', 'Noir'] },
    { n: 'iPhone 17 Pro', c: 'iphone', t: 'Populaire', i: BASE + 'iphone17pro.png', o: ['256GB', '512GB', '1TB'], k: ['Orange cosmique', 'Bleu profond', 'Argent'] },
    { n: 'iPhone 17', c: 'iphone', i: BASE + 'iphone17.webp', o: ['128GB', '256GB', '512GB'], k: ['Lavande', 'Bleu brume', 'Sauge', 'Noir'] },
    { n: 'iPhone 16 Pro Max', c: 'iphone', i: BASE + 'iphone16promax.png', o: ['256GB', '512GB', '1TB'], k: ['Titane désert', 'Titane naturel', 'Titane noir'] },
    { n: 'iPhone 16', c: 'iphone', i: BASE + 'iphone16.png', o: ['128GB', '256GB', '512GB'], k: ['Bleu', "Vert d'eau", 'Rose', 'Noir'] },
    { n: 'iPhone 15 Pro', c: 'iphone', i: BASE + 'iphone15pro.png', o: ['128GB', '256GB', '512GB'], k: ['Titane naturel', 'Titane bleu', 'Titane noir'] },
    { n: 'iPhone 15', c: 'iphone', i: BASE + 'iphone15.png', o: ['128GB', '256GB', '512GB'], k: ['Bleu', 'Rose', 'Noir'] },
    { n: 'Ordinateur HP', c: 'ordinateurs', t: 'Promo', i: BASE + 'hp-elitebook.webp', o: ['8GB RAM - 256GB SSD', '16GB RAM - 512GB SSD', '32GB RAM - 1TB SSD'], k: ['Argent', 'Noir', 'Bleu'] },
    { n: 'ThinkPad', c: 'ordinateurs', i: BASE + 'thinkpad-z13.webp', o: ['16GB RAM - 512GB SSD', '32GB RAM - 1TB SSD', '64GB RAM - 2TB SSD'], k: ['Noir', 'Gris', 'Rouge'] },
    { n: 'Ordinateur Windows', c: 'ordinateurs', i: BASE + 'surface-laptop.webp', o: ['8GB RAM - 256GB SSD', '16GB RAM - 512GB SSD'], k: ['Platine', 'Noir', 'Bleu'] },
    { n: 'Enceinte JBL', c: 'accessoires', t: 'Populaire', i: BASE + 'gbl1.webp', o: ['Standard', 'Pro', 'Max'], k: ['Noir', 'Rouge', 'Bleu'] }
  ];

  let cart = [];
  try {
    const stored = JSON.parse(localStorage.getItem('cart'));
    if (Array.isArray(stored)) {
      cart = stored.filter(item => item && item.n && item.d && Number.isFinite(item.q) && item.q > 0);
    }
  } catch (_) { cart = []; }

  const saveCart = () => {
    try { localStorage.setItem('cart', JSON.stringify(cart)); } catch (_) { }
  };

  const addItem = (name, detail, quantity) => {
    const existing = cart.find(item => item.n === name && item.d === detail);
    if (existing) existing.q += quantity;
    else cart.push({ n: name, d: detail, q: quantity });
    saveCart();
  };

  function bindBackImage(media) {
    if (!media || media.dataset.backBound === 'true') return;
    const back = media.querySelector('[data-back-img]');
    const toggle = media.querySelector('[data-view]');
    if (!back || !toggle) return;
    media.dataset.backBound = 'true';

    const show = () => {
      back.hidden = false;
      toggle.hidden = false;
      media.dataset.backReady = 'true';
    };
    const hide = () => {
      back.hidden = true;
      toggle.hidden = true;
      media.classList.remove('is-back');
      media.dataset.backReady = 'false';
    };

    if (back.complete) {
      if (back.naturalWidth > 0) show();
      else hide();
      return;
    }
    back.addEventListener('load', show, { once: true });
    back.addEventListener('error', hide, { once: true });
  }

  function setView(media, back) {
    if (!media) return;
    media.classList.toggle('is-back', back);
    const toggle = media.querySelector('[data-view]');
    if (!toggle) return;
    toggle.textContent = back ? 'Face' : 'Dos';
    toggle.setAttribute('aria-pressed', String(back));
    toggle.setAttribute('aria-label', back ? 'Voir la face avant' : 'Voir le dos');
  }

  function toggleView(button) {
    const media = button.closest('.product-media, .hero-product-media, .product-modal-media');
    if (!media) return;
    setView(media, !media.classList.contains('is-back'));
  }

  const featured = PRODUCTS[0];
  const featuredChoice = { o: featured.o[0], k: featured.k[0] };

  function drawFeatured() {
    $('#hn').textContent = featured.n;
    $('#hm').textContent = `${featuredChoice.o} · ${featuredChoice.k}`;
    $('#himg').src = featured.i;
    $('#himg').alt = `${featured.n} ${featuredChoice.k}`;

    const heroMedia = $('.hero-product-media');
    const heroBack = $('#hback');
    const heroToggle = $('#hview');
    if (heroBack) {
      heroBack.src = featured.b || '';
      heroBack.alt = '';
    }
    if (heroToggle) heroToggle.hidden = !featured.b;
    setView(heroMedia, false);
    if (featured.b) bindBackImage(heroMedia);

    $('#hs').innerHTML = featured.o.map(option =>
      `<button class="chip ${option === featuredChoice.o ? 'is-active' : ''}" type="button" data-o="${esc(option)}">${esc(option)}</button>`
    ).join('');

    $('#hk').innerHTML = featured.k.map(color =>
      `<button class="chip ${color === featuredChoice.k ? 'is-active' : ''}" type="button" data-k="${esc(color)}" style="background:${COLORS[color]}" aria-label="${esc(color)}" title="${esc(color)}"></button>`
    ).join('');
  }

  $('.hero-product').addEventListener('click', event => {
    const button = event.target.closest('button');
    if (!button) return;
    if ('view' in button.dataset) return toggleView(button);
    if (button.dataset.o) featuredChoice.o = button.dataset.o;
    if (button.dataset.k) featuredChoice.k = button.dataset.k;
    if (button.id === 'hadd') {
      addItem(featured.n, `${featuredChoice.o} - ${featuredChoice.k}`, 1);
      openCart();
      return;
    }
    drawFeatured();
  });
  drawFeatured();

  const grid = $('#grid');
  grid.innerHTML = PRODUCTS.map((product, index) => {
    const wide = index === 0 || index === 5;
    return `
      <article class="product-card ${wide ? 'is-wide' : ''}" data-category="${esc(product.c)}" data-reveal style="--delay:${(index % 4) * 60}ms">
        <div class="product-media">
          ${product.t ? `<span class="product-tag">${esc(product.t)}</span>` : ''}
          <span class="product-index" aria-hidden="true">${String(index + 1).padStart(2, '0')}</span>
          <img class="product-front" src="${esc(product.i)}" alt="${esc(product.n)}" loading="lazy" decoding="async">
          ${product.b ? `<img class="product-back" data-back-img src="${esc(product.b)}" alt="" aria-hidden="true" loading="lazy" decoding="async">
          <button class="media-view-toggle" type="button" data-view aria-pressed="false" aria-label="Voir le dos" hidden>Dos</button>` : ''}
        </div>
        <div class="product-info">
          <p class="product-meta">${esc(product.c === 'ordinateurs' ? 'Ordinateur' : product.c === 'accessoires' ? 'Audio' : 'iPhone')} · Sur devis</p>
          <h3>${esc(product.n)}</h3>
          <p>À partir de ${esc(product.o[0])}</p>
          <div class="product-footer">
            <span>Configurer</span>
            <button class="product-open" type="button" data-index="${index}" aria-label="Configurer ${esc(product.n)}">
              <span>Voir</span><span aria-hidden="true">↗</span>
            </button>
          </div>
        </div>
      </article>`;
  }).join('');

  $$('.product-media', grid).forEach(bindBackImage);

  function setFilter(filter) {
    $$('.filter').forEach(button => button.classList.toggle('is-active', button.dataset.filter === filter));
    $$('.product-card', grid).forEach(card => {
      const show = filter === 'all' || card.dataset.category.startsWith(filter);
      card.hidden = !show;
      if (show && !reduceMotion && card.animate) {
        card.animate(
          [{ opacity: 0, transform: 'translateY(14px) scale(.98)' }, { opacity: 1, transform: 'none' }],
          { duration: 380, easing: 'cubic-bezier(.2,.8,.2,1)' }
        );
      }
    });
  }

  $$('.filter').forEach(button => button.addEventListener('click', () => setFilter(button.dataset.filter)));

  const productDialog = $('#pm');
  let current;

  function openProduct(index) {
    const product = PRODUCTS[index];
    current = { product, o: product.o[0], k: product.k[0], q: 1, view: 'front' };
    drawProduct();
    productDialog.showModal();
  }

  function drawProduct() {
    const { product, o, k, q } = current;
    $('#pmb').innerHTML = `
      <div class="product-modal-media">
        <img class="product-front" src="${esc(product.i)}" alt="${esc(product.n)}" decoding="async">
        ${product.b ? `<img class="product-back" data-back-img src="${esc(product.b)}" alt="" aria-hidden="true" decoding="async">
        <button class="media-view-toggle" type="button" data-view aria-pressed="false" aria-label="Voir le dos" hidden>Dos</button>` : ''}
      </div>
      <div class="modal-info">
        <h3>${esc(product.n)}</h3>
        <p>${esc(o)} · ${esc(k)}</p>
        <h4>Version</h4>
        <div class="choice-row">${product.o.map(option =>
          `<button class="chip ${option === o ? 'is-active' : ''}" type="button" data-o="${esc(option)}">${esc(option)}</button>`
        ).join('')}</div>
        <h4>Couleur</h4>
        <div class="choice-row swatch-row modal-swatches">${product.k.map(color =>
          `<button class="chip ${color === k ? 'is-active' : ''}" type="button" data-k="${esc(color)}" style="background:${COLORS[color]}" aria-label="${esc(color)}" title="${esc(color)}"></button>`
        ).join('')}</div>
        <div class="modal-end">
          <div class="qty">
            <button type="button" data-q="-1" aria-label="Diminuer la quantité">−</button>
            <b>${q}</b>
            <button type="button" data-q="1" aria-label="Augmenter la quantité">+</button>
          </div>
          <button class="button button-accent" type="button" data-add>Ajouter au panier <span class="button-arrow" aria-hidden="true">↗</span></button>
        </div>
        <p class="modal-note">Le prix, le stock et le délai sont confirmés sur WhatsApp avant tout engagement.</p>
      </div>`;

    const media = $('.product-modal-media', $('#pmb'));
    bindBackImage(media);
    setView(media, current.view === 'back');
  }

  grid.addEventListener('click', event => {
    const viewButton = event.target.closest('[data-view]');
    if (viewButton) return toggleView(viewButton);
    const button = event.target.closest('[data-index]');
    if (button) openProduct(Number(button.dataset.index));
  });

  productDialog.addEventListener('click', event => {
    if (event.target === productDialog || event.target.closest('[data-x]')) return productDialog.close();
    const button = event.target.closest('button');
    if (!button) return;
    if ('view' in button.dataset) {
      const media = button.closest('.product-modal-media');
      current.view = media.classList.contains('is-back') ? 'front' : 'back';
      setView(media, current.view === 'back');
      return;
    }
    if (button.dataset.o) current.o = button.dataset.o;
    if (button.dataset.k) current.k = button.dataset.k;
    if (button.dataset.q) current.q = Math.max(1, current.q + Number(button.dataset.q));
    if ('add' in button.dataset) {
      addItem(current.product.n, `${current.o} - ${current.k}`, current.q);
      productDialog.close();
      openCart();
      return;
    }
    drawProduct();
  });

  const cartDialog = $('#cart');
  const orderButton = $('#order');

  function drawCart() {
    const count = cart.reduce((sum, item) => sum + item.q, 0);
    $$('.cart-count').forEach(badge => { badge.textContent = count; });
    orderButton.disabled = cart.length === 0;

    $('#cl').innerHTML = cart.length
      ? cart.map((item, index) => `
        <div class="cart-item">
          <div>
            <b>${esc(item.n)}</b>
            <small>${esc(item.d)}</small>
            <button class="remove" type="button" data-action="remove" data-index="${index}">Retirer</button>
          </div>
          <div class="qty">
            <button type="button" data-action="-1" data-index="${index}" aria-label="Diminuer la quantité">−</button>
            <b>${item.q}</b>
            <button type="button" data-action="1" data-index="${index}" aria-label="Augmenter la quantité">+</button>
          </div>
        </div>`).join('')
      : '<div class="cart-empty"><p>Votre panier est vide.</p><a href="#catalogue" data-x>Choisir un produit</a></div>';
  }

  function openCart() {
    drawCart();
    if (!cartDialog.open) cartDialog.showModal();
  }

  $$('[data-cart]').forEach(button => button.addEventListener('click', openCart));

  cartDialog.addEventListener('click', event => {
    if (event.target === cartDialog || event.target.closest('[data-x]:not([data-action])')) return cartDialog.close();
    const button = event.target.closest('[data-action]');
    if (!button) return;
    const index = Number(button.dataset.index);
    if (button.dataset.action === 'remove') cart.splice(index, 1);
    else if (cart[index]) cart[index].q = Math.max(1, cart[index].q + Number(button.dataset.action));
    saveCart();
    drawCart();
  });

  orderButton.addEventListener('click', () => {
    const message = 'Bonjour SMC INTERNATIONAL BUSINESS,\n\nJe souhaite commander :\n' +
      cart.map(item => `- ${item.n} (${item.d}) x ${item.q}`).join('\n') +
      '\n\nMerci de me confirmer le prix, la disponibilité et le délai.';
    window.open(waLink(message), '_blank', 'noopener');
  });
  drawCart();

  $$('[data-wa]').forEach(link => {
    const message = link.dataset.wa.startsWith('Bonjour')
      ? link.dataset.wa
      : `Bonjour SMC INTERNATIONAL BUSINESS, ${link.dataset.wa}`;
    link.href = waLink(message);
    link.target = '_blank';
    link.rel = 'noopener';
  });

  const header = $('#siteHeader');
  const scrollBar = $('#scrollBar');
  function onScroll() {
    header.classList.toggle('is-scrolled', window.scrollY > 18);
    const max = document.documentElement.scrollHeight - window.innerHeight;
    const progress = max > 0 ? (window.scrollY / max) * 100 : 0;
    scrollBar.style.width = `${progress}%`;
  }
  addEventListener('scroll', onScroll, { passive: true });
  addEventListener('resize', onScroll);
  onScroll();

  const revealTargets = $$('[data-reveal], #processTrack');
  if ('IntersectionObserver' in window) {
    const revealObserver = new IntersectionObserver(entries => {
      entries.forEach(entry => {
        if (!entry.isIntersecting) return;
        entry.target.classList.add('is-visible');
        revealObserver.unobserve(entry.target);
      });
    }, { threshold: .12, rootMargin: '0px 0px -60px 0px' });
    revealTargets.forEach(target => revealObserver.observe(target));
  } else {
    revealTargets.forEach(target => target.classList.add('is-visible'));
  }

  $$('[data-count]').forEach(element => {
    const target = Number(element.dataset.count);
    const suffix = element.dataset.suffix || '';
    const finish = () => { element.textContent = `${target}${suffix}`; };
    if (reduceMotion || !('IntersectionObserver' in window)) { finish(); return; }
    const observer = new IntersectionObserver(entries => {
      if (!entries[0].isIntersecting) return;
      observer.disconnect();
      const duration = 1200;
      const start = performance.now();
      const tick = now => {
        const progress = Math.min((now - start) / duration, 1);
        const eased = 1 - Math.pow(1 - progress, 3);
        element.textContent = `${Math.round(target * eased)}${suffix}`;
        if (progress < 1) requestAnimationFrame(tick);
      };
      requestAnimationFrame(tick);
    }, { threshold: .4 });
    observer.observe(element);
  });

  const navLinks = $$('[data-nav]');
  const sections = navLinks.map(link => document.querySelector(link.getAttribute('href'))).filter(Boolean);
  if ('IntersectionObserver' in window && sections.length) {
    const spy = new IntersectionObserver(entries => {
      entries.forEach(entry => {
        if (!entry.isIntersecting) return;
        navLinks.forEach(link => link.classList.toggle('is-active', link.getAttribute('href') === `#${entry.target.id}`));
      });
    }, { rootMargin: '-42% 0px -52% 0px' });
    sections.forEach(section => spy.observe(section));
  }

  if (!reduceMotion && matchMedia('(pointer: fine)').matches) {
    const tilt = $('.hero-product');
    if (tilt) {
      tilt.addEventListener('mousemove', event => {
        const rect = tilt.getBoundingClientRect();
        const x = (event.clientX - rect.left) / rect.width - .5;
        const y = (event.clientY - rect.top) / rect.height - .5;
        tilt.style.setProperty('--rx', `${(-y * 7).toFixed(2)}deg`);
        tilt.style.setProperty('--ry', `${(x * 9).toFixed(2)}deg`);
      });
      tilt.addEventListener('mouseleave', () => {
        tilt.style.setProperty('--rx', '0deg');
        tilt.style.setProperty('--ry', '0deg');
      });
    }

    const heroVisual = $('#heroVisual');
    if (heroVisual) {
      heroVisual.addEventListener('mousemove', event => {
        const rect = heroVisual.getBoundingClientRect();
        heroVisual.style.setProperty('--mx', ((event.clientX - rect.left) / rect.width - .5).toFixed(3));
        heroVisual.style.setProperty('--my', ((event.clientY - rect.top) / rect.height - .5).toFixed(3));
      });
      heroVisual.addEventListener('mouseleave', () => {
        heroVisual.style.setProperty('--mx', '0');
        heroVisual.style.setProperty('--my', '0');
      });
    }
  }

  const navDropdown = $('.nav-dropdown');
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

  const menuToggle = $('.menu-toggle');
  const mobileMenu = $('#mobileMenu');
  const menuClose = $('[data-menu-close]');
  const setMenu = open => {
    mobileMenu.classList.toggle('is-open', open);
    mobileMenu.setAttribute('aria-hidden', String(!open));
    menuToggle.setAttribute('aria-expanded', String(open));
    menuToggle.setAttribute('aria-label', open ? 'Fermer le menu' : 'Ouvrir le menu');
    document.body.style.overflow = open ? 'hidden' : '';
  };
  if (menuToggle && mobileMenu) {
    menuToggle.addEventListener('click', () => setMenu(!mobileMenu.classList.contains('is-open')));
    if (menuClose) menuClose.addEventListener('click', () => setMenu(false));
    $$('[data-menu-link]').forEach(link => link.addEventListener('click', () => setMenu(false)));
    addEventListener('keydown', event => {
      if (event.key === 'Escape' && mobileMenu.classList.contains('is-open')) setMenu(false);
    });
  }

  $('#yr').textContent = new Date().getFullYear();
})();
