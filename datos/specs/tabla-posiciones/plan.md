# Plan: Tabla de posiciones

**Módulo:** `datos/`
**Spec:** `spec.md`

## Archivo de código
Según `docs/estandares/datos.md` y `datos/README.md`:

- `datos/sql/posiciones.sql` (consulta SQL)
- `datos/liga.py` (función `posiciones` e impresión en `__main__`)

## Enfoque
- Escribir `sql/posiciones.sql` con un CTE `encuentros` que proyecta cada partido jugado (`goles_local IS NOT NULL AND goles_visitante IS NOT NULL`) dos veces con `UNION ALL` (una como local y otra como visitante).
- Agrupar por `equipo` para calcular `pj, pg, pe, pp, gf, gc, dg, puntos` y ordenar por `puntos DESC, dg DESC, gf DESC, equipo ASC`.
- Agregar `posiciones(base: sqlite3.Connection) -> list[tuple]` en `liga.py` delegando en `consultar(base, "posiciones")`, y mostrar la tabla debajo de los goles por fecha al correr `liga.py`.

## Estándares que aplican
- `datos.md`: SQL en `sql/posiciones.sql`, máximo 25 líneas, palabras clave en MAYÚSCULA, una cláusula por línea, columnas explícitas, alias con `AS`.
- `datos.md` y `general.md`: `snake_case`, type hints y docstring de una línea en funciones nuevas, máximo 20 líneas por función, 150 por archivo de código y 200 por test.
- Tests con `pytest`: `test_ca<N>_<frase>` en `tests/test_liga.py` y E2E en `tests/test_e2e.py` con `@pytest.mark.e2e`.

## Riesgos y casos borde
- Partido con un solo gol `NULL`: exigir ambos goles `IS NOT NULL` evita contar partidos incompletos o sumar `NULL`.
- No romper el E2E actual de `liga.py`: conservar intacta la impresión de `Fecha X: Y goles`.
