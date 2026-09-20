"""
app/models/imagen.py
Representa el resultado de procesar una imagen. Como este prototipo no usa
base de datos, se modela como dataclass en vez de un modelo ORM.
"""

from dataclasses import dataclass


@dataclass
class ImagenProcesada:
    nombre: str
    correo: str
    descripcion: str
    original_filename: str
    processed_filename: str
    original_size_kb: float
    optimized_size_kb: float
    reduccion_pct: float
    fecha: str
