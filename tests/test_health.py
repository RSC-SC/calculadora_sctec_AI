import json
from http.server import HTTPServer
from threading import Thread

import pytest
import urllib.request

from src.health import health_status, HealthHandler


def test_health_status_retorna_dict():
    resultado = health_status()
    assert isinstance(resultado, dict)


def test_health_status_chaves_esperadas():
    resultado = health_status()
    assert "status" in resultado
    assert "service" in resultado


def test_health_status_status_ok():
    assert health_status()["status"] == "ok"


def test_health_status_service():
    assert health_status()["service"] == "calculadora"


@pytest.fixture
def server():
    """Inicia o servidor HTTP numa thread separada e retorna a porta."""
    httpd = HTTPServer(("127.0.0.1", 0), HealthHandler)
    port = httpd.server_address[1]
    t = Thread(target=httpd.serve_forever, daemon=True)
    t.start()
    yield port
    httpd.shutdown()


def test_health_endpoint_retorna_200(server):
    resp = urllib.request.urlopen(f"http://127.0.0.1:{server}/health")
    assert resp.status == 200


def test_health_endpoint_json(server):
    resp = urllib.request.urlopen(f"http://127.0.0.1:{server}/health")
    data = json.loads(resp.read().decode("utf-8"))
    assert data == {"status": "ok", "service": "calculadora"}


def test_health_endpoint_404(server):
    with pytest.raises(urllib.error.HTTPError) as exc:
        urllib.request.urlopen(f"http://127.0.0.1:{server}/outra-rota")
    assert exc.value.code == 404
