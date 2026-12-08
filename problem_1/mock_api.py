"""Lightweight local mock REST API server for Problem Statement 1 (Tasks 1 & 2)."""

import json
from http.server import BaseHTTPRequestHandler, HTTPServer

BOOKS = [
    {"title": "The Art of Deception", "author_name": ["Kevin D. Mitnick"], "first_publish_year": 2002},
    {"title": "Applied Cryptography", "author_name": ["Bruce Schneier"], "first_publish_year": 1996},
    {"title": "Security Engineering", "author_name": ["Ross Anderson"], "first_publish_year": 2001},
    {"title": "Silence on the Wire", "author_name": ["Michal Zalewski"], "first_publish_year": 2005},
]

SCORES = [
    {"student": "Aarav", "score": 88},
    {"student": "Diya", "score": 94},
    {"student": "Kabir", "score": 76},
    {"student": "Meera", "score": 82},
    {"student": "Rohan", "score": 91},
]


class MockAPIHandler(BaseHTTPRequestHandler):
    def do_GET(self):
        routes = {"/books": {"docs": BOOKS}, "/scores": SCORES}
        if self.path not in routes:
            self.send_error(404, "Endpoint not found. Use /books or /scores.")
            return

        payload = json.dumps(routes[self.path]).encode("utf-8")
        self.send_response(200)
        self.send_header("Content-Type", "application/json")
        self.send_header("Content-Length", str(len(payload)))
        self.end_headers()
        self.wfile.write(payload)


if __name__ == "__main__":
    server = HTTPServer(("127.0.0.1", 8000), MockAPIHandler)
    print("Mock API running at http://127.0.0.1:8000 (/books, /scores) — Ctrl+C to stop")
    server.serve_forever()
