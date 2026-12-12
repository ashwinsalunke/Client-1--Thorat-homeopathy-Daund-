"""SEO metadata shared by preview and release pages."""
import json
import os
import re
from html import escape
from site_data import ADDRESS, CLINIC, LOCAL, PHONE
from site_images import HOME_HERO, SOCIAL_SHARE


def analytics_enabled(origin):
    return bool(origin) and os.environ.get("CLINIC_ANALYTICS") == "1"


def schema_graph(origin, path, title, description, label, primary=None):
    url = origin + path
    clinic = {"@id": origin + "/#clinic"}
    doctor = {"@id": origin + "/#doctor"}
    website = {"@id": origin + "/#website"}
    kind = "MedicalWebPage" if path.startswith("/conditions/") and path != "/conditions/" else "WebPage"
    page = {"@type": kind, "@id": url + "#webpage", "url": url, "name": title,
            "description": description, "inLanguage": "en-IN", "isPartOf": website}
    graph = [page]
    if primary:
        image_id = url + "#primaryimage"
        page["primaryImageOfPage"] = {"@id": image_id}
        graph.append({"@type": "ImageObject", "@id": image_id, "contentUrl": origin + primary.path,
                      "width": {"@type": "QuantitativeValue", "value": primary.width, "unitText": "px"},
                      "height": {"@type": "QuantitativeValue", "value": primary.height, "unitText": "px"},
                      "caption": primary.alt,
                      "encodingFormat": primary.media_type})
    if path == "/":
        page["mainEntity"] = clinic
        graph.extend([
            {**website, "@type": "WebSite", "url": url, "name": CLINIC, "publisher": clinic},
            {**clinic, "@type": "MedicalClinic", "url": url, "name": CLINIC,
             "telephone": PHONE, "employee": doctor, "hasMap": LOCAL["maps_url"],
             "sameAs": [LOCAL["profiles"]["facebook"], LOCAL["maps_url"]],
             "contactPoint": {"@type": "ContactPoint", "contactType": "appointment requests",
                              "telephone": PHONE, "url": origin + "/#book-appointment"},
             "areaServed": LOCAL["confirmed_areas"],
             "image": origin + "/assets/images/clinic/inside-clinic.webp",
             "address": {"@type": "PostalAddress", "streetAddress": f'{ADDRESS["street"]}, {ADDRESS["landmark"]}',
                         "addressLocality": ADDRESS["locality"], "addressRegion": ADDRESS["region"],
                         "postalCode": ADDRESS["postal_code"], "addressCountry": "IN"},
             "geo": {"@type": "GeoCoordinates", "latitude": LOCAL["pin"][0], "longitude": LOCAL["pin"][1]},
             "openingHoursSpecification": [
                 {"@type": "OpeningHoursSpecification", "dayOfWeek": [
                     f"https://schema.org/{day}" for day in
                     ("Monday", "Tuesday", "Wednesday", "Thursday", "Friday", "Saturday")],
                  "opens": start, "closes": end} for start, end in LOCAL["sessions"].values()]},
            {**doctor, "@type": "Person", "name": "Dr. Ranjit B. Thorat", "worksFor": clinic,
             "jobTitle": "Homeopathic consultant",
             "sameAs": [LOCAL["profiles"]["instagram"], LOCAL["profiles"]["youtube"]],
             "image": origin + "/assets/images/doctor/dr-ranjit-thorat.webp",
             "alumniOf": {"@type": "CollegeOrUniversity", "name": "Maharashtra University of Health Sciences"},
             "hasCredential": {"@type": "EducationalOccupationalCredential",
                               "name": "Bachelor of Homoeopathic Medicine and Surgery"},
             "identifier": [{"@type": "PropertyValue", "propertyID": registry, "value": number}
                            for registry, number in [("Maharashtra", "43143"), ("National Register", "NRH/0011472")]]}
        ])
    else:
        trail = [("Home", "/")]
        if path.startswith("/conditions/") and path != "/conditions/":
            trail.append(("Treatment directory", "/conditions/"))
        trail.append((label, path))
        page["breadcrumb"] = {"@id": url + "#breadcrumb"}
        graph.append({"@type": "BreadcrumbList", **page["breadcrumb"], "itemListElement": [
            {"@type": "ListItem", "position": n, "name": name, "item": origin + dest}
            for n, (name, dest) in enumerate(trail, 1)]})
    return {"@context": "https://schema.org", "@graph": graph}


def head(title, description, path, origin="", *, label="", stylesheet="brand", preload="", primary=None):
    metadata = [
        '<meta charset="utf-8">',
        '<meta name="viewport" content="width=device-width, initial-scale=1">',
    ]
    if preload:
        metadata.append(preload)
    metadata.extend([
        f'<title>{escape(title)}</title>',
        f'<meta name="description" content="{escape(description)}">',
        '<link rel="icon" type="image/png" sizes="64x64" href="/assets/images/brand/favicon.png">',
        f'<link rel="stylesheet" href="/assets/css/{stylesheet}.css">',
        '<meta property="og:type" content="website">',
        '<meta property="og:locale" content="en_IN">',
        f'<meta property="og:site_name" content="{CLINIC}">',
        f'<meta property="og:title" content="{escape(title)}">',
        f'<meta property="og:description" content="{escape(description)}">',
    ])
    if origin and path != "/404.html":
        url = escape(origin + path)
        share = primary or SOCIAL_SHARE
        graph = schema_graph(origin, path, title, description, label, HOME_HERO if path == "/" else primary)
        metadata.extend([
            f'<link rel="canonical" href="{url}">',
            f'<meta property="og:url" content="{url}">',
            f'<meta property="og:image" content="{escape(origin + share.path)}">',
            f'<meta property="og:image:type" content="{share.media_type}">',
            f'<meta property="og:image:width" content="{share.width}">',
            f'<meta property="og:image:height" content="{share.height}">',
            f'<meta property="og:image:alt" content="{escape(share.alt)}">',
            '<meta name="twitter:card" content="summary_large_image">',
            '<script type="application/ld+json">' + json.dumps(graph).replace("<", r"\u003c") + '</script>',
        ])
        if path == "/":
            for name, setting in (("google-site-verification", "CLINIC_GSC_TOKEN"), ("msvalidate.01", "CLINIC_BING_TOKEN")):
                token = os.environ.get(setting, "")
                if token:
                    if not re.fullmatch(r"[a-zA-Z0-9_-]{1,256}", token):
                        raise ValueError(f"Enter only the verification value in {setting}.")
                    metadata.append(f'<meta name="{name}" content="{token}">')
        if analytics_enabled(origin):
            metadata.append('<script src="/assets/js/analytics.js" defer></script>')
    else:
        metadata.append('<meta name="robots" content="noindex, follow">')
    return "\n  ".join(metadata)
