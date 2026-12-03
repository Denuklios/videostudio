#!/usr/bin/env python3
"""GTA 6: Wie bekommt man dauerhaft mehr Leben und Ausdauer? 3 Easter Eggs mit Stat-Boosts."""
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
    {"kopf": "GTA 6: <b>Dauerhaft stärker!</b>",
     "text": "In GTA 6 bekommst du dauerhaft mehr Leben und Ausdauer. Mit drei geheimen Easter Eggs. Das dritte gibt dir alles."},
    {"kopf": "Die <b>Toilette</b>", "label": "GEHEIMNIS 1/3",
     "text": "Scan in einer öffentlichen Toilette den QR-Code. Am Ende wirst du durch die Kanalisation gespült. Dafür gibt es mehr Ausdauer."},
    {"kopf": "Kampf gegen den <b>Teufel</b>", "label": "GEHEIMNIS 2/3",
     "text": "Fahr nachts gegen zehn Uhr nach Port Gellhorn zur Garage mit dem roten Licht. Dort kämpfst du gegen den Teufel. Belohnung: mehr Leben."},
    {"kopf": "Von Aliens <b>entführt</b>", "label": "GEHEIMNIS 3/3",
     "text": "Und das Beste: Findest du nachts ein Auto mit offenen Türen und Warnblinkern, wirst du von Aliens entführt."},
    {"kopf": "Leben + Ausdauer + <b>Fokus</b>",
     "text": "Rettest du die Aliens, bekommen Jason und Lucia dauerhaft mehr Leben, Ausdauer und Fokus."},
    {"kopf": "Speichern & <b>folgen</b>",
     "text": "Speicher dir das und folg für mehr!", "min_dauer": 2.2},
]
BILDER = ["toilette", "toilette", "garage", "auto", "alien"]
OBJ = {"toilette": ("qr", 540, 900), "garage": ("teufel", 540, 1000), "auto": ("auto", 540, 1150), "alien": ("alien", 540, 1100)}
def hv(n, wort, art="puls", glanz=MAG):
    m, x, y = OBJ[n]
    return hervorheben(x, y, maske=M(m), art=art, glanz=glanz, wort=wort) if hat(m) else ""
UEBER = [
    "",
    hv("toilette", "qr-code", "blink", CYAN),
    hv("garage", "teufel") + beben(1.1, .5, wort="teufel"),
    hv("auto", "türen", "blink", CYAN),
    hv("alien", "rettest"),
]
FX = [
    [fx_farbschnitte(["LEBEN", "AUSDAUER", "FOKUS"], wort="leben", dauer=1.4)],
    [fx_streifen("+ AUSDAUER", wort="ausdauer", dauer=1.4)],
    [fx_streifen("+ LEBEN", wort="belohnung", dauer=1.4)],
    [],
    [fx_streifen("ALLES DAUERHAFT", wort="dauerhaft", dauer=1.8)],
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
    "titel": "Wie bekommt man in GTA 6 dauerhaft mehr Leben?", "datei": "gta6-stat-boosts",
    "stil": {"bg1": "#0a0418", "bg2": "#2a0a3a", "akzent": MAG, "text": "#ffffff", "form": CYAN},
    "cover": {"titel": "GTA 6: <b>Dauerhaft stärker!</b>", "szene": 0},
    "hook": {"text": "GTA 6<br><b>STAT-BOOST</b>", "dauer": 1.3},
    "musik": "spannend",
    "emojis": {"leben": "❤️", "toilette": "🚽", "kanalisation": "💩", "teufel": "😈", "aliens": "👽", "fokus": "🎯"},
    "szenen": szenen,
}
(HIER / "projekt.json").write_text(json.dumps(projekt, ensure_ascii=False, indent=1))
print("ok")
