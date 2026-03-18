
# --------------------------------------------------
# Librerías
# --------------------------------------------------

from pathlib import Path
import pandas as pd
import streamlit as st
import plotly.express as px
from sklearn.ensemble import RandomForestRegressor
from sklearn.model_selection import train_test_split
from sklearn.metrics import mean_absolute_error, r2_score

# --------------------------------------------------
# Configuración de Streamlit
# --------------------------------------------------

st.set_page_config(
    page_title="NO₂ Barcelona (2019–2025)",
    page_icon="🌍",
    layout="wide",
)

# --------------------------------------------------
# Estilos CSS personalizados
# --------------------------------------------------

st.markdown("""
<style>
/* Fondo general */
html, body, [data-testid="stAppViewContainer"], .main {
    background-color: #0F172A !important;
    color: #F8FAFC !important;
}

/* Contenedor principal */
.block-container {
    padding-top: 0.4rem;
    padding-bottom: 2.5rem;
    max-width: 1450px;
}

/* Sidebar */
[data-testid="stSidebar"] {
    background-color: #16243B !important;
    border-right: 1px solid #2E3B55;
}

/* Texto general */
section.main p,
section.main label,
section.main span,
section.main li {
    color: #E2E8F0 !important;
    line-height: 1.5;
}

/* Headers */
h1 {
    color: #FFFFFF !important;
    font-weight: 800 !important;
    letter-spacing: -0.02em;
    margin-bottom: 0.2rem;
    font-size: 3rem !important;
}

h2, h3 {
    color: #FFFFFF !important;
    font-weight: 700 !important;
}

h2 {
    font-size: 2.15rem !important;
}

h3 {
    font-size: 1.65rem !important;
}

/* Métricas */
[data-testid="stMetric"] {
    background: linear-gradient(180deg, #1E293B 0%, #172033 100%);
    border: 1px solid #334155;
    border-radius: 18px;
    padding: 16px;
    box-shadow: 0 6px 18px rgba(0, 0, 0, 0.20);
    min-height: 120px;
}

div[data-testid="stMetricLabel"] {
    color: #F8FAFC !important;
    font-weight: 700 !important;
    font-size: 1.15rem !important;
    letter-spacing: 0.02em;
}

div[data-testid="stMetricValue"] {
    color: #FFFFFF !important;
    font-weight: 800 !important;
    font-size: 2.3rem !important;
}

/* Caja tipo info */
[data-testid="stAlertContainer"] {
    background-color: #163047 !important;
    border: 1px solid #3B82F6 !important;
    border-radius: 16px !important;
}

[data-testid="stAlertContainer"] * {
    color: #F8FAFC !important;
    font-size: 1.05rem !important;
    line-height: 1.5 !important;
}

/* Gráficos */
.stPlotlyChart {
    background: #1E293B;
    border: 1px solid #334155;
    border-radius: 18px;
    padding: 0 !important;
    overflow: hidden !important;
    box-shadow: 0 6px 18px rgba(0,0,0,0.18);
}

/* Evita esquinas internas raras */
.stPlotlyChart > div,
.js-plotly-plot,
.plot-container,
.plotly,
.main-svg {
    border-radius: 18px !important;
    overflow: hidden !important;
}

/* Expander */
div[data-testid="stExpander"] {
    border-radius: 14px !important;
    border: 1px solid #334155 !important;
    background-color: #17233A !important;
    overflow: hidden !important;
}

div[data-testid="stExpander"] details {
    background-color: #17233A !important;
    border-radius: 14px !important;
}

/* Dataframe */
[data-testid="stDataFrame"] {
    background-color: #17233A !important;
    border: 1px solid #334155 !important;
    border-radius: 14px !important;
    overflow: hidden !important;
}

/* Captions */
[data-testid="stCaptionContainer"] {
    color: #E2E8F0 !important;
    font-size: 1.08rem !important;
    line-height: 1.5 !important;
}

/* Inputs */
[data-baseweb="select"] > div,
[data-baseweb="base-input"] > div {
    background-color: #0B1730 !important;
    border: 1px solid #334155 !important;
    border-radius: 12px !important;
    color: #F8FAFC !important;
}

[data-baseweb="slider"] {
    border-radius: 12px !important;
}

[data-baseweb="tag"] {
    background-color: #1D4ED8 !important;
    border: 1px solid #60A5FA !important;
    color: white !important;
}

[data-baseweb="select"] span,
[data-baseweb="select"] div,
[data-baseweb="select"] input {
    color: #E2E8F0 !important;
}

[data-baseweb="select"] > div {
    background-color: #081225 !important;
    border: 1px solid #334155 !important;
    color: #F8FAFC !important;
}

[data-baseweb="popover"] [role="listbox"] {
    background-color: #0B1730 !important;
    border: 1px solid #334155 !important;
    border-radius: 12px !important;
}

[data-baseweb="popover"] [role="option"] {
    background-color: #0B1730 !important;
    color: #E2E8F0 !important;
}

[data-baseweb="popover"] [role="option"]:hover {
    background-color: #17304D !important;
    color: #FFFFFF !important;
}

[data-baseweb="popover"] [aria-selected="true"] {
    background-color: #1D4ED8 !important;
    color: #FFFFFF !important;
}

/* Divider */
hr {
    border-color: #334155 !important;
    margin-top: 1.2rem !important;
    margin-bottom: 1.2rem !important;
}

/* Oculta header superior de Streamlit */
header[data-testid="stHeader"] {
    display: none;
}

/* Tamaño general texto */
html, body {
    font-size: 18px;
}

/* Tamaño general texto */
html, body {
    font-size: 18px;
}

/* ---- FIX LEGIBILIDAD SIDEBAR ---- */

[data-testid="stSidebar"] label {
    color: #FFFFFF !important;
    font-weight: 600 !important;
}

[data-testid="stSidebar"] [data-testid="stCaptionContainer"] {
    color: #E2E8F0 !important;
}

[data-testid="stSidebar"] [data-baseweb="slider"] span {
    color: #FFFFFF !important;
}

[data-testid="stSidebar"] [data-baseweb="select"] span {
    color: #FFFFFF !important;
}

[data-testid="stSidebar"] input {
    color: #FFFFFF !important;
}

/* --- FIX TITULOS KPI --- */

[data-testid="stMetricLabel"] {
    color: #F8FAFC !important;
    font-weight: 700 !important;
    font-size: 1.2rem !important;
}

[data-testid="stMetric"] label {
    color: #F8FAFC !important;
}

/* refuerzo extra */
[data-testid="stMetric"] * {
    color: #F8FAFC !important;
}

</style>
""", unsafe_allow_html=True)
# --------------------------------------------------
# Rutas del proyecto
# --------------------------------------------------

