import requests

CKAN_BASE = "https://opendata-ajuntament.barcelona.cat/data/api/3/action"

def ckan(action: str, **params):
    """
    Cliente mínimo para la API CKAN del Ajuntament de Barcelona.
    action: endpoint (package_search, package_show, etc.)
    params: query params del endpoint
    """
    url = f"{CKAN_BASE}/{action}"
    r = requests.get(url, params=params, timeout=30)
    r.raise_for_status()
    data = r.json()

    if not data.get("success"):
        raise RuntimeError(data)

    return data["result"]sys.path.append(str(Path("..").resolve()))
