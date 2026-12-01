"""Render the same booking panel inside the popup and the homepage section."""

from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
APPOINTMENT_ASSETS = """<link rel="stylesheet" href="/assets/css/appointment.css">
  <script src="/assets/js/appointment.js" defer></script>"""


def panel(prefix):
    markup = (ROOT / "sections/appointment.html").read_text(encoding="utf-8")
    return markup.replace("{{id}}", prefix)


def render_appointment_section():
    return f"""<section class="appointment-section" id="book-appointment" aria-labelledby="booking-title">
{panel("booking")}
</section>"""


def render_appointment_popup():
    return f"""<dialog class="appointment-dialog" id="appointment" aria-labelledby="appointment-title" aria-describedby="appointment-intro">
  <button class="appointment-close" type="button" data-appointment-close aria-label="Close appointment booking" autofocus>
    <svg class="appointment-icon" viewBox="0 0 24 24" aria-hidden="true"><path d="m6 6 12 12M18 6 6 18"/></svg>
  </button>
  <div class="appointment-viewport">
{panel("appointment")}
  </div>
</dialog>"""
