import sys
from pathlib import Path

import pytest

sys.path.insert(0, str(Path(__file__).resolve().parent.parent))

from app import app
from init_db import EQUIPOS_DE_EJEMPLO, crear_base

NUEVO = {"nombre": "Switch piso 2", "marca": "Cisco", "modelo": "2960", "estado": "Operativo"}


@pytest.fixture
def cliente(tmp_path):
    app.config.update(TESTING=True, BASE_DE_DATOS=tmp_path / "prueba.db")
    crear_base(app.config["BASE_DE_DATOS"])
    return app.test_client()


def test_la_pagina_carga(cliente):
    respuesta = cliente.get("/")
    assert respuesta.status_code == 200
    assert "Inventario de equipos" in respuesta.text


def test_lista_los_ejemplos(cliente):
    assert len(cliente.get("/api/equipos").json) == len(EQUIPOS_DE_EJEMPLO)


def test_crear_la_base_dos_veces_no_duplica(cliente):
    crear_base(app.config["BASE_DE_DATOS"])
    assert len(cliente.get("/api/equipos").json) == len(EQUIPOS_DE_EJEMPLO)


def test_registra_un_equipo(cliente):
    respuesta = cliente.post("/api/equipos", json=NUEVO)
    assert respuesta.status_code == 201
    assert respuesta.json in cliente.get("/api/equipos").json


@pytest.mark.parametrize("datos", [
    {}, [], "texto", {**NUEVO, "nombre": "  "}, {**NUEVO, "marca": None},
    {**NUEVO, "estado": "Perdido"}, {**NUEVO, "modelo": "x" * 101},
])
def test_rechaza_datos_no_validos(cliente, datos):
    respuesta = cliente.post("/api/equipos", json=datos)
    assert respuesta.status_code == 400
    assert respuesta.json["error"]


def test_el_texto_no_se_ejecuta_como_sql(cliente):
    ataque = "x'); DROP TABLE equipos; --"
    cliente.post("/api/equipos", json={**NUEVO, "nombre": ataque})
    assert cliente.get("/api/equipos").json[-1]["nombre"] == ataque


def test_cambia_el_estado(cliente):
    assert cliente.patch("/api/equipos/1", json={"estado": "Dañado"}).status_code == 200
    assert cliente.get("/api/equipos").json[0]["estado"] == "Dañado"


@pytest.mark.parametrize("ruta, datos, codigo", [
    ("/api/equipos/999", {"estado": "Dañado"}, 404),
    ("/api/equipos/1", {"estado": "Perdido"}, 400),
    ("/api/equipos/1", {"estado": ["Dañado"]}, 400),
    ("/api/equipos/1", [], 400),
])
def test_cambios_de_estado_no_validos(cliente, ruta, datos, codigo):
    assert cliente.patch(ruta, json=datos).status_code == codigo
