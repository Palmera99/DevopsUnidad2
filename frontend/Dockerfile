# Imagen base liviana oficial de Nginx sobre Alpine Linux
FROM nginx:alpine

# Copiar los archivos estáticos de la interfaz web al directorio raíz de Nginx
COPY src/ /usr/share/nginx/html/

# Puerto interno del servidor web (mapeado a 8080:80 en compose.yaml)
EXPOSE 80

# Nginx se ejecuta en primer plano para el ciclo de vida del contenedor
CMD ["nginx", "-g", "daemon off;"]
