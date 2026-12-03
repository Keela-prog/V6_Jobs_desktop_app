import requests


def arbeitsagentur_jobsuche(params):
  url = "https://rest.arbeitsagentur.de/jobboerse/jobsuche-service/pc/v6/jobs"
  headers = {"X-API-Key": "jobboerse-jobsuche"}

  # Maximal 30 Treffer anfordern
  if params.get("size", 30) > 30:
    params["size"] = 30

  response = requests.get(url, headers=headers, params=params)

  if response.status_code == 200:
    if not response.text or not response.text.strip():
      return []
    daten = response.json()
    return daten.get("ergebnisliste", [])[:30]
  else:
    # Fehler weiterleiten an Dashboard
    raise Exception(
        f"API-Fehler ({response.status_code}): {response.text[:200]}"
    )
