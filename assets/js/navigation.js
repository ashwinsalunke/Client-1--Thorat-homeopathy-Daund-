(() => {
  const header = document.querySelector(".tc-header");
  const menu = header.querySelector(".tc-menu");
  const reducedMotion = matchMedia("(prefers-reduced-motion: reduce)");
  document.addEventListener("click", event => {
    if (menu.open && !menu.contains(event.target)) menu.open = false;
  });
  // Smooth scrolling follows the visitor's motion preferences.
  header.addEventListener("click", event => {
    const link = event.target.closest('a[href^="#"]');
    if (!link || link.hasAttribute("data-appointment-open") || event.ctrlKey || event.metaKey || event.shiftKey || event.altKey) return;
    const target = document.getElementById(link.hash.slice(1));
    if (!target) return;
    event.preventDefault();
    menu.open = false;
    target.scrollIntoView({
      behavior: reducedMotion.matches ? "instant" : "smooth",
      block: "start"
    });
    if (location.hash !== link.hash) history.pushState(null, "", link.hash);
    if (!target.hasAttribute("tabindex")) {
      target.setAttribute("tabindex", "-1");
      target.addEventListener("blur", () => target.removeAttribute("tabindex"), { once: true });
    }
    target.focus({ preventScroll: true });
  });
  header.addEventListener("keydown", event => {
    if (event.key === "Escape" && menu.open) {
      menu.open = false;
      menu.querySelector("summary").focus();
    }
  });
})();
