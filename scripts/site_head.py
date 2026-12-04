"""Shared document metadata for local previews and static releases."""
import json
from html import escape


def head(title, description, path, origin="", *, clinic=False):
    metadata = [
        '<meta charset="utf-8">',
        '<meta name="viewport" content="width=device-width, initial-scale=1">',
        f'<title>{escape(title)}</title>',
        f'<meta name="description" content="{escape(description)}">',
        '<link rel="icon" type="image/png" sizes="64x64" href="/assets/images/brand/favicon.png">',
        '<link rel="stylesheet" href="/assets/css/brand.css">',
        '<meta property="og:type" content="website">',
        f'<meta property="og:title" content="{escape(title)}">',
        f'<meta property="og:description" content="{escape(description)}">',
    ]
    if origin and path != "/404.html":
        url = escape(origin + path)
        metadata.extend([
            f'<link rel="canonical" href="{url}">',
            f'<meta property="og:url" content="{url}">',
            f'<meta property="og:image" content="{escape(origin)}/assets/images/clinic/inside-clinic.webp">',
            '<meta property="og:image:alt" content="Consultation room at Thorat Modern Homeopathy in Daund">',
            '<meta name="twitter:card" content="summary_large_image">',
        ])
    else:
        metadata.append('<meta name="robots" content="noindex, follow">')
    if clinic:
        info = {"@context": "https://schema.org", "@type": "MedicalClinic",
                "name": "Thorat Modern Homeopathy", "telephone": "+919860657166",
                "address": {"@type": "PostalAddress", "streetAddress": "Janta Colony, opposite Deshmukh Garaj",
                            "addressLocality": "Daund", "addressRegion": "Maharashtra",
                            "postalCode": "413801", "addressCountry": "IN"}}
        if origin:
            info["url"] = origin + "/"
        metadata.append('<script type="application/ld+json">' + json.dumps(info) + '</script>')
    return "\n  ".join(metadata)
