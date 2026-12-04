# Catálogo de documentos de consulta — Proyecto DevOps (Tarea Unidad 2, Set A.)

Solución web local para una unidad administrativa: un **frontend (Nginx)** muestra un catálogo
simulado de documentos y su categoría, y una **API (Python Flask)** entrega los datos y el estado
del servicio. Se ejecuta con Docker Compose, se versiona en GitHub y se valida con GitHub Actions.

## Arquitectura

```
Navegador → frontend (Nginx, 8080:80) → api (Flask, puerto interno 5000)
                       red_catalogo (red Docker propia)
```

- Solo el frontend se publica en el equipo (`http://localhost:8080`).
- La API **no** se expone al anfitrión; el frontend la consulta como `http://api:5000`.

## Estructura

```
s6-proyecto-devops/
├── frontend/ (src/, Dockerfile)
├── api/ (src/, tests/, requirements.txt, Dockerfile)
├── config/
├── .github/workflows/ci-pipeline.yml
├── compose.yaml
├── .env.example
├── .gitignore
├── README.md
└── evidencias/
```

## Requisitos

Git, Docker Desktop con Docker Compose, navegador y (opcional) Python 3.12 para pruebas locales.

## Instalación y configuración

```bash
git clone https://github.com/manuelpc44-prog/s6-proyecto-devops
cd s6-proyecto-devops
cp .env.example .env        # En PowerShell: Copy-Item .env.example .env
```

El archivo `.env` es local y está excluido por `.gitignore`. `.env.example` solo contiene valores ficticios.

## Ejecución

```bash
docker compose config            # valida la configuración
docker compose up -d --build     # construye e inicia los servicios
docker compose ps                # estado y healthchecks
```

Abrir `http://localhost:8080`.

## Pruebas y verificación

```bash
curl http://localhost:8080/health
curl http://localhost:8080/api/documentos
curl "http://localhost:8080/api/documentos?categoria=Circulares"
docker compose logs api frontend
```

Pruebas unitarias (opcional, sin Docker):

```bash
pip install -r api/requirements.txt
pytest api/tests -v
```

## Detener el entorno

```bash
docker compose down
```

## Seguridad: credenciales y datos sensibles

- No hay credenciales en el repositorio: las variables se leen desde `.env`.
- `.env.example` documenta las variables con valores ficticios.
- `.gitignore` excluye `.env`, registros y archivos temporales.
- Imágenes con versión fija y la API se ejecuta con un usuario sin privilegios.
- Opcional: escaneo de imagen con Trivy en el pipeline.

## Pipeline (GitHub Actions)

`.github/workflows/ci-pipeline.yml` se activa con push y pull_request hacia `main`:
validación de Compose → pruebas de la API → build y pruebas de humo (`/health`,
`/api/documentos`) → escaneo opcional → deploy simulado (solo muestra los comandos).
