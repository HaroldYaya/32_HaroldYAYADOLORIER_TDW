"""
app/database.py
Este prototipo no requiere base de datos (solo procesa imágenes en memoria/disco).
Se incluye este archivo para mantener la estructura estándar del equipo;
aquí iría la conexión MySQL / SQLAlchemy si el proyecto llegara a necesitarla.

Ejemplo de cómo se vería con SQLAlchemy:

    from flask_sqlalchemy import SQLAlchemy
    db = SQLAlchemy()

    def init_db(app):
        app.config["SQLALCHEMY_DATABASE_URI"] = os.environ.get("DATABASE_URL")
        db.init_app(app)
"""
