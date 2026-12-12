"""Regression tests for image discovery, responsive illustrations, and shared contact links."""

import json
import tempfile
import unittest
from pathlib import Path
from urllib.parse import urlsplit
from xml.etree import ElementTree

from test_release import Document, ROOT, build
from conditions import GUIDES, ILLUSTRATIONS, load_groups
from release_seo import IMAGE_SITEMAP
from site_data import LOCAL, PHONE, WHATSAPP
from site_footer import SOCIALS

SITEMAP = "{http://www.sitemaps.org/schemas/sitemap/0.9}"
IMAGES = "{" + IMAGE_SITEMAP + "}"


class ImagesAndFooterTest(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        release = tempfile.TemporaryDirectory()
        cls.addClassCleanup(release.cleanup)
        cls.output = Path(release.name)
        cls.origin = "https://clinic.example"
        build(cls.output, cls.origin)

    def test_condition_guides_have_unique_responsive_images(self):
        slugs = {topic.slug for group in load_groups() for topic in group["topics"]}
        self.assertEqual(set(GUIDES), slugs)
        self.assertEqual(set(ILLUSTRATIONS), slugs)
        self.assertEqual(len(set(ILLUSTRATIONS.values())), len(slugs))
        for slug in slugs:
            with self.subTest(slug=slug):
                file = self.output / "conditions" / slug / "index.html"
                markup = file.read_text()
                image = next(a for tag, a in Document(file).elements
                             if tag == "img" and a["src"].startswith("/assets/images/conditions/"))
                self.assertEqual(image["alt"], ILLUSTRATIONS[slug])
                self.assertEqual(image["fetchpriority"], "high")
                self.assertNotEqual(image.get("loading"), "lazy")
                self.assertIn("480w", image["srcset"])
                self.assertIn("900w", image["srcset"])
                self.assertIn("AI-generated educational illustration", markup)
                for guide_key in ("overview", "signs", "causes", "assessment", "care", "prevention"):
                    self.assertIn(f'id="{guide_key}"', markup)

    def test_image_sitemap_matches_rendered_editorial_images(self):
        sitemap = ElementTree.parse(self.output / "sitemap.xml")
        for entry in sitemap.iterfind(f"./{SITEMAP}url"):
            route = urlsplit(entry.findtext(SITEMAP + "loc")).path
            images = [tag.findtext(IMAGES + "loc") for tag in entry.findall(IMAGES + "image")]
            file = self.output / route.strip("/") / "index.html"
            nodes = Document(file).elements
            editorial = [a["src"] for tag, a in nodes if tag == "img" and a.get("alt")
                         and a["src"].startswith(("/assets/images/clinic/", "/assets/images/doctor/",
                                                  "/assets/images/conditions/"))]
            self.assertEqual(images, [self.origin + src for src in editorial], route)
            for url in images:
                asset = self.output / urlsplit(url).path.lstrip("/")
                self.assertTrue(asset.is_file(), str(asset))
                self.assertGreater(asset.stat().st_size, 0)
                if route.startswith("/conditions/"):
                    self.assertLess(asset.stat().st_size, 120 * 1024, str(asset))

    def test_consistent_social_and_contact_footer(self):
        capture = lambda path: path.read_text().split('<footer class="site-footer">', 1)[1].split("</footer>", 1)[0]
        shared = capture(self.output / "index.html")
        for file in self.output.rglob("*.html"):
            self.assertEqual(capture(file), shared, file)
        for platform, label, url in SOCIALS:
            self.assertIn(f'href="{url}" aria-label="{label}"', shared)
            self.assertIn(f'/assets/images/social/{platform}.svg', shared)
        self.assertIn(f'href="{WHATSAPP}"', shared)
        self.assertIn(f'class="clinic-call-float" href="tel:{PHONE}"', shared)
        self.assertIn(f'href="tel:{PHONE}"', shared)
        self.assertIn(f'href="{LOCAL["maps_url"]}"', shared)
        self.assertIn('href="/#book-appointment"', shared)
        for page in ("privacy", "terms", "medical-disclaimer", "site-map"):
            self.assertIn(f'href="/{page}/"', shared)
