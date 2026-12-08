import os
from datetime import datetime, timezone
from flask import Flask, jsonify, request

app = Flask(__name__)

# Catálogo simulado de documentos administrativos institucionales
DOCUMENTOS_CATALOGO = [
    {
        "id": 1,
        "codigo": "DOC-ADM-001",
        "titulo": "Manual de Procedimientos de Compras y Adquisiciones",
        "categoria": "Manuales",
        "version": "v2.4",
        "responsable": "Unidad de Abastecimiento",
        "fecha_actualizacion": "2026-10-15",
        "estado": "Vigente",
        "resumen": "Define el flujo estándar de solicitud, cotización, aprobación y recepción de compras administrativas."
    },
    {
        "id": 2,
        "codigo": "DOC-PRO-014",
        "titulo": "Procedimiento de Gestión y Control Documental Interno",
        "categoria": "Procedimientos",
        "version": "v3.1",
        "responsable": "Coordinación de Calidad",
        "fecha_actualizacion": "2026-11-02",
        "estado": "Vigente",
        "resumen": "Establece las reglas de codificación, control de versiones, distribución digital y retiro de documentos obsoletos."
    },
    {
        "id": 3,
        "codigo": "DOC-NOR-008",
        "titulo": "Normativa de Seguridad de la Información y Resguardo de Datos",
        "categoria": "Normativas",
        "version": "v1.9",
        "responsable": "Área de Seguridad TI",
        "fecha_actualizacion": "2026-09-28",
        "estado": "Vigente",
        "resumen": "Lineamientos sobre manejo de credenciales, clasificación de información confidencial y control de accesos."
    },
    {
        "id": 4,
        "codigo": "DOC-FOR-022",
        "titulo": "Formulario de Solicitud de Viáticos y Rendición de Gastos",
        "categoria": "Formularios",
        "version": "v4.0",
        "responsable": "Departamento de Finanzas",
        "fecha_actualizacion": "2026-11-18",
        "estado": "Vigente",
        "resumen": "Plantilla oficial para tramitar anticipos de viaje y rendir boletas o facturas dentro de los plazos establecidos."
    },
    {
        "id": 5,
        "codigo": "DOC-CIR-031",
        "titulo": "Circular sobre Uso del Portal Centralizado de Documentos",
        "categoria": "Circulares",
        "version": "v1.0",
        "responsable": "Jefatura Unidad Administrativa",
        "fecha_actualizacion": "2026-12-01",
        "estado": "Vigente",
        "resumen": "Instruye el reemplazo definitivo del envío de archivos por correo electrónico por la consulta en el catálogo web central."
    },
    {
        "id": 6,
        "codigo": "DOC-PRO-019",
        "titulo": "Procedimiento de Atención de Solicitudes y Mesa de Ayuda",
        "categoria": "Procedimientos",
        "version": "v2.0",
        "responsable": "Oficina de Partes y Soporte",
        "fecha_actualizacion": "2026-10-30",
        "estado": "Vigente",
        "resumen": "Estandariza los tiempos de respuesta (SLA) y escalamiento de requerimientos internos de la unidad."
    },
    {
        "id": 7,
        "codigo": "DOC-NOR-012",
        "titulo": "Política de Continuidad Operativa y Respaldo de Registros",
        "categoria": "Normativas",
        "version": "v1.5",
        "responsable": "Área de Infraestructura TI",
        "fecha_actualizacion": "2026-11-10",
        "estado": "Vigente",
        "resumen": "Define la frecuencia de copias de respaldo, ventanas de mantención y verificación de servicios críticos."
    }
]


@app.route("/health", methods=["GET"])
def health():
    """Endpoint de comprobación de salud del servicio API."""
    return jsonify({
        "status": "ok",
        "service": "catalogo-documentos-api",
        "version": "1.0.0",
        "environment": os.getenv("APP_ENV", "development"),
        "timestamp": datetime.now(timezone.utc).isoformat()
    }), 200


@app.route("/api/documentos", methods=["GET"])
def listar_documentos():
    """Entrega el catálogo simulado de documentos con filtro opcional por categoría o búsqueda."""
    categoria = request.args.get("categoria", "").strip().lower()
    busqueda = request.args.get("q", "").strip().lower()

    resultados = DOCUMENTOS_CATALOGO

    if categoria and categoria != "todas":
        resultados = [
            doc for doc in resultados
            if doc["categoria"].lower() == categoria
        ]

    if busqueda:
        resultados = [
            doc for doc in resultados
            if busqueda in doc["titulo"].lower()
            or busqueda in doc["codigo"].lower()
            or busqueda in doc["resumen"].lower()
        ]

    categorias_unicas = sorted({doc["categoria"] for doc in DOCUMENTOS_CATALOGO})

    return jsonify({
        "total": len(resultados),
        "categorias_disponibles": categorias_unicas,
        "documentos": resultados
    }), 200


@app.route("/api/categorias", methods=["GET"])
def listar_categorias():
    """Entrega el resumen de categorías disponibles y cantidad de documentos por categoría."""
    conteo = {}
    for doc in DOCUMENTOS_CATALOGO:
        cat = doc["categoria"]
        conteo[cat] = conteo.get(cat, 0) + 1

    return jsonify({
        "total_categorias": len(conteo),
        "categorias": [
            {"nombre": k, "cantidad": v} for k, v in sorted(conteo.items())
        ]
    }), 200


if __name__ == "__main__":
    port = int(os.getenv("API_PORT", "5000"))
    debug_mode = os.getenv("FLASK_DEBUG", "0") == "1"
    app.run(host="0.0.0.0", port=port, debug=debug_mode)