PROJECT_ROOT = Path(__file__).resolve().parents[1]
DATA_PATH = PROJECT_ROOT / "data" / "processed" / "no2_barcelona_2019_2025.parquet"

# --------------------------------------------------
# Diccionarios de estaciones y coordenadas
# --------------------------------------------------

STATIONS = {
    4: "Sants",
    42: "Eixample",
    43: "Gràcia",
    44: "Ciutadella",
    50: "Vall Hebron",
    54: "Palau Reial",
    57: "Poblenou",
    58: "Observatori Fabra",
    "4": "Sants",
    "42": "Eixample",
    "43": "Gràcia",
    "44": "Ciutadella",
    "50": "Vall Hebron",
    "54": "Palau Reial",
    "57": "Poblenou",
    "58": "Observatori Fabra",
}

STATIONS_GEO = {
    "Sants": (41.3790, 2.1400),
    "Eixample": (41.3893, 2.1649),
    "Gràcia": (41.4032, 2.1530),
    "Ciutadella": (41.3880, 2.1870),
    "Vall Hebron": (41.4280, 2.1420),
    "Palau Reial": (41.3874, 2.1152),
    "Poblenou": (41.4030, 2.2060),
    "Observatori Fabra": (41.4180, 2.1230),
}

# --------------------------------------------------
# Paleta de colores del dashboard
# --------------------------------------------------

PRIMARY = "#38BDF8"
PRIMARY_DARK = "#0EA5E9"
ACCENT = "#EF4444"
CYAN = "#22D3EE"
TEXT = "#F8FAFC"
MUTED = "#94A3B8"
BG = "#0F172A"
CARD = "#1E293B"
GRID = "#334155"

# --------------------------------------------------
# Parámetros globales
# --------------------------------------------------

OMS_LIMIT = 10

# --------------------------------------------------
# Funciones auxiliares
# --------------------------------------------------

# Función auxiliar que aplica un estilo consistente a las figuras de Plotly
# (colores, tipografía, márgenes y grid) para mantener coherencia visual
# en todo el dashboard.

