from __future__ import annotations

from pathlib import Path
import re
import pandas as pd


def read_csv_flexible(path: Path) -> pd.DataFrame:
    """
    Lee CSV con separador autodetectado (sep=None, engine=python).
    Maneja encoding utf-8 y fallback latin-1.
    """
    try:
        return pd.read_csv(path, sep=None, engine="python", encoding="utf-8")
    except UnicodeDecodeError:
        return pd.read_csv(path, sep=None, engine="python", encoding="latin-1")


def normalize_cols(cols) -> list[str]:
    """
    Normaliza nombres de columna:
    - quita BOM
    - strip
    - espacios -> _
    - lowercase
    """
    out = []
    for c in cols:
        c2 = str(c).strip().replace("\ufeff", "")
        c2 = c2.replace(" ", "_").lower()
        out.append(c2)
    return out


def is_wide_format(cols_norm: set[str]) -> bool:
    """
    Wide = tiene any/mes/dia y columnas h01.../v01...
    """
    return {"any", "mes", "dia"}.issubset(cols_norm) and any(
        re.fullmatch(r"h\d{2}", c) for c in cols_norm
    )


def parse_long(df: pd.DataFrame) -> pd.DataFrame:
    """
    Formato long esperado:
    nom_cabina + dateTime + qualitat_no2 + valor_no2
    (con variantes de nombre)
    """
    df = df.copy()
    df.columns = normalize_cols(df.columns)

    colmap = {
        "datetime": "dateTime",
        "date_time": "dateTime",
        "datahora": "dateTime",
        "datatime": "dateTime",
        "dateTime": "dateTime",
        "nom_cabina": "nom_cabina",
        "estacio": "nom_cabina",
        "qualitat_no2": "qualitat_no2",
        "valor_no2": "valor_no2",
        "valor": "valor_no2",
    }
    df = df.rename(columns={c: colmap.get(c, c) for c in df.columns})

    need = ["nom_cabina", "dateTime", "qualitat_no2", "valor_no2"]
    missing = [c for c in need if c not in df.columns]
    if missing:
        raise ValueError(f"LONG: faltan {missing}. Ej cols: {list(df.columns)[:30]}")

    return df[need].copy()


def parse_wide(df: pd.DataFrame) -> pd.DataFrame:
    """
    Formato wide típico:
    estacio/nom_cabina, codi_contaminant, any, mes, dia, h01,v01,...,h24,v24
    hXX = calidad, vXX = valor
    """
    df = df.copy()
    df.columns = normalize_cols(df.columns)

    # estación puede venir con distintos nombres
    station_candidates = ["nom_cabina", "estacio", "nom_estacio", "cabina", "estacion"]
    station_col = next((c for c in station_candidates if c in df.columns), None)
    if station_col is None:
        raise ValueError(f"WIDE: no encuentro columna estación. Ej cols: {list(df.columns)[:30]}")

    # contaminante
    contam_candidates = ["codi_contaminant", "codi_contaminante", "contaminant"]
    contam_col = next((c for c in contam_candidates if c in df.columns), None)

    # fecha
    for c in ["any", "mes", "dia"]:
        if c not in df.columns:
            raise ValueError(f"WIDE: falta columna {c}")

    # pares hXX/vXX
    hour_pairs = []
    for i in range(1, 25):
        h = f"h{i:02d}"
        v = f"v{i:02d}"
        if h in df.columns and v in df.columns:
            hour_pairs.append((i, h, v))
    if not hour_pairs:
        raise ValueError("WIDE: no encuentro pares h01/v01...")

    base_cols = [station_col, "any", "mes", "dia"]
    if contam_col:
        base_cols.insert(1, contam_col)

    base = df[base_cols].copy()
    base = base.rename(columns={station_col: "nom_cabina"})

    if contam_col:
        base = base.rename(columns={contam_col: "codi_contaminant"})
    else:
        base["codi_contaminant"] = pd.NA

    chunks = []
    for hour, hcol, vcol in hour_pairs:
        tmp = base.copy()
        tmp["hour"] = hour - 1  # h01 => 0:00
        tmp["qualitat_no2"] = df[hcol]
        tmp["valor_no2"] = df[vcol]
        chunks.append(tmp)

    out = pd.concat(chunks, ignore_index=True)

    out["dateTime"] = pd.to_datetime(
        dict(year=out["any"], month=out["mes"], day=out["dia"], hour=out["hour"]),
        errors="coerce",
    )

    return out[["nom_cabina", "dateTime", "qualitat_no2", "valor_no2", "codi_contaminant"]]


def build_df_all(files: list[Path]):
    """
    Construye el dataframe unificado a partir de una lista de CSVs
    mezclando parse_wide/parse_long según el formato.
    Devuelve: (df_all, errores)
    """
    dfs = []
    errores = []

    for f in files:
        try:
            raw = read_csv_flexible(f)
            cols_norm = set(normalize_cols(raw.columns))
            out = parse_wide(raw) if is_wide_format(cols_norm) else parse_long(raw)
            dfs.append(out)
        except Exception as e:
            errores.append((f.name, repr(e)))

    if not dfs:
        raise ValueError(f"No se pudo parsear ningún archivo. Ej primer error: {errores[:1]}")

    df_all = pd.concat(dfs, ignore_index=True)
    return df_all, errores
