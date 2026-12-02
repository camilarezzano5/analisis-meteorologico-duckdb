# Análisis de Datos Meteorológicos con DuckDB y Python

## 1. Descripción del proyecto

Este proyecto consiste en el análisis de datos meteorológicos de cuatro ciudades de Argentina durante el año 2024, utilizando Python, Pandas y DuckDB.

El objetivo es consultar, limpiar y analizar datos climáticos directamente desde archivos CSV, aprovechando las capacidades de DuckDB como motor de consultas analíticas embebido.

## 2. Fuente de datos

Los datos fueron obtenidos mediante la API histórica de Open-Meteo:

https://archive-api.open-meteo.com/v1/archive

Se analizaron cuatro ubicaciones:

- Buenos Aires
- Córdoba
- Mendoza
- Bariloche

El dataset contiene 1.464 registros correspondientes a 366 días de 2024 para las cuatro ciudades.

### Variables utilizadas

- `fecha`: fecha del registro.
- `temperatura_max`: temperatura máxima diaria.
- `temperatura_min`: temperatura mínima diaria.
- `temperatura_media`: temperatura media diaria.
- `precipitacion`: precipitación diaria.
- `ciudad`: ubicación geográfica.

Los datos representan las coordenadas de referencia seleccionadas para cada ciudad y no necesariamente registros de estaciones meteorológicas oficiales.

## 3. Tecnologías utilizadas

- Python
- DuckDB
- Pandas
- CSV
- SQL

## 4. Estructura del repositorio

```text
analisis-meteorologico-duckdb/
│
├── analisis_clima.py
├── datos_climaticos.csv
├── README.md
├── requirements.txt
└── resultados.zip
```

## 5. Instalación y ejecución

### Requisitos previos

Tener instalado Python 3 y Git.

### Clonar el repositorio

```bash
git clone https://github.com/camilarezzano5/analisis-meteorologico-duckdb.git
```

Ingresar a la carpeta:

```bash
cd analisis-meteorologico-duckdb
```

### Instalar dependencias

```bash
pip install -r requirements.txt
```

### Ejecutar el análisis

```bash
python analisis_clima.py
```

El script lee directamente el archivo CSV mediante DuckDB y genera los resultados de las consultas en formato CSV dentro de la carpeta `resultados`.

## 6. Implementación con DuckDB

El análisis utiliza una conexión en memoria:

```python
conexion = duckdb.connect(database=":memory:")
```

Los datos se consultan directamente desde el archivo CSV mediante:

```sql
CREATE VIEW clima AS
SELECT *
FROM read_csv_auto('datos_climaticos.csv');
```

Se realizan conversiones de tipos de datos, controles de valores nulos y limpieza de registros incompletos.

No se utiliza una base de datos SQL externa ni se genera un archivo binario de base de datos.

## 7. Consultas analíticas realizadas

Se implementaron cinco consultas diferentes:

1. **Temperatura promedio anual por ciudad:** permite comparar las temperaturas medias entre las ubicaciones.
2. **Promedios mensuales:** analiza la evolución de la temperatura durante el año.
3. **Máximas históricas:** identifica la temperatura máxima registrada y su fecha para cada ciudad.
4. **Días extremos:** cuenta los días con temperaturas máximas iguales o superiores a 35 °C o mínimas iguales o inferiores a 5 °C.
5. **Precipitaciones:** calcula la precipitación acumulada anual y el promedio diario por ciudad.

## 8. Principales resultados

### Temperatura promedio anual

| Ciudad | Temperatura promedio |
|---|---:|
| Córdoba | 17,93 °C |
| Buenos Aires | 17,68 °C |
| Mendoza | 17,56 °C |
| Bariloche | 8,87 °C |

### Temperaturas máximas registradas

| Ciudad | Máxima | Fecha |
|---|---:|---|
| Córdoba | 40,0 °C | 30/09/2024 |
| Mendoza | 38,6 °C | 02/02/2024 |
| Buenos Aires | 36,1 °C | 03/02/2024 |
| Bariloche | 34,9 °C | 22/01/2024 |

### Precipitaciones acumuladas

| Ciudad | Precipitación anual |
|---|---:|
| Buenos Aires | 1.096,8 mm |
| Bariloche | 1.073,0 mm |
| Córdoba | 752,8 mm |
| Mendoza | 142,7 mm |

## 9. Rendimiento

En una ejecución realizada en Google Colab se obtuvieron los siguientes tiempos:

- Lectura del CSV: aproximadamente 0,093 segundos.
- Tiempo total de las cinco consultas: aproximadamente 0,447 segundos.

Estos valores corresponden a una ejecución particular y pueden variar según el equipo y el entorno de ejecución.

## 10. Conclusiones

DuckDB permitió realizar consultas analíticas directamente sobre archivos CSV, sin necesidad de importar los datos a un servidor de bases de datos tradicional.

El análisis permitió comparar temperaturas, identificar valores máximos, reconocer días con condiciones térmicas extremas y estudiar las precipitaciones de las cuatro ciudades.

El proyecto demuestra la utilidad de DuckDB como motor embebido para el procesamiento y análisis eficiente de datos.

## 11. Reproducibilidad

Para replicar el análisis es necesario clonar el repositorio, instalar las dependencias indicadas en `requirements.txt` y ejecutar el script `analisis_clima.py`.

Los datos de entrada se encuentran incluidos en el repositorio, por lo que no es necesario descargarlos nuevamente.

Los resultados de las consultas se exportan automáticamente a archivos CSV.
