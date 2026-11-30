"""Render the treatment section and its static condition pages."""

import argparse
import json
from html import escape
from pathlib import Path
from typing import NamedTuple
from urllib.parse import urlsplit

ROOT = Path(__file__).resolve().parents[1]
BOOKING_URL = (
    "https://wa.me/917588072127?text=Hello%2C%20I%20would%20like%20to%20book"
    "%20a%20consultation%20with%20Dr.%20Thorat."
)
FONTS_URL = (
    "https://fonts.googleapis.com/css2?family=Bricolage+Grotesque:wght@600;700"
    "&family=DM+Sans:wght@400;500;600;700&display=swap"
)
SOURCE_NAMES = {
    "www.nhs.uk": "NHS",
    "medlineplus.gov": "MedlinePlus",
    "www.niddk.nih.gov": "NIDDK",
    "www.who.int": "World Health Organization",
    "www.cdc.gov": "CDC",
    "www.cancer.gov": "National Cancer Institute",
}
ICON_PATHS = {
    "leaf": "M12 21C6 20 2 16 3 8c5 0 8 3 9 8m0 5C11 10 15 5 21 4c1 8-2 14-9 17Zm0 0 5-10M12 21l-5-8",
    "skin": "M2 15h5m7 0h8M2 20h20M17 3c-4 3-6 7-7 11m0 0c-2 0-3 2-2 3 1 2 4 1 4-1 0-1-1-2-2-2Z",
    "lungs": "M12 3v10m0 0-3 3m3-3 3 3M9 7c-4 0-7 5-7 10s4 5 7 3V7Zm6 0c4 0 7 5 7 10s-4 5-7 3V7Z",
    "stomach": "M8 3v3c0 4 4 5 7 3 4-2 7 1 6 6-1 5-7 8-12 5-2-1-3-1-4 0l-1 2m0-19v4c0 4 2 7 5 8 1 1 0 2-1 2-3-1-6 0-6 3",
    "liver": "M3 13c0-5 4-7 9-7 3 0 5 2 9 1 2 0 2 2 1 3-3 4-6 7-10 7-3-1-4 1-6 2-2 1-3-1-3-3v-3Zm9-7c1 3 0 7-2 11",
    "heart": "M20 13 12 21 4 13C-2 7 6 1 12 7c6-6 14 0 8 6ZM3 12h5l2-3 3 6 2-3h6",
    "thyroid": "M11 10C8 3 3 4 4 10l1 5c1 5 5 4 6 0h2c1 4 5 5 6 0l1-5c1-6-4-7-7 0h-2Z",
    "joint": "M8 2c-1 4-4 6-4 9 0 2 2 3 4 2s3-1 5 0c3 1 5-1 4-3-1-3 2-5 3-8M6 22c1-3 1-6 4-7 2-1 5 0 5 2 0 2-2 3-2 5",
    "kidneys": "M8 4c-5-2-8 5-6 9 2 5 7 4 7 1 0-2-3-3-2-5 2-1 3-3 1-5Zm8 0c5-2 8 5 6 9-2 5-7 4-7 1 0-2 3-3 2-5-2-1-3-3-1-5ZM9 13c2 1 2 4 2 8m4-8c-2 1-2 4-2 8",
    "reproductive": "M12 16v6m-3-3h6m3-9a6 6 0 1 1-12 0 6 6 0 0 1 12 0Z",
    "family": "M20 12a8 8 0 1 1-16 0 8 8 0 0 1 16 0Zm-9-8c2 1 3 3 1 5m-3 4h.01m6 0h.01M9 16c2 2 4 2 6 0",
    "infection": "M12 2v3m0 14v3M2 12h3m14 0h3M5 5l2 2m10 10 2 2M5 19l2-2M17 7l2-2m0 5a7 7 0 1 1-14 0 7 7 0 0 1 14 0ZM10 10h.01m4 2h.01m-3 3h.01",
    "care": "M7 22c3-4 8-10 10-15 1-4-2-5-5-5S6 3 7 7c2 5 7 11 10 15m-9-17c2 2 6 2 8 0",
    "info": "M12 11v5m0-8h.01m9 4a9 9 0 1 1-18 0 9 9 0 0 1 18 0Z",
    "arrow": "M4 12h15m-6-6 6 6-6 6",
}


