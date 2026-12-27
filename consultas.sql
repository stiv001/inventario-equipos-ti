-- Consultas de ejemplo: sqlite3 database.db < consultas.sql

-- Todos los equipos
SELECT * FROM equipos;

-- Solo los que están operativos
SELECT * FROM equipos WHERE estado = 'Operativo';

-- Cuántos hay en cada estado
SELECT estado, COUNT(*) AS cantidad FROM equipos GROUP BY estado ORDER BY cantidad DESC;
