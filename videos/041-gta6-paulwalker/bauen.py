#!/usr/bin/env python3
"""GTA 6: Wo findet man das Paul-Walker-Auto?"""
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
    {"kopf": "GTA 6: <b>Paul-Walker-Auto</b>",
     "text": "Wo findet man das Paul-Walker-Auto in GTA 6? Es ist der grüne Sportwagen aus dem ersten Fast and Furious. Und du kannst ihn behalten."},
    {"kopf": "Die <b>Villa</b>", "label": "SCHRITT 1/3",
     "text": "Fahr über die Brücke nach Vespucci Island, mitten zwischen Vice City und Vice Beach. In einer Villa steht er in der Garage."},
    {"kopf": "Die <b>Seitentür</b>", "label": "SCHRITT 2/3",
     "text": "Brich die kleine Seitentür neben der Garage auf. Dann Scheibe einschlagen und kurzschließen. Das geht schon ganz am Anfang."},
    {"kopf": "Für <b>immer</b> behalten", "label": "SCHRITT 3/3",
     "text": "Fahr direkt zu Pay and Spray. Für ungefähr sechstausendsiebenhundertfünfzig Dollar gehört er dann für immer dir."},
    {"kopf": "Vorsicht, <b>Kofferraum</b>",
     "text": "Öffne vorher noch den Kofferraum. Darin liegt eine große Schlange. Das ist eine Anspielung auf den Film Toy Story."},
    {"kopf": "Speichern & <b>folgen</b>",
     "text": "Speicher dir das und folg für mehr!", "min_dauer": 2.2},
]
BILDER = ["auto", "villa", "auto", "spray", "schlange"]
OBJ = {"auto": ("wagen", 470, 765), "villa": ("haus", 875, 790), "spray": ("sprayauto", 585, 1030), "schlange": ("schlange", 615, 660)}
def hv(n, wort, art="puls", glanz=MAG):
    m, x, y = OBJ[n]
    return hervorheben(x, y, maske=M(m), art=art, glanz=glanz, wort=wort) if hat(m) else ""
UEBER = [
    hv("auto", "sportwagen"),
    hv("villa", "villa", "blink", CYAN),
    hv("auto", "scheibe"),
    hv("spray", "direkt", "blink", CYAN),
    beben(1.1, .5, wort="schlange") + hv("schlange", "schlange"),
]
FX = [
    [fx_farbschnitte(["DAS", "PAUL WALKER", "AUTO"], wort="grüne", dauer=1.4)],
    [],
    [],
    [fx_explosion(6750, nach=" $", wort="ungefähr")],
    [fx_streifen("SCHLANGE!", wort="liegt", dauer=1.3)],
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
    "titel": "Wo findet man das Paul-Walker-Auto in GTA 6?", "datei": "gta6-paulwalker",
    "stil": {"bg1": "#0a1420", "bg2": "#0a3a20", "akzent": MAG, "text": "#ffffff", "form": CYAN},
    "cover": {"titel": "GTA 6: <b>Paul-Walker-Auto</b>", "szene": 0},
    "hook": {"text": "GTA 6<br><b>PAUL WALKERS AUTO?!</b>", "dauer": 1.3},
    "musik": "spannend",
    "emojis": {"sportwagen": "🏎️", "villa": "🏝️", "scheibe": "🔨", "dollar": "💵", "schlange": "🐍", "kofferraum": "🚗"},
    "szenen": szenen,
}
(HIER / "projekt.json").write_text(json.dumps(projekt, ensure_ascii=False, indent=1))
print("ok")
