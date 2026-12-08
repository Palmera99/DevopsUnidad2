# Portal Centralizado de Documentos Administrativos — Proyecto DevOps (Unidad 2 / Semana 6)

Solución web local multicomponente construida bajo prácticas **DevOps** para centralizar la consulta de documentos administrativos de una unidad organizacional, evitando versiones desactualizadas enviadas por correo electrónico o carpetas compartidas.

## 1. Arquitectura de la solución

```text
Navegador (http://localhost:8080)
        │
        ▼  [Puerto expuesto 8080:80]
┌──────────────────────────────┐
│   frontend (nginx:alpine)    │  Proxy inverso (/api/ y /health)
└──────────────┬───────────────┘
               │  Red privada Docker: catalogo-net (DNS interno: "api")
               ▼  [Puerto interno 5000 - NO expuesto al host]
┌──────────────────────────────┐
│     api (python:3.11-slim)   │  Flask + Gunicorn (/health, /api/documentos)
└──────────────────────────────┘
```

| Servicio | Imagen Base | Puerto | Responsabilidad |
| :--- | :--- | :--- | :--- |
| `frontend` | `nginx:alpine` | `8080:80` (expuesto al host) | Sirve la interfaz web y enruta peticiones hacia `http://api:5000` mediante proxy inverso. |
| `api` | `python:3.11-slim` | `5000` (solo red interna) | Expone el catálogo simulado (`/api/documentos`, `/api/categorias`) y el estado (`/health`). |

## 2. Requisitos previos

- **Git** instalado y configurado.
- **Docker Desktop** con **Docker Compose v2** habilitado.
- Navegador web moderno (Chrome, Edge o Firefox).

## 3. Instalación y configuración desde cero

1. **Clonar el repositorio:**
   ```bash
   git clone https://github.com/Palmera99/DevopsUnidad2.git
   cd DevopsUnidad2
   ```

2. **Configurar variables de entorno locales (sin versionar secretos):**
   ```bash
   # PowerShell (Windows)
   Copy-Item .env.example .env

   # Linux / macOS / Git Bash
   cp .env.example .env
   ```

3. **Validar la definición declarativa de Docker Compose:**
   ```bash
   docker compose config
   ```

## 4. Ejecución y verificación local

1. **Construir e iniciar los contenedores en segundo plano:**
   ```bash
   docker compose up -d --build
   ```

2. **Comprobar estado y healthchecks de ambos servicios:**
   ```bash
   docker compose ps
   ```
   Ambos contenedores (`catalogo-api` y `catalogo-frontend`) deben aparecer en estado `Up (healthy)`.

3. **Probar los servicios en navegador y terminal:**
   - Interfaz web: abrir `http://localhost:8080` en el navegador.
   - Estado del servicio vía proxy interno:
     ```bash
     curl http://localhost:8080/health
     ```
   - Catálogo de documentos vía proxy interno:
     ```bash
     curl http://localhost:8080/api/documentos
     ```

4. **Revisar registros (logs) de ambos contenedores:**
   ```bash
   docker compose logs -f
   ```

5. **Detener el entorno de manera ordenada:**
   ```bash
   docker compose down
   ```

## 5. Integración continua (GitHub Actions)

El workflow definido en `.github/workflows/ci-pipeline.yml` se dispara automáticamente con `push` y `pull_request` hacia `main` y ejecuta:
1. Validación declarativa de `compose.yaml` (`docker compose config -q`).
2. Pruebas unitarias en Python (`pytest`) sobre `/health` y `/api/documentos`.
3. Construcción de contenedores y pruebas de integración en vivo contra `http://localhost:8080`.
4. Escaneo complementario DevSecOps de vulnerabilidades de imágenes con **Trivy**.
5. Despliegue controlado simulado (sin publicación en servidores externos).

## 6. Seguridad y buenas prácticas aplicadas

- El archivo `.env` real está excluido en `.gitignore`; solo se versiona `.env.example` con valores ficticios.
- La API (`catalogo-api`) corre bajo un usuario no privilegiado (`appuser`) y **no expone su puerto 5000** al equipo anfitrión.
- La comunicación entre contenedores utiliza exclusivamente el nombre de servicio `api` dentro de la red privada `catalogo-net`.
- Escaneo automatizado de imágenes Docker con Trivy en el pipeline CI.

---
**Autor:** Héctor Díaz Bravo — Ingeniería en Informática (IACC 2026)
