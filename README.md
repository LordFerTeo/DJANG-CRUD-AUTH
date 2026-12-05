# Django CRUD Auth - Taller: Ejercicio 81

Aplicación web full-stack de gestión de tareas desarrollada en **Django (Python)** siguiendo la arquitectura **MVT (Modelo - Vista - Template)**, con autenticación de usuarios, protección de rutas, operaciones CRUD completas sobre base de datos relacional y despliegue en producción.

## Enlace en vivo
- **Producción (Render + PostgreSQL):** https://djang-crud-auth-gsca.onrender.com

## Funcionalidades implementadas
- **Autenticación y sesiones:** Registro (`signup/`), inicio de sesión (`signin/`), cierre de sesión (`logout/`) y validación de integridad (`IntegrityError`) para usuarios duplicados.
- **CRUD completo de tareas:** Creación, listado de tareas pendientes y completadas, actualización, marcado como completada (`timezone.now()`) y eliminación.
- **Seguridad y control de acceso:** Protección de vistas privadas con `@login_required`, protección CSRF y aislamiento de datos por usuario (`user=request.user`).
- **Valor agregado:**
  - **Dashboard estadístico (`/dashboard/`):** Indicadores KPI y gráficas interactivas con Chart.js.
  - **Búsqueda y filtrado ORM:** Consulta por título/descripción (`Q` objects) y filtro de tareas importantes.
  - **Panel administrativo personalizado (`/admin/`):** Columnas, buscador, filtros laterales y campo `created` de solo lectura.
  - **Despliegue en la nube:** Configuración con Gunicorn, WhiteNoise y migración a **PostgreSQL** en Render.com.

## Ejecución local (Windows)
```powershell
py -m venv venv
.\venv\Scripts\Activate.ps1
python -m pip install -r requirements.txt
python manage.py migrate
python manage.py createsuperuser
python manage.py runserver
```
