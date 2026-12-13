(() => {
  const reels = [
    {
      title: "Diabetes and numb feet",
      video: "/assets/media/reels/Dgg78djt263.mp4",
      poster: "/assets/media/reels/Dgg78djt263.webp",
      instagram: "https://www.instagram.com/dr_ranjitthorat/reel/Dgg78djt263/"
    },
    {
      title: "Gutkha and oral health",
      video: "/assets/media/reels/DgfjBL5tSRF.mp4",
      poster: "/assets/media/reels/DgfjBL5tSRF.webp",
      instagram: "https://www.instagram.com/dr_ranjitthorat/reel/DgfjBL5tSRF/"
    },
    {
      title: "Understanding blood sugar readings",
      video: "/assets/media/reels/Dge8eHCIr1u.mp4",
      poster: "/assets/media/reels/Dge8eHCIr1u.webp",
      instagram: "https://www.instagram.com/dr_ranjitthorat/reel/Dge8eHCIr1u/"
    },
    {
      title: "What is Guillain-Barré syndrome?",
      video: "/assets/media/reels/DgbpSzJIqAN.mp4",
      poster: "/assets/media/reels/DgbpSzJIqAN.webp",
      instagram: "https://www.instagram.com/dr_ranjitthorat/reel/DgbpSzJIqAN/"
    },
    {
      title: "Acidity and antacids",
      video: "/assets/media/reels/DeJ9YocST3j.mp4",
      poster: "/assets/media/reels/DeJ9YocST3j.webp",
      instagram: "https://www.instagram.com/dr_ranjitthorat/reel/DeJ9YocST3j/"
    }
  ];

  const host = document.querySelector(".thorat-reels-host");
  const section = host?.querySelector(".thorat-reels");
  if (!section || section.dataset.ready) return;
  section.dataset.ready = "true";

  const rail = section.querySelector(".tr-rail");
  const track = section.querySelector(".tr-track");
  const template = host.querySelector(".tr-card-template");
  const dialog = section.querySelector(".tr-dialog");
  const player = dialog.querySelector("video");
  const playerStatus = dialog.querySelector(".tr-player-status");
  const previous = section.querySelector(".tr-prev");
  const next = section.querySelector(".tr-next");
  const toggle = section.querySelector(".tr-toggle");
  const motion = window.matchMedia("(prefers-reduced-motion: reduce)");
  const hover = window.matchMedia("(hover: hover)");
  const iconPaths = {
    reel: '<rect x="3" y="3" width="18" height="18" rx="4"/><path d="M3 9h18M7 3l4 6m3-6 4 6m-8 3 5 3-5 3z"/>',
    play: '<path d="m8 5 12 7-12 7z" fill="currentColor" stroke="none"/>',
    pause: '<path d="M9 6v12m6-12v12"/>',
    left: '<path d="m14 6-6 6 6 6"/>',
    right: '<path d="m10 6 6 6-6 6"/>'
  };
  const icon = (name, size) => '<svg width="' + size + '" height="' + size +
    '" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.75" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true">' +
    iconPaths[name] + '</svg>';

  function safeUrl(value) {
    try {
      if (!value.trim()) return "";
      const url = new URL(value.trim(), location.href);
      return url.protocol === "https:" || url.protocol === "http:" ? url.href : "";
    } catch {
      return "";
    }
  }

  function makeCard(reel, copy) {
    const card = template.content.firstElementChild.cloneNode(true);
    const play = card.querySelector(".tr-play");
    const link = card.querySelector(".tr-instagram");
    card.querySelector("h3").textContent = reel.title;
    card.querySelector(".tr-card-mark").innerHTML = icon("reel", 20);
    play.insertAdjacentHTML("afterbegin", icon("play", 15));
    play.setAttribute("aria-label", "Play " + reel.title);
    link.setAttribute("aria-label", "View " + reel.title + " on Instagram");
    const video = safeUrl(reel.video);
    const instagram = safeUrl(reel.instagram);
    const poster = safeUrl(reel.poster);
    if (video) {
      play.dataset.video = video;
      play.dataset.title = reel.title;
    } else {
      play.disabled = true;
    }
    if (instagram) link.href = instagram;
    else link.setAttribute("aria-disabled", "true");
    if (poster) {
      const image = document.createElement("img");
      image.className = "tr-poster";
      image.alt = "";
      image.width = 360;
      image.height = 640;
      image.loading = "lazy";
      image.decoding = "async";
      image.dataset.poster = poster;
      card.prepend(image);
    }
    if (copy) {
      card.setAttribute("aria-hidden", "true");
      play.tabIndex = -1;
      link.tabIndex = -1;
    }
    return card;
  }

  const available = reels.filter(reel => safeUrl(reel.video) || safeUrl(reel.instagram));
  if (!available.length) return;
  section.querySelector(".tr-carousel").hidden = false;
  const loop = available.length > 1;
  const cards = available.map(reel => makeCard(reel, false));
  if (loop) track.append(...available.map(reel => makeCard(reel, true)));
  track.append(...cards);
  if (loop) {
    // Leave enough repeated cards to fill the viewport at the loop boundary.
    for (let count = 0; count < 7; count += available.length) {
      track.append(...available.map(reel => makeCard(reel, true)));
    }
  }
  const posterObserver = new IntersectionObserver(([entry], observer) => {
    if (!entry.isIntersecting) return;
    for (const image of track.querySelectorAll("[data-poster]")) {
      image.src = image.dataset.poster;
    }
    observer.disconnect();
  }, { rootMargin: "400px" });
  posterObserver.observe(section);
  section.querySelector(".tr-controls").hidden = !loop;
  previous.innerHTML = icon("left", 22);
  next.innerHTML = icon("right", 22);

  const listeners = new AbortController();
  const on = (element, event, listener, options = {}) =>
    element.addEventListener(event, listener, {...options, signal: listeners.signal});
  let visible = false;
  let paused = false;
  let hovered = false;
  let touching = false;
  let manual = false;
  let manualTimer = 0;
  let frame = 0;
  let lastTime = 0;
  let position = 0;
  let runWidth = 0;
  let step = 0;
  let activeButton = null;

  function isMoving() {
    return loop && visible && !document.hidden && !motion.matches && !paused &&
      !hovered && !touching && !manual && !dialog.open && !rail.matches(":focus-within");
  }

  function move(time) {
    frame = 0;
    if (!isMoving()) return;
    if (lastTime) {
      position += Math.min(time - lastTime, 32) * .026;
      if (position >= runWidth * 2) position -= runWidth;
      rail.scrollLeft = position;
    }
    lastTime = time;
    frame = requestAnimationFrame(move);
  }

  function updateMotion() {
    if (isMoving() && runWidth) {
      if (frame) return;
      position = rail.scrollLeft;
      if (position < runWidth) position += runWidth;
      if (position >= runWidth * 2) position -= runWidth;
      lastTime = 0;
      frame = requestAnimationFrame(move);
    } else {
      cancelAnimationFrame(frame);
      frame = 0;
    }
  }

  function measure() {
    if (!host.isConnected) {
      listeners.abort();
      sizeObserver.disconnect();
      visibilityObserver.disconnect();
      clearTimeout(manualTimer);
      cancelAnimationFrame(frame);
      return;
    }
    if (!loop) return;
    const nextWidth = cards[0].offsetLeft - track.firstElementChild.offsetLeft;
    if (nextWidth && nextWidth !== runWidth) {
      const cyclePosition = runWidth ? (rail.scrollLeft % runWidth) / runWidth : 0;
      runWidth = nextWidth;
      step = cards[1].offsetLeft - cards[0].offsetLeft;
      rail.scrollLeft = runWidth * (1 + cyclePosition);
      position = rail.scrollLeft;
    }
    updateMotion();
  }

  function delayAutoScroll() {
    manual = true;
    updateMotion();
    clearTimeout(manualTimer);
    manualTimer = setTimeout(() => {
      manual = false;
      updateMotion();
    }, 1000);
  }

  function advance(direction) {
    if (!runWidth) return;
    delayAutoScroll();
    let start = rail.scrollLeft;
    if (start < step && direction < 0) start += runWidth;
    if (start + rail.clientWidth + step >= rail.scrollWidth && direction > 0) start -= runWidth;
    if (start !== rail.scrollLeft) rail.scrollLeft = start;
    rail.scrollTo({ left: start + direction * step, behavior: motion.matches ? "instant" : "smooth" });
  }

  function updateToggle() {
    toggle.hidden = motion.matches;
    toggle.setAttribute("aria-pressed", String(paused));
    toggle.querySelector(".tr-motion-icon").innerHTML = icon(paused ? "play" : "pause", 17);
    toggle.querySelector(".tr-motion-label").textContent = paused ? "Resume carousel" : "Pause carousel";
    updateMotion();
  }

  const sizeObserver = new ResizeObserver(measure);
  const visibilityObserver = new IntersectionObserver(([entry]) => {
    visible = entry.isIntersecting;
    updateMotion();
  });
  sizeObserver.observe(host);
  visibilityObserver.observe(rail);

  on(window, "resize", measure, { passive: true });
  on(document, "visibilitychange", updateMotion);
  on(motion, "change", updateToggle);
  on(rail, "pointerenter", event => {
    hovered = hover.matches && event.pointerType === "mouse";
    updateMotion();
  });
  on(rail, "pointerleave", () => {
    hovered = false;
    updateMotion();
  });
  on(rail, "pointerdown", event => {
    if (event.pointerType === "mouse") return;
    touching = true;
    updateMotion();
  }, { passive: true });
  function endTouch() {
    if (!touching) return;
    touching = false;
    delayAutoScroll();
  }
  on(window, "pointerup", endTouch, { passive: true });
  on(window, "pointercancel", endTouch, { passive: true });
  on(rail, "wheel", delayAutoScroll, { passive: true });
  on(rail, "scroll", () => {
    if (manual) delayAutoScroll();
  }, { passive: true });
  on(rail, "focusin", updateMotion);
  on(rail, "focusout", () => queueMicrotask(updateMotion));
  on(rail, "keydown", event => {
    if (event.target !== rail || !["ArrowLeft", "ArrowRight"].includes(event.key)) return;
    event.preventDefault();
    advance(event.key === "ArrowLeft" ? -1 : 1);
  });
  on(previous, "click", () => advance(-1));
  on(next, "click", () => advance(1));
  on(toggle, "click", () => {
    paused = !paused;
    updateToggle();
  });

  on(track, "click", event => {
    const button = event.target.closest(".tr-play[data-video]");
    if (!button) return;
    activeButton = button;
    dialog.querySelector("h3").textContent = button.dataset.title;
    playerStatus.hidden = true;
    dialog.showModal();
    player.src = button.dataset.video;
    player.play().catch(() => {});
    updateMotion();
  });
  on(dialog.querySelector(".tr-close"), "click", () => dialog.close());
  on(player, "error", () => {
    if (dialog.open) playerStatus.hidden = false;
  });
  on(dialog, "close", () => {
    player.pause();
    player.removeAttribute("src");
    player.load();
    activeButton?.focus({ preventScroll: true });
    activeButton = null;
    updateMotion();
  });

  measure();
  updateToggle();
})();
