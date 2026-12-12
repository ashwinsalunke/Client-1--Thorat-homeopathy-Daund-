"""Build a standalone static release. The output must be new or empty."""
import argparse
import re
import shutil
from pathlib import Path
from urllib.parse import urlsplit

from conditions import export
from release_seo import hosting_rules, write_crawler_files
from site_head import LOCAL, analytics_enabled
from site_images import SOCIAL_SHARE
from site_pages import HOME_STYLES, INFORMATION_PAGES, ROOT, homepage, error_page, information_page


def https_origin(value):
    url = urlsplit(value)
    if (url.scheme != "https" or not re.fullmatch(r"[a-zA-Z0-9.-]+", url.netloc)
            or not url.hostname or url.path not in ("", "/") or url.query or url.fragment):
        raise argparse.ArgumentTypeError("Use the HTTPS origin of the clinic domain without a path.")
    if url.hostname.lower().endswith(".hostingersite.com"):
        raise argparse.ArgumentTypeError("Temporary Hostinger sites require a review build without --origin.")
    return "https://" + url.netloc.lower()


def copy_public_assets(output, *, analytics):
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
        assets / "images/clinic/daund-consultation-room-400.webp",
        assets / "images/clinic/thorat-modern-homeopathy-exterior-480.webp",
        assets / "images/clinic/thorat-modern-homeopathy-exterior-720.webp",
        assets / "images/clinic/thorat-modern-homeopathy-exterior-840.webp",
        ROOT / SOCIAL_SHARE.path.lstrip("/"),
        *sorted((assets / "images/conditions").glob("*.webp")),
        assets / "images/youtube/youtube-logo.png",
        assets / "images/youtube/youtube-wordmark-342.webp",
        assets / "images/treatments/label-leaf.webp",
        *sorted((assets / "images/doctor").glob("*.webp")),
        *sorted((assets / "images/doctor").glob("consultation-*.avif")),
        *sorted((assets / "images/treatments/icons").glob("*.svg")),
        *sorted((assets / "images/social").glob("*.svg")),
    ]
    media = assets / "media"
    if media.is_dir():
        files.extend(file for file in media.rglob("*") if file.suffix.lower() in
                     {".mp4", ".webm", ".jpg", ".jpeg", ".webp", ".png"})
    for source in files:
        if source == assets / "js/analytics.js" and not analytics:
            continue
        relative = source.relative_to(ROOT)
        if not source.resolve().is_relative_to(assets) or any(part.startswith(".") for part in relative.parts):
            continue
        destination = output / relative
        destination.parent.mkdir(parents=True, exist_ok=True)
        shutil.copyfile(source, destination)


def build(output, origin=""):
    if origin:
        origin = https_origin(origin)
    output.mkdir(parents=True, exist_ok=True)
    if any(output.iterdir()) or output.resolve().is_relative_to(ROOT / "assets"):
        raise ValueError("Choose a new or empty release directory outside assets.")
    (output / "index.html").write_text(homepage(origin, bundled=True), encoding="utf-8")
    for route in INFORMATION_PAGES:
        directory = output / route.strip("/")
        directory.mkdir()
        (directory / "index.html").write_text(information_page(route, origin), encoding="utf-8")
    export(output, origin)
    (output / "404.html").write_text(error_page(), encoding="utf-8")
    analytics = analytics_enabled(origin)
    copy_public_assets(output, analytics=analytics)
    css = ROOT / "assets/css"
    home_css = "\n".join((css / f"{name}.css").read_text(encoding="utf-8") for name in HOME_STYLES)
    (output / "assets/css/home.css").write_text(home_css, encoding="utf-8")
    if analytics:
        relay = (ROOT / "hosting/usage.php").read_text(encoding="utf-8").replace("{{origin}}", origin)
        (output / "usage.php").write_text(relay, encoding="utf-8")
    (output / ".htaccess").write_text(hosting_rules(origin), encoding="utf-8")
    write_crawler_files(output, origin)


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("output", type=Path)
    mode = parser.add_mutually_exclusive_group()
    mode.add_argument("--production", action="store_true", help="Use the expected origin in content/local-seo.json.")
    mode.add_argument("--origin", type=https_origin, help="Approved HTTPS production origin. Omit for a noindex review build.")
    args = parser.parse_args()
    try:
        build(args.output, LOCAL["expected_origin"] if args.production else args.origin or "")
    except (ValueError, argparse.ArgumentTypeError) as error:
        parser.error(str(error))
