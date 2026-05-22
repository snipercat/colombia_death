# main.py
import streamlit as st
# Importamos la función de la carpeta vistas
from vistas import muertes_genero_causa as muerte_gen_cau

# Configuración de la página de Streamlit
st.set_page_config(page_title="Proyecto Final Data Engineering", layout="wide")

# Menú lateral para navegar (por si después tu hermano añade más vistas)
st.sidebar.title("Navegación")
opcion = st.sidebar.radio("Ir a:", ["Inicio", "Muertes por género y causa"])

if opcion == "Inicio":
    st.title("Bienvenido al Proyecto Final")
    st.write("Esta aplicación web interactiva procesa y transforma datos usando Pandas y Plotly.")
    st.info("Selecciona 'Muertes por género y causa' en el menú de la izquierda para comenzar.")
elif opcion == "Muertes por género y causa":
    # Llamamos a la vista que guardamos en la carpeta
    muerte_gen_cau.render_vista()