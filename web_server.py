#!/usr/bin/env python3
"""
Simple HTTP server for chengyu-cli, listening on 8080.
Endpoints:
  GET /random
  GET /search?q=keyword
  GET /list
  GET /
"""
import json
import random
import os
from http.server import HTTPServer, BaseHTTPRequestHandler
from urllib.parse import urlparse, parse_qs

DATA_FILE = os.path.join(os.path.dirname(__file__), "data", "chengyu.json")

def load_data():
    if not os.path.exists(DATA_FILE):
        return []
    with open(DATA_FILE, "r", encoding="utf-8") as f:
        return json.load(f)

class ChengyuHandler(BaseHTTPRequestHandler):
    def do_GET(self):
        parsed = urlparse(self.path)
        path = parsed.path
        query = parse_qs(parsed.query)

        self.send_response(200)
        self.send_header("Content-Type", "application/json; charset=utf-8")
        self.end_headers()

        data = load_data()
        if path == "/random":
            if data:
                item = random.choice(data)
                self.wfile.write(json.dumps(item, ensure_ascii=False).encode("utf-8"))
            else:
                self.wfile.write(b'{"error": "no data"}')
        elif path == "/search":
            keyword = query.get("q", [""])[0]
            results = [item for item in data if keyword in item.get("chengyu", "") or keyword in item.get("explanation", "") or keyword in item.get("word", "") or keyword in item.get("meaning", "")]
            self.wfile.write(json.dumps(results, ensure_ascii=False).encode("utf-8"))
        elif path == "/list":
            words = [item.get("chengyu") or item.get("word") for item in data]
            self.wfile.write(json.dumps(words, ensure_ascii=False).encode("utf-8"))
        elif path == "/":
            info = {"service": "chengyu-cli", "endpoints": ["/random", "/search?q=", "/list"]}
            self.wfile.write(json.dumps(info, ensure_ascii=False).encode("utf-8"))
        else:
            self.wfile.write(b'{"error": "not found"}')

    def log_message(self, format, *args):
        # Quiet logs
        pass

if __name__ == "__main__":
    port = 8080
    server = HTTPServer(("0.0.0.0", port), ChengyuHandler)
    print(f"Chengyu web server running on port {port}")
    server.serve_forever()
