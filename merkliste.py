import csv
from datetime import datetime
import os
import re

MERKLISTE_DATEI = "merkliste_jobs.csv"
BEWERBUNGEN_ORDNER = "Bewerbungen"


def merkliste_laden():
  if not os.path.exists(MERKLISTE_DATEI):
    return []
  with open(MERKLISTE_DATEI, "r", newline="", encoding="utf-8-sig") as f:
    reader = csv.DictReader(f, delimiter=";")
    liste = []
    for row in reader:
      row.setdefault("datum", "")
      row.setdefault("bewerbung_pfad", "")
      liste.append(row)
    return liste


def merkliste_speichern(merkliste):
  with open(MERKLISTE_DATEI, "w", newline="", encoding="utf-8-sig") as f:
    writer = csv.DictWriter(
        f,
        fieldnames=[
            "datum",
            "status",
            "stellenangebotsTitel",
            "firma",
            "ort",
            "bewerbung_pfad",
            "externeURL",
        ],
        delimiter=";",
    )
    writer.writeheader()
    writer.writerows(merkliste)


def bewerbung_vorbereiten(job):
  """Legt einen nummerierten Ordner + Bewerbung.txt an (oder öffnet die bestehende Datei)."""
  if job.get("bewerbung_pfad") and os.path.exists(job["bewerbung_pfad"]):
    return job["bewerbung_pfad"]

  os.makedirs(BEWERBUNGEN_ORDNER, exist_ok=True)

  # Nächste freie Nummer ermitteln (001, 002, 003, ...)
  vorhandene = os.listdir(BEWERBUNGEN_ORDNER)
  nummer = len(vorhandene) + 1
  while any(name.startswith(f"{nummer:03d}_") for name in vorhandene):
    nummer += 1

  sauber_firma = re.sub(r'[\\/*?:"<>|]', "", job["firma"])[:25].strip()
  sauber_titel = re.sub(r'[\\/*?:"<>|]', "", job["stellenangebotsTitel"])[
      :30
  ].strip()
  datum_prefix = datetime.now().strftime("%Y-%m-%d")

  ordner_name = f"{nummer:03d}_{datum_prefix}_{sauber_firma}_{sauber_titel}"
  ziel_ordner = os.path.join(BEWERBUNGEN_ORDNER, ordner_name)
  os.makedirs(ziel_ordner, exist_ok=True)

  datei_pfad = os.path.join(ziel_ordner, f"{nummer:03d}_Bewerbung.txt")

  with open(datei_pfad, "w", encoding="utf-8") as f:
    f.write(f"BEWERBUNGSUNTERLAGEN #{nummer:03d} – {job['stellenangebotsTitel']}\n")
    f.write("=" * 60 + "\n")
    f.write(f"Arbeitgeber: {job['firma']}\n")
    f.write(f"Arbeitsort:  {job['ort']}\n")
    f.write(f"Erstellt am: {datetime.now().strftime('%d.%m.%Y')}\n")
    f.write(f"Link:        {job['externeURL']}\n")
    f.write("=" * 60 + "\n\n")
    f.write("ANSCHREIBEN-ENTWURF:\n\n")
    f.write("Sehr geehrte Damen und Herren,\n\n")
    f.write(
        "mit großem Interesse habe ich Ihre Stellenausschreibung als"
        f" {job['stellenangebotsTitel']} gelesen...\n"
    )

  return datei_pfad


def uebersicht_exportieren(merkliste, filepath):
  """Exportiert eine übersichtliche Bewerbungs-Übersicht als CSV."""
  with open(filepath, "w", newline="", encoding="utf-8-sig") as f:
    writer = csv.writer(f, delimiter=";")
    writer.writerow([
        "Datum",
        "Arbeitgeber",
        "Stellenbezeichnung",
        "Arbeitsort",
        "Link / Quelle",
        "Aktueller Status",
    ])
    for job in merkliste:
      writer.writerow([
          job.get("datum", ""),
          job.get("firma", ""),
          job.get("stellenangebotsTitel", ""),
          job.get("ort", ""),
          job.get("externeURL", ""),
          job.get("status", ""),
      ])