def style_fig(fig, height=420, showlegend=False, y_range=None):
    fig.update_layout(
        template="plotly_dark",
        plot_bgcolor=CARD,
        paper_bgcolor=CARD,
        font=dict(color=TEXT),
        margin=dict(l=10, r=10, t=24, b=10),
        legend_title_text="",
        height=height,
        showlegend=showlegend,
        title_text=""
    )
    fig.update_xaxes(
        showgrid=True,
        gridcolor=GRID,
        zerolinecolor=GRID,
        tickfont=dict(color="#CBD5E1"),
        title_font=dict(color="#94A3B8")
    )
    fig.update_yaxes(
        showgrid=True,
        gridcolor=GRID,
        zerolinecolor=GRID,
        tickfont=dict(color="#CBD5E1"),
        title_font=dict(color="#94A3B8")
    )

    if y_range is not None:
        fig.update_yaxes(range=y_range)

    return fig
    
# --------------------------------------------------
# Carga y preparación de datos
# --------------------------------------------------

@st.cache_data
def load_data(path: Path) -> pd.DataFrame:
    df = pd.read_parquet(path)

    df["dateTime"] = pd.to_datetime(df["dateTime"], errors="coerce")
    df["valor_no2"] = pd.to_numeric(df["valor_no2"], errors="coerce")

    df = df.dropna(subset=["dateTime", "valor_no2", "nom_cabina"]).copy()

    df["station_name"] = df["nom_cabina"].map(STATIONS)
    df["station_name"] = df["station_name"].fillna(df["nom_cabina"].astype(str))

    df["year"] = df["dateTime"].dt.year
    df["hour"] = df["dateTime"].dt.hour
    df["date"] = df["dateTime"].dt.date
    df["month"] = df["dateTime"].dt.month
    df["day_name_en"] = df["dateTime"].dt.day_name()

    return df


if not DATA_PATH.exists():
    st.error(f"No se encontró el parquet: {DATA_PATH}")
    st.stop()

df = load_data(DATA_PATH)

# --------------------------------------------------
# Sidebar - filtros interactivos
# --------------------------------------------------
st.sidebar.title("Filtros")
st.sidebar.caption("Ajusta el periodo, estación y umbral para explorar patrones de NO₂.")

years = sorted(df["year"].dropna().unique().tolist())
selected_years = st.sidebar.multiselect("Año", years, default=years)

stations = sorted(df["station_name"].dropna().unique().tolist())
selected_stations = st.sidebar.multiselect("Estación", stations, default=[])

hour_range = st.sidebar.slider("Rango horario", 0, 23, (0, 23))
threshold = st.sidebar.slider("Umbral NO₂ (µg/m³)", 10, 120, 40)

# --------------------------------------------------
# Aplicación de filtros
# --------------------------------------------------
df_f = df[df["year"].isin(selected_years)].copy()
df_f = df_f[(df_f["hour"] >= hour_range[0]) & (df_f["hour"] <= hour_range[1])]

if selected_stations:
    df_f = df_f[df_f["station_name"].isin(selected_stations)]

if df_f.empty:
    st.warning("No hay datos para la combinación de filtros seleccionada.")
    st.stop()

# --------------------------------------------------
# Header del dashboard
# --------------------------------------------------
st.title("🌍 Calidad del aire en Barcelona")
st.markdown("**Dashboard interactivo sobre la evolución del dióxido de nitrógeno (NO₂) entre 2019 y 2025.**")
st.caption("Basado en datos abiertos del Ayuntamiento de Barcelona.")

# --------------------------------------------------
# KPIs principales
# --------------------------------------------------
mean_no2 = df_f["valor_no2"].mean()
p95_no2 = df_f["valor_no2"].quantile(0.95)
n_stations = df_f["station_name"].nunique()
n_rows = len(df_f)

k1, k2, k3, k4 = st.columns(4)
k1.metric("🌫️ NO₂ medio", f"{mean_no2:.1f} µg/m³")
k2.metric("📈 Percentil 95", f"{p95_no2:.1f} µg/m³")
k3.metric("📍 Estaciones", f"{n_stations}")
k4.metric("🗂️ Registros", f"{n_rows:,}")

st.divider()

st.info(
"Hallazgos clave: niveles más altos en estaciones de tráfico, picos claros en horas punta "
"y valores anuales aún por encima del límite recomendado por la OMS."
)

# --------------------------------------------------
# Tendencias temporales
# --------------------------------------------------

