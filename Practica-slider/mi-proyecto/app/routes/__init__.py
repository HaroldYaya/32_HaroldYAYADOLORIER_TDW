from flask import Blueprint, render_template

main = Blueprint("main", __name__)

# Slides del slider (distinto del carrusel de clase): tematica de
# programacion, usando las imagenes del Drive compartido. Se envian
# al template como JSON, no hay texto quemado en el JS.
SLIDES = [
    {"file": "imagen01.jpg", "tag": "editor.tsx", "title": "Estructura del proyecto",
     "desc": "Organizar carpetas y componentes es el primer paso antes de escribir logica."},
    {"file": "imagen02.jpg", "tag": "app.py", "title": "Backend en marcha",
     "desc": "El servidor procesa las rutas y conecta la logica con las plantillas HTML."},
    {"file": "imagen03.jpg", "tag": "styles.css", "title": "Dando estilo",
     "desc": "El diseno visual convierte una pantalla funcional en una experiencia agradable."},
    {"file": "imagen04.jpg", "tag": "config.env", "title": "Configuracion del entorno",
     "desc": "Variables, dependencias y entornos virtuales listos antes de programar."},
    {"file": "imagen05.jpg", "tag": "count.js", "title": "Componentes interactivos",
     "desc": "Cada componente maneja su propio estado y responde a las acciones del usuario."},
    {"file": "imagen06.jpg", "tag": "debug.log", "title": "Depurando errores",
     "desc": "Leer el error, entender la causa y corregirlo: parte normal del desarrollo."},
    {"file": "imagen07.jpg", "tag": "main.js", "title": "Logica del cliente",
     "desc": "JavaScript conecta la interfaz con el comportamiento dinamico de la pagina."},
    {"file": "imagen08.jpg", "tag": "deploy.sh", "title": "Listo para publicar",
     "desc": "Cuando todo funciona en local, el siguiente paso es llevarlo a produccion."},
]

@main.route("/")
def home():
    return render_template("base.html")

@main.route("/carrusel")
def carrusel():
    return render_template("carrusel_slider/carrusel.html")

@main.route("/slider")
def slider():
    return render_template("carrusel_slider/slider.html", slides=SLIDES)