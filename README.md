# 📚 Proyecto Final Django - Blog de Literatura

## 🧾 Descripción

Aplicación web tipo blog desarrollada en Django que permite a los usuarios registrarse, iniciar sesión, crear, editar y eliminar contenido, así como interactuar mediante mensajería interna.

El proyecto cumple con los requisitos solicitados incluyendo autenticación, perfiles, CRUD completo, mensajería y panel de administración.

---

## 🎥 Video demostración

👉 [Ver video del proyecto](https://www.youtube.com/watch?v=xjgOzA5f7Hg)

---

## 🚀 Funcionalidades

* Registro de usuarios
* Inicio y cierre de sesión
* Perfil de usuario editable (incluye avatar y datos personales)
* CRUD completo de páginas (crear, leer, editar y eliminar)
* Visualización de detalle de cada página
* Mensaje automático cuando no hay páginas creadas
* Mensajería interna entre usuarios
* Panel de administración de Django
* Vista "Acerca de mí"
* Navegación mediante navbar

---

## 🛠️ Tecnologías utilizadas

* Python
* Django
* HTML
* CSS
* CKEditor (texto enriquecido)

---

## ▶️ Cómo ejecutar el proyecto

```bash
git clone <tu-repo>
cd proyecto
pip install -r requirements.txt
python manage.py migrate
python manage.py runserver
```

Luego abrir en el navegador:

http://127.0.0.1:8000/

---

## 🔐 Acceso a administración

Para acceder al panel de administración:

http://127.0.0.1:8000/admin/

(Se requiere crear un superusuario con:)

```bash
python manage.py createsuperuser
```

---

## 📁 Estructura destacada

* App de páginas (modelo principal del blog)
* App de cuentas (registro, login, perfil)
* App de mensajería
* Templates con herencia (`base.html`)
* Archivos estáticos (CSS)

---

## 👩‍💻 Autora

Marysol Gonzalez
