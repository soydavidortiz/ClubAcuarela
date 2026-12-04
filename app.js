(() => {
  const header = document.querySelector('.site-header');
  const onScroll = () => { if (header) header.classList.toggle('scrolled', window.scrollY > 40); };
  onScroll();
  window.addEventListener('scroll', onScroll, { passive: true });

  // Hero slider
  const slider = document.querySelector('[data-slider]');
  if (slider) {
    const slides = Array.from(slider.querySelectorAll('.slide'));
    const dotsWrap = slider.querySelector('.slider-dots');
    const progress = slider.querySelector('.slider-progress span');
    const prev = slider.querySelector('[data-prev]');
    const next = slider.querySelector('[data-next]');
    let i = 0, timer = null, duration = 6000, paused = false;

    if (dotsWrap) {
      slides.forEach((_, idx) => {
        const b = document.createElement('button');
        b.type = 'button';
        b.className = 'dot' + (idx === 0 ? ' active' : '');
        b.setAttribute('aria-label', 'Ir a diapositiva ' + (idx + 1));
        b.addEventListener('click', () => go(idx, true));
        dotsWrap.appendChild(b);
      });
    }
    const dots = dotsWrap ? Array.from(dotsWrap.querySelectorAll('.dot')) : [];

    function isVideoSlideActive() {
      const active = slides[i];
      if (!active || !active.classList.contains('slide-video')) return false;
      // If YouTube API/player state is known, treat as active when playing/buffering; otherwise block auto-advance on video slide
      if (typeof window.heroVideoIsPlaying === 'boolean') return window.heroVideoIsPlaying || active.classList.contains('active');
      return true;
    }
    function shouldHold() {
      const active = slides[i];
      return !!(active && active.classList.contains('slide-video') && active.classList.contains('active'));
    }
    function stopTimer() { clearInterval(timer); timer = null; }
    function setProgress(reset) {
      if (!progress) return;
      if (shouldHold()) {
        progress.style.transition = 'none';
        progress.style.width = '0%';
        return;
      }
      if (reset) { progress.style.transition = 'none'; progress.style.width = '0%'; void progress.offsetWidth; progress.style.transition = 'width linear ' + duration + 'ms'; progress.style.width = '100%'; }
    }
    function pauseForVideo() {
      stopTimer();
      if (progress) { progress.style.transition = 'none'; progress.style.width = '0%'; }
    }
    function go(n, manual) {
      const leavingVideo = slides[i] && slides[i].classList.contains('slide-video');
      if (leavingVideo && typeof window.heroPauseVideo === 'function') {
        try { window.heroPauseVideo(); } catch (e) {}
      }
      slides[i].classList.remove('active');
      if (dots[i]) dots[i].classList.remove('active');
      i = (n + slides.length) % slides.length;
      slides[i].classList.add('active');
      if (dots[i]) dots[i].classList.add('active');
      if (manual) restart();
      else sync();
    }
    function step() { if (shouldHold()) { pauseForVideo(); return; } go(i + 1, false); }
    function restart() {
      if (paused) { stopTimer(); return; }
      stopTimer();
      if (shouldHold()) { pauseForVideo(); return; }
      setProgress(true);
      timer = setInterval(step, duration);
    }
    function sync() {
      if (paused) return;
      if (shouldHold()) pauseForVideo();
      else restart();
    }
    window.heroSliderSync = sync;
    window.heroSliderNext = () => go(i + 1, true);
    if (prev) prev.addEventListener('click', () => go(i - 1, true));
    if (next) next.addEventListener('click', () => go(i + 1, true));
    slider.addEventListener('mouseenter', () => { paused = true; stopTimer(); if (progress && !shouldHold()) { const w = getComputedStyle(progress).width; progress.style.transition = 'none'; progress.style.width = w; } });
    slider.addEventListener('mouseleave', () => { if (!paused) return; paused = false; sync(); });
    let tx = 0;
    slider.addEventListener('touchstart', e => { tx = e.changedTouches[0].clientX; }, {passive:true});
    slider.addEventListener('touchend', e => { const dx = e.changedTouches[0].clientX - tx; if (Math.abs(dx) > 40) go(i + (dx < 0 ? 1 : -1), true); }, {passive:true});
    sync();
  }

  // Reveal on scroll
  const io = ('IntersectionObserver' in window) ? new IntersectionObserver((entries) => {
    entries.forEach(e => { if (e.isIntersecting) { e.target.classList.add('in-view'); io.unobserve(e.target); } });
  }, { threshold: 0.12, rootMargin: '0px 0px -40px 0px' }) : null;
  document.querySelectorAll('.reveal, .reveal-up, .reveal-left, .reveal-right, .reveal-scale').forEach(el => { if (io) io.observe(el); else el.classList.add('in-view'); });

  // Counters
  const counters = document.querySelectorAll('[data-count]');
  if (counters.length && io) {
    const cio = new IntersectionObserver((entries) => {
      entries.forEach(e => {
        if (!e.isIntersecting) return;
        const el = e.target; cio.unobserve(el);
        const target = parseFloat(el.dataset.count); const prefix = el.dataset.prefix || ''; const suffix = el.dataset.suffix || '';
        const isFloat = String(el.dataset.count).includes('.');
        const dur = 1400; const t0 = performance.now();
        function tick(t) {
          const p = Math.min(1, (t - t0) / dur); const ease = 1 - Math.pow(1 - p, 3);
          const val = target * ease;
          el.textContent = prefix + (isFloat ? val.toFixed(1) : Math.round(val).toLocaleString('es-CO')) + suffix;
          if (p < 1) requestAnimationFrame(tick); else el.textContent = prefix + (isFloat ? target.toFixed(1) : Math.round(target).toLocaleString('es-CO')) + suffix;
        }
        requestAnimationFrame(tick);
      });
    }, { threshold: 0.5 });
    counters.forEach(c => cio.observe(c));
  }

  // Moments infinite carousel (one by one)
  document.querySelectorAll('[data-carousel]').forEach(carousel => {
    const track = carousel.querySelector('.moments-track');
    if (!track) return;
    const originals = Array.from(track.children);
    if (originals.length < 2) return;
    const gap = () => parseFloat(getComputedStyle(track).gap) || 0;
    const stepSize = () => originals[0].getBoundingClientRect().width + gap();
    // clone all for seamless loop
    originals.forEach(el => track.appendChild(el.cloneNode(true)));
    let index = 0, timer = null;
    function move(animate = true) {
      track.style.transition = animate ? 'transform .7s cubic-bezier(.22,.7,.2,1)' : 'none';
      track.style.transform = 'translateX(' + (-index * stepSize()) + 'px)';
    }
    function next() {
      index += 1;
      move(true);
      if (index === originals.length) {
        setTimeout(() => { index = 0; move(false); }, 720);
      }
    }
    function start() { timer = setInterval(next, 2800); }
    function stop() { clearInterval(timer); }
    carousel.addEventListener('mouseenter', stop);
    carousel.addEventListener('mouseleave', start);
    carousel.addEventListener('touchstart', stop, {passive:true});
    carousel.addEventListener('touchend', start, {passive:true});
    window.addEventListener('resize', () => move(false));
    move(false);
    start();
  });

  // Tabs
  document.querySelectorAll('[data-tabs]').forEach(tabs => {
    const btns = Array.from(tabs.querySelectorAll('[data-tab]'));
    const panels = Array.from(tabs.querySelectorAll('[data-panel]'));
    function activate(name) {
      btns.forEach(b => b.classList.toggle('active', b.dataset.tab === name));
      panels.forEach(p => p.classList.toggle('active', p.dataset.panel === name));
    }
    btns.forEach(b => b.addEventListener('click', () => activate(b.dataset.tab)));
    if (btns[0]) activate(btns[0].dataset.tab);
  });
})();

// Menú móvil (hamburguesa) — se inyecta por JS para no tocar el HTML de cada página
(() => {
  const nav = document.querySelector('.site-header .nav');
  const links = nav && nav.querySelector('.navlinks');
  if (!nav || !links || nav.querySelector('.nav-toggle')) return;
  const btn = document.createElement('button');
  btn.type = 'button';
  btn.className = 'nav-toggle';
  btn.setAttribute('aria-label', 'Abrir menú');
  btn.setAttribute('aria-expanded', 'false');
  btn.innerHTML = '<span></span><span></span><span></span>';
  nav.insertBefore(btn, links);
  const set = (open) => {
    document.body.classList.toggle('menu-open', open);
    btn.setAttribute('aria-expanded', String(open));
    btn.setAttribute('aria-label', open ? 'Cerrar menú' : 'Abrir menú');
  };
  btn.addEventListener('click', () => set(!document.body.classList.contains('menu-open')));
  links.addEventListener('click', (e) => { if (e.target.closest('a') && !e.target.closest('.has-sub > a')) set(false); });
  document.addEventListener('keydown', (e) => { if (e.key === 'Escape') set(false); });
})();