st.header("📊 Tendencias temporales")

df_year = (
    df_f.groupby("year", as_index=False)["valor_no2"]
    .mean()
    .sort_values("year")
)

st.subheader("Tendencia anual del NO₂")

fig_year = px.line(
    df_year,
    x="year",
    y="valor_no2",
    markers=True,
    labels={"year": "Año", "valor_no2": "NO₂ (µg/m³)"},
)
    
fig_year.add_hline(
    y=OMS_LIMIT,
    line_dash="dash",
    line_color=ACCENT,
    annotation_text="Límite OMS",
    annotation_position="top right"
)
    
fig_year.update_traces(
    line=dict(color=PRIMARY, width=3),
    marker=dict(size=8, color=PRIMARY_DARK),
    name="NO₂ medio",
    showlegend=False
)
    
fig_year = style_fig(fig_year, height=390, showlegend=False, y_range=[0, 80])
st.plotly_chart(fig_year, use_container_width=True, config={"displaylogo": False})
st.caption("La concentración media anual muestra una ligera mejora desde 2019, aunque sigue por encima del límite recomendado por la OMS.")

col3, col4 = st.columns(2)

with col3:
    st.subheader("Patrón horario medio")

    df_hour = (
        df_f.groupby("hour", as_index=False)["valor_no2"]
        .mean()
        .sort_values("hour")
    )

    fig_hour = px.line(
        df_hour,
        x="hour",
        y="valor_no2",
        markers=True,
        labels={"hour": "Hora del día", "valor_no2": "NO₂ (µg/m³)"},
    )

    fig_hour.add_hline(
        y=OMS_LIMIT,
        line_dash="dash",
        line_color=ACCENT,
        annotation_text="Límite OMS",
        annotation_position="top right"
    )

    fig_hour.update_traces(
        line=dict(color=PRIMARY, width=3),
        marker=dict(size=7, color=PRIMARY_DARK),
        name="NO₂ medio",
        showlegend=False
    )
    
    fig_hour = style_fig(fig_hour, showlegend=False, y_range=[0, 80])
    st.plotly_chart(fig_hour, use_container_width=True, config={"displaylogo": False})
    st.caption("Los picos de NO₂ se concentran en las horas punta de tráfico, especialmente entre las 7 y 9 de la mañana.")

with col4:
    st.subheader("Estacionalidad del NO₂ por mes")

    month_map = {
        1: "Ene", 2: "Feb", 3: "Mar", 4: "Abr",
        5: "May", 6: "Jun", 7: "Jul", 8: "Ago",
        9: "Sep", 10: "Oct", 11: "Nov", 12: "Dic"
    }

    df_month = (
        df_f.groupby("month", as_index=False)["valor_no2"]
        .mean()
        .sort_values("month")
    )
    df_month["month_name"] = df_month["month"].map(month_map)

    fig_month = px.line(
        df_month,
        x="month_name",
        y="valor_no2",
        markers=True,
        labels={"month_name": "Mes", "valor_no2": "NO₂ (µg/m³)"},
    )

    fig_month.add_hline(
        y=OMS_LIMIT,
        line_dash="dash",
        line_color=ACCENT,
        annotation_text="Límite OMS"
    )
    
    fig_month.update_traces(
        line=dict(color=PRIMARY, width=3),
        marker=dict(size=8, color=PRIMARY_DARK),
        name="NO₂ medio",
        showlegend=False
    )
    
    fig_month = style_fig(fig_month, showlegend=False, y_range=[0, 80])
    st.plotly_chart(fig_month, use_container_width=True, config={"displaylogo": False})
    st.caption("Los niveles más altos se observan en invierno, cuando las condiciones atmosféricas favorecen la acumulación de contaminantes.")

st.divider()

# --------------------------------------------------
# Patrones semanales
# --------------------------------------------------
        
st.header("📅 Patrones semanales")
st.subheader("Patrón horario por día de la semana")

dow_map_es = {
    "Monday": "Lunes",
    "Tuesday": "Martes",
    "Wednesday": "Miércoles",
    "Thursday": "Jueves",
    "Friday": "Viernes",
    "Saturday": "Sábado",
    "Sunday": "Domingo",
}
dow_order = ["Lunes", "Martes", "Miércoles", "Jueves", "Viernes", "Sábado", "Domingo"]

