# Imagen oficial de Nginx basada en Alpine
FROM nginx:1.27-alpine

# Configuración del proxy hacia el servicio "api" y archivos estáticos
COPY src/nginx.conf /etc/nginx/conf.d/default.conf
COPY src/index.html /usr/share/nginx/html/index.html

EXPOSE 80
