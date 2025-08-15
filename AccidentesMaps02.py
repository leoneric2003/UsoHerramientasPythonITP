

# Alumno: Eric León Olivares
# Fecha: 06/07/2025

# Mostrar la dispersión de accidentes en función de la ubicación geográfica. 
# El propósito es visualizar las zonas con mayor concentración de accidentes 
# en un mapa de dispersión, para focalizar acciones en puntos críticos.

###
# Ahora se usara un mapa real de las calles
# Se usa folium es una biblioteca de Python utilizada para crear 
# mapas interactivos con Leaflet.js, una librería JavaScript popular para mapas. 
# Esta herramienta es especialmente útil en el análisis y visualización 
# geoespacial de datos dentro del ecosistema de ciencia de datos en Python.


from pathlib import Path
import pandas as pd
import folium
from folium.plugins import MarkerCluster



# Carpeta del script .py (si ejecutas el .py directamente)
BASE_DIR = Path(__file__).resolve().parent
csv_path = BASE_DIR / "AccidentesHgo_2023.csv"

# Lectura del archivo de datos
df = pd.read_csv(csv_path, encoding="latin1")


# Seleccionar y normalizar coordenadas
coords = df[['LATITUD', 'LONGITUD']].copy()
coords['LATITUD'] = pd.to_numeric(coords['LATITUD'], errors='coerce')
coords['LONGITUD'] = pd.to_numeric(coords['LONGITUD'], errors='coerce')
coords = coords.dropna()
coords = coords[
    coords['LATITUD'].between(-90, 90) &
    coords['LONGITUD'].between(-180, 180)
]

# Mapa centrado de Pachuca
mapa = folium.Map(location=[20.11697, -98.73329], zoom_start=12, tiles='OpenStreetMap')

# Clúster de puntos
cluster = MarkerCluster().add_to(mapa)

# Añadir marcadores
for lat, lon in zip(coords['LATITUD'], coords['LONGITUD']):
    folium.Marker(location=[lat, lon]).add_to(cluster)

# Guardar
mapa.save("mapa_accidentes01.html")