df_week = (
    df_f.groupby(["day_name_en", "hour"], as_index=False)["valor_no2"]
    .mean()
)
day_colors = {
    "Lunes": "#1f77b4",
    "Martes": "#ff7f0e",
    "Miércoles": "#2ca02c",
    "Jueves": "#d62728",
    "Viernes": "#9467bd",
    "Sábado": "#8c564b",
    "Domingo": "#e377c2"
}

df_week["day_name"] = df_week["day_name_en"].map(dow_map_es)
df_week["day_name"] = pd.Categorical(
    df_week["day_name"],
    categories=dow_order,
    ordered=True
)
df_week = df_week.sort_values(["day_name", "hour"])

fig_week = px.line(
    df_week,
    x="hour",
    y="valor_no2",
    color="day_name",
    labels={
        "hour": "Hora del día",
        "valor_no2": "NO₂ (µg/m³)",
        "day_name": "Día de la semana"
    },
    category_orders={"day_name": dow_order},
    color_discrete_map=day_colors
)

fig_week.add_vline(
    x=8,
    line_dash="dash",
    line_color=ACCENT,
    annotation_text="Hora punta",
    annotation_position="top left"
)

fig_week.update_traces(line=dict(width=2.5))

for trace in fig_week.data:
    trace.name = str(trace.name)
    trace.showlegend = True

fig_week = style_fig(fig_week, showlegend=True, height=460)

fig_week.update_layout(
    margin=dict(l=10, r=170, t=30, b=20),
    legend=dict(
        title="Día",
        orientation="v",
        yanchor="top",
        y=1,
        xanchor="left",
        x=1.02,
        font=dict(color="#F8FAFC", size=14),
        title_font=dict(color="#F8FAFC", size=15)
    )
)

st.plotly_chart(fig_week, use_container_width=True, config={"displaylogo": False})

st.caption(
    "Los días laborables presentan concentraciones más altas durante las horas punta de tráfico, mientras que el fin de semana muestra niveles más bajos y más estables."
)

st.subheader("Dispersión de NO₂ por hora")

sample_n = min(12000, len(df_f))
df_scatter = df_f.sample(sample_n, random_state=42)

fig_scatter = px.scatter(
    df_scatter,
    x="hour",
    y="valor_no2",
    opacity=0.20,
    labels={"hour": "Hora", "valor_no2": "NO₂ (µg/m³)"},
    color_discrete_sequence=[CYAN]
)

fig_scatter.update_traces(
    marker=dict(size=6),
    name="NO₂",
    showlegend=False
)

fig_scatter = style_fig(fig_scatter, showlegend=False)
st.plotly_chart(fig_scatter, use_container_width=True, config={"displaylogo": False})
st.caption("No muestra solo la media: también deja ver dispersión, variabilidad y picos extremos.")

st.divider()

# --------------------------------------------------
# Distribución espacial
# --------------------------------------------------

st.header("📍 Distribución espacial")

st.subheader("Comparación entre estaciones")

df_station = (
    df_f.groupby("station_name", as_index=False)["valor_no2"]
    .mean()
    .sort_values("valor_no2", ascending=False)
    .head(15)
)

fig_station = px.bar(
    df_station,
    x="valor_no2",
    y="station_name",
    orientation="h",
    color="valor_no2",
    color_continuous_scale="Reds",
    labels={"valor_no2": "NO₂ (µg/m³)", "station_name": "Estación"}
)

fig_station.update_layout(
    yaxis_title="",
    xaxis_title="NO₂ (µg/m³)",
    yaxis={"categoryorder": "total ascending"},
    coloraxis_showscale=False,
)

fig_station = style_fig(fig_station, showlegend=False)
fig_station.update_layout(coloraxis_showscale=False)
st.plotly_chart(fig_station, use_container_width=True, config={"displaylogo": False})
st.caption("Permite identificar qué estaciones registran mayor exposición media al NO₂.")

st.subheader("Mapa de estaciones y concentración media de NO₂")

df_map = (
    df_f.groupby("station_name", as_index=False)["valor_no2"]
    .mean()
)

df_map["lat"] = df_map["station_name"].map(lambda x: STATIONS_GEO.get(x, (None, None))[0])
df_map["lon"] = df_map["station_name"].map(lambda x: STATIONS_GEO.get(x, (None, None))[1])
df_map = df_map.dropna(subset=["lat", "lon"])

