"""
app/__init__.py
Factory function: crea y configura la instancia de Flask (patrón app factory).
"""

import os
from flask import Flask

from .config import Config


def create_app(config_class: type = Config) -> Flask:
    app = Flask(__name__)
    app.config.from_object(config_class)

    # Asegurar que existan las carpetas de subida/procesado de imágenes
    os.makedirs(app.config["UPLOAD_FOLDER"], exist_ok=True)
    os.makedirs(app.config["PROCESSED_FOLDER"], exist_ok=True)

    # Registrar blueprints (rutas por módulo)
    from .routes.imagenes import imagenes_bp
    app.register_blueprint(imagenes_bp)

    return app
