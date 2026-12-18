# Tabla de posiciones

**Módulo:** `datos/`
**Estado:** implementada

## Problema
El módulo `datos/` solo consulta goles por fecha; falta calcular y mostrar la tabla de posiciones del torneo a partir de `data/partidos.csv`.

## Decisiones
- Puntos: victoria 3, empate 1, derrota 0.
- Columnas de `posiciones(base)`: `equipo, pj, pg, pe, pp, gf, gc, dg, puntos`.
- Desempate: `puntos` DESC, `dg` DESC, `gf` DESC, `equipo` ASC.
- Partidos sin ambos goles cargados (`NULL`) se ignoran; equipos sin partidos jugados quedan afuera.
- `python liga.py` mantiene la salida de goles por fecha y agrega la tabla de posiciones debajo.
- Sin filtros: siempre se calcula el torneo completo.

## Historias de usuario

| ID | Como | Quiero | Para |
|---|---|---|---|
| HU-1 | usuario del módulo | consultar la tabla de posiciones del torneo | ver el ranking actualizado de equipos según los partidos jugados |

## Criterios de aceptación

| ID | Historia | Dado | Cuando | Entonces |
|---|---|---|---|---|
| CA-1 | HU-1 | los partidos de `data/partidos.csv` cargados en memoria | se ejecuta `posiciones(base)` | devuelve `(equipo, pj, pg, pe, pp, gf, gc, dg, puntos)` con puntaje 3/1/0 y los totales correctos |
| CA-2 | HU-1 | equipos empatados en puntos, en `dg` y en `gf` | se ejecuta `posiciones(base)` | ordena por `puntos` DESC, `dg` DESC, `gf` DESC y `equipo` ASC |
| CA-3 | HU-1 | partidos sin jugar (ambos goles `NULL`), incluyendo un equipo sin partidos jugados | se ejecuta `posiciones(base)` | ignora esos partidos y excluye al equipo sin partidos jugados |
| CA-4 | HU-1 | un partido con solo uno de los goles cargado (`NULL` parcial) | se ejecuta `posiciones(base)` | ignora ese partido incompleto sin alterar la tabla |

## Fuera de alcance
- Filtros por fecha, equipo o condición de local/visitante.
- Equipos sin partidos jugados en la tabla.
- Exportación a otros formatos (CSV, JSON, HTML).
