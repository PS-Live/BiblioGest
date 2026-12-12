# Documentación de la Base de Datos — BiblioGest

## 1. Introducción

BiblioGest utiliza una base de datos relacional para almacenar y administrar la información necesaria para el funcionamiento del sistema de gestión bibliotecaria.

La aplicación utiliza SQLite durante el desarrollo local y PostgreSQL en el entorno de producción desplegado en Render.

## 2. Sistemas de gestión de bases de datos

| Entorno | Motor |
|---|---|
| Desarrollo local | SQLite |
| Producción | PostgreSQL |

La configuración de Django determina el motor utilizado según el entorno de ejecución.

## 3. Modelos principales

La aplicación `catalogo` contiene los modelos principales:

- **Libro:** representa los registros bibliográficos administrados por el sistema.
- **Categoria:** permite organizar y clasificar los libros del catálogo.

La definición de campos, restricciones y relaciones se encuentra en `catalogo/models.py`.

Django utiliza su sistema de migraciones para mantener sincronizada la estructura de la base de datos con los modelos.

## 4. Migraciones

Las migraciones permiten crear y modificar la estructura de las tablas de la base de datos.

Comandos principales:

Consultar las migraciones:

```bash
python manage.py showmigrations
```

Generar nuevas migraciones:

```bash
python manage.py makemigrations
```

Aplicar migraciones:

```bash
python manage.py migrate
```

## 5. Respaldo de la base de datos

El proyecto incorpora los siguientes archivos relacionados con el respaldo:

- `db/script.sql`: contiene el esquema estructural de la base de datos SQLite local, sin registros de usuarios.
- `db/generar_respaldo.py`: permite generar nuevamente el esquema SQL desde la base de datos local.
- `datos_bibliogest.json`: contiene un respaldo de datos bibliográficos.

**Importante:** el archivo `script.sql` corresponde a SQLite. No representa una exportación de la base de datos PostgreSQL de producción.

## 6. Consideraciones de seguridad

- No publicar contraseñas ni claves secretas.
- No incluir credenciales de servicios externos.
- Evitar publicar respaldos con información personal de usuarios.
- Mantener las variables sensibles fuera del repositorio.
- Realizar respaldos antes de efectuar modificaciones importantes.

## 7. Ubicación de los archivos

La documentación y los respaldos relacionados con la base de datos se encuentran organizados dentro de la carpeta `db/` y este documento dentro de `docs/`.