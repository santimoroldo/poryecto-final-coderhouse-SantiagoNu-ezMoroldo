# Proyecto Final Python - Coderhouse

Este proyecto es un Blog completo desarrollado con Django como entrega final para el curso de Python en Coderhouse.

## Funcionalidades principales (CRUD + Usuarios):
- **Catálogo de Posts:** Visualización de todos los artículos publicados.
- **Detalle de Posts:** Lectura de artículos individuales con soporte para imágenes y texto enriquecido (CKEditor).
- **Sistema de Usuarios:** - Registro de usuarios nuevos (Sign Up).
  - Inicio y cierre de sesión (Login/Logout).
  - Panel de Perfil de usuario con Avatar, descripción y enlace web.
- **Gestión de Contenido:** Los usuarios logueados pueden Crear, Editar y Eliminar sus propios posts desde la interfaz web.
- **Página Acerca de Mí:** Una sección con información personal del autor.

## Cómo probar este proyecto:

1. Clonar el repositorio.
2. Crear un entorno virtual y activarlo:
   `python -m venv env`
   `env\Scripts\activate`
3. Instalar las dependencias (Django, Pillow, CKEditor):
   `pip install django pillow django-ckeditor`
4. Aplicar las migraciones de la base de datos:
   `python manage.py makemigrations`
   `python manage.py migrate`
5. Crear un superusuario para acceder al panel de administración:
   `python manage.py createsuperuser`
6. Iniciar el servidor de desarrollo:
   `python manage.py runserver`
7. Ingresar a `http://127.0.0.1:8000/pages/` desde el navegador.
8. Link del video en el drive : https://drive.google.com/drive/folders/1n3KG_hyvfk8nMEWpjhYFkUMTk-pscqQx?usp=drive_link
---
*Desarrollado con mucha dedicación, mate y algo de heavy metal de fondo.* 🤘
