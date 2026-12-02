
import duckdb
import pandas as pd
import time
from pathlib import Path

# Configuración
ARCHIVO = "datos_climaticos.csv"
CARPETA_RESULTADOS = Path("resultados")
CARPETA_RESULTADOS.mkdir(exist_ok=True)

if not Path(ARCHIVO).exists():
    raise FileNotFoundError(f"No se encontró el archivo {ARCHIVO}")

# Conexión DuckDB en memoria
conexion = duckdb.connect(database=":memory:")

# Lectura directa del CSV
conexion.execute("""
    CREATE VIEW clima AS
    SELECT
        CAST(fecha AS DATE) AS fecha,
        TRY_CAST(temperatura_max AS DOUBLE) AS temperatura_max,
        TRY_CAST(temperatura_min AS DOUBLE) AS temperatura_min,
        TRY_CAST(temperatura_media AS DOUBLE) AS temperatura_media,
        TRY_CAST(precipitacion AS DOUBLE) AS precipitacion,
        ciudad
    FROM read_csv_auto('datos_climaticos.csv')
""")

# Medición del tiempo de lectura real
inicio = time.perf_counter()

conexion.execute("""
    SELECT COUNT(*) FROM clima
""").fetchone()

tiempo_carga = time.perf_counter() - inicio

# Limpieza de datos
conexion.execute("""
    CREATE VIEW clima_limpio AS
    SELECT *
    FROM clima
    WHERE temperatura_max IS NOT NULL
      AND temperatura_min IS NOT NULL
      AND temperatura_media IS NOT NULL
      AND precipitacion IS NOT NULL
""")

# Control de calidad
print("\n--- CONTROL DE DATOS ---")

control = conexion.execute("""
    SELECT
        COUNT(*) AS total_registros,
        COUNT(*) FILTER (WHERE temperatura_max IS NULL) AS nulos_maxima,
        COUNT(*) FILTER (WHERE temperatura_min IS NULL) AS nulos_minima,
        COUNT(*) FILTER (WHERE temperatura_media IS NULL) AS nulos_media,
        COUNT(*) FILTER (WHERE precipitacion IS NULL) AS nulos_precipitacion
    FROM clima
""").df()

print(control.to_string(index=False))

# Consultas analíticas
consultas = {
    "01_temperatura_promedio": """
        SELECT ciudad,
        ROUND(AVG(temperatura_media), 2) AS temperatura_promedio
        FROM clima_limpio
        GROUP BY ciudad
        ORDER BY temperatura_promedio DESC
    """,

    "02_promedios_mensuales": """
        SELECT ciudad, MONTH(fecha) AS mes,
        ROUND(AVG(temperatura_media), 2) AS promedio_mensual
        FROM clima_limpio
        GROUP BY ciudad, MONTH(fecha)
        ORDER BY ciudad, mes
    """,

    "03_maximas_historicas": """
        SELECT ciudad, fecha, temperatura_max
        FROM clima_limpio
        QUALIFY ROW_NUMBER() OVER (
            PARTITION BY ciudad
            ORDER BY temperatura_max DESC
        ) = 1
        ORDER BY temperatura_max DESC
    """,

    "04_dias_extremos": """
        SELECT ciudad, COUNT(*) AS dias_extremos
        FROM clima_limpio
        WHERE temperatura_max >= 35
           OR temperatura_min <= 5
        GROUP BY ciudad
        ORDER BY dias_extremos DESC
    """,

    "05_precipitaciones": """
        SELECT ciudad,
        ROUND(SUM(precipitacion), 2) AS precipitacion_anual,
        ROUND(AVG(precipitacion), 2) AS precipitacion_diaria_promedio
        FROM clima_limpio
        GROUP BY ciudad
        ORDER BY precipitacion_anual DESC
    """
}

print("\n--- RESULTADOS DEL ANÁLISIS ---")

tiempos = []

for nombre, sql in consultas.items():

    inicio = time.perf_counter()

    resultado = conexion.execute(sql).df()

    tiempo = time.perf_counter() - inicio
    tiempos.append(tiempo)

    print(f"\n{nombre.upper()}")
    print(resultado.to_string(index=False))

    resultado.to_csv(
        CARPETA_RESULTADOS / f"{nombre}.csv",
        index=False
    )

    print(f"Tiempo de ejecución: {tiempo:.6f} segundos")

# Resumen de rendimiento
print("\n--- RENDIMIENTO ---")
print(f"Tiempo de lectura: {tiempo_carga:.6f} segundos")
print(f"Tiempo total de consultas: {sum(tiempos):.6f} segundos")

conexion.close()

print("\nAnálisis finalizado correctamente.")
