#!/usr/bin/env python3
"""
Simple HTTP server for chengyu-cli, listening on 8080.
Endpoints:
  GET /random
  GET /search?q=keyword
  GET /list
"""
import json
import os
import random
from http.server import BaseHTTPRequestHandler, HTTPServer
from urllib.parse import urlparse, parse_qs

DATA_PATH = os.path.join(os.path.dirname(__file__), "data", "chengyu.json")

def load_data():
    with open(DATA_PATH, "r", encoding="utf-8") as f:
        return json.load(f)

class ChengyuHandler(BaseHTTPRequestHandler):
    def do_GET(self):
        parsed = urlparse(self.path)
        path = parsed.path
        query = parse_qs(parsed.query)

        data = load_data()
        self.send_response(200)
        self.send_header("Content-Type", "application/json; charset=utf-8")
        self.end_headers()

        if path == "/random":
            item = random.choice(data)
            self.wfile.write(json.dumps(item, ensure_ascii=False).encode("utf-8"))
        elif path == "/search":
            keyword = query.get("q", [""])[0]
            results = [item for item in data if keyword in item["word"] or keyword in item["meaning"]]
            self.wfile.write(json.dumps(results, ensure_ascii=False).encode("utf-8"))
        elif path == "/list":
            self.wfile.write(json.dumps(data, ensure_ascii=False).encode("utf-8"))
        else:
            self.wfile.write(json.dumps({"message": "chengyu-cli web service", "endpoints": ["/random", "/search?q=", "/list"]}).encode("utf-8"))

    def log_message(self, format, *args):
        pass  # silence logs

if __name__ == "__main__":
    port = 8080
    server = HTTPServer(("0.0.0.0", port), ChengyuHandler)
    print(f"Serving on port {port}")
    server.serve_forever()
