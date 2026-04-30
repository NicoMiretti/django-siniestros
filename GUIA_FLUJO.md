# 📋 Guía del Sistema de Denuncias de Siniestros

## 🎯 ¿Qué es esta aplicación?

Una aplicación web que permite **registrar, gestionar y filtrar denuncias de siniestros** (accidentes de vehículos). Los usuarios pueden ver un listado de siniestros, crear nuevos registros, editarlos y filtrar por cliente, póliza o estado sospechoso.

---

## 🏗️ Arquitectura General

```
┌─────────────────────────────────────────┐
│      NAVEGADOR DEL USUARIO (HTML)       │
│  (siniestros.html / formulario_siniestro.html)
├─────────────────────────────────────────┤
│       DJANGO - SERVIDOR WEB             │
│  (Procesa peticiones, gestiona lógica)  │
├──────────┬──────────┬──────────┬────────┤
│ URLS     │ VIEWS    │ FORMS    │ MODELS │
│ (URLs.py)│(Views.py)│(Forms.py)│(Models)│
├──────────┴──────────┴──────────┴────────┤
│    BASE DE DATOS SQLite (db.sqlite3)    │
│  (Almacena: Clientes, Vehículos, Siniestros)
└─────────────────────────────────────────┘
```

---

## 📁 Estructura de Carpetas

```
django-siniestros/
│
├── config/                    # ⚙️ Configuración principal del proyecto
│   ├── settings.py           # Configuraciones (BD, apps, middlewares)
│   ├── urls.py               # Rutas principales de la app
│   ├── wsgi.py               # Para desplegar en servidor
│   └── asgi.py               # Para desplegar (WebSockets)
│
├── principal/                # 🎯 La app principal (lógica de negocio)
│   ├── models.py             # Definición de tablas BD
│   ├── views.py              # Lógica de funciones (qué hace la app)
│   ├── forms.py              # Formularios para crear/editar
│   ├── urls.py               # Rutas de esta app (opcional en este proyecto)
│   ├── admin.py              # Panel administrativo
│   │
│   ├── migrations/           # 📦 Cambios de la BD (control de versiones)
│   │   └── 0001_initial.py  # Primera migración
│   │
│   └── templates/            # 🎨 Archivos HTML (lo que ve el usuario)
│       ├── siniestros.html          # Listado de siniestros
│       └── formulario_siniestro.html # Crear/Editar siniestro
│
├── manage.py                 # 🔧 Herramienta para comandos Django
└── requirements.txt          # 📚 Dependencias del proyecto

```

---

## 🗂️ Base de Datos (SQLite)

La aplicación usa **SQLite** (archivo `db.sqlite3`). Tiene **3 tablas principales**:

### 1️⃣ **Cliente** 
Almacena info de los asegurados:
```
┌─────────────────────────┐
│       CLIENTE           │
├─────────────────────────┤
│ ID (automático)         │
│ Nombre (ej: Juan Pérez) │
│ Dirección               │
│ Teléfono                │
└─────────────────────────┘
```

### 2️⃣ **Vehículo**
Almacena datos de los autos asegurados:
```
┌──────────────────────────────────┐
│         VEHÍCULO                 │
├──────────────────────────────────┤
│ ID (automático)                  │
│ Modelo (ej: Ford Fiesta)         │
│ Año                              │
│ Valor Auto ($)                   │
│ Número Póliza (ej: POL-12345)    │
│ Fecha Alta Póliza                │
└──────────────────────────────────┘
```

### 3️⃣ **Siniestro** 
Los accidentes reportados:
```
┌────────────────────────────────────┐
│         SINIESTRO                  │
├────────────────────────────────────┤
│ ID (automático)                    │
│ Número Siniestro (único)           │
│ Fecha del Siniestro                │
│ Descripción                        │
│ Monto Estimado ($)                 │
│ ¿Es Sospechoso? (Sí/No)            │
│ ID Cliente (relación con Cliente)  │
│ ID Vehículo (relación con Vehículo)│
└────────────────────────────────────┘
```

**Relaciones:**
- Un **Cliente** puede tener muchos **Siniestros**
- Un **Vehículo** puede tener muchos **Siniestros**
- Un **Siniestro** pertenece a UN Cliente y UN Vehículo

---

## 🔄 Flujo de la Aplicación

### 📥 **FLUJO 1: Ver Listado de Siniestros (Home)**

```
1. Usuario ingresa a http://localhost:8000/
                    ↓
2. URLS.py → Atrapa la ruta y llama a: lista_siniestros()
                    ↓
3. VIEWS.py → lista_siniestros():
   - Trae TODOS los siniestros de la BD
   - Aplica filtros si el usuario escribió algo:
     • Si filtró por cliente → busca en Cliente.nombre
     • Si filtró por póliza → busca en Vehículo.numero_poliza
     • Si marcó "Solo sospechosos" → filtra siniestro.sospechoso=True
                    ↓
4. TEMPLATE → siniestros.html:
   - Muestra tabla con todos los siniestros
   - Renderiza cada fila con datos de: Siniestro + Cliente + Vehículo
   - Incluye botones para crear y editar
                    ↓
5. HTML → Se muestra en el navegador del usuario
```

