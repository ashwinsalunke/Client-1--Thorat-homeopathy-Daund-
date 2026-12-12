"""Render the treatment section and its static condition pages."""

import argparse
import json
from html import escape
from pathlib import Path
from typing import NamedTuple
from urllib.parse import urlsplit

from site_head import head
from site_footer import footer
from site_images import (GUIDE_IMAGE_HEIGHT, GUIDE_IMAGE_SIZES, GUIDE_IMAGE_WIDTH,
                         GUIDE_MOBILE_WIDTH, Image, guide_image_path)
from appointments import APPOINTMENT_ASSETS, render_appointment_popup

ROOT = Path(__file__).resolve().parents[1]
VISIT_QUESTIONS = json.loads((ROOT / "content/visit-questions.json").read_text(encoding="utf-8"))
GUIDES = json.loads((ROOT / "content/condition-guides.json").read_text(encoding="utf-8"))
ILLUSTRATIONS = json.loads((ROOT / "content/condition-illustrations.json").read_text(encoding="utf-8"))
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


def banner():
    return f"""
    <div class="treatment-banner">
      <span class="treatment-banner__icon">{icon("leaf")}</span>
      <div>
        <h2>Homeopathy consultations in Daund</h2>
        <p>Meet with Dr. Thorat to discuss your health history and questions.</p>
      </div>
      <a class="treatment-button treatment-button--light" href="/#book-appointment" data-appointment-open aria-haspopup="dialog" aria-controls="appointment">Book a consultation {icon("arrow")}</a>
    </div>"""


def showcase_cards():
    entries = json.loads((ROOT / "content/treatment-cards.json").read_text(encoding="utf-8"))
    markup = []
    for entry in entries:
        image = escape(entry["image"])
        markup.append(f"""
      <a class="treatment-showcase__card" href="{escape(entry['href'])}">
        <span class="treatment-showcase__icon" aria-hidden="true">
          <img src="/assets/images/treatments/icons/{image}.svg" alt="" width="48" height="48" loading="lazy" decoding="async">
        </span>
        <div>
          <h3 id="treatment-{image}">{escape(entry['title'])}</h3>
          <p id="treatment-{image}-description">{escape(entry['description'])}</p>
        </div>
      </a>""")
    return "".join(markup)


def homepage_section():
    return f"""
<section class="treatment-showcase treatment-theme" id="treatments" aria-labelledby="treatments-title">
  <div class="treatment-showcase__inner">
    <div class="treatment-showcase__header">
      <a class="treatment-showcase__label" href="/conditions/" aria-label="Our Treatments, view all conditions">
        <img src="/assets/images/treatments/label-leaf.webp" alt="" width="26" height="23" loading="lazy" decoding="async"> Our Treatments
      </a>
      <h2 id="treatments-title">Browse <span>health concerns</span></h2>
      <p>Choose a topic to learn more before your visit.</p>
    </div>
    <div class="treatment-showcase__grid">
      {showcase_cards()}
    </div>
  </div>
</section>"""


def page(title, description, body, *, path, origin="", allow_booking=False, primary=None):
    appointment_assets = APPOINTMENT_ASSETS if allow_booking else ""
    appointment = render_appointment_popup() if allow_booking else ""
    guide_styles = ('<link rel="stylesheet" href="/assets/css/condition-guide.css">'
                    if path.startswith("/conditions/") and path != "/conditions/" else "")
    return f"""<!doctype html>
<html lang="en-IN">
<head>
  {head(f"{title} | Thorat Homeopathy Clinic, Daund", description, path, origin, label=title, primary=primary)}
  <link rel="stylesheet" href="/assets/css/treatments.css">
  {guide_styles}
  {appointment_assets}
</head>
<body class="condition-page treatment-theme">
  <a class="condition-skip" href="#content">Skip to content</a>
  <header class="condition-header">
    <div class="treatment-wrap condition-header__inner">
      <a href="/" class="condition-brand">
        <img class="clinic-brand-logo" src="/assets/images/brand/clinic-seal-128.webp" width="42" height="42" alt="" decoding="async">
        <span><strong>Thorat</strong> <small>Homeopathy Clinic</small></span>
      </a>
      <a class="condition-header__link" href="/conditions/">Treatment directory</a>
    </div>
  </header>
  <main class="treatment-wrap condition-main" id="content" tabindex="-1">
    {body}
  </main>
  {footer()}
  {appointment}
</body>
</html>
"""


