# 🐾 PetCare API

API REST desarrollada con Django Rest Framework para la gestión de mascotas y dueños.

---

# 📌 Descripción del Proyecto

PetCare API es una aplicación backend desarrollada utilizando Django y Django REST Framework que permite administrar mascotas y sus dueños mediante operaciones CRUD RESTful.

El sistema fue diseñado siguiendo buenas prácticas de desarrollo backend, arquitectura modular y control de versiones con Git y GitHub.

La API permite:

✅ Registrar dueños  
✅ Registrar mascotas  
✅ Relacionar mascotas con dueños  
✅ Buscar mascotas por nombre o especie  
✅ Realizar operaciones CRUD completas  
✅ Consumir endpoints mediante Postman  

---

# 🚀 Tecnologías Utilizadas

- Python 3
- Django
- Django REST Framework
- SQLite3
- Git
- GitHub
- Postman
- Visual Studio Code

---

# 📂 Estructura del Proyecto

```bash
petcare_api/
│
├── mascotas/
│   ├── migrations/
│   ├── models.py
│   ├── serializers.py
│   ├── views.py
│   ├── urls.py
│
├── duenos/
│   ├── migrations/
│   ├── models.py
│   ├── serializers.py
│   ├── views.py
│   ├── urls.py
│
├── docs/
│   ├── 01-get-duenos.png
│   ├── 02-post-dueno.png
│   ├── 03-put-dueno.png
│   ├── 04-delete-dueno.png
│   ├── 05-get-mascotas.png
│   ├── 06-post-mascota.png
│   ├── 07-put-mascota.png
│   ├── 08-delete-mascota.png
│   ├── 09-search-mascota.png
│   └── 10-relacion-mascota-dueno.png
│
├── config/
│
├── manage.py
├── requirements.txt
├── README.md
└── .gitignore
```

---

# ⚙️ Instalación y Configuración

# 1️⃣ Clonar repositorio

```bash
git clone https://github.com/SheylaChuco/petcare_api.git
```

---

# 2️⃣ Ingresar al proyecto

```bash
cd petcare_api
```

---

# 3️⃣ Crear entorno virtual

```bash
python -m venv venv
```

---

# 4️⃣ Activar entorno virtual

## Windows

```bash
venv\Scripts\activate
```

---

# 5️⃣ Instalar dependencias

```bash
pip install -r requirements.txt
```

---

# 6️⃣ Ejecutar migraciones

```bash
python manage.py makemigrations
python manage.py migrate
```

---

# 7️⃣ Ejecutar servidor

```bash
python manage.py runserver
```

---

# 🌐 URL Base de la API

```bash
http://127.0.0.1:8000/
```

---

# 📌 Funcionalidades Implementadas

✅ CRUD completo de dueños  
✅ CRUD completo de mascotas  
✅ Relación entre mascotas y dueños  
✅ Filtro de búsqueda por nombre o especie  
✅ Respuestas JSON personalizadas  
✅ API RESTful con Django REST Framework  
✅ Serializers y Generic Views  
✅ URLs organizadas por aplicación  

---

# 🗄️ Modelos del Sistema

# 👤 Modelo Dueño

| Campo | Tipo |
|---|---|
| nombre | CharField |
| telefono_contacto | CharField |

---

# 🐾 Modelo Mascota

| Campo | Tipo |
|---|---|
| nombre | CharField |
| especie | CharField |
| edad | IntegerField |
| dueno | ForeignKey |

---

# 🔗 Relación entre Entidades

Cada mascota está asociada a un dueño mediante una relación `ForeignKey`.

Esto permite:

- Un dueño puede tener múltiples mascotas.
- Una mascota pertenece a un único dueño.

---

# 📌 Endpoints de la API

# 👤 Dueños

