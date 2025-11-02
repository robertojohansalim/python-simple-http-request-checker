#! python3

from http.server import BaseHTTPRequestHandler, HTTPServer
from datetime import datetime
import os

PORT = int(os.getenv("PORT", "8000"))
OUTPUT_DIR = str(os.getenv("OUTPUT_DIR", "dumps"))

class DumpRequestHandler(BaseHTTPRequestHandler):
    def _dump_request(self):
        # Read request body
        content_length = int(self.headers.get("Content-Length", 0))
        body = self.rfile.read(content_length) if content_length > 0 else b""

        # Create timestamped filename
        ts = datetime.now().isoformat(sep=' ', timespec='seconds')

        # File name
        os.makedirs(OUTPUT_DIR, exist_ok=True)
        filename = os.path.join(OUTPUT_DIR, f"{ts}.txt")

        # Write all request info to file
        with open(filename, "wb") as f:
            f.write(f"Timestamp: {ts}\n".encode())
            f.write(f"Method: {self.command}\n".encode())
            f.write(f"Path: {self.path}\n".encode())
            f.write(b"\n--- HEADERS ---\n")
            for k, v in self.headers.items():
                f.write(f"{k}: {v}\n".encode())
            f.write(b"\n--- BODY ---\n")
            f.write(body)

    def _handle_all(self):
        self._dump_request()
        self.send_response(200)
        self.end_headers()
        self.wfile.write(b"OK\n")

    # Catch all HTTP methods
    do_GET = do_POST = do_PUT = do_DELETE = do_PATCH = do_OPTIONS = _handle_all

def run(server_class=HTTPServer, handler_class=DumpRequestHandler):
    server = server_class(("", PORT), handler_class)
    print(f"Server running on http://0.0.0.0:{PORT}")
    try:
        server.serve_forever()
    except KeyboardInterrupt:
        print("\nServer stopped manually.")
    finally:
        server.server_close()

if __name__ == "__main__":
    run()
 