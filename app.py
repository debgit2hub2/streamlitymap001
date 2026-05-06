import streamlit as st
import folium
from streamlit_folium import st_folium

st.title("Mapa con Streamlit + Leaflet")

# Crear mapa centrado (ej: Colombia)
m = folium.Map(location=[3.45, -76.53], zoom_start=10)
locations = [
    [3.45, -76.53],
    [3.40, -76.50],
]

for loc in locations:
    folium.Marker(location=loc).add_to(m)
# Agregar marcador
folium.Marker(
    location=[3.45, -76.53],
    popup="Cali",
    tooltip="Click aquí"
).add_to(m)
html = "<b>Ubicación</b><br><img src='https://via.placeholder.com/100'>"
folium.Marker([3.45, -76.53], popup=html).add_to(m)
# Mostrar mapa en Streamlit
st_data = st_folium(m, width=700, height=500)

# Mostrar info de interacción
st.write(st_data)