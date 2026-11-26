# Proyecto Django — Sistemas Distribuidos en la Nube 
Proyecto web desarrollado con **Django** que organiza distintas aplicaciones (`catalogos`, `general`, `inscripcion`, `proyecto`, `tutorias`, `usuarios`) y utiliza plantillas heredadas (`base.html` / SB Admin) junto con archivos estáticos y el **ORM de Django** para gestionar los datos desde las vistas, formularios y plantillas.

---

## 📁 Estructura del proyecto

```text
Homework/
├── Homework/                 # Configuración principal (settings.py, urls.py, wsgi.py)
├── catalogos/                # Modelos (carrera, plan), formularios, vistas y plantillas CRUD
├── general/                  # Vistas y recursos generales
├── inscripcion/              # Módulo de inscripciones
├── proyecto/                 # Módulo del proyecto personal / Tailwind
├── tutorias/                 # Módulo de tutorías
├── usuarios/                 # Gestión y autenticación de usuarios
├── static/                   # Archivos estáticos (CSS, JS, imágenes, SB Admin)
├── templates/                # Plantillas HTML globales (base.html)
├── manage.py                 # Utilidad de línea de comandos de Django
├── requirements.txt          # Dependencias del proyecto
└── .gitignore                # Archivos y carpetas excluidos del control de versiones
```

---

## ⚠️ Archivos ignorados en Git (`.gitignore`)

Por buenas prácticas y para evitar conflictos con archivos locales o binarios, no se suben al repositorio:

- **Entorno virtual:** `venv/`
- **Caché de Python:** `__pycache__/`, `*.pyc`
- **Bases de datos locales:** `db.sqlite3`, `dbsdycn.sqlite3`, `*.sqlite3`
- **Variables de entorno y logs:** `.env`, `*.log`
- **Archivos multimedia / estáticos recolectados:** `media/`, `staticfiles/`

Por ello, **ninguna base de datos viene precreada al clonar el repositorio** y debe generarse localmente siguiendo los pasos de instalación.

---

## 🚀 Instalación y creación de la base de datos desde cero

### 1. Clonar el repositorio y ubicarse en la carpeta del proyecto
```bash
git clone https://github.com/bradoooon/SistemasDsitribuidos
cd Homework
```
*(Asegúrate de posicionarte en la carpeta donde se encuentra el archivo `manage.py`.)*

### 2. Crear y activar el entorno virtual
En **Windows (PowerShell)**:
```powershell
python -m venv venv
.\venv\Scripts\Activate.ps1
```

En **Linux / macOS**:
```bash
python3 -m venv venv
source venv/bin/activate
```

### 3. Instalar dependencias
```bash
pip install --upgrade pip
pip install -r requirements.txt
```
> **Nota para colaboradores:** Si se agregan nuevas librerías al proyecto, actualiza el archivo de dependencias ejecutando `pip freeze > requirements.txt` con el entorno virtual activo.

### 4. Configurar la base de datos y variables de entorno
Revisa la sección `DATABASES` en `Homework/settings.py` (o tu archivo `.env`, si aplica) antes de ejecutar las migraciones:
- **SQLite (por defecto en desarrollo):** Django creará automáticamente el archivo `.sqlite3` indicado en `NAME` (por ejemplo, `db.sqlite3` o `dbsdycn.sqlite3`).
- **PostgreSQL:** Asegúrate de tener instalado el adaptador (`psycopg2` o `psycopg2-binary`), creada la base de datos y el usuario en minúsculas en PostgreSQL, y configuradas las credenciales (`ENGINE`, `NAME`, `USER`, `PASSWORD`, `HOST`, `PORT`).

### 5. Crear y aplicar migraciones (generar tablas desde los modelos)
Con el entorno virtual activado y dentro de la carpeta donde está `manage.py`:
```bash
# 1. Detectar los modelos definidos en models.py y generar archivos de migración
python manage.py makemigrations

# 2. Crear físicamente las tablas en la base de datos configurada
python manage.py migrate
```

### 6. Crear un superusuario (para acceder al panel `/admin/`)
```bash
python manage.py createsuperuser
```

### 7. Ejecutar el servidor de desarrollo
```bash
python manage.py runserver
```
Accede desde tu navegador a:
- **Aplicación principal:** `http://127.0.0.1:8000/`
- **Panel de administración:** `http://127.0.0.1:8000/admin/`

---

## 🧱 Modelos, ORM y plantillas

- **Modelos (`models.py`):** Definen las entidades y relaciones de la base de datos mediante el ORM de Django. Por ejemplo, en `catalogos/models.py` se definen los modelos `carrera` y `plan` vinculados mediante `ForeignKey(..., on_delete=models.CASCADE)`.
- **Operaciones con el ORM (`views.py` y `forms.py`):** Las vistas y formularios (`ModelForm`, como `CarreraForm`) permiten listar, crear, editar y eliminar registros sin escribir consultas SQL manuales, enviando los datos al contexto de las plantillas.
- **Plantillas y estáticos (`templates/` y `static/`):**
  - Se utiliza herencia de plantillas mediante `{% extends 'base.html' %}` y bloques dinámicos (`{% block contenido %}`, `{% block encabezado %}`, `{% block titulo %}`).
  - Los datos enviados por el ORM se renderizan en HTML con etiquetas de plantilla (`{{ ... }}`, `{% for ... %}`, `{% csrf_token %}`).
  - Los estilos, scripts e imágenes locales se cargan con `{% load static %}` y `{% static '...' %}`.

---

## 🔄 Flujo recomendado de trabajo en Git

1. Mantener `main` actualizada antes de iniciar cambios:
   ```bash
   git checkout main
   git pull origin main
   ```
2. Crear una rama independiente para nuevas tareas o módulos:
   ```bash
   git checkout -b nombre-de-tu-rama
   ```
3. Verificar con `git status` que no se estén rastreando archivos locales (`*.sqlite3`, `venv/`, `.env`) antes de realizar `git commit` y `git push`.
