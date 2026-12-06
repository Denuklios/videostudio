#!/usr/bin/env python3
"""GTA 6: Wo findet man den Geist (Geisterfrau / La Llorona)?"""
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
    {"kopf": "Der <b>Geist</b> in GTA 6",
     "text": "Wo findet man den Geist in GTA 6? Nachts steht eine Frau mitten auf der Straße. Und dein Auto spielt verrückt."},
    {"kopf": "Die <b>Straße</b>", "label": "SCHRITT 1/3",
     "text": "Fahr in die Berge von Lummox County. Auf die Straße nördlich von Brets Waffenladen."},
    {"kopf": "Nachts & <b>allein</b>", "label": "SCHRITT 2/3",
     "text": "Komm nachts zwischen ein und vier Uhr. Schick deinen Partner nach Hause. Du musst allein sein."},
    {"kopf": "Ganz <b>langsam</b>", "label": "SCHRITT 3/3",
     "text": "Fahr ganz langsam. Dein Auto fängt an zu spinnen. Und plötzlich steht sie vor dir."},
    {"kopf": "Die <b>weinende Frau</b>",
     "text": "Das ist La Llorona, die weinende Frau aus der mexikanischen Legende. Belohnung? Keine. Nur Gänsehaut."},
    {"kopf": "Speichern & <b>folgen</b>",
     "text": "Speicher dir das und folg für mehr!", "min_dauer": 2.2},
]
BILDER = ["geist", "strasse", "cockpit", "panne", "geist"]
OBJ = {"geist": ("frau", 532, 870), "strasse": ("auto", 530, 1160), "cockpit": ("fahrer", 540, 1400), "panne": ("wagen", 525, 980)}
def hv(n, wort, art="puls", glanz=MAG):
    m, x, y = OBJ[n]
    return hervorheben(x, y, maske=M(m), art=art, glanz=glanz, wort=wort) if hat(m) else ""
UEBER = [
    hv("geist", "frau") + beben(1.1, .5, wort="verrückt"),
    hv("strasse", "straße", "blink", CYAN),
    hv("cockpit", "allein"),
    hv("panne", "spinnen", "blink", CYAN) + beben(1.1, .5, wort="plötzlich"),
    hv("geist", "llorona"),
]
FX = [
    [fx_farbschnitte(["NACHTS", "ALLEIN", "LANGSAM"], wort="nachts", dauer=1.4)],
    [],
    [fx_uhr("1–4 UHR", wort="nachts")],
    [],
    [fx_streifen("KEINE BELOHNUNG", wort="belohnung", dauer=1.6)],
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
    "titel": "Wo findet man den Geist in GTA 6?", "datei": "gta6-geist",
    "stil": {"bg1": "#05060c", "bg2": "#1a1f2e", "akzent": MAG, "text": "#ffffff", "form": CYAN},
    "cover": {"titel": "Der <b>Geist</b> in GTA 6", "szene": 0},
    "hook": {"text": "GTA 6<br><b>GEIST?!</b>", "dauer": 1.3},
    "musik": "spannend",
    "emojis": {"geist": "👻", "frau": "😱", "nachts": "🌙", "allein": "🚗", "gänsehaut": "🥶"},
    "szenen": szenen,
}
(HIER / "projekt.json").write_text(json.dumps(projekt, ensure_ascii=False, indent=1))
print("ok")
