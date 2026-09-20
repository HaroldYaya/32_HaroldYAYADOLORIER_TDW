"""
app/routes/imagenes.py
Blueprint con las rutas del módulo de imágenes: mostrar formulario,
recibir la subida y procesar/optimizar la imagen.
"""

from flask import Blueprint, render_template, request, redirect, url_for, flash

from ..services.imagen_service import procesar_formulario, ValidacionError

imagenes_bp = Blueprint("imagenes", __name__)


@imagenes_bp.route("/", methods=["GET"])
def index():
    return render_template("imagenes/index.html")


@imagenes_bp.route("/upload", methods=["POST"])
def upload():
    try:
        resultado = procesar_formulario(request)
    except ValidacionError as e:
        for error in e.errores:
            flash(error, "error")
        return redirect(url_for("imagenes.index"))

    return render_template("imagenes/resultado.html", resultado=resultado)
