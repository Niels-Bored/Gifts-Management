# 🎁 Sistema de Control de Regalos

Sistema web desarrollado en Django para gestionar y controlar el presupuesto de regalos por persona, asegurando que no se exceda el límite de gasto establecido.

## 📋 Características

- ✅ Gestión de personas con límites de gasto personalizados
- ✅ Asignación de múltiples regalos por persona
- ✅ Validación automática de presupuesto (previene exceder el límite)
- ✅ URLs de compra para cada regalo
- ✅ Visualización de totales globales en tiempo real
- ✅ Filtros por persona en la lista de regalos
- ✅ Cálculo automático de presupuesto gastado y disponible

## 🛠️ Tecnologías

- Python 3.8+
- Django 4.x+
- SQLite (por defecto, configurable a otras BD)

## 📦 Instalación

### 1. Clonar el repositorio

```bash
git clone https://github.com/tu-usuario/sistema-control-regalos.git
cd sistema-control-regalos
```

### 2. Crear entorno virtual

**En Windows:**
```bash
python -m venv venv
venv\Scripts\activate
```

**En macOS/Linux:**
```bash
python3 -m venv venv
source venv/bin/activate
```

### 3. Instalar dependencias

```bash
pip install django
```

### 4. Crear el proyecto Django

```bash
django-admin startproject gift_project .
python manage.py startapp gifts
```

### 5. Crear migraciones y aplicarlas

```bash
python manage.py makemigrations
python manage.py migrate
```

### 6. Crear superusuario

```bash
python manage.py createsuperuser
```

Proporciona:
- Username (nombre de usuario)
- Email (opcional)
- Password (contraseña)

### 7. Ejecutar el servidor

```bash
python manage.py runserver
```

El servidor estará disponible en: `http://127.0.0.1:8000`

### 10. Acceder al panel de administración

Navega a: `http://127.0.0.1:8000/admin`

Inicia sesión con las credenciales del superusuario que creaste.

## 📖 Uso

### Crear una Persona

1. En el admin, ve a **Personas** → **Agregar Persona**
2. Ingresa el nombre y el límite de gasto
3. Haz clic en **Guardar**

### Asignar Regalos a una Persona

**Opción 1: Desde la edición de persona**
1. Edita una persona existente
2. En la parte inferior verás el inline de "Regalos"
3. Agrega uno o más regalos con nombre, precio y URL (opcional)
4. Guarda

**Opción 2: Desde la sección de regalos**
1. Ve a **Regalos** → **Agregar Regalo**
2. Completa nombre, precio, URL y selecciona la persona
3. Guarda

### Validación de Presupuesto

El sistema **automáticamente valida** que:
- La suma de regalos no exceda el límite de gasto de la persona
- Si intentas agregar un regalo que excede el presupuesto, verás un mensaje de error indicando cuánto presupuesto queda disponible

### Ver Totales Globales

En las listas de **Personas** y **Regalos**, verás columnas con el emoji 🌍 que muestran:
- **🌍 PRESUPUESTO TOTAL**: Suma de todos los límites asignados
- **🌍 GASTADO TOTAL**: Suma del precio de todos los regalos
- **🌍 DISPONIBLE**: Presupuesto restante global

Los totales aparecen en la primera fila de cada tabla.

### Filtrar Regalos por Persona

1. Ve a la lista de **Regalos**
2. Usa el filtro lateral "Persona" para ver regalos de una persona específica

## 🗂️ Estructura del Proyecto

```
gift_project/
│
├── gift_project/
│   ├── __init__.py
│   ├── settings.py
│   ├── urls.py
│   └── wsgi.py
│
├── gifts/
│   ├── migrations/
│   ├── __init__.py
│   ├── admin.py          # Configuración del admin
│   ├── models.py         # Modelos Person y Gift
│   ├── apps.py
│   ├── tests.py
│   └── views.py
│
├── manage.py
└── db.sqlite3            # Base de datos (se crea automáticamente)
```

## 📊 Modelos

### Person (Persona)
- `name` (CharField): Nombre de la persona
- `expense_limit` (DecimalField): Límite de gasto asignado

**Métodos:**
- `total_spent()`: Calcula el total gastado en regalos
- `remaining_budget()`: Calcula el presupuesto restante

### Gift (Regalo)
- `name` (CharField): Nombre del regalo
- `price` (DecimalField): Precio del regalo
- `url` (URLField): URL del sitio de compra (opcional)
- `person` (ForeignKey): Persona a quien se le dará el regalo

**Validación:**
- `clean()`: Valida que el total de regalos no exceda el límite de la persona

## 🔧 Personalización

### Cambiar la moneda

Actualmente el sistema muestra los valores con el símbolo `$`. Para cambiar esto, edita los métodos en `admin.py` que formatean los precios:

```python
# Busca líneas como:
return f"${total:.2f}"

# Y cámbialo a tu moneda, por ejemplo:
return f"€{total:.2f}"  # Para euros
return f"£{total:.2f}"  # Para libras
```

### Usar otra base de datos

Por defecto, Django usa SQLite. Para usar PostgreSQL, MySQL u otra:

1. Instala el driver correspondiente:
```bash
pip install psycopg2-binary  # Para PostgreSQL
pip install mysqlclient       # Para MySQL
```

2. Edita `settings.py`:
```python
DATABASES = {
    'default': {
        'ENGINE': 'django.db.backends.postgresql',
        'NAME': 'nombre_bd',
        'USER': 'usuario',
        'PASSWORD': 'contraseña',
        'HOST': 'localhost',
        'PORT': '5432',
    }
}
```

## 📝 Licencia

Este proyecto está bajo la Licencia MIT.

## 👥 Contribuciones

Las contribuciones son bienvenidas. Por favor:

1. Haz fork del proyecto
2. Crea una rama para tu feature (`git checkout -b feature/AmazingFeature`)
3. Commit tus cambios (`git commit -m 'Add some AmazingFeature'`)
4. Push a la rama (`git push origin feature/AmazingFeature`)
5. Abre un Pull Request