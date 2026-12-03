from PIL import Image, ImageDraw, ImageFont

# 1. Quadratische Leinwand mit leicht abgerundetem App-Hintergrund (256x256)
GROESSE = 256
canvas = Image.new("RGBA", (GROESSE, GROESSE), (0, 0, 0, 0))
draw = ImageDraw.Draw(canvas)

# Abgerundetes dunkles App-Kachel-Rechteck (passend zum Splashscreen)
draw.rounded_rectangle(
    [8, 8, GROESSE - 8, GROESSE - 8],
    radius=46,
    fill="#1e293b",
    outline="#334155",
    width=4,
)

# 2. Schriftarten laden (fett für "Jobs" links und extragroß für "V6" in der Lupe)
try:
  font_jobs = ImageFont.truetype("arialbd.ttf", 48)
  font_v6 = ImageFont.truetype("arialbd.ttf", 58)
except IOError:
  font_jobs = ImageFont.load_default()
  font_v6 = ImageFont.load_default()

# 3. Links: Das Wort "Jobs" platzieren
draw.text((24, 92), "Jobs", fill="#f8fafc", font=font_jobs)

# 4. Rechts: Die Lupe, die das "V6" fokussiert & vergrößert
cx, cy = 182, 114
r = 52

# Lupengriff (schräg nach unten rechts)
draw.line(
    [(cx + 35, cy + 35), (cx + 68, cy + 68)], fill="#94a3b8", width=16
)
draw.ellipse([cx + 60, cy + 60, cx + 76, cy + 76], fill="#64748b")

# Lupenlinse (Vergrößerungs-Glas mit leuchtendem Cyan-Rahmen)
draw.ellipse(
    [cx - r, cy - r, cx + r, cy + r],
    fill="#0f172a",
    outline="#38bdf8",
    width=8,
)

# Feiner Glanzbogen oben links auf der Linse
draw.arc(
    [cx - r + 11, cy - r + 11, cx + r - 11, cy + r - 11],
    start=195,
    end=255,
    fill="#bae6fd",
    width=4,
)

# 5. Das vergrößerte "V6" exakt zentriert in der Lupe
draw.text(
    (cx, cy),
    "V6",
    fill="#38bdf8",
    font=font_v6,
    anchor="mm",
)

# 6. Speichern als PNG (für Splashscreen) & Multi-Size ICO (für Windows-Icon)
canvas.save("v6_jobs_logo.png")
canvas.save(
    "v6_jobs.ico",
    format="ICO",
    sizes=[(256, 256), (128, 128), (64, 64), (32, 32), (16, 16)],
)

print(
    "Fertig! Klares Logo (v6_jobs.ico & v6_jobs_logo.png) wurde erstellt."
)
