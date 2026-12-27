"""Inventario de equipos de TI: página web y API JSON con Flask y SQLite."""
import os
import sqlite3
from contextlib import closing

from flask import Flask, jsonify, render_template, request

from init_db import BASE_DE_DATOS

ESTADOS = ["Operativo", "En mantenimiento", "Dañado", "De baja"]
CAMPOS = ["nombre", "marca", "modelo", "estado"]
LARGO_MAXIMO = 100

app = Flask(__name__)
app.config["BASE_DE_DATOS"] = BASE_DE_DATOS
app.json.ensure_ascii = False


def conectar():
    conexion = sqlite3.connect(app.config["BASE_DE_DATOS"])
    conexion.row_factory = sqlite3.Row  # permite leer las columnas por nombre
    return conexion


def leer_json():
    """Devuelve los datos enviados, o {} si no es un objeto JSON válido."""
    datos = request.get_json(silent=True)
    return datos if isinstance(datos, dict) else {}


def error(mensaje, codigo):
    return jsonify({"error": mensaje}), codigo


@app.get("/")
def index():
    return render_template("index.html", estados=ESTADOS)


@app.get("/api/equipos")
def listar_equipos():
    with closing(conectar()) as conexion:
        filas = conexion.execute("SELECT * FROM equipos ORDER BY id").fetchall()
    return jsonify([dict(fila) for fila in filas])


@app.post("/api/equipos")
def crear_equipo():
    datos = leer_json()
    equipo = {campo: str(datos.get(campo) or "").strip() for campo in CAMPOS}
    if not all(equipo.values()):
        return error("Completa nombre, marca, modelo y estado.", 400)
    if any(len(valor) > LARGO_MAXIMO for valor in equipo.values()):
        return error(f"Cada campo admite hasta {LARGO_MAXIMO} caracteres.", 400)
    if equipo["estado"] not in ESTADOS:
        return error("Estado no válido.", 400)
    with closing(conectar()) as conexion, conexion:
        # Los :parametros evitan la inyección SQL
        cursor = conexion.execute(
            "INSERT INTO equipos (nombre, marca, modelo, estado) "
            "VALUES (:nombre, :marca, :modelo, :estado)", equipo)
    return jsonify({"id": cursor.lastrowid, **equipo}), 201


@app.patch("/api/equipos/<int:equipo_id>")
def cambiar_estado(equipo_id):
    estado = leer_json().get("estado")
    if estado not in ESTADOS:
        return error("Estado no válido.", 400)
    with closing(conectar()) as conexion, conexion:
        cambiados = conexion.execute(
            "UPDATE equipos SET estado = ? WHERE id = ?", (estado, equipo_id)).rowcount
    if cambiados == 0:
        return error("Ese equipo no existe.", 404)
    return jsonify({"ok": True})


if __name__ == "__main__":
    # El modo debug solo se activa a propósito: FLASK_DEBUG=1
    app.run(debug=os.getenv("FLASK_DEBUG") == "1", port=5000)
