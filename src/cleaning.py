import pandas as pd


def clean_types(df: pd.DataFrame) -> pd.DataFrame:
    """
    - dateTime: soporta mezcla de epoch en segundos + datetime normal
    - valor_no2: extrae número de strings tipo "86 µg/m³"
    - year: crea columna año
    """
    df = df.copy()

    raw_dt = df["dateTime"]

    # detectar valores numéricos (epoch)
    dt_num = pd.to_numeric(raw_dt, errors="coerce")
    is_numeric = dt_num.notna()

    dt_parsed = pd.Series(pd.NaT, index=df.index, dtype="datetime64[ns]")

    # epoch en segundos
    dt_parsed.loc[is_numeric] = pd.to_datetime(
        dt_num.loc[is_numeric],
        unit="s",
        errors="coerce"
    )

    # datetime normal
    dt_parsed.loc[~is_numeric] = pd.to_datetime(
        raw_dt.loc[~is_numeric],
        errors="coerce"
    )

    df["dateTime"] = dt_parsed

    # valor_no2: "86 µg/m³" -> 86.0
    s = df["valor_no2"].astype(str)
    s = s.str.replace(",", ".", regex=False)
    s = s.str.extract(r"([-+]?\d*\.?\d+)", expand=False)
    df["valor_no2"] = pd.to_numeric(s, errors="coerce")

    # year
    df["year"] = df["dateTime"].dt.year

    return df


def optimize_memory(df: pd.DataFrame) -> pd.DataFrame:
    """
    Optimiza memoria:
    - nom_cabina y qualitat_no2 a category
    - year a Int64
    """
    df = df.copy()

    df["nom_cabina"] = (
        df["nom_cabina"]
        .astype("string")
        .str.strip()
        .astype("category")
    )

    df["qualitat_no2"] = (
        df["qualitat_no2"]
        .astype("string")
        .str.strip()
        .astype("category")
    )

    df["year"] = df["year"].astype("Int64")

    return df