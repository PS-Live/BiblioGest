# BiblioGest
### Sistema de Gestión de Biblioteca

BiblioGest es una aplicación web desarrollada con Django, orientada a la gestión y organización de información bibliográfica. Permite administrar un catálogo de libros, organizarlos mediante categorías y facilitar la consulta de información por parte de los usuarios.

## 🌐 Acceso al proyecto

- **Aplicación web:** https://bibliogest-pzi6.onrender.com/
- **Repositorio GitHub:** https://github.com/PS-Live/BiblioGest

## ✨ Funcionalidades

- Administración del catálogo bibliográfico.
- Registro, modificación y eliminación de libros.
- Organización de libros mediante categorías.
- Búsqueda y filtrado de información bibliográfica.
- Visualización de detalles de los libros.
- Gestión de cuentas y autenticación de usuarios.
- Control de permisos de acceso.
- Almacenamiento de portadas mediante Cloudinary.

## 🛠️ Tecnologías utilizadas

| Tecnología | Utilización |
|---|---|
| Python | Lenguaje de programación |
| Django 5.2.18 | Framework web |
| SQLite | Base de datos local |
| PostgreSQL | Base de datos de producción |
| Cloudinary | Almacenamiento de imágenes |
| WhiteNoise | Gestión de archivos estáticos |
| Gunicorn | Servidor WSGI |
| Render | Plataforma de despliegue |
| Git y GitHub | Control de versiones |

## 📁 Estructura del proyecto

```text
BiblioGest/
├── catalogo/
│   ├── migrations/
│   ├── static/
│   ├── templates/
│   ├── admin.py
│   ├── forms.py
│   ├── models.py
│   ├── tests.py
│   ├── urls.py
│   ├── validators.py
│   └── views.py
├── config/
├── cuentas/
├── db/
│   ├── generar_respaldo.py
│   └── script.sql
├── docs/
│   ├── arquitectura.md
│   ├── base-de-datos.md
│   └── instalacion-desarrollo.md
├── .gitignore
├── build.sh
├── datos_bibliogest.json
├── manage.py
├── requirements.txt
└── README.md
```

## ⚙️ Instalación local

### 1. Clonar el repositorio

```bash
git clone https://github.com/PS-Live/BiblioGest.git
cd BiblioGest
```

### 2. Crear el entorno virtual

```powershell
python -m venv .venv
```

### 3. Activar el entorno virtual

```powershell
.\.venv\Scripts\Activate.ps1
```

### 4. Instalar las dependencias

```bash
pip install -r requirements.txt
```

### 5. Aplicar migraciones

```bash
python manage.py migrate
```

### 6. Crear un administrador

```bash
python manage.py createsuperuser
```

### 7. Ejecutar el servidor

```bash
python manage.py runserver
```

La aplicación estará disponible en:

http://127.0.0.1:8000/

## 🧪 Pruebas automatizadas

El proyecto incorpora pruebas automatizadas dentro de `catalogo/tests.py`.

Para ejecutarlas:

```bash
python manage.py test catalogo
```

## 🗄️ Base de datos y respaldos

BiblioGest utiliza SQLite para el desarrollo local y PostgreSQL en producción.

El proyecto incluye:

- `db/script.sql`: esquema estructural de SQLite sin registros de usuarios.
- `db/generar_respaldo.py`: script para regenerar el esquema SQL local.
- `datos_bibliogest.json`: respaldo de datos bibliográficos.

El archivo SQL local no corresponde a una exportación de PostgreSQL de producción.

## 📚 Documentación adicional

La carpeta `docs/` contiene documentación complementaria:

- `arquitectura.md`: descripción de la arquitectura y componentes del sistema.
- `base-de-datos.md`: información sobre modelos, motores de base de datos y respaldos.
- `instalacion-desarrollo.md`: instrucciones para preparar el entorno local.

## 🚀 Despliegue

BiblioGest se encuentra desplegado en Render:

https://bibliogest-pzi6.onrender.com/

La configuración de producción utiliza variables de entorno para los servicios externos y la conexión a la base de datos.

## 🔐 Seguridad

- No publicar contraseñas ni claves secretas.
- No subir archivos `.env` con credenciales.
- No compartir respaldos que contengan información personal.
- Mantener las dependencias y configuraciones actualizadas.

## 👨‍💻 Proyecto académico

**BiblioGest — Sistema de Gestión de Biblioteca**

Repositorio mantenido por **PS-Live**.

---

*Proyecto desarrollado como aplicación web de gestión bibliotecaria.*