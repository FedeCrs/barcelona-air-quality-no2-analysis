# Análisis de la calidad del aire en Barcelona – NO₂ (2019–2025)

Proyecto de análisis de datos y visualización interactiva sobre la evolución del dióxido de nitrógeno (NO₂) en Barcelona utilizando datos abiertos del Ayuntamiento de Barcelona.

El proyecto incluye un pipeline de preparación de datos, análisis exploratorio y un dashboard interactivo desarrollado con Streamlit.

---

## Vista del dashboard

Dashboard interactivo desarrollado con Streamlit para explorar la evolución del NO₂ en Barcelona.

![Dashboard](figures/dashboard_preview.png)

---

## Objetivo del proyecto

Analizar la evolución de las concentraciones de NO₂ en Barcelona entre 2019 y 2025 para identificar:

- tendencias temporales
- patrones horarios y semanales
- diferencias entre estaciones de medición
- comparación con otros contaminantes atmosféricos

Además, se implementa un modelo predictivo exploratorio para ilustrar el potencial de aplicar técnicas de machine learning en el análisis de calidad del aire.

---

## Herramientas utilizadas

- Python  
- Pandas  
- Plotly  
- Streamlit  
- Scikit-learn  
- Datos abiertos del Ayuntamiento de Barcelona  

---

## Dashboard interactivo

El proyecto incluye un dashboard interactivo que permite explorar los datos de contaminación de forma dinámica.

Principales funcionalidades:

- evolución temporal del NO₂
- patrones horarios y semanales
- distribución espacial por estaciones
- comparación entre contaminantes
- modelo predictivo exploratorio

---

## Estructura del proyecto

- data/ → datos crudos y procesados
- figures/ → gráficos exportados
- notebooks/ → análisis exploratorio y construcción del dataset
- reports/ → informe final del proyecto
- streamlit_app/ → dashboard interactivo
- requirements.txt → dependencias del proyecto


---

## Fuente de datos

Portal de datos abiertos del Ayuntamiento de Barcelona  
Red de estaciones de calidad del aire

---

## Cómo ejecutar el proyecto

Instalar dependencias

- pip install -r requirements.txt

---

## Generar dataset procesado

Ejecutar el notebook:

- notebooks/no2_barcelona_analysis.ipynb

---

## Ejecutar el dashboard

- streamlit run streamlit_app/app.py

---

## Presentación

Puedes ver la presentación del proyecto aquí:

- presentation/presentation_no2_barcelona.pdf

---

## Autor

Fede Caruso

LinkedIn:  
- https://linkedin.com/in/fede-caruso
