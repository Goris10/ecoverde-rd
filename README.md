# EcoVerde RD 🌱

Sitio web sobre el **medio ambiente en la República Dominicana**, hecho con **Django**, HTML, CSS, Bootstrap 5 y JavaScript.
Proyecto final del curso de Django.

## Funcionalidades

| Requisito | Dónde está |
|---|---|
| Página principal (Home) | `/` · `core/templates/core/home.html` |
| Páginas de contenido | `/nosotros/`, `/consejos/` |
| Política de privacidad | `/privacidad/` |
| Contacto que envía correos + redes sociales (X, Instagram, Facebook, LinkedIn, GitHub) | `/contacto/` · vista `contacto` en `core/views.py` |
| Sección de noticias / artículos (desde la base de datos) | `/articulos/` y `/articulos/<slug>/` |
| Listado cargado desde la base de datos | `/especies/` (modelo `Especie`) |
| Editar el contenido desde el admin | `/admin/` → Artículos, Especies, Mensajes de contacto |
| Login con templates de Django que da acceso al admin | `/login/` · `core/templates/registration/login.html` |
| Header y footer comunes con `{% include %}` + `{% extends %}` | `core/templates/base.html`, `partials/header.html`, `partials/footer.html` |
| Ícono de la página (favicon), logo y frase | `core/static/core/img/favicon.svg`, `logo.svg` · “Cuidar hoy, respirar mañana” |
| Metadatos SEO (description, keywords, Open Graph) | `<head>` de `base.html` (cada página define los suyos) |
| Barra de navegación, carrusel, listas, imágenes responsivas | `base.html`, `home.html`, `consejos.html`, etc. |
| CSS propio en un archivo separado | `core/static/core/css/styles.css` |
| JavaScript propio en un archivo separado (alertas, modales, efectos) | `core/static/core/js/main.js` |
| Efectos hover (color, texto, fondo) | tarjetas, botones “Leer más”, tarjetas que giran, menú, footer |

## Cómo ejecutarlo

```bash
python -m venv .venv
# Windows:  .venv\Scripts\activate      Linux/Mac:  source .venv/bin/activate
python -m pip install -r requirements.txt
python manage.py migrate          # crea las tablas y carga los artículos y especies de ejemplo
python manage.py crear_admin      # crea el usuario administrador del equipo
python manage.py runserver
```

Abre http://127.0.0.1:8000/

### Usuario administrador (solo para desarrollo)

`python manage.py crear_admin` crea el usuario **admin** con la contraseña **EcoVerde2026**.
Para usar otros datos: `python manage.py crear_admin --usuario NOMBRE --password CLAVE --email CORREO`.

### Envío de correos

Sin configuración, los correos del formulario de contacto se **muestran en la consola** donde corre el servidor
(ideal para la exposición). Para enviarlos de verdad con Gmail, crea una *contraseña de aplicación* y define:

```bash
set EMAIL_HOST_USER=tucorreo@gmail.com
set EMAIL_HOST_PASSWORD=tu-contraseña-de-aplicación
set CONTACT_EMAIL=correo-que-recibe@gmail.com
```

(En PowerShell: `$env:EMAIL_HOST_USER="..."`.) Todos los mensajes además quedan guardados en el admin.

## Estructura

```
ecoverde/            configuración del proyecto (settings, urls)
core/
  models.py          Articulo, Especie, MensajeContacto
  views.py           vistas de cada página
  admin.py           configuración del panel de administración
  forms.py           formulario de contacto
  migrations/0002_*  datos iniciales (artículos y especies)
  management/commands/crear_admin.py
  templates/         base.html, partials/, core/, registration/login.html
  static/core/       css/styles.css, js/main.js, img/
herramientas/generar_imagenes.py   genera las ilustraciones SVG del sitio
core/static/core/img/fotos/         fotos reales (Wikimedia Commons, licencia libre) · autores en /creditos/
```

## Tecnologías

Python 3 · Django 5.1 · SQLite · HTML5 · CSS3 · Bootstrap 5.3 · Bootstrap Icons · JavaScript
