import streamlit as st
import os
from datetime import datetime
import pandas as pd

# Título y configuración
st.set_page_config(page_title="Alerta Sequía Natagaima", layout="centered")
st.title("ALERTA TEMPRANA DE SEQUÍA")
st.markdown("**Plátano y Limón Tahití – Natagaima y Ataco**")
st.markdown("**Mapa actualizado: 23 de noviembre 2025**")

ruta = "/content/drive/MyDrive/AlertaSequiaNatagaima2025.tif"   

if os.path.exists(ruta):
    st.image(ruta, use_column_width=True)
    st.success("Mapa cargado correctamente – Rojo = riega YA")
else:
    st.error(f"No se encontró el archivo en: {ruta}")
    st.info("Posibles soluciones:\n1. Cambia el nombre exacto aquí arriba\n2. Mueve el archivo a la carpeta raíz de Mi Unidad\n3. Ejecuta de nuevo la exportación en Earth Engine")

st.markdown("---")

st.header("Recibe esta alerta cada lunes por WhatsApp")
st.write("**Solo $120.000 al año** ($10.000 al mes)")

with st.form("form_suscripcion"):
    col1, col2 = st.columns(2)
    with col1:
        nombre = st.text_input("Nombre completo")
    with col2:
        celular = st.text_input("Celular WhatsApp", placeholder="+57300xxxxxxx")
    
    vereda = st.text_input("Vereda o nombre de tu finca")
    
    enviado = st.form_submit_button("¡Suscribirme ahora!", type="primary")
    
    if enviado:
        nuevo = {
            "Fecha": datetime.now().strftime("%Y-%m-%d %H:%M"),
            "Nombre": nombre,
            "Celular": celular,
            "Vereda/Finca": vereda
        }
        archivo_csv = "/content/drive/MyDrive/suscripciones_sequia.csv"
        if not os.path.exists(archivo_csv):
            pd.DataFrame([nuevo]).to_csv(archivo_csv, index=False)
        else:
            pd.DataFrame([nuevo]).to_csv(archivo_csv, mode='a', header=False, index=False)
        
        st.success(f"¡Listo {nombre}! Te llega la primera alerta este lunes 📲")
        st.balloons()

st.markdown("---")
st.caption("Desarrollado por Edison Stiven Poloche Veloza estudiante de Ingeniería Forestal – Universidad del Tolima")
