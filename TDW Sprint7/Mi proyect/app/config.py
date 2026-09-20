"""
app/config.py
Configuración de la aplicación, leída desde variables de entorno (.env).
"""

import os
from dotenv import load_dotenv

load_dotenv()

BASE_DIR = os.path.abspath(os.path.join(os.path.dirname(__file__), ".."))


class Config:
    SECRET_KEY = os.environ.get("SECRET_KEY", "clave-secreta-desarrollo")

    UPLOAD_FOLDER = os.path.join(BASE_DIR, "app", "static", "uploads")
    PROCESSED_FOLDER = os.path.join(BASE_DIR, "app", "static", "processed")

    ALLOWED_EXTENSIONS = {"png", "jpg", "jpeg", "webp"}
    MAX_CONTENT_LENGTH = int(os.environ.get("MAX_CONTENT_LENGTH_MB", 5)) * 1024 * 1024

    # Parámetros de optimización de imagen (Pillow)
    IMG_MAX_WIDTH = int(os.environ.get("IMG_MAX_WIDTH", 800))
    IMG_QUALITY = int(os.environ.get("IMG_QUALITY", 70))
