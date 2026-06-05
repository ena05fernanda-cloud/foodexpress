# 🍔 FoodExpress - Plataforma Web para Pedidos de Comida

FoodExpress es una moderna plataforma web desarrollada en Python con **Django**, estructurada en módulos independientes (apps) y diseñada bajo una estética premium, responsive y minimalista usando **Bootstrap 5** y **Vanilla CSS**.

Esta aplicación resuelve la necesidad de los restaurantes pequeños de contar con un menú digital interactivo y un sistema de control de comandas rápido y ágil.

---

## 🛠️ Requerimientos y Tecnologías Utilizadas

- **Core**: Python 3.14+ y Django 5.0.14
- **Base de Datos**: SQLite3 (Integrada)
- **Imagen**: Pillow (Para carga de imágenes)
- **Frontend**: HTML5, CSS3, JS (ES6), Bootstrap 5 y FontAwesome 6

---

## 📂 Estructura del Proyecto

El código fuente sigue rigurosamente la estructura modular propuesta:

```
foodexpress/
│
├── manage.py
├── requirements.txt
│
├── foodexpress/             # Configuración principal de Django
│   ├── settings.py
│   ├── urls.py
│   └── wsgi.py
│
├── apps/                    # Módulos y aplicaciones independientes
│   ├── usuarios/            # Registro, login, logout e historial de clientes
│   ├── productos/           # Catálogo del menú y gestión CRUD de platos
│   ├── pedidos/             # Procesamiento de checkout y control de estados
│   └── carrito/             # Manejo del carrito de compras en sesión
│
├── templates/               # Vistas HTML generales y por aplicación
├── static/                  # Hojas de estilo CSS personalizadas, scripts JS y recursos
└── db.sqlite3               # Base de datos local
```

---

## 🚀 Guía de Inicio Rápido

Sigue estos pasos para arrancar el servidor en tu máquina local:

### 1. Activar el Entorno Virtual
Abre una consola (PowerShell en Windows) en el directorio `foodexpress/` y ejecuta:
```powershell
.\venv\Scripts\activate
```

### 2. Ejecutar Servidor de Desarrollo
Corre el servidor local de Django con:
```powershell
python manage.py runserver
```

La aplicación estará disponible de inmediato en tu navegador en: [http://127.0.0.1:8000/](http://127.0.0.1:8000/)

---

## 🔑 Credenciales del Administrador

Hemos creado una cuenta de administrador para que puedas probar las funcionalidades de gestión CRUD de productos y pedidos inmediatamente:

- **Usuario**: `admin`
- **Contraseña**: `adminpass`

### Cómo probarlo:
1. Inicia sesión con la cuenta de administrador.
2. Verás habilitada la pestaña **Admin Panel** en la barra de navegación superior.
3. Desde allí podrás agregar, editar y eliminar platos del menú.
4. También podrás supervisar los pedidos entrantes y transicionar su estado (*Pendiente -> Preparando -> Despachar -> Entregado*).

---

## 🧪 Pruebas Unitarias Automatizadas

El sistema cuenta con pruebas unitarias para validar las funcionalidades clave. Ejecuta el suite de pruebas con:
```powershell
python manage.py test
```
