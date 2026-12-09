#!/usr/bin/env python3
"""GTA 6: Wie bekommt man die Scarface-Waffe?"""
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
    {"kopf": "GTA 6: <b>Scarface-Waffe</b>",
     "text": "Wie bekommt man die Scarface-Waffe in GTA 6? Eine Maschinenpistole, die du nirgends kaufen kannst. Und Schritt drei ist der Trick."},
    {"kopf": "Nur <b>mittags!</b>", "label": "SCHRITT 1/3",
     "text": "Fahr zum Sunlite Motel in Ocean Beach. Aber nur mittags, zwischen zwölf und eins im Spiel."},
    {"kopf": "Zweiter <b>Stock</b>", "label": "SCHRITT 2/3",
     "text": "Unten an der Straße siehst du einen Tatort. Geh in den zweiten Stock und drück gegen die verschlossene Tür."},
    {"kopf": "Der <b>Trick</b>", "label": "SCHRITT 3/3",
     "text": "Jetzt der Trick: Geh über die Treppe auf der anderen Seite weg und komm zurück. Plötzlich ist die Tür offen."},
    {"kopf": "Little <b>Friend</b>",
     "text": "Drinnen liegt die legendäre Maschinenpistole mit Schalldämpfer. Schnapp sie dir und hau ab, denn die Polizei kommt gleich."},
    {"kopf": "Speichern & <b>folgen</b>",
     "text": "Speicher dir das und folg für mehr!", "min_dauer": 2.2},
]
BILDER = ["zimmer", "mittag", "motel", "motel", "flucht"]
OBJ = {"zimmer": ("koffer", 540, 1300), "mittag": ("uhr", 540, 700), "motel": ("spieler", 520, 1100), "flucht": ("polizei", 700, 600)}
def hv(n, wort, art="puls", glanz=MAG):
    m, x, y = OBJ[n]
    return hervorheben(x, y, maske=M(m), art=art, glanz=glanz, wort=wort) if hat(m) else ""
UEBER = [
    hv("zimmer", "maschinenpistole"),
    hv("mittag", "zwölf", "blink", CYAN),
    hv("motel", "tür"),
    beben(1.1, .5, wort="plötzlich"),
    hv("flucht", "polizei", "blink", CYAN),
]
FX = [
    [fx_farbschnitte(["GEHEIM", "LEGENDÄR", "GRATIS"], wort="maschinenpistole", dauer=1.4)],
    [fx_uhr("12 UHR", wort="mittags")],
    [fx_streifen("2. STOCK", wort="zweiten", dauer=1.3)],
    [fx_streifen("TÜR OFFEN!", wort="plötzlich", dauer=1.3)],
    [],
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
    "titel": "Wie bekommt man die Scarface-Waffe in GTA 6?", "datei": "gta6-scarface",
    "stil": {"bg1": "#08121c", "bg2": "#3a1020", "akzent": MAG, "text": "#ffffff", "form": CYAN},
    "cover": {"titel": "GTA 6: <b>Scarface-Waffe</b>", "szene": 0},
    "hook": {"text": "GTA 6<br><b>SCARFACE-WAFFE</b>", "dauer": 1.3},
    "musik": "spannend",
    "emojis": {"motel": "🏨", "mittags": "☀️", "tatort": "🚨", "treppe": "🏃", "polizei": "🚓"},
    "szenen": szenen,
}
(HIER / "projekt.json").write_text(json.dumps(projekt, ensure_ascii=False, indent=1))
print("ok")
