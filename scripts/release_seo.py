"""Generate crawler and web-server files from the finished public tree."""
import json
import re
from html.parser import HTMLParser
from pathlib import Path
from urllib.parse import urlsplit
from xml.etree.ElementTree import Element, SubElement, ElementTree, register_namespace

ROOT = Path(__file__).resolve().parents[1]
IMAGE_SITEMAP = "http://www.google.com/schemas/sitemap-image/1.1"
EDITORIAL_IMAGE_FOLDERS = ("/assets/images/doctor/", "/assets/images/clinic/", "/assets/images/conditions/")
register_namespace("image", IMAGE_SITEMAP)


class PageSignals(HTMLParser):
    def __init__(self, text):
        super().__init__()
        self.canonicals = []
        self.noindex = False
        self.redirects = False
        self.images = []
        self.feed(text)

    def handle_starttag(self, tag, attrs):
        attrs = dict(attrs)
        if tag == "link" and "canonical" in attrs.get("rel", "").lower().split():
            self.canonicals.append(attrs.get("href"))
        if tag == "meta" and attrs.get("name", "").lower() in ("robots", "googlebot"):
            directives = re.split(r"[\s,]+", attrs.get("content", "").lower())
            self.noindex |= bool({"noindex", "none"}.intersection(directives))
        if tag == "meta" and attrs.get("http-equiv", "").lower() == "refresh":
            self.redirects = True
        if tag == "img" and (attrs.get("alt") or "").strip():
            path = attrs.get("src", "")
            if path.startswith(EDITORIAL_IMAGE_FOLDERS):
                self.images.append(path)


def write_crawler_files(output, origin):
    robots = "User-agent: *\nAllow: /\n"
    if origin:
        sitemap = Element("urlset", xmlns="http://www.sitemaps.org/schemas/sitemap/0.9")
        for file in sorted(output.rglob("*.html")):
            relative = file.relative_to(output).as_posix()
            path = "/" + (relative.removesuffix("index.html") if file.name == "index.html" else relative)
            url = origin + path
            signals = PageSignals(file.read_text(encoding="utf-8"))
            if signals.canonicals == [url] and not (signals.noindex or signals.redirects):
                entry = SubElement(sitemap, "url")
                SubElement(entry, "loc").text = url
                for path in dict.fromkeys(signals.images):
                    if (output / path.lstrip("/")).is_file():
                        image = SubElement(entry, f"{{{IMAGE_SITEMAP}}}image")
                        SubElement(image, f"{{{IMAGE_SITEMAP}}}loc").text = origin + path
        ElementTree(sitemap).write(output / "sitemap.xml", encoding="utf-8", xml_declaration=True)
        robots += f"Sitemap: {origin}/sitemap.xml\n"
    (output / "robots.txt").write_text(robots, encoding="utf-8")


def hosting_rules(origin):
    base = (ROOT / "hosting.htaccess").read_text(encoding="utf-8")
    if not origin:
        return base + '\n<IfModule mod_headers.c>\n  Header always set X-Robots-Tag "noindex, follow"\n</IfModule>\n'
    host = urlsplit(origin).hostname
    bare = host.removeprefix("www.")
    # Preview aliases remain crawlable and carry a noindex header.
    rules = [
        '<IfModule mod_setenvif.c>',
        rf'  SetEnvIfNoCase Host "^(?!{re.escape(host)}$)" clinic_preview',
        '</IfModule>',
        '<IfModule mod_headers.c>',
        '  Header always set X-Robots-Tag "noindex, follow" env=clinic_preview',
        '</IfModule>',
        '<IfModule mod_rewrite.c>', '  RewriteEngine On',
    ]
    production_hosts = rf'  RewriteCond %{{HTTP_HOST}} ^(?:www\.)?{re.escape(bare)}$ [NC]'
    redirects = json.loads((ROOT / "content/legacy-redirects.json").read_text(encoding="utf-8"))
    for source, dest in redirects.items():
        legacy = urlsplit(source)
        rules.append(production_hosts)
        if legacy.query:
            rules.append(rf'  RewriteCond %{{QUERY_STRING}} (^|&){re.escape(legacy.query)}(&|$)')
        rules.append(f'  RewriteRule ^{re.escape(legacy.path.lstrip("/"))}$ {origin}{dest} [R=301,L,NE,QSD]')
    rules.extend([
        production_hosts,
        r'  RewriteCond %{THE_REQUEST} \s/+[^?\s]*index\.html(?:[?\s])',
        rf'  RewriteRule ^(.*)index\.html$ {origin}/$1 [R=301,L]',
        production_hosts,
        '  RewriteCond %{REQUEST_FILENAME} -d',
        f'  RewriteRule ^(.*[^/])$ {origin}/$1/ [R=301,L]',
        production_hosts,
        rf'  RewriteCond %{{HTTP_HOST}} !^{re.escape(host)}$ [OR]',
        '  RewriteCond %{HTTPS} !=on',
        f'  RewriteRule ^ {origin}%{{REQUEST_URI}} [R=301,L,NE]',
        '</IfModule>',
    ])
    return base + "\n" + "\n".join(rules) + "\n"
