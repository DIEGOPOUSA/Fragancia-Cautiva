# Fragancia Cautiva

# Fragancia Cautiva

Este es mi proyecto **Fragancia Cautiva**, una tienda web de perfumes tipo dupe (inspirados en marcas conocidas), desarrollada para la asignatura Programación Web (PGY3221).

---

## Descripción

La aplicación simula una tienda online donde:

- Los usuarios pueden registrarse, ver productos, agregarlos al carrito y comprar (simulado).
- Los administradores pueden gestionar productos, pedidos y usuarios desde un panel.

Todo el sistema está conectado a una base de datos Oracle.

---

## Tecnologías utilizadas

- Frontend: HTML, CSS, Bootstrap, JavaScript, jQuery  
- Backend: Python (Django)  
- Base de datos: Oracle  
- API REST: Django REST Framework  
- Control de versiones: GitHub  

---

## Funcionalidades principales

- Registro y login de usuarios  
- Catálogo de perfumes  
- Carrito de compras  
- Historial de pedidos  
- Panel de administración  
- API REST propia con autenticación por token  

---

## API REST

La aplicación incluye una API que permite acceder a los datos de categorías y productos.

### Endpoints principales:

- POST `/api/login/` → obtiene token  
- GET `/api/lista_categorias/` → lista categorías  
- POST `/api/agregarC/` → crea categoría  
- PUT/DELETE `/api/controlC/<id>` → editar o eliminar  
- GET `/api/lista_productos/` → lista productos  

Todos los endpoints requieren autenticación con:


---

## Pruebas con Postman

1. Hacer login para obtener token  
2. Probar GET sin token → debe dar error  
3. Probar GET con token → funciona  
4. Probar POST, PUT y DELETE  

---

## Ejecución del proyecto

Abrir en navegador:  
http://127.0.0.1:8000/

---

## Notas

- El sistema de pago es simulado  
- Se usa autenticación por token para la API  
- Proyecto enfocado en práctica académica  















//extras//


# Comandos utilizados y su significado

## 🔹 Instalación de dependencias

```bash
pip install django djangorestframework oracledb Pillow
```

**¿Qué hace?**
Instala las librerías necesarias para el proyecto:

* Django → framework principal
* djangorestframework → para crear la API REST
* oracledb → conexión con la base de datos Oracle
* Pillow → manejo de imágenes (productos)

---

## 🔹 Crear migraciones

```bash
python manage.py makemigrations
```

**¿Qué hace?**
Detecta los cambios en los modelos (tablas) y crea archivos de migración para la base de datos.

---

## 🔹 Aplicar migraciones

```bash
python manage.py migrate
```

**¿Qué hace?**
Crea o actualiza las tablas en la base de datos según las migraciones generadas.

---

## 🔹 Crear superusuario

```bash
python manage.py createsuperuser
```

**¿Qué hace?**
Crea un usuario administrador para acceder al panel de administración de Django.

---

## 🔹 Asignar rol administrador

```bash
python manage.py hacer_admin admin
```

**¿Qué hace?**
Convierte un usuario en administrador dentro del sistema de la aplicación (no solo de Django).

---

## 🔹 Levantar el servidor

```bash
python manage.py runserver
```

**¿Qué hace?**
Inicia el servidor local para poder ejecutar y visualizar la página web en el navegador.

---

## 🔹 Ver librerías instaladas

```bash
pip freeze
```

**¿Qué hace?**
Muestra todas las librerías instaladas en el entorno de Python.

---

## 🔹 Consola interactiva de Django

```bash
python manage.py shell
```

**¿Qué hace?**
Abre una consola para ejecutar código Python dentro del proyecto (pruebas o consultas).

---




