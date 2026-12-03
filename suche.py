from data.Quellen.arbeitsagentur import arbeitsagentur_jobsuche


def baue_suchkriterien(
    was,
    wo,
    umkreis,
    size,
    angebotsart,
    tage_wahl,
    keine_zeitarbeit,
    kein_pav,
    homeoffice,
):
  """Übersetzt die Auswahl aus dem Dashboard in V6-API-Parameter."""
  params = {
      "size": int(size),
      "angebotsart": int(angebotsart.split(" - ")[0]),
  }

  if was.strip():
    params["was"] = was.strip()

  if wo.strip():
    params["wo"] = wo.strip()
    if umkreis != "Egal":
      params["umkreis"] = int(umkreis.replace(" km", ""))

  if keine_zeitarbeit:
    params["zeitarbeit"] = False

  if kein_pav:
    params["pav"] = False

  if homeoffice:
    params["arbeitszeit"] = "ho"

  tage_map = {
      "Heute (1 Tag)": 1,
      "Letzte 3 Tage": 3,
      "Letzte 7 Tage": 7,
      "Letzte 30 Tage": 30,
  }
  if tage_wahl in tage_map:
    params["veroeffentlichtseit"] = tage_map[tage_wahl]

  return params


def jobs_suchen(params):
  """Führt die Suche aus und liefert sauber formatierte Job-Dictionaries zurück."""
  rohe_ergebnisse = arbeitsagentur_jobsuche(params)
  aufbereitete_jobs = []

  for j in rohe_ergebnisse:
    lokationen = j.get("stellenlokationen", [])
    ort = (
        lokationen[0].get("adresse", {}).get("ort", "Unbekannt")
        if lokationen
        else "Unbekannt"
    )

    refnr = j.get("referenznummer", "")
    url = (
        j.get("externeURL")
        or f"https://arbeitsagentur.de/jobsuche/jobdetail/{refnr}"
    )

    aufbereitete_jobs.append({
        "stellenangebotsTitel": j.get("stellenangebotsTitel", "Kein Titel"),
        "firma": j.get("firma", "Unbekannt"),
        "ort": ort,
        "externeURL": url,
    })

  return aufbereitete_jobs
