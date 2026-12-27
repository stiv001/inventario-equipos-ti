# Inventario de equipos de TI

[![CI](https://github.com/stiv001/inventario-equipos-ti/actions/workflows/ci.yml/badge.svg)](https://github.com/stiv001/inventario-equipos-ti/actions/workflows/ci.yml)

Aplicación web pequeña para registrar computadoras, servidores e impresoras y saber en qué estado está cada una. Hecha con Python (Flask), SQLite y una API JSON.

> **English:** small IT asset inventory built with Flask and SQLite, with a JSON API and a single-page interface.

![Pantalla del inventario](docs/captura.png)

## Qué hace

- Registra equipos con nombre, marca, modelo y estado.
- Cambia el estado desde la tabla: *Operativo*, *En mantenimiento*, *Dañado* o *De baja*.
- Muestra cuántos equipos hay en cada estado.

## Cómo usarlo

Necesita Python 3.10 o superior.

```powershell
python -m venv .venv
.venv\Scripts\activate          # en Linux: source .venv/bin/activate
pip install -r requirements.txt
python init_db.py               # crea la base con equipos de ejemplo
python app.py
```

Abre <http://127.0.0.1:5000>.

## API

| Método | Ruta | Qué hace |
|---|---|---|
| `GET` | `/api/equipos` | Lista los equipos |
| `POST` | `/api/equipos` | Registra uno: `nombre`, `marca`, `modelo` y `estado` |
| `PATCH` | `/api/equipos/<id>` | Cambia el `estado` |

```bash
curl -X POST http://127.0.0.1:5000/api/equipos \
  -H "Content-Type: application/json" \
  -d '{"nombre":"Switch piso 2","marca":"Cisco","modelo":"2960","estado":"Operativo"}'
```

Los datos no válidos responden `400` con un mensaje y un equipo que no existe responde `404`.

## Decisiones

- **Consultas con parámetros** en lugar de unir texto, para evitar inyección SQL.
- **El texto se escapa** antes de mostrarlo, para que nadie pueda insertar HTML en la tabla.
- **El estado se valida dos veces:** en la API y con un `CHECK` en la base de datos.

## Pruebas

```bash
pip install -r requirements-dev.txt
python -m pytest
```

## Límites

Es un proyecto de práctica: no tiene usuarios ni contraseñas, así que está pensado para ejecutarse en el propio equipo y no para publicarlo en internet.

## Licencia

[MIT](LICENSE)
