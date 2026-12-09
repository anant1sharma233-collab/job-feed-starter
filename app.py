
import json
from http.server import BaseHTTPRequestHandler, ThreadingHTTPServer
from urllib.parse import urlparse, parse_qs
from jobfeed.feed import load, search

class Handler(BaseHTTPRequestHandler):
    def do_GET(self):
        parsed = urlparse(self.path)
        if parsed.path != "/jobs":
            self._send(404, {"error": "use /jobs?city=Pune&q=analyst"})
            return
        q = parse_qs(parsed.query)
        jobs = load()
        result = search(jobs,
                        city=q.get("city", [None])[0],
                        role_contains=q.get("q", [None])[0])
        self._send(200, result)

    def _send(self, code, data):
        body = json.dumps(data).encode()
        self.send_response(code)
        self.send_header("Content-Type", "application/json")
        self.send_header("Content-Length", str(len(body)))
        self.end_headers()
        self.wfile.write(body)

    def log_message(self, *args):
        pass

if __name__ == "__main__":
    print("Open http://127.0.0.1:8000/jobs?city=Pune&q=analyst")
    ThreadingHTTPServer(("127.0.0.1", 8000), Handler).serve_forever()