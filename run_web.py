from http.server import BaseHTTPRequestHandler, ThreadingHTTPServer
from pathlib import Path
from urllib.request import Request, urlopen
from urllib.error import HTTPError
import json

PI_URL = "http://172.20.10.2:5000/detect"
class Handler(BaseHTTPRequestHandler):
    def send_data(self, code, data, content_type):
        self.send_response(code)
        self.send_header("Content-Type", content_type)
        self.send_header("Content-Length", str(len(data)))
        self.end_headers()
        self.wfile.write(data)
    def do_GET(self):
        if self.path in ("/", "/index.html"):
            self.send_data(200, Path(__file__).with_name("index.html").read_bytes(), "text/html; charset=utf-8")
        else:
            self.send_error(404)
    def do_POST(self):
        if self.path != "/detect":
            self.send_error(404)
            return
        try:
            with urlopen(Request(PI_URL, data=b"", method="POST"), timeout=55) as response:
                self.send_data(response.status, response.read(), "application/json")
        except Exception:
            self.send_data(502, json.dumps({"success": False}).encode(), "application/json")

if __name__ == "__main__":
    print("FreshGuard: http://127.0.0.1:8000", flush=True)
    ThreadingHTTPServer(("127.0.0.1", 8000), Handler).serve_forever()
