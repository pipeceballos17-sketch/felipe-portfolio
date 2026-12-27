import http.server

class NoCacheHandler(http.server.SimpleHTTPRequestHandler):
    def end_headers(self):
        self.send_header("Cache-Control", "no-store, no-cache, must-revalidate, max-age=0")
        self.send_header("Pragma", "no-cache")
        super().end_headers()

class Server(http.server.ThreadingHTTPServer):
    request_queue_size = 256  # several browsers at once

if __name__ == "__main__":
    http.server.test(ServerClass=Server, HandlerClass=NoCacheHandler, port=8080)
