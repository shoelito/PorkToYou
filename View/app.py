import streamlit as st
import requests

#Vistas
from LeftSliderBar import crear_sidebar
from IngresarCerdos import ingresar_cerdos
from Alimentacion import alimentacion
from Sanidad import sanidad
from Produccion import produccion
from Economia import economia

# FastAPI por defecto corre en el puerto 8000
st.set_page_config(page_title="PorkToYou", page_icon="🐖", layout="wide")
API_URL = "http://localhost:8000"

crear_sidebar()

if st.session_state.seccion_activa == "Inicio":
    st.title("PorkToYou Ltda")
    st.subheader("Bienvenido a la aplicación")
    st.info("Por favor, selecciona una opción en el menú de la izquierda.")
    
elif st.session_state.seccion_activa == "Ingresar Cerdos":
    ingresar_cerdos()

elif st.session_state.seccion_activa == "Alimentacion":
    alimentacion()

elif st.session_state.seccion_activa == "Sanidad":
    sanidad()

elif st.session_state.seccion_activa == "Producción":
    produccion()

elif st.session_state.seccion_activa == "Economia":
    economia()




# Botón para probar la conexión con la API
#if st.button("Probar conexión con FastAPI"):
#    try:
#        response = requests.get(f"{API_URL}/")
#        if response.status_code == 200:
#            st.success(f"Respuesta de la API: {response.json()['mensaje']}")
#        else:
#            st.error("La API respondió, pero con error.")
#    except Exception as e:
#        st.error(f"No se pudo conectar a la API. ¿Está corriendo? Error: {e}")

# Botón para probar la conexión hasta la Base de Datos
#if st.button("Probar conexión con MongoDB"):
#    try:
#        response = requests.get(f"{API_URL}/test-db")
#        if response.status_code == 200:
#            st.success("¡Todo el flujo funciona! Streamlit -> FastAPI -> MongoDB")
#            st.json(response.json())
#        else:
#            st.error(f"Error en la BD: {response.json().get('detail')}")
#    except Exception as e:
#        st.error("Error conectando con la API.")