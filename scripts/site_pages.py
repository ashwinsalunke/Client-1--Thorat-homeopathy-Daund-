"""Assemble public pages from the same source for preview and release."""
from pathlib import Path
from appointments import APPOINTMENT_ASSETS, render_appointment_popup, render_appointment_section
from conditions import homepage_section
from site_head import head

ROOT = Path(__file__).resolve().parents[1]


def fragment(name):
    return (ROOT / name).read_text(encoding="utf-8")


def homepage(origin=""):
    styles = ("hero", "our-clinic", "treatments", "reels", "doctor", "youtube")
    stylesheets = "\n".join(f'<link rel="stylesheet" href="/assets/css/{name}.css">' for name in styles)
    return f"""<!doctype html>
<html lang="en">
<head>
  {head("Thorat Homeopathy Clinic in Daund | Dr. Ranjit B. Thorat",
        "Find clinic hours, directions, patient information and appointment requests for Dr. Ranjit B. Thorat at Thorat Modern Homeopathy in Daund.", "/", origin, clinic=True)}
  {stylesheets}
  {APPOINTMENT_ASSETS}
  <script src="/assets/js/navigation.js" defer></script>
  <script src="/assets/js/reels.js" defer></script>
</head>
<body class="clinic-home">
<a class="site-skip" href="#content">Skip to content</a>
{fragment("sections/header.html")}
<main id="content" tabindex="-1">
{fragment("Coastal Teal - Elementor.html")}
{fragment("sections/our-clinic.html")}
{homepage_section()}
{fragment("Coastal Teal - Instagram Reels Elementor.html")}
{fragment("sections/doctor.html")}
{fragment("sections/youtube.html")}
{render_appointment_section()}
</main>
{fragment("sections/site-footer.html")}
{render_appointment_popup()}
</body></html>"""


def error_page():
    return f"""<!doctype html><html lang="en"><head>
  {head("Page not found | Thorat Homeopathy Clinic", "Return to the clinic homepage or browse the treatment directory.", "/404.html")}
</head><body>
<main class="site-error"><h1>Page not found</h1><p>The page you requested could not be found.</p>
<p><a href="/">Return to the clinic homepage</a> or <a href="/conditions/">browse the treatment directory</a>.</p></main>
{fragment("sections/site-footer.html")}</body></html>"""
