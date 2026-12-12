"""Render the shared public footer."""

from datetime import date
from html import escape

from site_data import LOCAL, WHATSAPP, fragment

SOCIALS = (
    ("whatsapp", "WhatsApp", WHATSAPP),
    ("instagram", "Instagram", LOCAL["profiles"]["instagram"]),
    ("youtube", "YouTube", LOCAL["profiles"]["youtube"]),
    ("facebook", "Facebook", LOCAL["profiles"]["facebook"]),
)


def footer():
    socials = "\n".join(
        f'<li><a href="{escape(url)}" aria-label="{label}" target="_blank" rel="noopener noreferrer">'
        f'<img src="/assets/images/social/{platform}.svg" width="24" height="24" alt="" loading="lazy" decoding="async">'
        f'</a></li>'
        for platform, label, url in SOCIALS
    )
    return (fragment("sections/site-footer.html")
            .replace("{{social_links}}", socials)
            .replace("{{footer_areas}}", escape(", ".join(LOCAL["confirmed_areas"])))
            .replace("{{year}}", str(date.today().year)))