def directory_page(groups, origin=""):
    return page("Treatment directory", "Browse conditions listed at Thorat Homeopathy Clinic in Daund and additional patient information on common health concerns.", f"""
    <nav class="condition-breadcrumb" aria-label="Breadcrumb"><a href="/">Home</a><span aria-hidden="true">/</span><span aria-current="page">Treatment directory</span></nav>
    <div class="treatment-heading treatment-heading--left">
      <h1>Treatment directory</h1>
      <p>Browse the clinic’s listed topics and additional health information by category.</p>
    </div>
    <div class="treatment-grid">
      {cards(groups)}
    </div>
    {banner()}""", path="/conditions/", origin=origin, allow_booking=True)


GUIDE_SECTIONS = (
    ("overview", "Overview"),
    ("signs", "Signs and symptoms"),
    ("causes", "Causes and risk factors"),
    ("assessment", "Diagnosis and assessment"),
    ("care", "Established medical care"),
    ("prevention", "Daily habits and prevention"),
)

INFORMATION_RELATIONS = {
    "general-health": ("fever", "child-health"),
    "mental-wellness": ("general-health", "thyroid-conditions"),
    "ear-nose-and-throat": ("tonsil-problems", "sinusitis", "allergies"),
    "headache-and-migraine": ("sinusitis", "eye-concerns"),
    "allergies": ("asthma", "sinusitis", "skin-conditions"),
    "weight-management": ("diabetes", "high-blood-pressure", "thyroid-conditions"),
    "eye-concerns": ("headache-and-migraine", "allergies"),
    "mens-health": ("general-health", "bladder-conditions", "sperm-disorders"),
    "womens-health": ("menstrual-concerns", "pregnancy-questions", "general-health"),
}


def illustration(topic, primary):
    if primary is None:
        return ""
    return f"""
      <figure class="condition-hero__figure">
        <img src="{primary.path}"
          srcset="{guide_image_path(topic.slug, GUIDE_MOBILE_WIDTH)} {GUIDE_MOBILE_WIDTH}w, {primary.path} {primary.width}w"
          sizes="{GUIDE_IMAGE_SIZES}" width="{primary.width}" height="{primary.height}"
          alt="{escape(primary.alt)}" fetchpriority="high" decoding="async">
        <figcaption>AI-generated educational illustration</figcaption>
      </figure>"""


