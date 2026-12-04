# Imagen oficial y liviana, con versión fija (no se usa "latest")
FROM python:3.12-slim

# Evita archivos .pyc y buffer de salida para ver logs en tiempo real
ENV PYTHONDONTWRITEBYTECODE=1 PYTHONUNBUFFERED=1

WORKDIR /app

# Se copian primero los requisitos para aprovechar la caché de capas
COPY requirements.txt .
RUN pip install --no-cache-dir -r requirements.txt

COPY src/ ./src/

# Usuario sin privilegios (buena práctica DevSecOps)
RUN useradd --create-home appuser
USER appuser

# Puerto interno de la API (no se publica al equipo anfitrión)
EXPOSE 5000

# Gunicorn como servidor de aplicación en lugar del servidor de desarrollo
CMD ["gunicorn", "--bind", "0.0.0.0:5000", "--chdir", "src", "app:app"]
