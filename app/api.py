
import json
import time
from http.server import BaseHTTPRequestHandler, HTTPServer
from urllib.parse import urlparse

from cache import CacheAside

cache = CacheAside(ttl_seconds=30)

# Simulated database
database = {
    "1": {"id": 1, "name": "Research Document", "version": 1}
}


def load_from_database(item_id):
    # Simulate database response time
    time.sleep(0.05)
    return database.get(item_id, {"error": "Item not found"})


class RequestHandler(BaseHTTPRequestHandler):

    def do_GET(self):
        item_id = urlparse(self.path).path.strip("/")

        if not item_id:
            self.send_error(400, "Provide an item ID")
            return

        start = time.perf_counter()
        result = cache.get(
            item_id,
            lambda: load_from_database(item_id)
        )
        elapsed_ms = (time.perf_counter() - start) * 1000

        response = {
            "data": result,
            "response_time_ms": round(elapsed_ms, 3)
        }

        body = json.dumps(response).encode("utf-8")

        self.send_response(200)
        self.send_header("Content-Type", "application/json")
        self.send_header("Content-Length", str(len(body)))
        self.end_headers()
        self.wfile.write(body)

    def log_message(self, format, *args):
        print(format % args)


if __name__ == "__main__":
    server = HTTPServer(("127.0.0.1", 8000), RequestHandler)
    print("API running at http://127.0.0.1:8000/1")
    server.serve_forever()
