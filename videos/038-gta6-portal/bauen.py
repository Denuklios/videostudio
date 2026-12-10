#!/usr/bin/env python3
"""GTA 6: Wie öffnet man das Vice-City-Portal?"""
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
    {"kopf": "GTA 6: <b>Vice-City-Portal</b>",
     "text": "Wie öffnet man das Vice-City-Portal in GTA 6? Es bringt dich zurück in einen Club von zweitausendzwei. Und am Ende gibt es eine Belohnung."},
    {"kopf": "Der <b>Funkturm</b>", "label": "SCHRITT 1/3",
     "text": "Klettere mit Jason auf den Funkturm von Badger auf Key Lento. Zieh oben den Hebel und drück den Knopf neben dem Fernseher."},
    {"kopf": "12 <b>Umspannwerke</b>", "label": "SCHRITT 2/3",
     "text": "Dann fährst du zwölf Umspannwerke ab und drückst an jedem einen Schalter. Wechsel nie die Figur, sonst geht alles von vorn los."},
    {"kopf": "Reaktor <b>2</b>", "label": "SCHRITT 3/3",
     "text": "Danach kommt eine Nachricht: Reaktor zwei, neunzehn bis sechs Uhr. Geh nachts ins Kraftwerk, dort leuchtet das Portal."},
    {"kopf": "Zurück <b>auf die PS2</b>",
     "text": "Plötzlich stehst du im Malibu Club und alles sieht aus wie früher. Als Belohnung gibt es Tommys Hawaiihemd und ein Motorrad."},
    {"kopf": "Speichern & <b>folgen</b>",
     "text": "Speicher dir das und folg für mehr!", "min_dauer": 2.2},
]
BILDER = ["portal", "turm", "umspann", "portal", "club"]
OBJ = {"portal": ("tor", 540, 900), "turm": ("turm", 540, 900), "umspann": ("spieler", 540, 1200), "club": ("figur", 540, 1200)}
def hv(n, wort, art="puls", glanz=MAG):
    m, x, y = OBJ[n]
    return hervorheben(x, y, maske=M(m), art=art, glanz=glanz, wort=wort) if hat(m) else ""
UEBER = [
    hv("portal", "portal"),
    hv("turm", "hebel", "blink", CYAN),
    hv("umspann", "schalter"),
    hv("portal", "leuchtet", "blink", CYAN),
    beben(1.1, .5, wort="plötzlich") + hv("club", "hawaiihemd"),
]
FX = [
    [fx_farbschnitte(["GEHEIM", "PORTAL", "2002"], wort="zurück", dauer=1.4)],
    [],
    [fx_punkte("12", unter="UMSPANNWERKE", wort="zwölf")],
    [fx_uhr("19–6 UHR", wort="neunzehn")],
    [fx_streifen("PS2-LOOK!", wort="plötzlich", dauer=1.3)],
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
    "titel": "Wie öffnet man das Vice-City-Portal in GTA 6?", "datei": "gta6-portal",
    "stil": {"bg1": "#120a24", "bg2": "#3a0a3a", "akzent": MAG, "text": "#ffffff", "form": CYAN},
    "cover": {"titel": "GTA 6: <b>Vice-City-Portal</b>", "szene": 0},
    "hook": {"text": "GTA 6<br><b>GEHEIMES PORTAL</b>", "dauer": 1.3},
    "musik": "spannend",
    "emojis": {"portal": "🌀", "funkturm": "📡", "umspannwerke": "⚡", "nachricht": "📱", "hawaiihemd": "🌺", "motorrad": "🏍️"},
    "szenen": szenen,
}
(HIER / "projekt.json").write_text(json.dumps(projekt, ensure_ascii=False, indent=1))
print("ok")
