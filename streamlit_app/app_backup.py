from pathlib import Path
import pandas as pd
import streamlit as st
import matplotlib.pyplot as plt
import plotly.express as px

st.set_page_config(
    page_title="NO₂ Barcelona (2019–2025)",
    page_icon="🌍",
    layout="wide",
)

PROJECT_ROOT = Path(__file__).resolve().parents[1]
DATA_PATH = PROJECT_ROOT / "data" / "processed" / "no2_barcelona_2019_2025.parquet"

@st.cache_data(show_spinner=False)
def load_data(path: Path) -> pd.DataFrame:
    df = pd.read_parquet(path)
    df["dateTime"] = pd.to_datetime(df["dateTime"], errors="coerce")
    df = df.dropna(subset=["dateTime", "valor_no2", "nom_cabina"])
    df["hour"] = df["dateTime"].dt.hour
    df["date"] = df["dateTime"].dt.date
    df["dow"] = df["dateTime"].dt.day_name()
    return df

df = load_data(DATA_PATH)

st.title("🌍 NO₂ en Barcelona (2019–2025)")
st.caption("Dashboard interactivo construido con Streamlit a partir de datos de Open Data BCN.")

# Sidebar filtros
st.sidebar.title("Filtros")
years = sorted(df["year"].dropna().unique().tolist()) if "year" in df.columns else sorted(df["dateTime"].dt.year.unique().tolist())
year_sel = st.sidebar.multiselect("Año", years, default=years)

stations = sorted(df["nom_cabina"].astype(str).unique().tolist())
station_sel = st.sidebar.multiselect("Estación", stations, default=[])

h_min, h_max = st.sidebar.slider("Rango horario", 0, 23, (0, 23))

df_f = df.copy()
df_f["year"] = df_f["dateTime"].dt.year
df_f = df_f[df_f["year"].isin(year_sel)]
df_f = df_f[(df_f["hour"] >= h_min) & (df_f["hour"] <= h_max)]
if station_sel:
    df_f = df_f[df_f["nom_cabina"].astype(str).isin(station_sel)]

# KPIs
c1, c2, c3, c4 = st.columns(4)
c1.metric("NO₂ medio", f"{df_f['valor_no2'].mean():.1f} µg/m³")
c2.metric("P95 (picos)", f"{df_f['valor_no2'].quantile(0.95):.1f} µg/m³")
c3.metric("Estaciones", f"{df_f['nom_cabina'].nunique()}")
c4.metric("Filas (filtro)", f"{len(df_f):,}")

st.divider()

left, right = st.columns(2)

with left:
    st.subheader("Tendencia media anual")
    df_year = df_f.groupby("year")["valor_no2"].mean().sort_index()
    fig = plt.figure(figsize=(8, 4.5))
    plt.plot(df_year.index, df_year.values, marker="o")
    plt.xlabel("Año")
    plt.ylabel("NO₂ (µg/m³)")
    plt.grid(True, alpha=0.3)
    st.pyplot(fig, clear_figure=True)

with right:
    st.subheader("Patrón horario medio")
    df_hour = df_f.groupby("hour")["valor_no2"].mean().reindex(range(24))
    fig = plt.figure(figsize=(8, 4.5))
    plt.plot(df_hour.index, df_hour.values, marker="o")
    plt.xlabel("Hora del día")
    plt.ylabel("NO₂ (µg/m³)")
    plt.xticks(range(0, 24, 2))
    plt.grid(True, alpha=0.3)
    st.pyplot(fig, clear_figure=True)

st.divider()

st.subheader("Top estaciones (NO₂ medio)")
df_station = (
    df_f.groupby(df_f["nom_cabina"].astype(str))["valor_no2"]
        .mean()
        .sort_values(ascending=False)
        .head(15)
)
fig = plt.figure(figsize=(10, 5))
plt.barh(df_station.index[::-1], df_station.values[::-1])
plt.xlabel("NO₂ (µg/m³)")
plt.ylabel("Estación")
plt.grid(True, axis="x", alpha=0.3)
st.pyplot(fig, clear_figure=True)

st.divider()

st.subheader("Mapa de calor: día de semana × hora (NO₂ medio)")
dow_map_es = {
    "Monday":"Lunes","Tuesday":"Martes","Wednesday":"Miércoles","Thursday":"Jueves",
    "Friday":"Viernes","Saturday":"Sábado","Sunday":"Domingo"
}
dow_order_es = ["Lunes","Martes","Miércoles","Jueves","Viernes","Sábado","Domingo"]

tmp = df_f.copy()
tmp["dow"] = tmp["dow"].map(dow_map_es)

pivot = (
    tmp.groupby(["dow", "hour"])["valor_no2"]
       .mean()
       .reset_index()
       .pivot(index="dow", columns="hour", values="valor_no2")
).reindex(dow_order_es)

fig = plt.figure(figsize=(12, 4.5))
plt.imshow(pivot.values, aspect="auto")
plt.yticks(range(len(pivot.index)), pivot.index)
plt.xticks(range(0, 24, 2), list(range(0, 24, 2)))
plt.xlabel("Hora")
plt.ylabel("Día de semana")
plt.colorbar(label="NO₂ (µg/m³)")
st.pyplot(fig, clear_figure=True)

with st.expander("Ver muestra de datos filtrados"):
    st.dataframe(df_f[["nom_cabina", "dateTime", "valor_no2", "qualitat_no2", "year"]].head(200))
