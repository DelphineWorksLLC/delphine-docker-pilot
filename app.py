from http.server import (
    BaseHTTPRequestHandler,
    ThreadingHTTPServer
)
import json


class Handler(BaseHTTPRequestHandler):

    def do_GET(self):

        if self.path != "/":
            self.send_error(404)
            return

        response = {
            "message": "Hello from Delphine Works!"
        }

        body = json.dumps(response).encode("utf-8")

        self.send_response(200)
        self.send_header(
            "Content-Type", "application/json"
        )
        self.send_header(
            "Content-Length", str(len(body))
        )
        self.end_headers()
        self.wfile.write(body)


def main():

    server = ThreadingHTTPServer(
        ("0.0.0.0", 8000),
        Handler
    )

    print("Application running on port 8000")

    server.serve_forever()


if __name__ == "__main__":
    main()
