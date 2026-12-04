"""Build a standalone static release. The output must be new or empty."""
import argparse
import re
import shutil
from pathlib import Path
from urllib.parse import urlsplit
from xml.etree.ElementTree import Element, SubElement, ElementTree

from conditions import export
from site_pages import ROOT, homepage, error_page


def https_origin(value):
    url = urlsplit(value)
    if (url.scheme != "https" or not re.fullmatch(r"[a-zA-Z0-9.-]+", url.netloc)
            or not url.hostname or url.path not in ("", "/") or url.query or url.fragment):
        raise argparse.ArgumentTypeError("Use the HTTPS origin of the clinic domain without a path.")
    return "https://" + url.netloc.lower()


def copy_public_assets(output):
    assets = ROOT / "assets"
    files = [
        *sorted((assets / "css").glob("*.css")),
        *sorted((assets / "js").glob("*.js")),
        *sorted((assets / "fonts").glob("*.woff2")),
        *sorted((assets / "fonts").glob("*-LICENSE.txt")),
        assets / "data/youtube-catalogue.json",
        assets / "images/brand/clinic-seal-128.webp",
        assets / "images/brand/favicon.png",
        assets / "images/clinic/inside-clinic.webp",
        assets / "images/youtube/youtube-logo.png",
        assets / "images/treatments/label-leaf.webp",
        *sorted((assets / "images/doctor").glob("*.webp")),
        *sorted((assets / "images/treatments/icons").glob("*.svg")),
    ]
    media = assets / "media"
    if media.is_dir():
        files.extend(file for file in media.rglob("*") if file.suffix.lower() in
                     {".mp4", ".webm", ".jpg", ".jpeg", ".webp", ".png"})
    for source in files:
        relative = source.relative_to(ROOT)
        if not source.resolve().is_relative_to(assets) or any(part.startswith(".") for part in relative.parts):
            continue
        destination = output / relative
        destination.parent.mkdir(parents=True, exist_ok=True)
        shutil.copyfile(source, destination)


def build(output, origin=""):
    output.mkdir(parents=True, exist_ok=True)
    if any(output.iterdir()) or output.resolve().is_relative_to(ROOT / "assets"):
        raise ValueError("Choose a new or empty release directory outside assets.")
    (output / "index.html").write_text(homepage(origin), encoding="utf-8")
    export(output, origin)
    (output / "404.html").write_text(error_page(), encoding="utf-8")
    copy_public_assets(output)
    shutil.copyfile(ROOT / "hosting.htaccess", output / ".htaccess")
    robots = "User-agent: *\nDisallow:\n"
    if origin:
        sitemap = Element("urlset", xmlns="http://www.sitemaps.org/schemas/sitemap/0.9")
        for file in sorted(output.rglob("index.html")):
            path = file.relative_to(output).as_posix().removesuffix("index.html")
            SubElement(SubElement(sitemap, "url"), "loc").text = origin + "/" + path
        ElementTree(sitemap).write(output / "sitemap.xml", encoding="utf-8", xml_declaration=True)
        robots += f"Sitemap: {origin}/sitemap.xml\n"
    (output / "robots.txt").write_text(robots, encoding="utf-8")


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("output", type=Path)
    parser.add_argument("--origin", type=https_origin, help="Approved HTTPS production origin. Omit for a noindex review build.")
    args = parser.parse_args()
    try:
        build(args.output, args.origin or "")
    except ValueError as error:
        parser.error(str(error))