class Topic(NamedTuple):
    slug: str
    title: str
    summary: str
    preparation: str
    source: str
    medical_first: bool = False


def load_groups():
    groups = json.loads((ROOT / "content/conditions.json").read_text(encoding="utf-8"))
    for group in groups:
        group["topics"] = [Topic(*entry) for entry in group["topics"]]
    return groups


def icon(name):
    return f'<svg viewBox="0 0 24 24" aria-hidden="true"><path d="{ICON_PATHS[name]}"/></svg>'


def topic_link(topic):
    return f'<a href="/conditions/{escape(topic.slug)}/">{escape(topic.title)}</a>'


def cards(groups):
    markup = []
    for group in groups:
        links = "".join(f"<li>{topic_link(topic)}</li>" for topic in group["topics"])
        markup.append(f"""
      <article class="treatment-card" id="category-{group['icon']}">
        <span class="treatment-card__icon">{icon(group['icon'])}</span>
        <div class="treatment-card__content">
          <h2>{escape(group['name'])}</h2>
          <ul>{links}</ul>
        </div>
      </article>""")
    return "".join(markup)


def booking_link(label="Book a consultation"):
    return f'<a class="treatment-button treatment-button--light" href="{escape(BOOKING_URL)}">{escape(label)} {icon("arrow")}</a>'


def banner():
    return f"""
    <div class="treatment-banner">
      <span class="treatment-banner__icon">{icon("leaf")}</span>
      <div>
        <h2>Homeopathy consultations in Daund</h2>
        <p>Meet with Dr. Thorat to discuss your health history and questions.</p>
      </div>
      {booking_link()}
    </div>"""


def showcase_cards():
    entries = json.loads((ROOT / "content/treatment-cards.json").read_text(encoding="utf-8"))
    markup = []
    for entry in entries:
        image = escape(entry["image"])
        markup.append(f"""
      <a class="treatment-showcase__card" href="{escape(entry['href'])}" aria-labelledby="treatment-{image}" aria-describedby="treatment-{image}-description">
        <img class="treatment-showcase__icon" src="/assets/images/treatments/{image}.webp" alt="" width="76" height="76" loading="lazy" decoding="async">
        <div>
          <h3 id="treatment-{image}">{escape(entry['title'])}</h3>
          <p id="treatment-{image}-description">{escape(entry['description'])}</p>
        </div>
      </a>""")
    return "".join(markup)


def homepage_section():
    return f"""
<link rel="stylesheet" href="/assets/css/treatments.css">
<section class="treatment-showcase treatment-theme" id="treatments" aria-labelledby="treatments-title">
  <div class="treatment-showcase__inner">
    <div class="treatment-showcase__header">
      <a class="treatment-showcase__label" href="/conditions/" aria-label="Our Treatments, view all conditions">
        <img src="/assets/images/treatments/label-leaf.webp" alt="" width="26" height="23"> Our Treatments
      </a>
      <h2 id="treatments-title">Conditions &amp; <span>Homeopathy Consultations</span></h2>
      <p>Browse common health concerns and prepare questions for a homeopathy consultation at our Daund clinic.</p>
    </div>
    <div class="treatment-showcase__grid">
      {showcase_cards()}
    </div>
    <div class="treatment-showcase__banner">
      <div class="treatment-showcase__banner-mark">
        <img src="/assets/images/treatments/banner-leaf.webp" alt="" width="69" height="73" loading="lazy" decoding="async">
      </div>
      <div class="treatment-showcase__banner-copy">
        <h3>Personalized Homeopathic Care</h3>
        <p>Meet with Dr. Thorat to discuss your symptoms, health history, and care options.</p>
      </div>
      {booking_link("Book a Consultation")}
    </div>
  </div>
</section>"""


