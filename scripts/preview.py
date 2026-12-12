"""Serve the clinic's section-by-section local review page and public assets."""

import argparse
import mimetypes
from http import HTTPStatus
from http.server import BaseHTTPRequestHandler, ThreadingHTTPServer
from urllib.parse import unquote, urlsplit

from conditions import render_path
from site_pages import INFORMATION_PAGES, ROOT, homepage, error_page, information_page


class PreviewHandler(BaseHTTPRequestHandler):
    def do_GET(self):
        request_path = unquote(urlsplit(self.path).path)
        if request_path.startswith("/assets/"):
            asset_root = (ROOT / "assets").resolve()
            asset = (ROOT / request_path.lstrip("/")).resolve()
            if not asset.is_relative_to(asset_root) or not asset.is_file() or any(
                part.startswith(".") for part in asset.relative_to(asset_root).parts
            ):
                self.send_content(error_page().encode(), "text/html; charset=utf-8", HTTPStatus.NOT_FOUND)
                return
            self.send_content(asset.read_bytes(), mimetypes.guess_type(asset.name)[0] or "application/octet-stream")
            return
        if request_path.startswith("/conditions") and not request_path.endswith("/"):
            canonical = request_path + "/"
            if render_path(canonical) is not None:
                self.send_response(HTTPStatus.MOVED_PERMANENTLY)
                self.send_header("Location", canonical)
                self.end_headers()
                return
        if request_path.startswith("/conditions/"):
            conditions_page = render_path(request_path)
            if conditions_page is None:
                self.send_content(error_page().encode(), "text/html; charset=utf-8", HTTPStatus.NOT_FOUND)
                return
            self.send_content(conditions_page.encode("utf-8"), "text/html; charset=utf-8")
            return
        if request_path in INFORMATION_PAGES:
            self.send_content(information_page(request_path).encode("utf-8"), "text/html; charset=utf-8")
            return
        canonical = request_path + "/"
        if canonical in INFORMATION_PAGES:
            self.send_response(HTTPStatus.MOVED_PERMANENTLY)
            self.send_header("Location", canonical)
            self.end_headers()
            return
        if request_path == "/robots.txt":
            self.send_content(b"User-agent: *\nAllow: /\n", "text/plain; charset=utf-8")
            return
        if request_path != "/":
            self.send_content(error_page().encode(), "text/html; charset=utf-8", HTTPStatus.NOT_FOUND)
            return

        self.send_content(homepage().encode(), "text/html; charset=utf-8")

    def send_content(self, content, content_type, status=HTTPStatus.OK):
        self.send_response(status)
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
