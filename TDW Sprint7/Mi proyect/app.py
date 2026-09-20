"""
app.py
Punto de entrada de la aplicación. Crea la instancia con la factory
function y la ejecuta en modo desarrollo.
"""

from app import create_app

app = create_app()

if __name__ == "__main__":
    app.run(debug=True)