def page(title, description, body):
    return f"""<!doctype html>
<html lang="en">
<head>
  <meta charset="utf-8">
  <meta name="viewport" content="width=device-width, initial-scale=1">
  <title>{escape(title)} | Thorat Homeopathy Clinic, Daund</title>
  <meta name="description" content="{escape(description)}">
  <link rel="stylesheet" href="{escape(FONTS_URL)}">
  <link rel="stylesheet" href="/assets/css/treatments.css">
</head>
<body class="condition-page treatment-theme">
  <a class="condition-skip" href="#content">Skip to content</a>
  <header class="condition-header">
    <div class="treatment-wrap condition-header__inner">
      <a href="/" class="condition-brand">
        {icon("leaf")} <span><strong>Thorat</strong><small>Homeopathy Clinic</small></span>
      </a>
      <a class="condition-header__link" href="/conditions/">Treatment directory</a>
    </div>
  </header>
  <main class="treatment-wrap condition-main" id="content">
    {body}
  </main>
</body>
</html>
"""


def directory_page(groups):
    return page("Treatment directory", "Browse conditions listed at Thorat Homeopathy Clinic in Daund and additional patient information on common health concerns.", f"""
    <nav class="condition-breadcrumb" aria-label="Breadcrumb"><a href="/">Home</a><span aria-hidden="true">/</span><span aria-current="page">Treatment directory</span></nav>
    <div class="treatment-heading treatment-heading--left">
      <h1>Treatment directory</h1>
      <p>Browse the clinic’s listed topics and additional health information by category.</p>
    </div>
    <div class="treatment-grid">
      {cards(groups)}
    </div>
    {banner()}""")


def detail_page(topic, group):
    source_name = SOURCE_NAMES[urlsplit(topic.source).hostname]
    information_only = group.get("information_only", False)
    related = [] if information_only else [item for item in group["topics"] if item != topic][:3]
    related_section = (
        f'<section class="condition-related"><h2>Related topics</h2>'
        f'<ul>{"".join(f"<li>{topic_link(item)}</li>" for item in related)}</ul></section>'
        if related else ""
    )
    care_note = ""
    if topic.medical_first:
        care_note = """<aside class="condition-note">
          <h2>Medical care first</h2>
          <p>Contact an appropriate medical professional for assessment and treatment. Follow the care plan agreed with your treating team.</p>
        </aside>"""
    consultation = banner() if not topic.medical_first and not information_only else ""

    return page(topic.title, topic.summary, f"""
    <nav class="condition-breadcrumb" aria-label="Breadcrumb"><a href="/">Home</a><span aria-hidden="true">/</span><a href="/conditions/">Treatment directory</a><span aria-hidden="true">/</span><span aria-current="page">{escape(topic.title)}</span></nav>
    <article class="condition-article">
      <div class="treatment-heading treatment-heading--left">
        <p class="treatment-label">{icon(group['icon'])} {escape(group['name'])}</p>
        <h1>{escape(topic.title)}</h1>
        <p>{escape(topic.summary)}</p>
      </div>
      {care_note}
      <section class="condition-preparation">
        <h2>What to have ready</h2>
        <p>{escape(topic.preparation)}</p>
        <a class="condition-source" href="{escape(topic.source)}">Read more about {escape(topic.title.lower())} from {escape(source_name)}</a>
      </section>
      {related_section}
      <p class="condition-evidence">
        Evidence for homeopathy as a treatment for health conditions is limited. Continue prescribed care.
        <a href="https://www.nccih.nih.gov/health/homeopathy">Read the NIH overview of homeopathy.</a>
      </p>
    </article>
    {consultation}""")


def render_path(path):
    groups = load_groups()
    if path == "/conditions/":
        return directory_page(groups)
    for group in groups:
        for topic in group["topics"]:
            if path == f"/conditions/{topic.slug}/":
                return detail_page(topic, group)
    return None


def export(output):
    groups = load_groups()
    target = output / "conditions"
    target.mkdir(parents=True, exist_ok=True)
    (target / "index.html").write_text(directory_page(groups), encoding="utf-8")
    for group in groups:
        for topic in group["topics"]:
            directory = target / topic.slug
            directory.mkdir(exist_ok=True)
            (directory / "index.html").write_text(detail_page(topic, group), encoding="utf-8")


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("output", type=Path, help="Static website output directory")
    export(parser.parse_args().output)
