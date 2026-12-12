"""Regression checks for both release modes. Run python3 -m unittest discover -s tests."""
import json
import sys
import tempfile
import unittest
from html.parser import HTMLParser
from pathlib import Path
from urllib.parse import urljoin, urlsplit
from xml.etree import ElementTree

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "scripts"))

from build import build
from conditions import load_groups
from site_pages import INFORMATION_PAGES


class Document(HTMLParser):
    def __init__(self, path):
        super().__init__()
        self.elements = []
        self.title = ""
        self.in_title = False
        self.feed(path.read_text(encoding="utf-8"))

    def handle_starttag(self, tag, attributes):
        self.elements.append((tag, dict(attributes)))
        if tag == "title":
            self.in_title = True

    def handle_data(self, data):
        if self.in_title:
            self.title += data

    def handle_endtag(self, tag):
        if tag == "title":
            self.in_title = False


class ReleaseTest(unittest.TestCase):
    def setUp(self):
        temp = tempfile.TemporaryDirectory()
        self.addCleanup(temp.cleanup)
        self.output = Path(temp.name)
        self.origin = "https://clinic.example"

    def test_release_routes_links_and_assets(self):
        build(self.output, self.origin)
        pages = {}
        for file in self.output.rglob("*.html"):
            route = "/" + file.relative_to(self.output).as_posix().removesuffix("index.html")
            pages[route] = Document(file)
        expected = {"/", "/404.html", "/conditions/", *INFORMATION_PAGES}
        expected.update(f"/conditions/{t.slug}/" for g in load_groups() for t in g["topics"])
        self.assertEqual(set(pages), expected)
        self.assertEqual(len({p.title for p in pages.values()}), len(pages))
        sitemap = ElementTree.parse(self.output / "sitemap.xml")
        self.assertEqual({x.text for x in sitemap.iterfind("./{*}url/{http://www.sitemaps.org/schemas/sitemap/0.9}loc")},
                         {self.origin + route for route in expected if route != "/404.html"})
        all_ids = {route: [a["id"] for _, a in p.elements if "id" in a] for route, p in pages.items()}
        for route, document in pages.items():
            with self.subTest(route=route):
                self.assertEqual(len(set(all_ids[route])), len(all_ids[route]))
                self.assertEqual(sum(t == "h1" for t, _ in document.elements), 1)
                self.assertEqual(sum(t == "main" for t, _ in document.elements), 1)
                self.assertTrue(any(a.get("name") == "description" and a.get("content") for _, a in document.elements))
                canon = [a["href"] for _, a in document.elements if a.get("rel") == "canonical"]
                self.assertEqual(canon, [] if route == "/404.html" else [self.origin + route])
                for tag, a in document.elements:
                    if tag == "img":
                        self.assertIn("alt", a)
                        self.assertGreater(int(a["width"]), 0)
                        self.assertGreater(int(a["height"]), 0)
                    refs = [a[k] for k in ("href", "src") if k in a]
                    refs.extend(item.strip().split()[0] for item in a.get("srcset", "").split(",") if item.strip())
                    for ref in refs:
                        dest = urlsplit(urljoin(self.origin + route, ref))
                        if dest.netloc != "clinic.example" or dest.scheme != "https":
                            continue
                        if dest.path in pages:
                            if dest.fragment:
                                self.assertIn(dest.fragment, all_ids[dest.path])
                        else:
                            self.assertTrue((self.output / dest.path.lstrip("/")).is_file(), ref)
        self.assertTrue((self.output / ".htaccess").is_file())
        self.assertFalse((self.output / "scripts").exists())
        self.assertFalse((self.output / ".git").exists())
        with self.assertRaises(ValueError):
            build(self.output, self.origin)

    def test_review_indexing(self):
        build(self.output)
        for file in self.output.rglob("*.html"):
            self.assertIn('content="noindex, follow"', file.read_text())
        self.assertFalse((self.output / "sitemap.xml").exists())

    def test_catalogue_destinations(self):
        data = json.loads((ROOT / "assets/data/youtube-catalogue.json").read_text())
        ids = {item["id"] for item in data["videos"]}
        self.assertTrue(set(data["popular"]) <= ids)
        for group in ("videos", "shorts", "live"):
            for item in data[group]:
                self.assertRegex(item["id"], r"^[A-Za-z0-9_-]{11}$")
                self.assertTrue(item["title"].strip())
                self.assertEqual(urlsplit(item["image"]).hostname, "i.ytimg.com")
