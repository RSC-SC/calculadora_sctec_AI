from http.server import HTTPServer, BaseHTTPRequestHandler
import json


def health_status():
    """Retorna o status atual da aplicação."""
    return {"status": "ok", "service": "calculadora"}


class HealthHandler(BaseHTTPRequestHandler):
    """HTTP handler que responde apenas em /health com JSON."""

    def do_GET(self):
        if self.path == "/health":
            self.send_response(200)
            self.send_header("Content-Type", "application/json")
            self.end_headers()
            self.wfile.write(json.dumps(health_status()).encode("utf-8"))
        else:
            self.send_response(404)
            self.end_headers()


def serve(host="0.0.0.0", port=8080):
    """Inicia o servidor HTTP com o endpoint /health."""
    server = HTTPServer((host, port), HealthHandler)
    print(f"Servidor rodando em http://{host}:{port}/health")
    try:
        server.serve_forever()
    except KeyboardInterrupt:
        server.server_close()
        print("\nServidor encerrado.")
