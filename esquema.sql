CREATE TABLE IF NOT EXISTS equipos (
    id     INTEGER PRIMARY KEY AUTOINCREMENT,
    nombre TEXT NOT NULL,
    marca  TEXT NOT NULL,
    modelo TEXT NOT NULL,
    estado TEXT NOT NULL
        CHECK (estado IN ('Operativo', 'En mantenimiento', 'Dañado', 'De baja'))
);
