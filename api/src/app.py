"""API Flask del catálogo de documentos de consulta (datos simulados).

Endpoints:
  GET /health          -> estado del servicio
  GET /api/documentos  -> catálogo simulado (admite ?categoria=...)
"""
from flask import Flask, jsonify, request

app = Flask(__name__)

# Datos simulados: no hay base de datos ni información real.
DOCUMENTOS = [
    {"id": 1, "titulo": "Manual de procedimientos administrativos", "categoria": "Procedimientos", "version": "2.1", "estado": "vigente"},
    {"id": 2, "titulo": "Formulario de solicitud de permisos", "categoria": "Formularios", "version": "1.4", "estado": "vigente"},
    {"id": 3, "titulo": "Circular de rendición de gastos", "categoria": "Circulares", "version": "3.0", "estado": "vigente"},
    {"id": 4, "titulo": "Protocolo de respaldo de archivos", "categoria": "Procedimientos", "version": "1.2", "estado": "en revisión"},
    {"id": 5, "titulo": "Plantilla de acta de reunión", "categoria": "Formularios", "version": "1.0", "estado": "vigente"},
    {"id": 6, "titulo": "Circular de uso de carpetas compartidas", "categoria": "Circulares", "version": "2.2", "estado": "vigente"},
]


@app.get("/health")
def health():
    """Comprobación de estado utilizada por Compose, Nginx y el pipeline."""
    return jsonify({"status": "ok", "servicio": "api-catalogo-documentos"}), 200


@app.get("/api/documentos")
def documentos():
    """Entrega el catálogo simulado; permite filtrar por categoría."""
    categoria = request.args.get("categoria")
    datos = DOCUMENTOS
    if categoria:
        datos = [d for d in DOCUMENTOS if d["categoria"].lower() == categoria.lower()]
    categorias = sorted({d["categoria"] for d in DOCUMENTOS})
    return jsonify({"total": len(datos), "categorias": categorias, "documentos": datos}), 200


if __name__ == "__main__":
    # Solo para desarrollo local; en el contenedor se utiliza gunicorn (ver Dockerfile).
    app.run(host="0.0.0.0", port=5000)