fig_map = px.scatter_mapbox(
    df_map,
    lat="lat",
    lon="lon",
    size="valor_no2",
    color="valor_no2",
    hover_name="station_name",
    zoom=11,
    mapbox_style="carto-positron",
    labels={"valor_no2": "NO₂ medio (µg/m³)"},
    color_continuous_scale="Reds",
    size_max=28
)

fig_map.update_layout(
    margin=dict(l=0, r=0, t=0, b=0),
    paper_bgcolor=CARD,
    plot_bgcolor=CARD,
    coloraxis_colorbar=dict(title="NO₂"),
    height=500
)

st.plotly_chart(fig_map, use_container_width=True, config={"displaylogo": False})
st.caption("Ayuda a ver si la contaminación se reparte de forma uniforme o se concentra en zonas concretas.")

st.divider()

# --------------------------------------------------
# Episodios de contaminación
# --------------------------------------------------

st.header("⚠️ Episodios de contaminación")

st.subheader("Mapa de calor: día de semana × hora")

tmp = df_f.copy()
tmp["day_name"] = tmp["day_name_en"].map(dow_map_es)

pivot = (
    tmp.groupby(["day_name", "hour"], as_index=False)["valor_no2"]
    .mean()
    .pivot(index="day_name", columns="hour", values="valor_no2")
    .reindex(dow_order)
)

fig_heatmap = px.imshow(
    pivot,
    aspect="auto",
    color_continuous_scale="Reds",
    labels=dict(x="Hora", y="Día", color="NO₂ (µg/m³)"),
    text_auto=".0f"
)

fig_heatmap.update_traces(textfont_size=10)
fig_heatmap = style_fig(fig_heatmap, showlegend=False)
st.plotly_chart(fig_heatmap, use_container_width=True, config={"displaylogo": False})
st.caption("Las mayores concentraciones aparecen en días laborables durante las horas punta de actividad urbana.")

st.subheader(f"% de horas por encima de {threshold} µg/m³")

df_threshold = df_f.copy()
df_threshold["above_threshold"] = df_threshold["valor_no2"] > threshold

df_exceed = (
    df_threshold.groupby("year", as_index=False)["above_threshold"]
    .mean()
    .sort_values("year")
)

df_exceed["pct_above"] = df_exceed["above_threshold"] * 100

fig_exceed = px.bar(
    df_exceed,
    x="year",
    y="pct_above",
    labels={"year": "Año", "pct_above": "% horas > umbral"},
    color_discrete_sequence=[ACCENT]
)

fig_exceed = style_fig(fig_exceed, showlegend=False)
st.plotly_chart(fig_exceed, use_container_width=True, config={"displaylogo": False})
st.caption("La frecuencia de episodios por encima de 40 µg/m³ disminuye con el tiempo, aunque todavía se registran episodios relevantes.")

st.divider()

# --------------------------------------------------
# Comparación entre contaminantes
# --------------------------------------------------

CONTAMINANTS_PATH = PROJECT_ROOT / "data" / "processed" / "contaminants_barcelona_2019_2025.parquet"

@st.cache_data
def load_contaminants(path: Path) -> pd.DataFrame:
    df = pd.read_parquet(path)

    df["dateTime"] = pd.to_datetime(df["dateTime"], errors="coerce")
    df["value"] = pd.to_numeric(df["value"], errors="coerce")

    if "year" not in df.columns:
        df["year"] = df["dateTime"].dt.year

    if "hour" not in df.columns:
        df["hour"] = df["dateTime"].dt.hour

    df = df.dropna(subset=["dateTime", "pollutant", "value", "station_name"]).copy()

    return df

st.divider()
st.header("☣️ Comparación entre contaminantes")

