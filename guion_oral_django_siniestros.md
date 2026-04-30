# Guion Oral de 5 Minutos - django-siniestros

## Objetivo de la presentacion

Explicar de forma clara como esta armado el proyecto, como se conectan sus componentes y cual es el flujo principal dentro de la aplicacion.

---

## Guion sugerido

### Minuto 0:00 a 0:40 - Introduccion general

"Este proyecto es una aplicacion web hecha con Django para registrar y gestionar siniestros de vehiculos. La idea principal es poder crear denuncias, listarlas, filtrarlas y editarlas. La aplicacion sigue la estructura tipica de Django, separando configuracion, logica, datos y vistas HTML."

"Lo que voy a mostrar es como esta organizado el proyecto, que hace cada carpeta y despues el flujo completo desde que el usuario entra a la pagina hasta que Django consulta o guarda datos en SQLite."

Mientras decis esto, mostra:
- la carpeta raiz del proyecto
- la carpeta `config`
- la carpeta `principal`

---

### Minuto 0:40 a 1:30 - Estructura de carpetas

"En la raiz tengo el archivo `manage.py`, que es el punto de entrada para ejecutar comandos de Django, por ejemplo correr el servidor o aplicar migraciones."

"Despues tengo la carpeta `config`, que contiene la configuracion global del proyecto. Aca estan `settings.py`, donde se define la base de datos, las apps instaladas y configuraciones generales; `urls.py`, donde se definen las rutas principales; y tambien `wsgi.py` y `asgi.py`, que se usan para el despliegue de la aplicacion."

"La carpeta mas importante para la logica del sistema es `principal`, que es la app donde esta el negocio. Aca tengo los modelos, las vistas, los formularios, el admin y los templates HTML que ve el usuario."

Mientras decis esto, mostra:
- `manage.py`
- `config/settings.py`
- `config/urls.py`
- carpeta `principal`

---

### Minuto 1:30 a 2:20 - Modelos y base de datos

"En `models.py` se define la estructura de la base de datos. Este proyecto usa SQLite, o sea que la base esta guardada en un archivo local llamado `db.sqlite3`."

"Hay tres modelos principales. El primero es `Cliente`, que guarda nombre, direccion y telefono. El segundo es `Vehiculo`, que guarda modelo, anio, valor del auto, numero de poliza y fecha de alta de la poliza. Y el tercero es `Siniestro`, que representa la denuncia del accidente."

"El modelo `Siniestro` tiene datos propios, como numero de siniestro, fecha, descripcion, monto estimado y si es sospechoso o no. Ademas, se relaciona con `Cliente` y con `Vehiculo` mediante claves foraneas. Eso significa que cada siniestro pertenece a un cliente y a un vehiculo."

Mientras decis esto, mostra:
- `principal/models.py`
- si queres, nombra tambien `db.sqlite3` desde `settings.py`

Frase de apoyo:
"Aca se ve bien la parte relacional del sistema: cliente, vehiculo y siniestro quedan vinculados entre si."

---

### Minuto 2:20 a 3:10 - URLs, vistas y formularios

"Despues, el flujo sigue con las URLs y las vistas. En `config/urls.py` se conectan las rutas con las funciones que responden a cada pedido. Por ejemplo, la ruta raiz llama a la vista `lista_siniestros`, la ruta `nuevo/` llama a `crear_siniestro` y `editar/<id>/` llama a `editar_siniestro`."

"En `views.py` esta la logica principal. La vista `lista_siniestros` consulta todos los siniestros y ademas permite filtrarlos por cliente, por poliza o por si son sospechosos. La vista `crear_siniestro` muestra un formulario y guarda un nuevo registro. Y la vista `editar_siniestro` recupera un siniestro existente, muestra sus datos y despues los actualiza."

"En `forms.py` se usa un `ModelForm`, que toma el modelo `Siniestro` y genera automaticamente el formulario HTML. Eso simplifica bastante el desarrollo, porque Django tambien valida los datos antes de guardarlos."

