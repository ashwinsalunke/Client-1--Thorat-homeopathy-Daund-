"""Check crawler signals, linked data, migration targets and optional integrations."""
import json
import os
import tempfile
import unittest
from pathlib import Path
from unittest.mock import patch
from urllib.parse import urlsplit

from test_release import Document, ROOT, build
from release_seo import PageSignals, write_crawler_files
from site_data import LOCAL


class SEOTest(unittest.TestCase):
    def setUp(self):
        temp = tempfile.TemporaryDirectory()
        self.addCleanup(temp.cleanup)
        self.output = Path(temp.name)
        self.origin = "https://clinic.example"

    def test_metadata_and_entities(self):
        build(self.output, self.origin)
        descriptions = set()
        for file in self.output.rglob("*.html"):
            text = file.read_text()
            nodes = Document(file).elements
            headings = [int(t[1]) for t, _ in nodes if t in ("h1", "h2", "h3", "h4", "h5", "h6")]
            self.assertEqual(headings[0], 1, file)
            self.assertTrue(all(b <= a + 1 for a, b in zip(headings, headings[1:])), file)
            self.assertIn(("html", {"lang": "en-IN"}), nodes)
            metas = {a.get("property", a.get("name")): a["content"] for t, a in nodes if t == "meta" and "content" in a}
            self.assertTrue(metas["description"].strip())
            self.assertNotIn(metas["description"], descriptions)
            descriptions.add(metas["description"])
            if file.name == "404.html":
                self.assertTrue(PageSignals(text).noindex)
                continue
            route = "/" + file.relative_to(self.output).as_posix().removesuffix("index.html")
            url = self.origin + route
            self.assertEqual(metas["og:url"], url)
            guide = route.startswith("/conditions/") and route != "/conditions/"
            self.assertEqual(metas["og:image:type"], "image/webp" if guide else "image/jpeg")
            self.assertTrue((self.output / urlsplit(metas["og:image"]).path.lstrip("/")).is_file())
            raw = text.split('<script type="application/ld+json">')[1].split("</script>")[0]
            schema = json.loads(raw)
            self.assertEqual(schema["@context"], "https://schema.org")
            graph = {n["@type"]: n for n in schema["@graph"]}
            webpage = graph["MedicalWebPage" if guide else "WebPage"]
            self.assertEqual(webpage["url"], url)
            self.assertEqual(webpage["isPartOf"]["@id"], self.origin + "/#website")
            if guide:
                primary = graph["ImageObject"]
                self.assertEqual(primary["@id"], webpage["primaryImageOfPage"]["@id"])
                self.assertEqual(primary["contentUrl"], metas["og:image"])
                self.assertNotIn("reviewedBy", webpage)
            if route == "/":
                clinic, doctor = graph["MedicalClinic"], graph["Person"]
                self.assertEqual(doctor["worksFor"]["@id"], clinic["@id"])
                self.assertEqual(clinic["employee"]["@id"], doctor["@id"])
                self.assertEqual(webpage["mainEntity"]["@id"], clinic["@id"])
                self.assertEqual(graph["WebSite"]["publisher"]["@id"], clinic["@id"])
                links = {a.get("href") for t, a in nodes if t == "a"}
                self.assertIn(clinic["hasMap"], links)
                self.assertEqual(clinic["areaServed"], LOCAL["confirmed_areas"])
                self.assertIn("tel:" + clinic["telephone"], links)
            else:
                trail = graph["BreadcrumbList"]
                self.assertEqual(webpage["breadcrumb"]["@id"], trail["@id"])
                items = trail["itemListElement"]
                self.assertEqual(items[-1]["item"], url)
                self.assertEqual([i["position"] for i in items], list(range(1, len(items) + 1)))

    def test_sitemap_excludes_alternates_and_noindex(self):
        build(self.output, self.origin)
        for path, markup in [
            ("alias.html", '<link rel="canonical" href="https://clinic.example/">'),
            ("draft.html", '<link rel="canonical" href="https://clinic.example/draft.html"><meta name="robots" content="follow, NOINDEX">'),
            ("private.html", '<title>Private</title>'),
            ("move.html", '<link rel="canonical" href="https://clinic.example/move.html"><meta http-equiv="refresh" content="0; url=/">')]:
            (self.output / path).write_text(markup)
        write_crawler_files(self.output, self.origin)
        sitemap = (self.output / "sitemap.xml").read_text()
        for name in ("alias.html", "draft.html", "private.html", "move.html", "404.html", "#"):
            self.assertNotIn(name, sitemap)
        self.assertEqual((self.output / "robots.txt").read_text(), f"User-agent: *\nAllow: /\nSitemap: {self.origin}/sitemap.xml\n")

    def test_redirect_destinations(self):
        build(self.output, self.origin)
        for source, dest in json.loads((ROOT / "content/legacy-redirects.json").read_text()).items():
            with self.subTest(source=source):
                parts = urlsplit(dest)
                self.assertFalse(parts.netloc or parts.query)
                file = self.output / parts.path.lstrip("/") / "index.html"
                self.assertTrue(file.is_file())
                if parts.fragment:
                    self.assertIn(f'id="{parts.fragment}"', file.read_text())

    def test_opt_in_configuration(self):
        with patch.dict(os.environ, CLINIC_GSC_TOKEN="example_token", CLINIC_BING_TOKEN="new_bing_token", CLINIC_ANALYTICS="1"):
            build(self.output / "live", self.origin)
            build(self.output / "review")
        live, review = self.output / "live", self.output / "review"
        self.assertIn('content="example_token"', (live / "index.html").read_text())
        self.assertIn('name="msvalidate.01" content="new_bing_token"', (live / "index.html").read_text())
        self.assertNotIn("new_bing_token", (review / "index.html").read_text())
        self.assertIn('id="analytics-consent"', (live / "privacy/index.html").read_text())
        self.assertIn(self.origin, (live / "usage.php").read_text())
        self.assertFalse((review / "usage.php").exists())
        self.assertFalse((review / "assets/js/analytics.js").exists())
        self.assertNotIn("analytics.js", (review / "index.html").read_text())
        self.assertNotIn("example_token", (review / "index.html").read_text())
        self.assertEqual((review / "robots.txt").read_text(), "User-agent: *\nAllow: /\n")
        self.assertIn('Header always set X-Robots-Tag "noindex, follow"', (review / ".htaccess").read_text())

    def test_homepage_image_preload_matches_source(self):
        build(self.output, self.origin)
        nodes = Document(self.output / "index.html").elements
        preload = next(a for t, a in nodes if t == "link" and a.get("as") == "image")
        source = next(a for t, a in nodes if t == "source" and a.get("type") == "image/avif")
        self.assertEqual(preload["imagesrcset"], source["srcset"])
        self.assertEqual(preload["imagesizes"], source["sizes"])

    def test_serious_conditions_prioritize_medical_care(self):
        build(self.output, self.origin)
        for slug in ("cancer", "tuberculosis", "diabetes", "kidney-failure", "heart-disease"):
            with self.subTest(slug=slug):
                page = (self.output / "conditions" / slug / "index.html").read_text()
                self.assertIn('<h2 id="medical-care">Medical care first</h2>', page)
                self.assertNotIn("data-appointment-open", page)
