import sqlite3

import liga
from liga import cargar, goles_por_fecha


def _crear_base(filas: list[tuple]) -> sqlite3.Connection:
    base = sqlite3.connect(":memory:")
    base.execute(
        "CREATE TABLE partidos (fecha INTEGER, local TEXT, visitante TEXT,"
        " goles_local INTEGER, goles_visitante INTEGER)"
    )
    base.executemany("INSERT INTO partidos VALUES (?, ?, ?, ?, ?)", filas)
    return base


def test_suma_los_goles_de_los_partidos_jugados():
    assert goles_por_fecha(cargar()) == [(1, 10), (2, 8)]


def test_ca1_calcula_tabla_de_posiciones_desde_csv():
    base = cargar()

    resultado = liga.posiciones(base)

    assert resultado == [
        ("boca-unidos", 2, 1, 1, 0, 4, 1, 3, 4),
        ("sportivo", 2, 1, 1, 0, 3, 1, 2, 4),
        ("camba-cua", 2, 1, 1, 0, 4, 3, 1, 4),
        ("mandiyu", 2, 1, 1, 0, 2, 1, 1, 4),
        ("alvear", 2, 1, 0, 1, 1, 3, -2, 3),
        ("boca", 2, 0, 2, 0, 3, 3, 0, 2),
        ("river", 2, 0, 0, 2, 1, 3, -2, 0),
        ("curupay", 2, 0, 0, 2, 0, 3, -3, 0),
    ]


def test_ca2_ordena_por_puntos_dg_gf_y_equipo():
    base = _crear_base([
        (1, "zeta", "psi", 3, 1),
        (1, "omega", "eps", 2, 0),
        (1, "delta", "alfa", 1, 1),
        (1, "tau", "rho", 1, 0),
    ])

    resultado = liga.posiciones(base)

    assert resultado == [
        ("zeta", 1, 1, 0, 0, 3, 1, 2, 3),
        ("omega", 1, 1, 0, 0, 2, 0, 2, 3),
        ("tau", 1, 1, 0, 0, 1, 0, 1, 3),
        ("alfa", 1, 0, 1, 0, 1, 1, 0, 1),
        ("delta", 1, 0, 1, 0, 1, 1, 0, 1),
        ("rho", 1, 0, 0, 1, 0, 1, -1, 0),
        ("psi", 1, 0, 0, 1, 1, 3, -2, 0),
        ("eps", 1, 0, 0, 1, 0, 2, -2, 0),
    ]


def test_ca3_excluye_partidos_sin_jugar_y_equipos_sin_jugados():
    base = _crear_base([
        (1, "mandiyu", "boca", 2, 0),
        (2, "mandiyu", "river", None, None),
        (2, "alvear", "curupay", None, None),
    ])

    resultado = liga.posiciones(base)

    assert resultado == [
        ("mandiyu", 1, 1, 0, 0, 2, 0, 2, 3),
        ("boca", 1, 0, 0, 1, 0, 2, -2, 0),
    ]


def test_ca4_ignora_partidos_con_un_solo_gol_cargado():
    base = _crear_base([
        (1, "mandiyu", "boca", 1, 0),
        (2, "mandiyu", "river", 2, None),
        (2, "alvear", "curupay", None, 3),
    ])

    resultado = liga.posiciones(base)

    assert resultado == [
        ("mandiyu", 1, 1, 0, 0, 1, 0, 1, 3),
        ("boca", 1, 0, 0, 1, 0, 1, -1, 0),
    ]