Mientras decis esto, mostra:
- `config/urls.py`
- `principal/views.py`
- `principal/forms.py`

Frase de apoyo:
"Aca se ve como Django separa muy bien el enrutamiento, la logica y la carga de datos."

---

### Minuto 3:10 a 4:10 - Templates y flujo completo

"En la carpeta `templates` estan los archivos HTML. En este caso hay dos: `siniestros.html`, que muestra el listado general, y `formulario_siniestro.html`, que se usa tanto para crear como para editar."

"Por ejemplo, cuando un usuario entra a la pagina principal, Django recibe la URL, busca la ruta correspondiente, ejecuta la vista `lista_siniestros`, consulta los datos en la base SQLite usando el modelo `Siniestro` y finalmente renderiza el template `siniestros.html` con esa informacion."

"Si el usuario toca el boton de nueva denuncia, entra a la vista `crear_siniestro`, se renderiza el formulario y, cuando envia los datos, Django los valida y los guarda en la base. Si el usuario entra a modificar, pasa algo parecido, pero en lugar de crear un objeto nuevo, se recupera uno existente y se actualiza."

Mientras decis esto, mostra:
- `principal/templates/siniestros.html`
- `principal/templates/formulario_siniestro.html`
- despues volve a `views.py` para remarcar el flujo

Frase de apoyo:
"El flujo completo seria: URL, vista, modelo, base de datos, template y navegador."

---

### Minuto 4:10 a 5:00 - Cierre

"En resumen, el proyecto esta armado con la arquitectura clasica de Django. `config` centraliza configuracion, `principal` contiene la logica del sistema, los modelos definen la base de datos, las vistas procesan las acciones del usuario, los formularios validan los datos y los templates muestran el resultado en pantalla."

"La base SQLite alcanza perfectamente para este tipo de proyecto academico o de desarrollo local, y el uso de relaciones entre modelos permite representar bien la informacion del negocio."

"Lo importante del flujo es que cada componente tiene una responsabilidad concreta: la URL dirige, la vista decide, el modelo accede a los datos, el formulario valida y el template presenta."

"Eso hace que el proyecto sea facil de entender, mantener y explicar."

---

## Resumen ultra corto por si te trabas

"Es una app Django para gestionar siniestros. `config` maneja la configuracion general y `principal` contiene la logica. Los modelos definen Cliente, Vehiculo y Siniestro en SQLite. Las URLs llaman vistas, las vistas usan modelos y formularios, y despues renderizan templates HTML. El flujo principal es listar, crear, filtrar y editar siniestros."

---

## Orden recomendado para mostrar pantalla

1. Raiz del proyecto.
2. `config/settings.py`.
3. `config/urls.py`.
4. `principal/models.py`.
5. `principal/forms.py`.
6. `principal/views.py`.
7. `principal/templates/siniestros.html`.
8. `principal/templates/formulario_siniestro.html`.
9. Si llegas con tiempo, mostrar la app corriendo en navegador.

---

## Tips para exponer mejor

- Habla en bloques: estructura, datos, logica, flujo.
- No leas el codigo linea por linea salvo que te lo pidan.
- Cada vez que cambies de archivo, explica por que ese archivo existe.
- Si te preguntan por la base de datos, remarca que SQLite esta configurada en `settings.py` y que Django accede usando ORM.
- Si te preguntan por el flujo, respondi siempre con esta secuencia: URL -> View -> Model -> DB -> Template.

---

## Frases utiles para sonar seguro

- "Esta carpeta concentra la configuracion global del proyecto."
- "Aca esta la logica de negocio de la aplicacion."
- "Este modelo representa la tabla en la base de datos."
- "La vista recibe la peticion, procesa la informacion y devuelve una respuesta."
- "Django usa el ORM para consultar SQLite sin escribir SQL manualmente."
- "Este template es la parte visual que termina viendo el usuario."
- "El flujo principal de la aplicacion pasa por URL, vista, modelo y template."
