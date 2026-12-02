# Análisis de Datos Meteorológicos con DuckDB

## Descripción
Proyecto de análisis de datos meteorológicos de cuatro ciudades argentinas durante el año 2024, utilizando Python, SQL y DuckDB.

## Tecnologías
- Python
- DuckDB
- Pandas
- CSV

## Datos
Los datos fueron obtenidos de la API histórica de Open-Meteo para:
- Buenos Aires
- Córdoba
- Mendoza
- Bariloche

El conjunto contiene 1.464 registros con información de temperaturas máximas, mínimas y medias, precipitaciones y fechas.

## Instalación

Instalar las dependencias:

pip install -r requirements.txt

## Ejecución

Colocar el archivo datos_climaticos.csv en la misma carpeta que el script y ejecutar:

python analisis_clima.py

## Análisis realizados

1. Temperatura promedio anual por ciudad.
2. Temperaturas promedio por mes y ciudad.
3. Temperaturas máximas históricas por ciudad.
4. Cantidad de días con temperaturas extremas.
5. Precipitaciones acumuladas y promedio diario por ciudad.

## Resultados principales

- Córdoba registró la mayor temperatura promedio anual: 17,93 °C.
- Córdoba alcanzó la máxima más alta: 40 °C.
- Bariloche registró la mayor cantidad de días extremos: 210.
- Buenos Aires presentó la mayor precipitación acumulada: 1.096,8 mm.
- Mendoza registró la menor precipitación acumulada: 142,7 mm.

## Tecnología de almacenamiento

DuckDB consulta directamente el archivo CSV mediante read_csv_auto y utiliza una base de datos en memoria. No se generan archivos binarios de base de datos.

Los resultados de las consultas se exportan automáticamente a archivos CSV dentro de la carpeta resultados.

## Estructura del proyecto

- analisis_clima.py
- datos_climaticos.csv
- requirements.txt
- README.md
- resultados/

## Reproducibilidad

Para reproducir el análisis, descargar el repositorio, instalar las dependencias y ejecutar el script siguiendo las instrucciones anteriores.
