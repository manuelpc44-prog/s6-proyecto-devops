"""Pruebas mínimas de la API: /health y /api/documentos."""
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "src"))

from app import app  # noqa: E402


def cliente():
    app.config["TESTING"] = True
    return app.test_client()


def test_health_responde_ok():
    r = cliente().get("/health")
    assert r.status_code == 200
    assert r.get_json()["status"] == "ok"


def test_documentos_devuelve_catalogo():
    r = cliente().get("/api/documentos")
    datos = r.get_json()
    assert r.status_code == 200
    assert datos["total"] == len(datos["documentos"]) >= 1
    for campo in ("id", "titulo", "categoria", "version", "estado"):
        assert campo in datos["documentos"][0]


def test_documentos_filtra_por_categoria():
    r = cliente().get("/api/documentos?categoria=Circulares")
    datos = r.get_json()
    assert datos["total"] >= 1
    assert all(d["categoria"] == "Circulares" for d in datos["documentos"])
