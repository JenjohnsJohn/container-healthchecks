import unittest
import app


class Tests(unittest.TestCase):
    def test_recovery(self):
        from http.server import BaseHTTPRequestHandler, HTTPServer
        from threading import Thread

        class Endpoint(BaseHTTPRequestHandler):
            def do_GET(self):
                self.send_response(self.server.code if self.path == "/ready" else 404)
                self.end_headers()

        with HTTPServer(("127.0.0.1", 0), Endpoint) as server:
            for code in (503, 302, 200):
                server.code = code
                worker = Thread(target=server.handle_request, daemon=True)
                worker.start()
                self.assertEqual(app.ready(server.server_port), code == 200)
                worker.join(3)
