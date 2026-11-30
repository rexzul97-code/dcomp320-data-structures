"""Modern web dashboard for the DCOMP320 project (standard library only).

Run:  python app_web.py            then open http://127.0.0.1:8000
      python app_web.py --port 9000 --no-browser

The dashboard calls the same algorithms and reports as the terminal menu.
"""

from __future__ import annotations

import argparse
import json
import mimetypes
import os
import re
import threading
import webbrowser
from http.server import BaseHTTPRequestHandler, ThreadingHTTPServer
from typing import Callable, Dict, Tuple
from urllib.parse import parse_qs, urlparse

import reporting
from visualizations import theme as T

ROOT = os.path.dirname(os.path.abspath(__file__))
WEB_DIR = os.path.join(ROOT, "web")
ASSET_DIR = os.path.join(ROOT, "assets")
DIAGRAM_DIR = T.DIAGRAM_DIR
SAFE_NAME = re.compile(r"^[A-Za-z0-9_.\-]+$")


def _images(diagrams) -> list:
    return [{"title": title, "url": "/diagrams/" + os.path.basename(path)}
            for title, path in diagrams]


# ----------------------------------------------------------------- API
def api_hanoi(query: Dict[str, str]) -> dict:
    n = query.get("n", "3")
    data = reporting.hanoi_web_data(n)             # validates n (ValueError)
    return {"title": "Tower of Hanoi", "text": reporting.hanoi_report(n),
            "images": _images(reporting.hanoi_diagrams(n)), "hanoi": data}


def api_tree(query: Dict[str, str]) -> dict:
    return {"title": "Binary Tree Traversals", "text": reporting.tree_report(),
            "images": _images(reporting.tree_diagrams())}


def api_huffman(query: Dict[str, str]) -> dict:
    sample = query.get("text", "").strip() or "abcde"
    return {"title": "Huffman Coding", "text": reporting.huffman_report(sample),
            "images": _images(reporting.huffman_diagrams())}


def api_graph(query: Dict[str, str]) -> dict:
    fig = query.get("fig", "1")
    if fig not in ("1", "2"):
        raise ValueError("fig must be 1 or 2")
    number = int(fig)
    return {"title": f"Graph Algorithms - Figure {number}", "text": reporting.graph_report(number),
            "images": _images(reporting.graph_diagrams(number))}


ROUTES: Dict[str, Callable[[Dict[str, str]], dict]] = {
    "/api/hanoi": api_hanoi, "/api/tree": api_tree,
    "/api/huffman": api_huffman, "/api/graph": api_graph,
}

STATIC: Dict[str, Tuple[str, str]] = {
    "/": (WEB_DIR, "index.html"), "/style.css": (WEB_DIR, "style.css"),
    "/app.js": (WEB_DIR, "app.js"), "/assets/logo.png": (ASSET_DIR, "logo.png"),
}


class Handler(BaseHTTPRequestHandler):
    server_version = "DCOMP320/1.0"

    def log_message(self, fmt, *args):           # keep the console quiet
        pass

    def _send(self, status: int, body: bytes, ctype: str) -> None:
        self.send_response(status)
        self.send_header("Content-Type", ctype)
        self.send_header("Content-Length", str(len(body)))
        self.send_header("Cache-Control", "no-store")
        self.send_header("X-Content-Type-Options", "nosniff")
        self.end_headers()
        self.wfile.write(body)

    def _json(self, status: int, payload: dict) -> None:
        self._send(status, json.dumps(payload).encode("utf-8"), "application/json; charset=utf-8")

    def _file(self, directory: str, name: str) -> None:
        path = os.path.join(directory, name)
        if not os.path.isfile(path):
            return self._json(404, {"error": "Not found"})
        ctype = mimetypes.guess_type(path)[0] or "application/octet-stream"
        if ctype.startswith("text/") or ctype == "application/javascript":
            ctype += "; charset=utf-8"
        with open(path, "rb") as handle:
            self._send(200, handle.read(), ctype)

    def do_GET(self) -> None:                     # noqa: N802 (http.server naming)
        url = urlparse(self.path)
        route = url.path
        query = {k: v[0] for k, v in parse_qs(url.query, keep_blank_values=True).items()}
        if route in STATIC:
            return self._file(*STATIC[route])
        if route.startswith("/diagrams/"):
            name = route[len("/diagrams/"):]
            if not SAFE_NAME.match(name) or not name.lower().endswith((".png", ".gif")):
                return self._json(404, {"error": "Not found"})
            return self._file(DIAGRAM_DIR, name)
        if route in ROUTES:
            try:
                return self._json(200, ROUTES[route](query))
            except ValueError as err:
                return self._json(400, {"error": str(err)})
            except Exception as err:               # pragma: no cover - safety net
                return self._json(500, {"error": f"Unexpected error: {err}"})
        self._json(404, {"error": "Not found"})


def make_server(port: int = 8000, host: str = "127.0.0.1") -> ThreadingHTTPServer:
    return ThreadingHTTPServer((host, port), Handler)


def main() -> None:
    parser = argparse.ArgumentParser(description="DCOMP320 web dashboard")
    parser.add_argument("--port", type=int, default=8000)
    parser.add_argument("--no-browser", action="store_true", help="do not open the browser")
    args = parser.parse_args()
    server = make_server(args.port)
    url = f"http://127.0.0.1:{server.server_address[1]}"
    print(f"DCOMP320 dashboard running at {url}  (press Ctrl+C to stop)")
    if not args.no_browser:
        threading.Timer(0.8, lambda: webbrowser.open(url)).start()
    try:
        server.serve_forever()
    except KeyboardInterrupt:
        print("\nStopped.")
    finally:
        server.server_close()


if __name__ == "__main__":
    main()