if CONTAMINANTS_PATH.exists():
    df_cont = load_contaminants(CONTAMINANTS_PATH)

    if selected_years:
        df_cont = df_cont[df_cont["year"].isin(selected_years)].copy()

    if selected_stations:
        df_cont = df_cont[df_cont["station_name"].isin(selected_stations)].copy()

    df_cont = df_cont[
        (df_cont["hour"] >= hour_range[0]) &
        (df_cont["hour"] <= hour_range[1])
    ].copy()

    if df_cont.empty:
        st.info("No hay datos de contaminantes para la combinación de filtros seleccionada.")
    else:
        cont_colors = {
            "NO2": "#38BDF8",
            "PM10": "#F59E0B",
            "O3": "#EF4444"
        }

        st.subheader("Concentración media por contaminante")

        df_cont_mean = (
            df_cont.groupby(["year", "pollutant"], as_index=False)["value"]
            .mean()
            .groupby("pollutant", as_index=False)["value"]
            .mean()
            .sort_values("value", ascending=True)
        )

        fig_cont_mean = px.bar(
            df_cont_mean,
            x="value",
            y="pollutant",
            orientation="h",
            color="pollutant",
            color_discrete_map=cont_colors,
            labels={
                "pollutant": "Contaminante",
                "value": "Concentración media (µg/m³)"
            }
        )

        fig_cont_mean = style_fig(fig_cont_mean, height=360, showlegend=False)
        st.plotly_chart(fig_cont_mean, use_container_width=True, config={"displaylogo": False})
        st.caption("Comparación de la concentración media de NO₂, PM10 y O₃ en el periodo analizado.")

        st.subheader("Distribución de concentraciones por contaminante")

        min_n = df_cont["pollutant"].value_counts().min()

        df_cont_box_plot = (
            df_cont.groupby("pollutant", group_keys=False)
            .apply(lambda x: x.sample(min(len(x), min_n), random_state=42))
            .reset_index(drop=True)
        )

        fig_cont_box = px.box(
            df_cont_box_plot,
            x="pollutant",
            y="value",
            color="pollutant",
            color_discrete_map=cont_colors,
            labels={
                "pollutant": "Contaminante",
                "value": "Concentración (µg/m³)"
            },
            points=False
        )

        fig_cont_box = style_fig(fig_cont_box, height=420, showlegend=False)
        st.plotly_chart(fig_cont_box, use_container_width=True, config={"displaylogo": False})
        st.caption("El box plot permite comparar la mediana, la dispersión y la presencia de valores extremos en cada contaminante.")
# --------------------------------------------------
# Predicción vs valor real
# --------------------------------------------------

@st.cache_resource
def train_model(df_ml: pd.DataFrame):
    X = df_ml[["hour", "month"]]
    y = df_ml["valor_no2"]

    X_train, X_test, y_train, y_test = train_test_split(
        X, y, test_size=0.2, random_state=42
    )

    model = RandomForestRegressor(
        n_estimators=100,
        random_state=42,
        n_jobs=-1
    )
    model.fit(X_train, y_train)
    pred = model.predict(X_test)

    return y_test, pred

st.header("🔮 Predicción vs valor real")

df_ml = df_f[["hour", "month", "valor_no2"]].dropna().copy()

y_test, pred = train_model(df_ml)

mae = mean_absolute_error(y_test, pred)
r2 = r2_score(y_test, pred)

st.markdown(
    f"**MAE:** {mae:.2f} µg/m³ &nbsp;&nbsp;&nbsp; **R²:** {r2:.2f}"
)

df_pred_plot = pd.DataFrame({
    "valor_real": y_test.values,
    "prediccion": pred
})

sample_pred = df_pred_plot.sample(min(1500, len(df_pred_plot)), random_state=42)

fig_pred = px.scatter(
    sample_pred,
    x="valor_real",
    y="prediccion",
    opacity=0.5,
    labels={
        "valor_real": "Valor real de NO₂ (µg/m³)",
        "prediccion": "Predicción (µg/m³)"
    },
    color_discrete_sequence=[PRIMARY]
)

fig_pred.add_shape(
    type="line",
    x0=sample_pred["valor_real"].min(),
    y0=sample_pred["valor_real"].min(),
    x1=sample_pred["valor_real"].max(),
    y1=sample_pred["valor_real"].max(),
    line=dict(color=ACCENT, dash="dash")
)

fig_pred = style_fig(fig_pred, showlegend=False)
st.plotly_chart(fig_pred, use_container_width=True, config={"displaylogo": False})

st.caption(
    "Modelo exploratorio basado en variables temporales. "
    "No busca una predicción operativa, sino mostrar el potencial de extender "
    "el análisis descriptivo hacia una capa predictiva."
)

# --------------------------------------------------
# Tabla de datos filtrados
# --------------------------------------------------
    
with st.expander("Ver muestra de datos filtrados"):
    st.dataframe(
        df_f[["station_name", "dateTime", "valor_no2", "qualitat_no2", "year"]]
        .rename(columns={
            "station_name": "Estación",
            "dateTime": "Fecha y hora",
            "valor_no2": "NO₂ (µg/m³)",
            "qualitat_no2": "Calidad",
            "year": "Año"
        })
        .head(200),
        use_container_width=True
    )
