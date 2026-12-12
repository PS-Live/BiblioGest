# Arquitectura de BiblioGest

## 1. Descripción general

BiblioGest es una aplicación web de gestión bibliotecaria desarrollada con Django. Su propósito es facilitar la administración y consulta de un catálogo bibliográfico.

## 2. Estructura principal

El proyecto se organiza en las siguientes aplicaciones:

- **catalogo:** administra libros, categorías, formularios, validaciones, vistas y pruebas.
- **cuentas:** contiene funcionalidades relacionadas con las cuentas de usuario.
- **config:** centraliza la configuración general del proyecto Django.

## 3. Tecnologías

- Python
- Django
- SQLite para desarrollo local.
- PostgreSQL para producción.
- Cloudinary para almacenamiento de imágenes.
- WhiteNoise para archivos estáticos.
- Gunicorn para servir la aplicación.
- Render para el despliegue.

## 4. Arquitectura de funcionamiento

La aplicación sigue el patrón MTV de Django:

- **Modelos:** representan las entidades y los datos.
- **Vistas:** procesan las solicitudes y coordinan la lógica.
- **Plantillas:** presentan la información al usuario.
- **URLs:** relacionan las rutas con las vistas correspondientes.
- **Formularios y validadores:** gestionan y verifican los datos ingresados.

## 5. Despliegue

La aplicación se encuentra publicada en Render. La configuración de producción utiliza PostgreSQL y Cloudinary mediante las correspondientes variables de entorno.

## 6. Repositorio

https://github.com/PS-Live/BiblioGest
