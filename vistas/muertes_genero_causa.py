import streamlit as st
import pandas as pd
import plotly.express as px

def render_vista():

    st.title("Dashboard de Análisis de Datos")


    df = pd.read_excel("datos/Anexo1.NoFetal2019_CE_15-03-23.xlsx")

    # Mapear los códigos de SEXO a nombres legibles
    gender_map = {1: "Hombre", 2: "Mujer", 3: "Desconocido"}
    df["SEXO_TEXTO"] = df["SEXO"].map(gender_map).fillna("Desconocido")

    # 2. Crear el filtro dinámico en la barra lateral
    # Convertimos los sexos únicos a una lista de Python
    available_genders = list(df["SEXO_TEXTO"].unique())
    # Insertamos "Todos" al principio de la lista (posición 0)
    available_genders.insert(0, "Todos")

    selected_gender = st.sidebar.selectbox("Sexo:", available_genders)

    # Filtrar el DataFrame según la selección
    if selected_gender == "Todos":
        # Si elige "Todos", el DataFrame filtrado es una copia del original completo
        df_filtered = df.copy()
    else:
        # Si elige un sexo específico, filtramos la tabla
        df_filtered = df[df["SEXO_TEXTO"] == selected_gender]

    # 3. Agrupar los datos para contar las muertes por manera
    # Agrupamos por MANERA_MUERTE y contamos las ocurrencias
    df_counts = df_filtered.groupby("MANERA_MUERTE").size().reset_index(name="CANTIDAD")

    # 4. Crear la gráfica de barras con Plotly
    fig = px.bar(
        df_counts, 
        x="MANERA_MUERTE", 
        y="CANTIDAD",
        title=f"Número de Muertes por Manera - Filtro: {selected_gender}",
        labels={"MANERA_MUERTE": "Manera de Muerte", "CANTIDAD": "Cantidad de Casos"}
    )

    # Mostrar la gráfica en la app de Streamlit
    st.plotly_chart(fig)