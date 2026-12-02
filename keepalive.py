import threading
from http.server import BaseHTTPRequestHandler, HTTPServer
from config import PORT

class Handler(BaseHTTPRequestHandler):
    def do_GET(self):
        self.send_response(200)
        self.send_header("Content-Type", "text/plain; charset=utf-8")
        self.end_headers()
        self.wfile.write(b"Universal Finder Bot is running")
    def log_message(self, format, *args):
        pass

def start_keepalive():
    threading.Thread(target=lambda: HTTPServer(("0.0.0.0", PORT), Handler).serve_forever(),
                     daemon=True).start()
