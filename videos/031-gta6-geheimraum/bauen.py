#!/usr/bin/env python3
"""GTA 6: Geheimer Raum – das neue große Rätsel (Pferde-Denkmal, Code 7304) – Trend #gta6."""
import json, sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / "engine"))
from effekte import *  # noqa

CYAN, MAG = "#3ff0ff", "#ff4fd8"
HIER = Path(__file__).resolve().parent
B = HIER / "bilder"
M = lambda n: str(B / f"maske_{n}.png")
hat = lambda n: (B / f"maske_{n}.png").exists()

szenen = [
    {"kopf": "GTA 6: <b>Geheimer Raum!</b>",
     "text": "In GTA 6 gibt es einen geheimen Raum. Und kaum einer kennt den Code."},
    {"kopf": "Das neue <b>Rätsel</b>",
     "text": "Alles beginnt bei diesem Denkmal mit vier Pferden. Es ist das neue große Rätsel. So kommst du rein."},
    {"kopf": "Kapitel 2 + <b>E-Mails</b>", "label": "SCHRITT 1/3",
     "text": "Beende Kapitel zwei. Dann fotografierst du mit dem Handy zwei geheime E-Mails. Die Orte stehen in der Beschreibung."},
    {"kopf": "Die <b>Hütte</b> am See", "label": "SCHRITT 2/3",
     "text": "Fahr zur Evergreen-Hütte am Tallaloko-See."},
    {"kopf": "Code: <b>7304</b>", "label": "SCHRITT 3/3",
     "text": "Gib an der Tür den Code 7304 ein."},
    {"kopf": "Die <b>Beute</b>",
     "text": "Drinnen wartet ein seltenes Messer und Schmuck für über 60.000 Dollar."},
    {"kopf": "Speichern & <b>folgen</b>",
     "text": "Speicher dir das und folg für mehr!", "min_dauer": 2.2},
]
BILDER = ["denkmal", "denkmal", "huette", "huette", "tuer", "raum"]
OBJ = {"denkmal": ("denkmal", 540, 1000), "huette": ("huette", 540, 1000), "tuer": ("tastatur", 540, 1000), "raum": ("beute", 540, 1150)}
def hv(n, wort, art="puls", glanz=MAG):
    m, x, y = OBJ[n]
    return hervorheben(x, y, maske=M(m), art=art, glanz=glanz, wort=wort) if hat(m) else ""
UEBER = [
    hv("denkmal", "geheimen") + beben(1.1, .5, wort="code"),
    hv("denkmal", "denkmal", "blink", CYAN),
    "",
    hv("huette", "evergreen"),
    hv("tuer", "tür", "blink", CYAN),
    hv("raum", "messer"),
]
FX = [
    [],
    [fx_farbschnitte(["4", "PFERDE", "1", "RÄTSEL"], wort="rätsel", dauer=1.4)],
    [fx_streifen("ORTE IN DER BESCHREIBUNG", wort="beschreibung", dauer=1.6)],
    [],
    [fx_explosion(7304, nach="", unter="DER CODE", wort="code", plus=-.2, dauer=1.8)],
    [fx_explosion(60000, nach=" $", unter="SCHMUCK", wort="schmuck", plus=-.2, dauer=1.8)],
]
for i, sz in enumerate(szenen[:-1]):
    sz["foto"] = f"bilder/{BILDER[i]}.png"
    sz["ueber"] = UEBER[i]
    sz["fx"] = FX[i]
    m, x, y = OBJ[BILDER[i]]
    if hat(m):
        sz["objekt"] = {"maske": M(m), "x": x, "y": y}
szenen[-1]["foto"] = "../../kanal/schluss.png"
szenen[-1]["ueber"] = hervorheben(540, 860, maske=str(HIER.parents[1] / "kanal/maske_logo.png"),
                                  art="puls", glanz=MAG, halten=None, wort="folg")
szenen[-1]["fx"] = [fx_strahlen(dauer=3.0)]
for sz in szenen:
    sz["bild"] = ""
projekt = {
    "titel": "GTA 6: Geheimer Raum (Code 7304)", "datei": "gta6-geheimraum",
    "stil": {"bg1": "#0a0418", "bg2": "#2a0a3a", "akzent": MAG, "text": "#ffffff", "form": CYAN},
    "cover": {"titel": "GTA 6: <b>Geheimer Raum!</b>", "szene": 0},
    "hook": {"text": "GTA 6<br><b>GEHEIMRAUM</b>", "dauer": 1.3},
    "musik": "spannend",
    "emojis": {"geheimen": "🤫", "rätsel": "🧩", "e-mails": "📸", "hütte": "🛖", "code": "🔢", "messer": "🔪", "schmuck": "💎"},
    "aussprache": {"7304": "sieben drei null vier", "60.000": "sechzigtausend"},
    "szenen": szenen,
}
(HIER / "projekt.json").write_text(json.dumps(projekt, ensure_ascii=False, indent=1))
print("ok")
