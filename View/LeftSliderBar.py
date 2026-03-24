import streamlit as st

def crear_sidebar():
    pool_de_iconos = [
        "🐖", "🌾", "💉", "⚖️", "💰"
    ]

    if 'seccion_activa' not in st.session_state:
        st.session_state.seccion_activa = "Inicio"

    # 2. Dibujar el menú
    with st.sidebar:
        st.header("Menú Principal")
        st.write("Selecciona una opción:")
        st.markdown("---")

        # Botones
        if st.button(f"{pool_de_iconos[0]} Ingresar Cerdos", use_container_width=True):
            st.session_state.seccion_activa = "Ingresar Cerdos"
        if st.button(f"{pool_de_iconos[1]} Alimentacion", use_container_width=True):
            st.session_state.seccion_activa = "Alimentacion"
        if st.button(f"{pool_de_iconos[2]} Sanidad", use_container_width=True):
            st.session_state.seccion_activa = "Sanidad"
        if st.button(f"{pool_de_iconos[3]} Producción", use_container_width=True):
            st.session_state.seccion_activa = "Producción"
        if st.button(f"{pool_de_iconos[4]} Economia", use_container_width=True):
            st.session_state.seccion_activa = "Economia"