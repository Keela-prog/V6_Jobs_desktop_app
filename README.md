# 🔎 V6 Jobs – Desktop-App zur Jobsuche & Bewerbungsverwaltung

Eine Desktop-Anwendung auf Python- und `tkinter`-Basis zur gezielten Jobsuche über die Schnittstelle (V6) der Bundesagentur für Arbeit – inklusive lokaler Merkliste, automatischer Bewerbungsordner-Erstellung und CSV-Export.

## ✨ Funktionen

- **🔍 Gezielte V6-Jobsuche:** Filter nach Suchbegriff, Ort, Umkreis (bis `100 km`), Trefferanzahl, Angebotsart (`Arbeit`, `Selbstständigkeit`, `Ausbildung`, `Praktikum`), Veröffentlichungszeitraum sowie Optionen für Zeitarbeit, private Arbeitsvermittler und Homeoffice.

- **⭐ Merkliste & Status-Tracking:** Übernahme ausgewählter Stellen in eine persistente lokale Merkliste (`merkliste_jobs.csv`) mit Statusverwaltung (*Gemerkt*, *Beworben*, *Vorstellungsgespräch*, *Absage*).

- **📁 Automatische Bewerbungsordner:** Legt per Klick für jede Stelle einen durchnummerierten Unterordner (`001_YYYY-MM-DD_Firma_Titel/`) samt vorausgefülltem Anschreiben-Entwurf an und öffnet diesen direkt.

- **📊 Excel-kompatibler CSV-Export:** Exportiert die gesamte Bewerbungsübersicht als saubere CSV-Datei (`;`-getrennt, UTF-8-SIG).

- **🔗 Direkt-Links:** Doppelklick auf einen Eintrag öffnet die jeweilige Stellenanzeige direkt im Browser.

## 📁 Projektstruktur

```text
V6_Jobs_desktop_app/
├── main.py                      # Einstiegspunkt zum Starten des Dashboards
├── dashboard.py                 # Benutzeroberfläche (SplashScreen, Such-Tab & Merkliste-Tab)
├── suche.py                     # Übersetzung der Suchfilter & Aufbereitung der API-Ergebnisse
├── merkliste.py                 # CSV-Speicherung, Bewerbungsordner-Generator & Export
├── make_icon.py                 # Hilfsskript zur Erstellung des Anwendungs-Icons
├── start_v6_jobs.bat            # Windows-Starter ohne Konsolenfenster
├── data/
│   └── Quellen/
│       └── arbeitsagentur.py    # Anbindung an die BA-Jobsuche-API (V6)
├── img/
│   ├── v6_jobs.ico              # Anwendungs-Icon
│   └── v6_jobs_logo.png         # Logo für den Startbildschirm
├── requirements.txt             # Benötigte Python-Pakete
├── .gitignore                   # Schließt persönliche Bewerbungsdaten & Cache aus
└── README.md                    # Projektdokumentation
```

## 🚀 Installation & Start

```bash
pip install -r requirements.txt
python main.py
```

Unter Windows lässt sich die Anwendung alternativ direkt per Doppelklick über **`start_v6_jobs.bat`** starten.

---

<!-- ```bash
<p align="center">
  <em><strong>KISS-IT</strong> – Hobby-Projekt für Automatisierung, APIs und einfache technische Lösungen.</em><br><br>
  Made with ❤️
</p>
``` -->

### KISS-IT

*Hobby-Projekt für Automatisierung, APIs und einfache technische Lösungen.*

```bash
                                Made with ❤️
```
