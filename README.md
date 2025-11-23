# 🛰️ Alerta Temprana de Sequía – Natagaima y Ataco (Tolima)
**Proyecto desarrollado por:** Edison Stiven Poloche Veloza  
**Año:** 2025  
**Tecnologías:** Google Earth Engine · Streamlit · Python · Machine Learning Geoespacial

---

## 📍 Descripción general
Este proyecto implementa un sistema **web de alerta temprana de sequía** para el municipio de **Natagaima** y zona rural hacia **Ataco** (Tolima).  
El objetivo es brindar a agricultores, UMATA y entidades locales una herramienta de **visualización rápida**, **alertas de riesgo** y **suscripción** para recibir avisos anticipados cuando se detecten niveles críticos de sequía.

La plataforma combina análisis satelital, procesamiento geoespacial y una interfaz web simple y accesible.

---

## 🛰️ Datos satelitales (Google Earth Engine)
El mapa de sequía fue generado en Google Earth Engine utilizando índices espectrales apropiados para sequía agrícola.

**Detalles del dataset:**
- **Área:** Natagaima – Ataco (Tolima)
- **Fecha de procesamiento:** Noviembre 2025  
- **Producto exportado:** `AlertaSequiaNatagaima2025.tif`
- **Clasificación visual:**  
  - 🔴 **Rojo = riesgo inmediato (regar YA)**  
  - 🟡 Amarillo = vigilancia  
  - 🟢 Verde = condiciones normales  

Este archivo es cargado en la aplicación para permitir su visualización desde cualquier dispositivo.

---

## 🌐 Aplicación web (Streamlit)
La interfaz web está construida con **Streamlit**, permitiendo:

### ✔ Visualización del mapa de sequía  
El archivo TIFF es renderizado directamente en el navegador, mostrando las zonas críticas en rojo.

### ✔ Formulario de suscripción  
Los usuarios pueden registrarse para recibir alertas.  
La suscripción tiene un costo anual de **$120.000 COP**.

### ✔ Almacenamiento automático  
Los suscriptores son guardados en un archivo CSV dentro de Google Drive (o repositorio sincronizado).

---

## 📂
---

## ▶️ Cómo ejecutar el proyecto localmente

### **1. Clonar el repositorio**
```bash
git clone https://github.com/espolchev-ai/alerta-sequia-natagaima.git
cd alerta-sequia-natagaima
 Estructura del repositorio
 pip install -r requirements.txt
streamlit run app.py

