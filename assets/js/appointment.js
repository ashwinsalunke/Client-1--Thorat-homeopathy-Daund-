(() => {
  const clinicCalendar = new Intl.DateTimeFormat("en-IN", {
    timeZone: "Asia/Kolkata",
    year: "numeric",
    month: "2-digit",
    day: "2-digit"
  });

  function clinicToday() {
    const parts = Object.fromEntries(clinicCalendar.formatToParts(new Date()).map(part => [part.type, part.value]));
    return `${parts.year}-${parts.month}-${parts.day}`;
  }

  function setupForm(panel) {
    const form = panel.querySelector("form");
    const fullName = form.elements.namedItem("fullName");
    const countryCode = form.elements.namedItem("countryCode");
    const phone = form.elements.namedItem("phone");
    const day = form.elements.namedItem("day");
    const month = form.elements.namedItem("month");
    const year = form.elements.namedItem("year");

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

    function validateDate() {
      const d = Number(day.value);
      const m = Number(month.value);
      const y = Number(year.value);
      const selected = new Date(Date.UTC(y, m - 1, d));
      if (selected.getUTCFullYear() !== y || selected.getUTCMonth() !== m - 1 || selected.getUTCDate() !== d) {
        day.setCustomValidity("Enter a valid day, month and year.");
        return "";
      }

      const dd = day.value.padStart(2, "0");
      const mm = month.value.padStart(2, "0");
      const isoDate = `${year.value}-${mm}-${dd}`;
      day.setCustomValidity(isoDate < clinicToday() ? "Choose today or a future date." : "");
      return `${dd}/${mm}/${year.value}`;
    }

    fullName.addEventListener("input", () => fullName.setCustomValidity(""));
    phone.addEventListener("input", validatePhone);
    countryCode.addEventListener("change", validatePhone);
    for (const field of [day, month, year]) {
      field.addEventListener("input", () => day.setCustomValidity(""));
    }

    form.querySelector(".appointment-submit").disabled = false;
    form.addEventListener("submit", event => {
      event.preventDefault();
      fullName.setCustomValidity(fullName.value.trim() ? "" : "Enter your full name.");
      const mobile = validatePhone();
      const date = validateDate();
      if (!form.reportValidity()) return;

      const fields = new FormData(form);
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

      const whatsapp = new URL(`https://wa.me/${panel.dataset.whatsappNumber}`);
      whatsapp.searchParams.set("text", message);
      document.dispatchEvent(new Event("clinic:appointment-handoff"));
      window.location.assign(whatsapp.href);
    });
  }

  document.querySelectorAll("[data-appointment-panel]").forEach(setupForm);

  const dialog = document.getElementById("appointment");
  if (!dialog || typeof dialog.showModal !== "function") return;

  const closeButton = dialog.querySelector("[data-appointment-close]");
  let returnFocus;

  function openBooking(trigger) {
    if (dialog.open) return;
    const menu = trigger?.closest(".tc-menu");
    returnFocus = menu?.querySelector("summary") ?? trigger;
    if (menu) menu.open = false;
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
})();
