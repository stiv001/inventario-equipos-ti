"""Crea la base de datos con unos equipos de ejemplo: python init_db.py"""
import sqlite3
import sys
from contextlib import closing
from pathlib import Path

CARPETA = Path(__file__).parent
BASE_DE_DATOS = CARPETA / "database.db"

EQUIPOS_DE_EJEMPLO = [
    ("Laptop de recepción", "HP", "ProBook 450", "Operativo"),
    ("Laptop de pruebas", "Dell", "Inspiron 15 3000", "En mantenimiento"),
    ("Servidor local", "Dell", "PowerEdge T40", "Operativo"),
    ("Impresora de contabilidad", "Epson", "EcoTank L3250", "Dañado"),
]


def crear_base(ruta=BASE_DE_DATOS, con_ejemplos=True):
    with closing(sqlite3.connect(ruta)) as conexion, conexion:
        conexion.executescript((CARPETA / "esquema.sql").read_text(encoding="utf-8"))
        # Solo si está vacía, para no duplicar los ejemplos al ejecutarlo otra vez
        vacia = conexion.execute("SELECT COUNT(*) FROM equipos").fetchone()[0] == 0
        if con_ejemplos and vacia:
            conexion.executemany(
                "INSERT INTO equipos (nombre, marca, modelo, estado) VALUES (?, ?, ?, ?)",
                EQUIPOS_DE_EJEMPLO,
            )


if __name__ == "__main__":
    crear_base()
    print(f"Base de datos lista: {BASE_DE_DATOS}", file=sys.stderr)
