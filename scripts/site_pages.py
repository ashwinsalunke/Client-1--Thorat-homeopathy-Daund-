"""Assemble public pages from the same source for preview and release."""
from html import escape
from appointments import APPOINTMENT_ASSETS, render_appointment_popup, render_appointment_section
from conditions import homepage_section, load_groups, page, topic_link
from site_data import LOCAL, ROOT, fragment
from site_footer import footer
from site_head import analytics_enabled, head


HOME_STYLES = ("brand", "hero", "our-clinic", "treatments", "reels", "doctor", "youtube", "appointment")
HERO_SIZES = "(min-width: 1248px) 568px, (min-width: 700px) calc(50vw - 56px), calc(100vw - 36px)"
HERO_AVIF = ", ".join(f"/assets/images/doctor/consultation-{width}.avif {width}w" for width in (640, 704, 800, 1200))


def homepage(origin="", *, bundled=False):
    stylesheets = "\n  ".join(f'<link rel="stylesheet" href="/assets/css/{name}.css">' for name in HOME_STYLES[1:-1])
    hero = fragment("Coastal Teal - Elementor.html").replace("{{hero_avif}}", HERO_AVIF).replace("{{hero_sizes}}", HERO_SIZES)
    hero_preload = (f'<link rel="preload" as="image" type="image/avif" imagesrcset="{HERO_AVIF}" '
                    f'imagesizes="{HERO_SIZES}" fetchpriority="high">')
    nearby = [area for area in LOCAL["confirmed_areas"] if area != "Daund"]
    nearby_copy = f'<p>We also see patients from {escape(", ".join(nearby))}.</p>' if nearby else ""
    faq = fragment("sections/clinic-visit.html").replace("{{nearby_areas}}", nearby_copy)
    return f"""<!doctype html>
<html lang="en-IN">
<head>
  {head("Homeopathy Clinic in Daund | Dr. Ranjit Thorat",
        "Visit Thorat Modern Homeopathy in Daund, Pune district. Consult Dr. Ranjit B. Thorat, BHMS, for individual homeopathic consultations. Book an appointment.",
        "/", origin, stylesheet="home" if bundled else "brand", preload=hero_preload)}
  {stylesheets if not bundled else ""}
  {APPOINTMENT_ASSETS if not bundled else '<script src="/assets/js/appointment.js" defer></script>'}
  <script src="/assets/js/navigation.js" defer></script>
  <script src="/assets/js/reels.js" defer></script>
</head>
<body class="clinic-home">
<a class="site-skip" href="#content">Skip to content</a>
{fragment("sections/header.html")}
<main id="content" tabindex="-1">
{hero}
{fragment("sections/our-clinic.html")}
{homepage_section()}
{fragment("Coastal Teal - Instagram Reels Elementor.html")}
{fragment("sections/doctor.html")}
{fragment("sections/youtube.html")}
{render_appointment_section()}
{faq}
</main>
{footer()}
{render_appointment_popup()}
</body></html>"""


def error_page():
    return f"""<!doctype html><html lang="en-IN"><head>
  {head("Page not found | Thorat Homeopathy Clinic", "Return to the clinic homepage or browse the treatment directory.", "/404.html")}
</head><body>
<main class="site-error"><h1>Page not found</h1><p>The page you requested could not be found.</p>
<p><a href="/">Return to the clinic homepage</a> or <a href="/conditions/">browse the treatment directory</a>.</p></main>
{footer()}</body></html>"""


def privacy_page(origin=""):
    preferences = "<h2>Analytics</h2><p>Analytics is switched off on this version of the website.</p>"
    if analytics_enabled(origin):
        preferences = """<h2>Optional usage counts</h2>
        <p>You can allow the clinic to count appointment requests, WhatsApp handoffs, calls and direction clicks using Google Analytics. Counts exclude form details, visited pages and link destinations. This browser stores your choice locally. You can change it here at any time.</p>
        <label><input type="checkbox" id="analytics-consent"> Allow anonymous interaction counts on this browser</label>"""
    body = fragment("sections/privacy.html").replace("{{analytics_preferences}}", preferences)
    return page("Privacy policy", "How Thorat Modern Homeopathy handles appointment details, WhatsApp requests and website usage in Daund.", body, path="/privacy/", origin=origin)


INFORMATION_PAGES = {
    "/privacy/": ("Privacy policy", "How Thorat Modern Homeopathy handles appointment details, WhatsApp requests and website usage in Daund."),
    "/terms/": ("Terms of Use", "Read the terms for using the Thorat Modern Homeopathy website and requesting an appointment."),
    "/medical-disclaimer/": ("Medical Disclaimer", "How to use the clinic’s educational health guides and when to seek medical or emergency care."),
    "/site-map/": ("Site Map", "Find homeopathy clinic details, appointment information and all health guides on the Thorat Modern Homeopathy website."),
}


def information_page(path, origin=""):
    title, description = INFORMATION_PAGES[path]
    if path == "/privacy/":
        return privacy_page(origin)
    if path == "/site-map/":
        sections = [
            '<h2>Clinic information</h2><ul><li><a href="/">Homepage</a></li>'
            '<li><a href="/#our-clinic">Our clinic</a></li><li><a href="/#doctor">About the doctor</a></li>'
            '<li><a href="/#book-appointment">Request an appointment</a></li>'
            '<li><a href="/conditions/">Treatment directory</a></li>',
            *(f'<li><a href="{route}">{name}</a></li>' for route, (name, _) in INFORMATION_PAGES.items() if route != path),
            '</ul>',
        ]
        for group in load_groups():
            links = "".join(f"<li>{topic_link(topic)}</li>" for topic in group["topics"])
            sections.append(f'<section><h2>{escape(group["name"])}</h2><ul>{links}</ul></section>')
        body = f'<article class="condition-article"><h1>{title}</h1>{"".join(sections)}</article>'
    else:
        body = fragment(f"sections{path.rstrip('/')}.html")
    breadcrumb = (f'<nav class="condition-breadcrumb" aria-label="Breadcrumb"><a href="/">Home</a>'
                  f'<span aria-hidden="true">/</span><span aria-current="page">{title}</span></nav>')
    return page(title, description, breadcrumb + body, path=path, origin=origin)