| Método | Endpoint | Descripción |
|---|---|---|
| GET | `/api/duenos/` | Listar dueños |
| POST | `/api/duenos/` | Crear dueño |
| PUT | `/api/duenos/{id}/` | Actualizar dueño |
| DELETE | `/api/duenos/{id}/` | Eliminar dueño |

---

# 🐾 Mascotas

| Método | Endpoint | Descripción |
|---|---|---|
| GET | `/api/mascotas/` | Listar mascotas |
| POST | `/api/mascotas/` | Crear mascota |
| PUT | `/api/mascotas/{id}/` | Actualizar mascota |
| DELETE | `/api/mascotas/{id}/` | Eliminar mascota |

---

# 🔍 Filtro de Búsqueda

La API permite buscar mascotas por nombre o especie utilizando parámetros de búsqueda.

## Endpoint

```bash
GET /api/mascotas/?search=Perro
```

---

# 📌 Ejemplos JSON

# ✅ Crear Dueño

## Request

```json
{
    "nombre": "Carlos Perez",
    "telefono_contacto": "987654321"
}
```

---

## Response

```json
{
    "id": 1,
    "nombre": "Carlos Perez",
    "telefono_contacto": "987654321"
}
```

---

# ✅ Crear Mascota

## Request

```json
{
    "nombre": "Max",
    "especie": "Perro",
    "edad": 3,
    "dueno": 1
}
```

---

## Response

```json
{
    "id": 1,
    "nombre": "Max",
    "especie": "Perro",
    "edad": 3,
    "dueno": 1,
    "dueno_nombre": "Carlos Perez"
}
```

---

# ✨ Personalización de Respuesta JSON

Se implementó una personalización en el serializer de mascotas para mostrar el nombre del dueño directamente en la respuesta JSON.

## Ejemplo

```json
{
    "id": 1,
    "nombre": "Max",
    "especie": "Perro",
    "edad": 3,
    "dueno": 1,
    "dueno_nombre": "Carlos Perez"
}
```

Esto permite visualizar información relacionada de manera más clara y representa el punto extra solicitado en el proyecto.

---

# 📸 Evidencias del Funcionamiento

# ✅ GET Dueños

![GET Dueños](docs/01-get-duenos.png)

---

# ✅ POST Dueño

![POST Dueño](docs/02-post-dueno.png)

---

# ✅ PUT Dueño

![PUT Dueño](docs/03-put-dueno.png)

---

# ✅ DELETE Dueño

![DELETE Dueño](docs/04-delete-dueno.png)

---

# ✅ GET Mascotas

![GET Mascotas](docs/05-get-mascotas.png)

---

# ✅ POST Mascota

![POST Mascota](docs/06-post-mascota.png)

---

# ✅ PUT Mascota

![PUT Mascota](docs/07-put-mascota.png)

---

# ✅ DELETE Mascota

![DELETE Mascota](docs/08-delete-mascota.png)

---

# ✅ Búsqueda de Mascotas

![Busqueda Mascotas](docs/09-search-mascota.png)

---

# ✅ Relación Mascota - Dueño

![Relacion Mascota Dueño](docs/10-relacion-mascota-dueno.png)

---

# 🧪 Pruebas Realizadas

Las pruebas fueron realizadas utilizando Postman para validar:

✅ Operaciones CRUD completas  
✅ Respuestas JSON  
✅ Integridad de relaciones  
✅ Funcionamiento de endpoints  
✅ Filtro de búsqueda  
✅ Actualización y eliminación de registros  

---

# 📌 Arquitectura Implementada

El proyecto sigue una arquitectura modular utilizando:

- Models
- Serializers
- Generic Views
- URLs independientes por aplicación
- Relaciones entre modelos
- Django REST Framework

---


# 🔗 Repositorio GitHub

```bash
https://github.com/SheylaChuco/petcare_api.git
```

---

# 👨‍💻 Autor

- Nombre: SHEYLA CHUCO BRAVO
- Carrera: Diseño y Desarrollo de Software
---

