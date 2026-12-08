# Imagen base liviana y oficial de Python
FROM python:3.11-slim

# Evita archivos .pyc y habilita logs en tiempo real en stdout
ENV PYTHONDONTWRITEBYTECODE=1 \
    PYTHONUNBUFFERED=1

WORKDIR /app

# Crear usuario no privilegiado por buenas prácticas de seguridad DevSecOps
RUN useradd --create-home --shell /bin/bash appuser

# Instalar dependencias primero para aprovechar la caché de capas de Docker
COPY requirements.txt .
RUN pip install --no-cache-dir -r requirements.txt

# Copiar código fuente de la API y preparar carpeta de logs
COPY src/ ./src/
RUN mkdir -p /app/logs && chown -R appuser:appuser /app

USER appuser

# Puerto interno de la API (NO se expone directamente al host en compose.yaml)
EXPOSE 5000

# Comando de inicio en producción controlada con Gunicorn
CMD ["gunicorn", "--pythonpath", "/app/src", "--bind", "0.0.0.0:5000", "--workers", "2", "--access-logfile", "-", "app:app"]