def detail_page(topic, group, groups, origin=""):
    guide = GUIDES[topic.slug]
    source_name = SOURCE_NAMES[urlsplit(topic.source).hostname]
    information_only = group.get("information_only", False)
    visit = VISIT_QUESTIONS.get(topic.slug)
    topics = {item.slug: item for category in groups for item in category["topics"]}
    related_slugs = visit["related"] if visit else INFORMATION_RELATIONS.get(
        topic.slug, [item.slug for item in group["topics"] if item != topic][:3]
    )
    related_html = "".join(f"<li>{topic_link(topics[slug])}</li>" for slug in related_slugs)
    discussion = (f'<section><h2>{escape(visit["heading"])}</h2>'
                  f'<p>{escape(visit["text"])}</p></section>') if visit else ""
    primary = None
    if topic.slug in ILLUSTRATIONS:
        primary = Image(guide_image_path(topic.slug, GUIDE_IMAGE_WIDTH), GUIDE_IMAGE_WIDTH, GUIDE_IMAGE_HEIGHT,
                        ILLUSTRATIONS[topic.slug])
    section_html = "".join(f'<section><h2 id="{key}">{title}</h2><p>{escape(guide[key])}</p></section>'
                           for key, title in GUIDE_SECTIONS)
    contents = "".join(f'<li><a href="#{key}">{title}</a></li>' for key, title in GUIDE_SECTIONS)
    question, answer = guide["faq"]
    allow_booking = not (topic.medical_first or information_only)
    consultation = banner() if allow_booking else ""
    seek_heading = "Medical care first" if topic.medical_first else "When to seek medical care"
    care_first = ("Contact an appropriate medical professional for assessment and follow the care plan "
                  "agreed with your treating team.") if topic.medical_first else ""

    return page(topic.title, topic.summary, f"""
    <nav class="condition-breadcrumb" aria-label="Breadcrumb"><a href="/">Home</a><span aria-hidden="true">/</span><a href="/conditions/">Treatment directory</a><span aria-hidden="true">/</span><span aria-current="page">{escape(topic.title)}</span></nav>
    <article class="condition-article condition-article--guide">
      <header class="condition-hero{' condition-hero--illustrated' if primary else ''}">
        <div class="treatment-heading treatment-heading--left">
          <p class="treatment-label">{icon(group['icon'])} {escape(group['name'])}</p>
          <h1>{escape(topic.title)}</h1>
          <p>{escape(topic.summary)}</p>
        </div>
        {illustration(topic, primary)}
      </header>
      <aside class="condition-note condition-warning" aria-labelledby="medical-care">
        <h2 id="medical-care">{seek_heading}</h2>
        <p>{escape(guide["seek"])}</p>
        {f'<p>{care_first}</p>' if care_first else ''}
      </aside>
      <div class="condition-reading">
        <nav class="condition-contents" aria-labelledby="guide-contents">
          <h2 id="guide-contents">On this page</h2>
          <ul>{contents}<li><a href="#medical-care">When to seek care</a></li>
            <li><a href="#guide-question">Common question</a></li><li><a href="#guide-references">References</a></li>
          </ul>
        </nav>
        <div class="condition-sections">
          {section_html}
          <section class="condition-preparation">
            <h2>Preparing for a visit</h2>
            <p>{escape(topic.preparation)}</p>
          </section>
          {discussion}
          <section class="condition-evidence">
            <h2>Homeopathy and ongoing care</h2>
            <p>Evidence for homeopathy as a treatment for health conditions is limited. Continue prescribed care.
              Discuss any complementary products with your treating clinician.</p>
          </section>
          <section aria-labelledby="guide-question">
            <h2 id="guide-question">Common question</h2>
            <dl class="condition-answer"><dt>{escape(question)}</dt><dd>{escape(answer)}</dd></dl>
          </section>
          <section class="condition-related">
            <h2>Related health topics</h2>
            <ul>{related_html or '<li><a href="/conditions/">Browse the treatment directory</a></li>'}</ul>
          </section>
          <section aria-labelledby="guide-references">
            <h2 id="guide-references">References</h2>
            <ul class="condition-references">
              <li><a class="condition-source" href="{escape(topic.source)}">{escape(topic.title)} information from {escape(source_name)}</a></li>
              <li><a href="https://www.nccih.nih.gov/health/homeopathy">NIH NCCIH overview of homeopathy</a></li>
              <li><a href="/medical-disclaimer/">Medical disclaimer</a></li>
            </ul>
          </section>
        </div>
      </div>
    </article>
    {consultation}""", path=f"/conditions/{topic.slug}/", origin=origin, allow_booking=allow_booking, primary=primary)


def render_path(path):
    groups = load_groups()
    if path == "/conditions/":
        return directory_page(groups)
    for group in groups:
        for topic in group["topics"]:
            if path == f"/conditions/{topic.slug}/":
                return detail_page(topic, group, groups)
    return None


def export(output, origin=""):
    groups = load_groups()
    target = output / "conditions"
    target.mkdir(parents=True, exist_ok=True)
    (target / "index.html").write_text(directory_page(groups, origin), encoding="utf-8")
    for group in groups:
        for topic in group["topics"]:
            directory = target / topic.slug
            directory.mkdir(exist_ok=True)
            (directory / "index.html").write_text(detail_page(topic, group, groups, origin), encoding="utf-8")


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("output", type=Path, help="Static website output directory")
    export(parser.parse_args().output)
