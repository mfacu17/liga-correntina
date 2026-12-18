# Revisión: Tabla de posiciones (`datos/`)

**Spec:** `datos/specs/tabla-posiciones/spec.md`
**Resultado:** Aprobada con observaciones menores (sin desvíos bloqueantes).

## Historias de usuario

| ID | Estado | Prueba E2E |
|---|---|---|
| HU-1 | Cumplida | `test_hu1_muestra_tabla_de_posiciones_ordenada` (`datos/tests/test_e2e.py:18-34`) |

Se mantiene además `test_el_script_corre_de_punta_a_punta` (`datos/tests/test_e2e.py:11-14`), verificando que no se rompió la salida previa de goles por fecha.

## Criterios de aceptación

| ID | Estado | Test |
|---|---|---|
| CA-1 | Cumplido | `test_ca1_calcula_tabla_de_posiciones_desde_csv` (`datos/tests/test_liga.py:21-35`) |
| CA-2 | Cumplido | `test_ca2_ordena_por_puntos_dg_gf_y_equipo` (`datos/tests/test_liga.py:38-57`) — ejercita los 4 criterios de desempate (`puntos`, `dg`, `gf`, `equipo`) |
| CA-3 | Cumplido | `test_ca3_excluye_partidos_sin_jugar_y_equipos_sin_jugados` (`datos/tests/test_liga.py:60-72`) |
| CA-4 | Cumplido | `test_ca4_ignora_partidos_con_un_solo_gol_cargado` (`datos/tests/test_liga.py:75-87`) — cubre ambos casos de `NULL` parcial `(2, None)` y `(None, 3)` |

## T3 (prueba humana) antes de los E2E

- T3 figura marcada como completada (`[x]`) en `datos/specs/tabla-posiciones/tasks.md:11`.
- Nota objetiva: al revisar solo los archivos en disco (sin historial git ni timestamps), se confirma que está marcada, pero no es posible verificar mecánicamente que se haya marcado antes de escribir `datos/tests/test_e2e.py`.

## Tareas en `tasks.md`

- Todas las tareas (T1 a T5) están marcadas `[x]` (`datos/specs/tabla-posiciones/tasks.md:9-13`) y coinciden con lo implementado:
  - T1: 4 tests unitarios (`CA-1` a `CA-4`) en `datos/tests/test_liga.py`.
  - T2: `datos/sql/posiciones.sql`, `posiciones()` y salida en `__main__` en `datos/liga.py`.
  - T3: marcada.
  - T4: E2E de `HU-1` en `datos/tests/test_e2e.py`.
  - T5: documentación agregada en `datos/README.md:14-18` y estado actualizado a `implementada` en `datos/specs/tabla-posiciones/spec.md:4`.

## Casos borde sin test

- **Sin partidos jugados** (tabla `partidos` vacía o todos los partidos con goles `NULL`): `posiciones(base)` debería devolver `[]`; no tiene test explícito.
- **Empate `0-0`**: si bien el valor `0` aparece en otros marcadores, no hay un caso de empate sin goles que valide ambos goles en `0` (`pe=1`, `gf=0`, `gc=0`, `dg=0`, `puntos=1`).
- **Nombres de equipo mayores a 14 caracteres en consola**: en `datos/liga.py:50-52` el ancho fijo `{equipo:<14}` desalinearía las columnas si hubiera nombres más largos (menor, solo presentación).

## Código escrito solo para que un test pase

- No se encontró. Tanto `datos/sql/posiciones.sql` como `datos/liga.py` implementan la lógica de forma genérica sin valores hardcodeados ni ramas artificiales.

## Cambios fuera del alcance de la spec

- No se encontraron. Solo se tocaron archivos del módulo `datos/` previstos en `plan.md` y `tasks.md`.

## Cumplimiento de estándares (`general.md` y `datos.md`)

### Cumplido
- **Nombres:** `snake_case` en Python y SQL, `UPPER_SNAKE_CASE` en constantes (`RAIZ`, `SCRIPT`), sin tildes ni ñ en identificadores, dominio en español, tests nombrados `test_ca<N>_<frase>` y E2E con `@pytest.mark.e2e`.
- **Límites:**
  - Funciones ≤ 20 líneas (`posiciones`: 3 líneas; `_crear_base`: 8; `test_ca1`: 15; `test_ca2`: 20 — justo en el límite; `test_ca3`: 13; `test_ca4`: 13; `test_hu1`: 18 con decorador).
  - Parámetros ≤ 3 en todas las funciones (0 a 2).
  - Anidamiento ≤ 2 niveles (`if __name__` -> `for` en `datos/liga.py:45-52`; 0 niveles en tests).
  - Archivo de código ≤ 150 líneas (`datos/liga.py`: 52 líneas).
  - Consulta SQL ≤ 25 líneas (`datos/sql/posiciones.sql`: 22 líneas).
  - Archivos de test ≤ 200 líneas (`datos/tests/test_liga.py`: 87; `datos/tests/test_e2e.py`: 34).
- **Arquitectura (`datos.md`):** SQL separado en `datos/sql/posiciones.sql`; `posiciones(base)` solo delega en `consultar(base, "posiciones")`; SQLite en memoria; sin dependencias nuevas; `pathlib.Path` sin concatenación de rutas. (Crear `sql/posiciones.sql` además de editar `liga.py` responde a `datos.md:28-29`, que prevalece sobre la regla general de un archivo de código según `general.md:4`).
- **SQL (`datos.md`):** palabras clave en MAYÚSCULA, una cláusula por línea, columnas explícitas (sin `SELECT *`), alias siempre con `AS`, tratamiento explícito de `NULL` (`WHERE goles_local IS NOT NULL AND goles_visitante IS NOT NULL`).
- **Python (`datos.md`):** `posiciones` (`datos/liga.py:40-41`) tiene type hints y docstring de una línea; `_crear_base` (`datos/tests/test_liga.py:7`) tiene type hints.
- **Tests (`general.md`):** estructura Dado / Cuando / Entonces, independientes entre sí, sin `if`/`for` dentro de los tests, un solo E2E nuevo para la historia principal, sin modificar tests previos.

### Desvíos u observaciones menores
- `datos/tests/test_liga.py:21,38,60,75` y `datos/tests/test_e2e.py:18`: las funciones de test nuevas no incluyen type hint de retorno (`-> None`). `docs/estandares/datos.md:43` indica "Type hints en funciones nuevas" (aunque sigue el estilo de los tests preexistentes del módulo).
- `datos/liga.py:40`: el nombre `posiciones` es sustantivo en lugar de verbo + objeto (`docs/estandares/general.md:27`), pero sigue la convención del módulo (`goles_por_fecha` en `docs/estandares/datos.md:10`) y lo definido explícitamente en `spec.md:11`.
- `datos/liga.py:50,52`: los anchos de formato (`14`, `2`, `3`) se repiten como literales entre el encabezado y las filas; `docs/estandares/general.md:29` desaconseja números mágicos sin constante (observación menor de formato de salida).
- `datos/tests/test_liga.py:9-13`: `_crear_base` duplica el `CREATE TABLE partidos` de `datos/liga.py:11-14` para armar fixtures en memoria (aceptable para aislar los tests unitarios del CSV).
- `datos/tests/test_liga.py:3-4`: importa el módulo `liga` completo y a la vez `from liga import cargar, goles_por_fecha` (menor, probable resto de la fase rojo T1 para evitar `ImportError`).
