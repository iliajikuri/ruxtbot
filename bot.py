"""Cybrancee/Pterodactyl entry point for RuxtBot."""

from rustbot.__main__ import main
import os
import threading
from http.server import HTTPServer, SimpleHTTPRequestHandler


def run_server():
  port = int(os.environ.get('PORT', 8080))
  server = HTTPServer(('', port), SimpleHTTPRequestHandler)
  server.serve_forever()


threading.Thread(target=run_server, daemon=True).start()

if __name__ == "__main__":
    main()
