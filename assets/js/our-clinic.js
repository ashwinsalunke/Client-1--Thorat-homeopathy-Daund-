(() => {
  const gallery = document.querySelector('[data-clinic-gallery]');
  if (!gallery || gallery.dataset.ready) return;
  gallery.dataset.ready = 'true';

  const slides = [...gallery.querySelectorAll('.clinic__slide')];
  const toggle = gallery.querySelector('[data-clinic-toggle]');
  const reducedMotion = matchMedia('(prefers-reduced-motion: reduce)');
  const interval = 5000;
  let index = 0;
  let paused = reducedMotion.matches;
  let hovered = false;
  let visible = false;
  let timer;
  let request = 0;

  function schedule() {
    clearTimeout(timer);
    if (!paused && !hovered && visible && !document.hidden) {
      timer = setTimeout(() => show(index + 1), interval);
    }
  }

  function updateToggle() {
    toggle.setAttribute('aria-label', paused ? 'Play automatic photos' : 'Pause automatic photos');
    gallery.querySelector('[data-clinic-pause]').toggleAttribute('hidden', paused);
    gallery.querySelector('[data-clinic-play]').toggleAttribute('hidden', !paused);
    schedule();
  }

  async function show(next, manual = false) {
    clearTimeout(timer);
    const currentRequest = ++request;
    const target = (next + slides.length) % slides.length;
    const photo = slides[target].querySelector('img');
    // Decode before fading so the next image never reveals a blank frame.
    try { await photo.decode(); } catch {
      if (currentRequest === request) {
        paused = true;
        updateToggle();
        gallery.querySelector('[data-clinic-status]').textContent = 'This photo could not load. Please try another photo.';
      }
      return;
    }
    if (currentRequest !== request) return;
    if (!manual && (paused || hovered || !visible || document.hidden)) return schedule();
    slides.forEach((slide, position) => {
      slide.classList.toggle('is-previous', position === index && position !== target);
      slide.classList.toggle('is-active', position === target);
      slide.setAttribute('aria-hidden', String(position !== target));
    });
    index = target;
    const label = slides[index].dataset.label;
    gallery.querySelector('[data-clinic-caption]').textContent = label;
    gallery.querySelector('[data-clinic-count]').textContent = `${String(index + 1).padStart(2, '0')} / ${String(slides.length).padStart(2, '0')}`;
    if (manual) gallery.querySelector('[data-clinic-status]').textContent = `${label}, photo ${index + 1} of ${slides.length}`;
    schedule();
  }

  function step(direction) {
    paused = true;
    updateToggle();
    show(index + direction, true);
  }
  gallery.querySelector('[data-clinic-prev]').addEventListener('click', () => step(-1));
  gallery.querySelector('[data-clinic-next]').addEventListener('click', () => step(1));
  toggle.addEventListener('click', () => { paused = !paused; updateToggle(); });
  gallery.addEventListener('pointerenter', event => {
    if (event.pointerType !== 'mouse') return;
    hovered = true;
    schedule();
  });
  gallery.addEventListener('pointerleave', () => { hovered = false; schedule(); });
  // Keyboard interaction stops rotation until the visitor explicitly plays it.
  gallery.addEventListener('focusin', event => {
    if (!event.target.matches(':focus-visible')) return;
    paused = true;
    updateToggle();
  });
  document.addEventListener('visibilitychange', schedule);
  reducedMotion.addEventListener('change', () => {
    if (reducedMotion.matches) paused = true;
    updateToggle();
  });
  const observer = new IntersectionObserver(entries => {
    visible = entries[0].isIntersecting;
    schedule();
  }, { threshold: 0.25 });
  observer.observe(gallery);
  gallery.querySelector('.clinic__controls').hidden = false;
  updateToggle();
})();
