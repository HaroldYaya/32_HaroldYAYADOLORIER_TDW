"""
app/services/imagen_service.py
Lógica de negocio: validación de datos del formulario y optimización
de la imagen subida (redimensionar + comprimir con Pillow).
"""

import os
import uuid
from datetime import datetime

from flask import current_app
from werkzeug.utils import secure_filename
from PIL import Image

from ..models.imagen import ImagenProcesada


class ValidacionError(Exception):
    """Se lanza cuando el formulario no pasa la validación del servidor."""
    def __init__(self, errores: list[str]):
        self.errores = errores
        super().__init__(", ".join(errores))


def _allowed_file(filename: str) -> bool:
    ext_permitidas = current_app.config["ALLOWED_EXTENSIONS"]
    return "." in filename and filename.rsplit(".", 1)[1].lower() in ext_permitidas


def _optimize_image(input_path: str, output_path: str) -> tuple[int, int]:
    """Redimensiona (si excede el ancho máximo) y comprime la imagen con Pillow."""
    max_width = current_app.config["IMG_MAX_WIDTH"]
    quality = current_app.config["IMG_QUALITY"]

    with Image.open(input_path) as img:
        img = img.convert("RGB")

        if img.width > max_width:
            ratio = max_width / float(img.width)
            new_height = int(float(img.height) * ratio)
            img = img.resize((max_width, new_height), Image.LANCZOS)

        img.save(output_path, "JPEG", optimize=True, quality=quality)

    return os.path.getsize(input_path), os.path.getsize(output_path)


def procesar_formulario(request) -> ImagenProcesada:
    """
    Valida los datos del formulario (respaldo de la validación JS del cliente)
    y, si son correctos, guarda y optimiza la imagen subida.
    Lanza ValidacionError con la lista de errores si algo no es válido.
    """
    nombre = request.form.get("nombre", "").strip()
    correo = request.form.get("correo", "").strip()
    descripcion = request.form.get("descripcion", "").strip()
    archivo = request.files.get("imagen")

    errores = []
    if not nombre:
        errores.append("El nombre es obligatorio.")
    if not correo or "@" not in correo:
        errores.append("El correo no es válido.")
    if not descripcion:
        errores.append("La descripción es obligatoria.")
    if not archivo or archivo.filename == "":
        errores.append("Debes seleccionar una imagen.")
    elif not _allowed_file(archivo.filename):
        errores.append("Formato de imagen no permitido (solo png, jpg, jpeg, webp).")

    if errores:
        raise ValidacionError(errores)

    filename = secure_filename(archivo.filename)
    ext = filename.rsplit(".", 1)[1].lower()
    unique_name = f"{uuid.uuid4().hex}.{ext}"
    input_path = os.path.join(current_app.config["UPLOAD_FOLDER"], unique_name)
    archivo.save(input_path)

    output_name = f"opt_{uuid.uuid4().hex}.jpg"
    output_path = os.path.join(current_app.config["PROCESSED_FOLDER"], output_name)
    original_size, optimized_size = _optimize_image(input_path, output_path)
    reduccion_pct = round((1 - optimized_size / original_size) * 100, 1) if original_size else 0

    return ImagenProcesada(
        nombre=nombre,
        correo=correo,
        descripcion=descripcion,
        original_filename=filename,
        processed_filename=output_name,
        original_size_kb=round(original_size / 1024, 1),
        optimized_size_kb=round(optimized_size / 1024, 1),
        reduccion_pct=reduccion_pct,
        fecha=datetime.now().strftime("%d/%m/%Y %H:%M"),
    )
