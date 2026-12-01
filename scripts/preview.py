"""Serve the clinic's section-by-section local review page and public assets."""

import argparse
import mimetypes
from http import HTTPStatus
from http.server import BaseHTTPRequestHandler, ThreadingHTTPServer
from pathlib import Path
from urllib.parse import unquote, urlsplit

from appointments import APPOINTMENT_ASSETS, render_appointment_popup, render_appointment_section
from conditions import homepage_section, render_path

ROOT = Path(__file__).resolve().parents[1]
SNIPPETS = (
    ROOT / "Coastal Teal - Elementor.html",
    ROOT / "sections/our-clinic.html",
    ROOT / "Coastal Teal - Instagram Reels Elementor.html",
    ROOT / "sections/doctor.html",
    ROOT / "sections/youtube.html",
)


class PreviewHandler(BaseHTTPRequestHandler):
    def do_GET(self):
        request_path = unquote(urlsplit(self.path).path)
        if request_path.startswith("/assets/"):
            asset_root = (ROOT / "assets").resolve()
            asset = (ROOT / request_path.lstrip("/")).resolve()
            if not asset.is_relative_to(asset_root) or not asset.is_file() or any(
                part.startswith(".") for part in asset.relative_to(asset_root).parts
            ):
                self.send_error(HTTPStatus.NOT_FOUND)
                return
            self.send_content(asset.read_bytes(), mimetypes.guess_type(asset.name)[0] or "application/octet-stream")
            return
        if request_path.startswith("/conditions/"):
            conditions_page = render_path(request_path)
            if conditions_page is None:
                self.send_error(HTTPStatus.NOT_FOUND)
                return
            self.send_content(conditions_page.encode("utf-8"), "text/html; charset=utf-8")
            return
        if request_path != "/":
            self.send_error(HTTPStatus.NOT_FOUND)
            return

        sections = [path.read_text(encoding="utf-8") for path in SNIPPETS]
        sections.insert(2, homepage_section())
        sections.extend((
            render_appointment_section(),
            (ROOT / "sections/site-footer.html").read_text(encoding="utf-8"),
            render_appointment_popup(),
        ))
        content = "\n".join(sections)
        page = f"""<!doctype html>
<html lang="en">
<head>
  <meta charset="utf-8">
  <meta name="viewport" content="width=device-width, initial-scale=1">
  <title>Thorat Homeopathy Clinic | Local Preview</title>
  <style>body {{ margin: 0; }}</style>
  {APPOINTMENT_ASSETS}
</head>
<body>
{content}
</body>
</html>""".encode("utf-8")

        self.send_content(page, "text/html; charset=utf-8")

    def send_content(self, content, content_type):
        self.send_response(HTTPStatus.OK)
        self.send_header("Content-Type", content_type)
        self.send_header("Content-Length", str(len(content)))
        self.send_header("X-Content-Type-Options", "nosniff")
        self.send_header("Cache-Control", "no-store")
        self.end_headers()
        self.wfile.write(content)


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--port", type=int, default=8000)
    args = parser.parse_args()

    with ThreadingHTTPServer(("127.0.0.1", args.port), PreviewHandler) as server:
        print(f"Local preview: http://127.0.0.1:{server.server_port}/", flush=True)
        try:
            server.serve_forever()
        except KeyboardInterrupt:
            pass


if __name__ == "__main__":
    main()
