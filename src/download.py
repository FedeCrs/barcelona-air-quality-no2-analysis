import re
from pathlib import Path
import requests

from .ckan_client import ckan
from .paths import DATA_RAW


def get_resources_2019_2025(
    package_id: str = "qualitat-aire-detall-bcn",
    start_year: int = 2019,
    end_year: int = 2025,
    fmt: str = "CSV",
):
    """
    Devuelve lista de recursos (archivos) del paquete CKAN filtrados por:
    - formato (CSV)
    - nombre empieza por año (YYYY_)
    - rango de años [start_year, end_year]
    """
    pkg = ckan("package_show", id=package_id)
    resources = pkg["resources"]

    selected = []
    for r in resources:
        name = (r.get("name") or "").strip()
        rfmt = (r.get("format") or "").strip().upper()

        if rfmt != fmt.upper():
            continue

        m = re.match(r"^(20\d{2})_", name)
        if not m:
            continue

        year = int(m.group(1))
        if start_year <= year <= end_year:
            selected.append(r)

    return sorted(selected, key=lambda x: x.get("name", ""))


def download_resources(resources, output_dir: Path = DATA_RAW, overwrite: bool = False):
    """
    Descarga resources CKAN a output_dir.
    - Si overwrite=False, no re-descarga si el archivo ya existe.
    """
    output_dir.mkdir(parents=True, exist_ok=True)

    for r in resources:
        filename = r["name"]
        url = r["url"]
        path = output_dir / filename

        if path.exists() and not overwrite:
            continue

        resp = requests.get(url, timeout=60)
        resp.raise_for_status()
        path.write_bytes(resp.content)
