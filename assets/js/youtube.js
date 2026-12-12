(() => {
  const section = document.getElementById("youtube");
  if (!section) return;

  const library = section.querySelector("[data-video-library]");
  const rail = section.querySelector("#clinic-video-rail");
  const template = section.querySelector("#clinic-video-card");
  const categories = [...section.querySelectorAll("[data-video-category]")];
  const scrollButtons = [...section.querySelectorAll("[data-video-scroll]")];
  const pageButtons = [...section.querySelectorAll("[data-video-page]")];
  const range = section.querySelector("[data-video-range]");
  const pager = section.querySelector("[data-video-pager]");
  const dialog = section.querySelector("dialog");
  const dialogTitle = dialog.querySelector("h3");
  const player = dialog.querySelector("[data-video-player]");
  const youtubeLink = dialog.querySelector("[data-video-watch]");
  const reduceMotion = window.matchMedia("(prefers-reduced-motion: reduce)");
  const pageSize = 12;
  const youtube = "https://www.youtube.com";

  let collections;
  let category = "videos";
  let page = 0;
  let trigger;

  function setAvailable(button, available) {
    button.setAttribute("aria-disabled", String(!available));
  }

  function updateScrollButtons() {
    const lastOffset = rail.scrollWidth - rail.clientWidth;
    setAvailable(scrollButtons[0], rail.scrollLeft > 2);
    setAvailable(scrollButtons[1], rail.scrollLeft < lastOffset - 2);
  }

  function createCard(video) {
    const fragment = template.content.cloneNode(true);
    const link = fragment.querySelector("a");
    const image = fragment.querySelector("img");
    const duration = fragment.querySelector(".clinic-videos__duration");
    const isShort = category === "shorts";

    link.href = isShort ? `${youtube}/shorts/${video.id}` : `${youtube}/watch?v=${video.id}`;
    link.dataset.videoId = video.id;
    fragment.querySelector(".clinic-videos__video-title").textContent = video.title;
    image.addEventListener("error", () => { image.hidden = true; }, { once: true });
    image.width = isShort ? 360 : 640;
    image.height = isShort ? 520 : 360;
    image.src = video.image;
    if (video.duration) {
      duration.textContent = video.duration;
      duration.hidden = false;
    }
    return fragment;
  }

  function renderPage() {
    const videos = collections[category];
    const start = page * pageSize;
    const end = Math.min(start + pageSize, videos.length);
    const fragment = document.createDocumentFragment();
    for (const video of videos.slice(start, end)) fragment.append(createCard(video));
    rail.dataset.format = category;
    rail.replaceChildren(fragment);
    rail.scrollLeft = 0;

    const categoryButton = categories.find(button => button.dataset.videoCategory === category);
    rail.setAttribute("aria-label", categoryButton.textContent);
    for (const button of categories) button.setAttribute("aria-pressed", String(button === categoryButton));
    range.textContent = videos.length
      ? `${start + 1}–${end} of ${videos.length} ${category === "shorts" ? "Shorts" : "videos"}`
      : "No videos in this collection.";
    pager.hidden = videos.length <= pageSize;
    setAvailable(pageButtons[0], start > 0);
    setAvailable(pageButtons[1], end < videos.length);
    updateScrollButtons();
  }

  for (const button of categories) {
    button.addEventListener("click", () => {
      category = button.dataset.videoCategory;
      page = 0;
      renderPage();
    });
  }

  for (const button of scrollButtons) {
    button.addEventListener("click", () => {
      if (button.getAttribute("aria-disabled") === "true") return;
      const width = rail.firstElementChild.getBoundingClientRect().width;
      const gap = parseFloat(getComputedStyle(rail).columnGap);
      const step = width + gap;
      const visible = Math.max(1, Math.floor((rail.clientWidth + gap) / step));
      rail.scrollBy({
        left: Number(button.dataset.videoScroll) * visible * step,
        behavior: reduceMotion.matches ? "instant" : "smooth",
      });
    });
  }

  for (const button of pageButtons) {
    button.addEventListener("click", () => {
      if (button.getAttribute("aria-disabled") === "true") return;
      page += Number(button.dataset.videoPage);
      renderPage();
    });
  }

  rail.addEventListener("scroll", updateScrollButtons, { passive: true });
  if ("ResizeObserver" in window) new ResizeObserver(updateScrollButtons).observe(rail);
  else window.addEventListener("resize", updateScrollButtons);

  rail.addEventListener("click", event => {
    const link = event.target.closest("[data-video-id]");
    if (!link || typeof dialog.showModal !== "function" || event.button !== 0
      || event.metaKey || event.ctrlKey || event.shiftKey || event.altKey) return;

    const id = link.dataset.videoId;
    if (!/^[A-Za-z0-9_-]{11}$/.test(id)) return;
    event.preventDefault();

    const title = link.querySelector(".clinic-videos__video-title").textContent;
    dialogTitle.textContent = title;
    dialog.dataset.format = category;
    youtubeLink.href = link.href;
    trigger = link;
    dialog.showModal();

    const frame = document.createElement("iframe");
    frame.title = title;
    frame.src = `https://www.youtube-nocookie.com/embed/${id}?autoplay=1&playsinline=1&rel=0`;
    frame.referrerPolicy = "strict-origin-when-cross-origin";
    frame.allow = "autoplay; encrypted-media; picture-in-picture; fullscreen";
    frame.allowFullscreen = true;
    player.replaceChildren(frame);
  });

  dialog.addEventListener("close", () => {
    player.replaceChildren();
    trigger?.focus({ preventScroll: true });
  });

  async function loadCatalogue() {
    try {
      const response = await fetch("/assets/data/youtube-catalogue.json");
      if (!response.ok) throw new Error("Catalogue unavailable");
      const catalogue = await response.json();
      const byId = new Map(catalogue.videos.map(video => [video.id, video]));
      collections = { ...catalogue, popular: catalogue.popular.map(id => byId.get(id)).filter(Boolean) };
      library.hidden = false;
      renderPage();
    } catch {
      library.hidden = true;
      section.querySelector("[data-video-error]").hidden = false;
    }
  }

  if ("IntersectionObserver" in window) {
    const observer = new IntersectionObserver(entries => {
      if (!entries.some(entry => entry.isIntersecting)) return;
      observer.disconnect();
      loadCatalogue();
    }, { rootMargin: "800px" });
    observer.observe(section);
  } else {
    loadCatalogue();
  }
})();