### ➕ **FLUJO 2: Crear Nuevo Siniestro**

```
1. Usuario hace clic en "+ Registrar Nueva Denuncia"
                    ↓
2. URLS.py → Llama a: crear_siniestro() (GET)
                    ↓
3. VIEWS.py → crear_siniestro():
   - Si es GET (primer acceso):
     • FORMS.py crea un formulario vacío → SiniestroForm()
     • Envía a template con formulario en blanco
                    ↓
4. TEMPLATE → formulario_siniestro.html:
   - Muestra formulario con campos:
     • Número Siniestro, Fecha, Cliente, Vehículo
     • Descripción, Monto, ¿Sospechoso?
   - Usuario llena datos y hace clic "Guardar Datos"
                    ↓
5. FORMS.py → Valida que los datos sean correctos
                    ↓
6. MODELS.py → Guarda en BD si todo es válido
   - Crea nuevo registro en tabla SINIESTRO
                    ↓
7. VIEWS.py → Redirige a: lista_siniestros() (vuelve al listado)
```

### ✏️ **FLUJO 3: Editar un Siniestro**

```
1. Usuario hace clic en "Modificar" en un siniestro
                    ↓
2. URLS.py → Llama a: editar_siniestro(id=5)  [id del siniestro]
                    ↓
3. MODELS.py → Busca el siniestro con ID 5
                    ↓
4. VIEWS.py → editar_siniestro():
   - Si es GET:
     • FORMS.py crea el formulario PRE-LLENADO con datos actuales
     • Envía a template
                    ↓
5. TEMPLATE → formulario_siniestro.html:
   - Muestra los datos actuales en los campos
   - Usuario modifica lo que necesita y hace clic "Guardar Datos"
                    ↓
6. VIEWS.py → Recibe POST, valida con FORMS.py
                    ↓
7. MODELS.py → Actualiza el registro en BD
                    ↓
8. VIEWS.py → Redirige a: lista_siniestros()
```

---

## 📦 Componentes Clave Explicados

### 1️⃣ **MODELS.py** (La estructura de datos)

Define las **tablas de la BD** como clases Python:

```python
class Cliente(models.Model):
    nombre = models.CharField(max_length=100)  # Texto
    telefono = models.CharField(max_length=20)
    # Django crea automáticamente un ID

class Siniestro(models.Model):
    numero_siniestro = models.CharField(...)  # Texto único
    fecha_siniestro = models.DateField()      # Fecha
    monto_estimado = models.DecimalField(...) # Número con decimales
    sospechoso = models.BooleanField()        # True/False
    
    # Relaciones a otras tablas:
    cliente = models.ForeignKey(Cliente, ...)  # Este siniestro es DE UN cliente
    vehiculo = models.ForeignKey(Vehiculo, ...)# Este siniestro es DE UN vehículo
```

### 2️⃣ **VIEWS.py** (La lógica)

Son **funciones que procesan peticiones** del usuario:

```python
def lista_siniestros(request):
    # 1. Trae todos los siniestros
    siniestros = Siniestro.objects.all()
    
    # 2. Aplica filtros si los hay
    if request.GET.get('sospechoso'):
        siniestros = siniestros.filter(sospechoso=True)
    
    # 3. Envía datos al HTML
    return render(request, 'siniestros.html', {'siniestros': siniestros})
```

### 3️⃣ **FORMS.py** (Validación y entrada de datos)

Crea formularios a partir de los **Models**:

```python
class SiniestroForm(forms.ModelForm):
    class Meta:
        model = Siniestro
        fields = '__all__'  # Incluye TODOS los campos del modelo
        widgets = {
            'fecha_siniestro': forms.DateInput(attrs={'type': 'date'})
        }
```

Automáticamente:
- Crea campos HTML para cada modelo
- Valida que Cliente y Vehículo existan
- Convierte strings a fechas, decimales, etc.

### 4️⃣ **URLS.py** (Enrutamiento)**

Mapea **rutas URL** a **funciones de Views**:

```python
urlpatterns = [
    path('', lista_siniestros, name='lista_siniestros'),
    # URL: http://localhost:8000/ → Llama a lista_siniestros()
    
    path('nuevo/', crear_siniestro, name='crear_siniestro'),
    # URL: http://localhost:8000/nuevo/ → Llama a crear_siniestro()
    
    path('editar/<int:id>/', editar_siniestro, name='editar_siniestro'),
    # URL: http://localhost:8000/editar/5/ → Llama a editar_siniestro(id=5)
]
```

### 5️⃣ **TEMPLATES** (Lo que ve el usuario)

Son archivos **HTML + Variables Django**:

