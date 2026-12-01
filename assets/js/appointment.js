(() => {
  const dialog = document.getElementById("appointment");
  if (!dialog || typeof dialog.showModal !== "function") return;

  const form = dialog.querySelector("form");
  const closeButton = dialog.querySelector("[data-appointment-close]");
  const fullName = form.elements.namedItem("fullName");
  const countryCode = form.elements.namedItem("countryCode");
  const phone = form.elements.namedItem("phone");
  const preferredDate = form.elements.namedItem("date");
  const clinicCalendar = new Intl.DateTimeFormat("en-IN", {
    timeZone: "Asia/Kolkata",
    year: "numeric",
    month: "2-digit",
    day: "2-digit"
  });
  let returnFocus;

  function updateEarliestDate() {
    const parts = Object.fromEntries(clinicCalendar.formatToParts(new Date()).map(part => [part.type, part.value]));
    preferredDate.min = `${parts.year}-${parts.month}-${parts.day}`;
  }

  function openBooking(trigger) {
    if (dialog.open) return;
    const menu = trigger?.closest(".tc-menu");
    returnFocus = menu?.querySelector("summary") ?? trigger;
    if (menu) menu.open = false;
    updateEarliestDate();
    dialog.showModal();
  }

  document.addEventListener("click", event => {
    const trigger = event.target.closest("[data-appointment-open]");
    if (!trigger || event.defaultPrevented || event.button !== 0 ||
      event.ctrlKey || event.metaKey || event.shiftKey || event.altKey) return;

    event.preventDefault();
    openBooking(trigger);
  });

  closeButton.addEventListener("click", () => dialog.close());
  dialog.addEventListener("click", event => {
    if (event.target === dialog) dialog.close();
  });
  dialog.addEventListener("close", () => {
    if (location.hash === "#appointment") {
      history.replaceState(history.state, "", location.pathname + location.search);
    }
    returnFocus?.focus({ preventScroll: true });
    returnFocus = undefined;
  });

  function openFromHash() {
    if (location.hash === "#appointment") openBooking();
  }
  window.addEventListener("hashchange", openFromHash);
  openFromHash();

  function validatePhone() {
    const digits = phone.value.replace(/\D/g, "");
    const validLength = countryCode.value === "91"
      ? digits.length === 10
      : digits.length >= 5 && digits.length + countryCode.value.length <= 15;
    const valid = /^[\d\s()-]+$/.test(phone.value) && validLength;
    const message = countryCode.value === "91"
      ? "Enter a 10-digit mobile number without +91."
      : "Enter a valid phone number without the country code.";
    phone.setCustomValidity(phone.value && !valid ? message : "");
    return digits;
  }

  fullName.addEventListener("input", () => fullName.setCustomValidity(""));
  phone.addEventListener("input", validatePhone);
  countryCode.addEventListener("change", validatePhone);

  form.addEventListener("submit", event => {
    event.preventDefault();
    updateEarliestDate();
    fullName.setCustomValidity(fullName.value.trim() ? "" : "Enter your full name.");
    const mobile = validatePhone();
    if (!form.reportValidity()) return;

    const fields = new FormData(form);
    const date = preferredDate.value.split("-").reverse().join("/");
    const message = [
      "Hello, I’d like to request an appointment at Thorat Modern Homeopathy.",
      "",
      `Full name: ${fullName.value.trim()}`,
      `Mobile number: +${countryCode.value} ${mobile}`,
      `Consultation type: ${fields.get("consultation")}`,
      `Preferred appointment date (DD/MM/YYYY): ${date}`,
      `Preferred session: ${fields.get("session")}`,
      "Contact consent: Yes, I agree to be contacted regarding this appointment.",
      "",
      "Please confirm availability. Thank you."
    ].join("\n");

    const whatsapp = new URL(`https://wa.me/${dialog.dataset.whatsappNumber}`);
    whatsapp.searchParams.set("text", message);
    window.location.assign(whatsapp.href);
  });
})();
