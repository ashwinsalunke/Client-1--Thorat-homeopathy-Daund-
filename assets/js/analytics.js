// Included only in a production build with optional counting enabled.
(() => {
  const key = "clinic-usage-counts";
  const choice = document.getElementById("analytics-consent");
  function permitted() {
    try { return localStorage.getItem(key) === "yes"; }
    catch { return false; }
  }
  if (choice) {
    choice.checked = permitted();
    choice.addEventListener("change", () => {
      try {
        if (choice.checked) localStorage.setItem(key, "yes");
        else localStorage.removeItem(key);
      } catch { choice.checked = false; }
    });
  }
  function count(action) {
    if (!permitted()) return;
    fetch("/usage.php", {
      method: "POST", body: action, credentials: "omit",
      referrerPolicy: "no-referrer", keepalive: true
    }).catch(() => {});
  }
  document.addEventListener("clinic:appointment-handoff", () => {
    count("appointment_request");
    count("whatsapp_click");
  });
  document.addEventListener("click", event => {
    const link = event.target.closest("a");
    if (!link) return;
    if (link.protocol === "tel:") count("telephone_click");
    else if (link.matches(".clinic__directions, [data-directions]")) count("directions_click");
    else if (link.hostname === "wa.me") count("whatsapp_click");
  });
})();
