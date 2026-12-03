# Teil 1 Import, SplashScreen
from datetime import datetime
import os
import tkinter as tk
from tkinter import filedialog, messagebox, ttk
import webbrowser

from merkliste import (
bewerbung_vorbereiten,
merkliste_laden,
merkliste_speichern,
uebersicht_exportieren,
)
from suche import baue_suchkriterien, jobs_suchen


class SplashScreen(tk.Toplevel):
    """Startbildschirm für V6 Jobs"""

    def __init__(self, parent):
        super().__init__(parent)
        self.overrideredirect(True)

        breite, hoehe = 420, 290
        x = (self.winfo_screenwidth() // 2) - (breite // 2)
        y = (self.winfo_screenheight() // 2) - (hoehe // 2)
        self.geometry(f"{breite}x{hoehe}+{x}+{y}")
        self.configure(bg="#1e293b")

        logo_pfad = os.path.join("img", "v6_jobs_logo.png")
        if os.path.exists(logo_pfad):
            self.logo_img = tk.PhotoImage(file=logo_pfad).subsample(2, 2)
            tk.Label(self, image=self.logo_img, bg="#1e293b").pack(pady=(20, 5))


        tk.Label(
            self,
            text="V6 JOBS",
            font=("Segoe UI", 24, "bold"),
            fg="#38bdf8",
            bg="#1e293b",
        ).pack(pady=(5, 2))
        tk.Label(
            self,
            text="Volle Kraft voraus bei der Jobsuche",
            font=("Segoe UI", 11),
            fg="#e2e8f0",
            bg="#1e293b",
        ).pack(pady=2)
        tk.Label(
            self,
            text="Cockpit wird gestartet...",
            font=("Segoe UI", 9, "italic"),
            fg="#94a3b8",
            bg="#1e293b",
        ).pack(side="bottom", pady=15)

# Teil 2.1 Dashboard starten, SplashScreen beenden
class V6JobsDashboard(tk.Tk):

    def __init__(self):
        super().__init__()
        self.withdraw()

        icon_pfad = os.path.join("img", "v6_jobs.ico")
        if os.path.exists(icon_pfad):
            self.iconbitmap(icon_pfad)

        self.geometry("1180x680")
        self.minsize(920, 550)

        self.merkliste = merkliste_laden()

        self.notebook = ttk.Notebook(self)
        self.notebook.pack(fill="both", expand=True, padx=8, pady=8)

        self.tab_suche = ttk.Frame(self.notebook)
        self.tab_merkliste = ttk.Frame(self.notebook)

        self.notebook.add(self.tab_suche, text="🔍 Jobsuche")
        self.notebook.add(self.tab_merkliste, text="⭐ Merkliste & Bewerbungen")

        self._baue_tab_suche()
        self._baue_tab_merkliste()
        self.merkliste_anzeigen()

        self.splash = SplashScreen(self)
        self.after(1500, self._splash_beenden)

    def _splash_beenden(self):
        self.splash.destroy()
        self.deiconify()

# Teil 2.2 Dashboard Tab Suche erstellen
    def _baue_tab_suche(self):
        frm_filter = ttk.LabelFrame(
            self.tab_suche, text="Suchfilter (V6 Engine)", padding=10
        )
        frm_filter.pack(fill="x", padx=8, pady=6)

        ttk.Label(frm_filter, text="Suchbegriff:").grid(
            row=0, column=0, sticky="w", padx=4, pady=4
        )
        self.entry_was = ttk.Entry(frm_filter, width=25)
        self.entry_was.grid(row=0, column=1, sticky="ew", padx=4, pady=4)

        ttk.Label(frm_filter, text="Ort:").grid(
            row=0, column=2, sticky="w", padx=4, pady=4
        )
        self.entry_wo = ttk.Entry(frm_filter, width=20)
        self.entry_wo.grid(row=0, column=3, sticky="ew", padx=4, pady=4)

        ttk.Label(frm_filter, text="Umkreis:").grid(
            row=0, column=4, sticky="w", padx=4, pady=4
        )
        self.combo_umkreis = ttk.Combobox(
            frm_filter,
            width=12,
            state="readonly",
            values=["Egal", "10 km", "25 km", "50 km", "100 km"],
        )
        self.combo_umkreis.set("25 km")
        self.combo_umkreis.grid(row=0, column=5, sticky="w", padx=4, pady=4)

        ttk.Label(frm_filter, text="Treffer:").grid(
            row=0, column=6, sticky="w", padx=4, pady=4
        )
        self.combo_size = ttk.Combobox(
            frm_filter, width=8, state="readonly", values=["5", "10", "20", "30"]
        )
        self.combo_size.set("30")
        self.combo_size.grid(row=0, column=7, sticky="w", padx=4, pady=4)

        ttk.Label(frm_filter, text="Angebotsart:").grid(
            row=1, column=0, sticky="w", padx=4, pady=4
        )
        self.combo_art = ttk.Combobox(
            frm_filter,
            width=22,
            state="readonly",
            values=[
                "1 - Arbeit",
                "2 - Selbstständigkeit",
                "4 - Ausbildung",
                "34 - Praktikum",
            ],
        )
        self.combo_art.set("1 - Arbeit")
        self.combo_art.grid(row=1, column=1, sticky="ew", padx=4, pady=4)

        ttk.Label(frm_filter, text="Veröffentlicht:").grid(
            row=1, column=2, sticky="w", padx=4, pady=4
        )
        self.combo_tage = ttk.Combobox(
            frm_filter,
            width=18,
            state="readonly",
            values=[
                "Alle",
                "Heute (1 Tag)",
                "Letzte 3 Tage",
                "Letzte 7 Tage",
                "Letzte 30 Tage",
            ],
        )
        self.combo_tage.set("Alle")
        self.combo_tage.grid(row=1, column=3, sticky="ew", padx=4, pady=4)

        # Checkboxen Zeitarbeit, priv. Vermittler, Homeoffice
        self.var_keine_zeitarbeit = tk.BooleanVar(value=False)
        self.var_kein_pav = tk.BooleanVar(value=False)
        self.var_homeoffice = tk.BooleanVar(value=False)

        frm_checks = ttk.Frame(frm_filter)
        frm_checks.grid(row=1, column=4, columnspan=4, sticky="w", padx=4, pady=4)

        ttk.Checkbutton(
            frm_checks,
            text="Zeitarbeit ausblenden",
            variable=self.var_keine_zeitarbeit,
        ).pack(side="left", padx=6)
        ttk.Checkbutton(
            frm_checks, text="Ohne priv. Vermittler", variable=self.var_kein_pav
        ).pack(side="left", padx=6)
        ttk.Checkbutton(
            frm_checks, text="Nur Homeoffice", variable=self.var_homeoffice
        ).pack(side="left", padx=6)

        frm_filter.columnconfigure(1, weight=1)
        frm_filter.columnconfigure(3, weight=1)

        frm_actions = ttk.Frame(self.tab_suche)
        frm_actions.pack(fill="x", padx=8, pady=4)

        ttk.Button(
            frm_actions, text="🔍 Suche starten", command=self.suche_starten
        ).pack(side="left", padx=4)
        ttk.Button(
            frm_actions,
            text="⭐ Markierte in Merkliste übernehmen",
            command=self.in_merkliste_uebernehmen,
        ).pack(side="left", padx=4)
        self.lbl_treffer = ttk.Label(frm_actions, text="Bereit.")
        self.lbl_treffer.pack(side="right", padx=6)

        frm_table = ttk.Frame(self.tab_suche)
        frm_table.pack(fill="both", expand=True, padx=8, pady=6)

        spalten = ("stellenangebotsTitel", "firma", "ort", "externeURL")
        self.tree_suche = ttk.Treeview(
            frm_table, columns=spalten, show="headings", selectmode="extended"
        )
        self.tree_suche.heading("stellenangebotsTitel", text="Titel")
        self.tree_suche.heading("firma", text="Arbeitgeber")
        self.tree_suche.heading("ort", text="Ort")
        self.tree_suche.heading("externeURL", text="URL")

        self.tree_suche.column("stellenangebotsTitel", width=360)
        self.tree_suche.column("firma", width=220)
        self.tree_suche.column("ort", width=150)
        self.tree_suche.column("externeURL", width=320)

        scrollbar = ttk.Scrollbar(
            frm_table, orient="vertical", command=self.tree_suche.yview
        )
        self.tree_suche.configure(yscrollcommand=scrollbar.set)

        self.tree_suche.pack(side="left", fill="both", expand=True)
        scrollbar.pack(side="right", fill="y")
        self.tree_suche.bind(
            "<Double-1>", lambda e: self.open_link(self.tree_suche, 3)
        )

# Teil 2.3 Dashboard Tab Merkliste erstellen
    def _baue_tab_merkliste(self):
        frm_top = ttk.Frame(self.tab_merkliste)
        frm_top.pack(fill="x", padx=8, pady=8)

        ttk.Label(frm_top, text="Status:").pack(side="left", padx=4)
        self.combo_status = ttk.Combobox(
            frm_top,
            width=18,
            state="readonly",
            values=["Gemerkt", "Beworben", "Vorstellungsgespräch", "Absage"],
        )
        self.combo_status.set("Beworben")
        self.combo_status.pack(side="left", padx=4)

        ttk.Button(
            frm_top, text="✔ Status speichern", command=self.status_aendern
        ).pack(side="left", padx=4)
        ttk.Button(
            frm_top,
            text="📁 Bewerbung anlegen / öffnen",
            command=self.bewerbung_oeffnen,
        ).pack(side="left", padx=10)
        ttk.Button(
            frm_top,
            text="📊 Übersicht exportieren (CSV)",
            command=self.liste_exportieren,
        ).pack(side="left", padx=4)
        ttk.Button(frm_top, text="🗑 Löschen", command=self.eintrag_loeschen).pack(
            side="right", padx=4
        )

        frm_table = ttk.Frame(self.tab_merkliste)
        frm_table.pack(fill="both", expand=True, padx=8, pady=6)

        spalten = (
            "datum",
            "status",
            "stellenangebotsTitel",
            "firma",
            "ort",
            "bewerbung_pfad",
            "externeURL",
        )
        self.tree_merkliste = ttk.Treeview(
            frm_table, columns=spalten, show="headings", selectmode="extended"
        )
        self.tree_merkliste.heading("datum", text="Datum")
        self.tree_merkliste.heading("status", text="Status")
        self.tree_merkliste.heading("stellenangebotsTitel", text="Titel")
        self.tree_merkliste.heading("firma", text="Arbeitgeber")
        self.tree_merkliste.heading("ort", text="Ort")
        self.tree_merkliste.heading("bewerbung_pfad", text="Bewerbungsdatei")
        self.tree_merkliste.heading("externeURL", text="URL")

        self.tree_merkliste.column("datum", width=90)
        self.tree_merkliste.column("status", width=130)
        self.tree_merkliste.column("stellenangebotsTitel", width=270)
        self.tree_merkliste.column("firma", width=180)
        self.tree_merkliste.column("ort", width=120)
        self.tree_merkliste.column("bewerbung_pfad", width=160)
        self.tree_merkliste.column("externeURL", width=200)

        scrollbar = ttk.Scrollbar(
            frm_table, orient="vertical", command=self.tree_merkliste.yview
        )
        self.tree_merkliste.configure(yscrollcommand=scrollbar.set)

        self.tree_merkliste.pack(side="left", fill="both", expand=True)
        scrollbar.pack(side="right", fill="y")
        self.tree_merkliste.bind(
            "<Double-1>", lambda e: self.open_link(self.tree_merkliste, 6)
        )

# Teil 2.4 Dashboard Suche starten, Merkliste, Export
    def suche_starten(self):
            params = baue_suchkriterien(
            was=self.entry_was.get(),
            wo=self.entry_wo.get(),
            umkreis=self.combo_umkreis.get(),
            size=self.combo_size.get(),
            angebotsart=self.combo_art.get(),
            tage_wahl=self.combo_tage.get(),
            keine_zeitarbeit=self.var_keine_zeitarbeit.get(),
            kein_pav=self.var_kein_pav.get(),
            homeoffice=self.var_homeoffice.get(),
            )

            self.lbl_treffer.config(text="Suche läuft...")
            self.update_idletasks()

            try:
                ergebnisse = jobs_suchen(params)
                for row in self.tree_suche.get_children():
                    self.tree_suche.delete(row)

                for eintrag in ergebnisse:
                    self.tree_suche.insert(
                    "",
                    "end",
                    values=(
                    eintrag["stellenangebotsTitel"],
                    eintrag["firma"],
                    eintrag["ort"],
                    eintrag["externeURL"],
                    ),
                    )

                    self.lbl_treffer.config(text=f"{len(ergebnisse)} Treffer geladen")

                    if not ergebnisse:
                            messagebox.showinfo(
                                "Keine Treffer",
                                "Keine Stellenangebote mit diesen Filtern gefunden.",
                                )
            except Exception as e:
                    self.lbl_treffer.config(text="Fehler bei der Suche.")
                    messagebox.showerror("API-Fehler", str(e))

    def in_merkliste_uebernehmen(self):
            auswahl = self.tree_suche.selection()
            if not auswahl:
                messagebox.showinfo(
                "Hinweis",
                "Bitte markiere zuerst einen oder mehrere Jobs in der Liste.",
                )
                return

            vorhandene_urls = {job["externeURL"] for job in self.merkliste}
            neu_hinzugefuegt = 0
            heute = datetime.now().strftime("%d.%m.%Y")

            for item_id in auswahl:
                werte = self.tree_suche.item(item_id, "values")
                if werte[3] not in vorhandene_urls:
                    self.merkliste.append({
                        "datum": heute,
                        "status": "Gemerkt",
                        "stellenangebotsTitel": werte[0],
                        "firma": werte[1],
                        "ort": werte[2],
                        "bewerbung_pfad": "",
                        "externeURL": werte[3],
                })
                vorhandene_urls.add(werte[3])
                neu_hinzugefuegt += 1

            merkliste_speichern(self.merkliste)
            self.merkliste_anzeigen()
            messagebox.showinfo(
            "Merkliste",
            f"{neu_hinzugefuegt} neue(r) Job(s) in die Merkliste übernommen!",
            )

    def bewerbung_oeffnen(self):
            auswahl = self.tree_merkliste.selection()
            if not auswahl:
                messagebox.showinfo(
                "Hinweis", "Bitte wähle zuerst einen Job in der Merkliste aus."
                )
                return

            idx = self.tree_merkliste.index(auswahl[0])
            job = self.merkliste[idx]

            datei_pfad = bewerbung_vorbereiten(job)
            job["bewerbung_pfad"] = datei_pfad
            merkliste_speichern(self.merkliste)
            self.merkliste_anzeigen()
            os.startfile(datei_pfad)

    def liste_exportieren(self):
        if not self.merkliste:
            messagebox.showinfo("Hinweis", "Deine Merkliste ist noch leer.")
            return

        standard_name = (
        f"Bewerbungsuebersicht_{datetime.now().strftime('%Y-%m-%d')}.csv"
        )
        filepath = filedialog.asksaveasfilename(
        initialfile=standard_name,
        defaultextension=".csv",
        filetypes=[("CSV Dateien (Excel)", "*.csv")],
        )
        if not filepath:
            return

        try:
            uebersicht_exportieren(self.merkliste, filepath)
            messagebox.showinfo(
            "Export",
            f"Die Übersicht wurde erfolgreich gespeichert:\n{filepath}",
            )
        except Exception as e:
            messagebox.showerror("Fehler", str(e))

    def status_aendern(self):
        auswahl = self.tree_merkliste.selection()
        if not auswahl:
            return
        neuer_status = self.combo_status.get()
        for item_id in auswahl:
            idx = self.tree_merkliste.index(item_id)
        self.merkliste[idx]["status"] = neuer_status
        merkliste_speichern(self.merkliste)
        self.merkliste_anzeigen()

    def eintrag_loeschen(self):
        auswahl = self.tree_merkliste.selection()
        if not auswahl:
            return
        indizes = sorted(
        [self.tree_merkliste.index(i) for i in auswahl], reverse=True
        )
        for idx in indizes:
            del self.merkliste[idx]
        merkliste_speichern(self.merkliste)
        self.merkliste_anzeigen()

    def merkliste_anzeigen(self):
        for row in self.tree_merkliste.get_children():
            self.tree_merkliste.delete(row)
        for job in self.merkliste:
            self.tree_merkliste.insert(
        "",
        "end",
        values=(
        job.get("datum", ""),
        job.get("status", ""),
        job.get("stellenangebotsTitel", ""),
        job.get("firma", ""),
        job.get("ort", ""),
        job.get("bewerbung_pfad", ""),
        job.get("externeURL", ""),
        ),
        )

    def open_link(self, tree, url_index):
        item = tree.focus()
        if not item:
            return
        werte = tree.item(item, "values")
        if werte and len(werte) > url_index and werte[url_index]:
            webbrowser.open(werte[url_index])