```html
<!-- siniestros.html -->
<table>
    {% for s in siniestros %}
        <tr>
            <td>{{ s.numero_siniestro }}</td>
            <td>{{ s.cliente.nombre }}</td>  <!-- Acceso a dato relacionado -->
            <td>{{ s.vehiculo.numero_poliza }}</td>
            <td>
                <a href="{% url 'editar_siniestro' s.id %}">Modificar</a>
            </td>
        </tr>
    {% endfor %}
</table>
```

---

## 🔐 Flujo de Datos: Vista General

```
┌─────────────────────────────────────────────────────────────────┐
│                      USUARIO EN NAVEGADOR                       │
└────────────────────────┬────────────────────────────────────────┘
                         │ Usuario ingresa URL o hace clic
                         ↓
┌─────────────────────────────────────────────────────────────────┐
│  1. URLS.py: ¿A qué URL voy?                                    │
│     "GET /editar/5/" → Llama a editar_siniestro(id=5)           │
└────────────────────────┬────────────────────────────────────────┘
                         ↓
┌─────────────────────────────────────────────────────────────────┐
│  2. VIEWS.py: ¿Qué hago?                                        │
│     editar_siniestro():                                         │
│     - Busca siniestro con ID 5 en MODELS                       │
│     - Si GET: Crea formulario prellenado con FORMS             │
│     - Si POST: Valida y guarda cambios en MODELS               │
└────────────────────────┬────────────────────────────────────────┘
                         ↓
┌─────────────────────────────────────────────────────────────────┐
│  3. MODELS.py + BD (SQLite):                                   │
│     Trae datos de la tabla SINIESTRO                           │
│     └── SELECT * FROM siniestro WHERE id=5                    │
└────────────────────────┬────────────────────────────────────────┘
                         ↓
┌─────────────────────────────────────────────────────────────────┐
│  4. FORMS.py:                                                   │
│     Valida que los datos sean correctos                        │
│     Convierte strings a tipos Django                           │
└────────────────────────┬────────────────────────────────────────┘
                         ↓
┌─────────────────────────────────────────────────────────────────┐
│  5. TEMPLATES (.html):                                          │
│     Renderiza HTML con los datos                               │
│     {% for %}, {% if %}, {{ variable }}                         │
└────────────────────────┬────────────────────────────────────────┘
                         ↓
┌─────────────────────────────────────────────────────────────────┐
│              HTML ENVIADO AL NAVEGADOR                          │
│                (Lo que ve el usuario)                           │
└─────────────────────────────────────────────────────────────────┘
```

---

## 🌐 Rutas Disponibles

| URL | Método | Función | Descripción |
|-----|--------|---------|-------------|
| `/` | GET | `lista_siniestros()` | Ver todos los siniestros |
| `/nuevo/` | GET | `crear_siniestro()` | Mostrar formulario vacío |
| `/nuevo/` | POST | `crear_siniestro()` | Guardar nuevo siniestro |
| `/editar/<id>/` | GET | `editar_siniestro()` | Mostrar formulario prellenado |
| `/editar/<id>/` | POST | `editar_siniestro()` | Guardar cambios |
| `/admin/` | GET/POST | Admin Panel | Panel administrativo (opcional) |

---

## 💾 Ciclo de Vida de un Siniestro

```
1. CREAR
   Usuario → Formulario vacío → FORMS valida → MODELS guarda en BD

2. MOSTRAR EN LISTADO
   BD (SQLite) → MODELS trae datos → VIEWS procesa → TEMPLATE renderiza

3. FILTRAR
   Usuario escribe filtro → VIEWS filtra en DB → TEMPLATE muestra resultado

4. EDITAR
   Usuario hace clic "Modificar" → FORMS prellenado → Usuario modifica → MODELS actualiza BD

5. PRESENTAR
   Si sospechoso=True → Mostrar en rojo en la tabla
```

---

## 🎓 Puntos Clave para la Presentación

### ✅ Fortalezas:
- **Separación de responsabilidades**: Cada archivo tiene una función clara
- **Seguridad**: Django valida automáticamente los datos (CSRF token)
- **BD relacional**: Los datos conectados entre Cliente-Vehículo-Siniestro
- **DRY (Don't Repeat Yourself)**: El formulario se genera automáticamente del modelo

### 🔧 Tecnologías Usadas:
- **Python + Django 6.0.4**
- **SQLite** (BD local, perfecto para desarrollo)
- **HTML + Django Templates**
- **ORM Django** (abstracción de BD)

### 📊 Cómo se comunican los componentes:
```
URLs (Enrutador) 
    ↓
Views (Lógica)
    ↓
Models (Datos) ↔ BD SQLite
    ↓
Forms (Validación)
    ↓
Templates (Presentación)
    ↓
Navegador (Usuario)
```

---

## 🚀 Para Ejecutar la Aplicación

```bash
# 1. Instalar dependencias
pip install -r requirements.txt

# 2. Crear/actualizar BD
python manage.py migrate

# 3. Ejecutar servidor
python manage.py runserver

# 4. Abrir navegador
http://localhost:8000/
```

---

**¡Listo! Usa esta guía para compartir pantalla y explicar el flujo al profesor.** 📚
