import sys
from pathlib import Path

# Agregar api/src al path para importar la aplicación Flask
sys.path.insert(0, str(Path(__file__).resolve().parent.parent / "src"))

from app import app


def test_health_endpoint():
    """Verifica que /health responda HTTP 200 y estado ok."""
    client = app.test_client()
    response = client.get("/health")
    assert response.status_code == 200
    data = response.get_json()
    assert data["status"] == "ok"
    assert data["service"] == "catalogo-documentos-api"
    assert "timestamp" in data


def test_documentos_endpoint_retorna_catalogo():
    """Verifica que /api/documentos retorne el catálogo simulado con estructura válida."""
    client = app.test_client()
    response = client.get("/api/documentos")
    assert response.status_code == 200
    data = response.get_json()
    assert data["total"] >= 5
    assert isinstance(data["documentos"], list)
    assert isinstance(data["categorias_disponibles"], list)

    primer_doc = data["documentos"][0]
    for campo in ("id", "codigo", "titulo", "categoria", "version", "estado"):
        assert campo in primer_doc


def test_documentos_filtro_por_categoria():
    """Verifica el filtrado contextual por categoría en /api/documentos."""
    client = app.test_client()
    response = client.get("/api/documentos?categoria=Procedimientos")
    assert response.status_code == 200
    data = response.get_json()
    assert data["total"] >= 1
    assert all(doc["categoria"] == "Procedimientos" for doc in data["documentos"])


def test_categorias_endpoint():
    """Verifica el endpoint auxiliar de categorías."""
    client = app.test_client()
    response = client.get("/api/categorias")
    assert response.status_code == 200
    data = response.get_json()
    assert data["total_categorias"] >= 3
