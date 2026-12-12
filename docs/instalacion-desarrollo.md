# Manual de Instalación y Configuración — BiblioGest

## 1. Introducción

Este documento describe el procedimiento para preparar un entorno local de desarrollo de BiblioGest, aplicación web desarrollada con Django.

## 2. Requisitos previos

Para ejecutar el proyecto se requiere:

- Python.
- Git.
- Visual Studio Code u otro editor de código.
- Terminal PowerShell o equivalente.
- Acceso a Internet para instalar las dependencias.

## 3. Obtener el código fuente

Clonar el repositorio oficial:

```bash
git clone https://github.com/PS-Live/BiblioGest.git
```

Ingresar al directorio:

```bash
cd BiblioGest
```

## 4. Crear el entorno virtual

En Windows PowerShell:

```powershell
python -m venv .venv
```

Activar el entorno virtual:

```powershell
.\.venv\Scripts\Activate.ps1
```

Al activarse correctamente, la terminal mostrará el indicador `(.venv)`.

## 5. Instalar dependencias

Con el entorno virtual activo, ejecutar:

```bash
pip install -r requirements.txt
```

Este procedimiento instala las dependencias definidas por el proyecto.

## 6. Aplicar migraciones

Ejecutar:

```bash
python manage.py migrate
```

Este comando prepara la estructura de la base de datos local.

Para consultar el estado de las migraciones:

```bash
python manage.py showmigrations
```

## 7. Crear un usuario administrador

Para acceder al panel administrativo de Django:

```bash
python manage.py createsuperuser
```

Seguir las instrucciones de la terminal para configurar las credenciales.

## 8. Ejecutar el servidor local

Iniciar el servidor de desarrollo:

```bash
python manage.py runserver
```

La aplicación estará disponible en:

http://127.0.0.1:8000/

## 9. Ejecutar pruebas automatizadas

Para ejecutar las pruebas de la aplicación de catálogo:

```bash
python manage.py test catalogo
```

Django mostrará los resultados de las pruebas ejecutadas.

## 10. Configuración de servicios externos

En producción, BiblioGest utiliza PostgreSQL, Cloudinary y servicios de alojamiento de Render.

Para configurar estos servicios se deben proporcionar las variables de entorno correspondientes, de acuerdo con la configuración del proyecto.

Las credenciales y claves privadas no deben incluirse directamente en el código fuente ni publicarse en GitHub.

## 11. Despliegue

La versión publicada de BiblioGest se encuentra disponible en:

https://bibliogest-pzi6.onrender.com/

Repositorio oficial:

https://github.com/PS-Live/BiblioGest

## 12. Consideraciones finales

Se recomienda mantener actualizadas las dependencias, verificar las migraciones antes de desplegar cambios y conservar respaldos de la información antes de realizar modificaciones importantes.