#!/usr/bin/env python3
"""GTA 6: Wo findet man die geheime Forschungsstation?"""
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
    {"kopf": "GTA 6: <b>Geheime Station</b>",
     "text": "Wo findet man die geheime Forschungsstation in GTA 6? Drinnen warten Geld, eine Waffe und ein Monster."},
    {"kopf": "Die <b>Insel</b>", "label": "SCHRITT 1/3",
     "text": "Fahr mit dem Boot in die Sümpfe südwestlich von Pelican Valley. Such die kleine Insel mit den hohen Antennen."},
    {"kopf": "Das <b>Passwort</b>", "label": "SCHRITT 2/3",
     "text": "Schalt hinter dem Haus den Strom ein. Im Schlafzimmer ist ein Wort in den Boden geritzt. Das ist das Passwort für den Computer."},
    {"kopf": "Die <b>Codes</b>", "label": "SCHRITT 3/3",
     "text": "Der Tresor öffnet mit null null sieben zwei, das Bootshaus mit null zwei eins zwei. Dort liegen Geld und eine Maschinenpistole."},
    {"kopf": "Vorsicht, <b>Krabbe!</b>",
     "text": "Aber Vorsicht. Wenn du den Computer verlässt, kann dich eine riesige Mutanten-Krabbe anspringen."},
    {"kopf": "Speichern & <b>folgen</b>",
     "text": "Speicher dir das und folg für mehr!", "min_dauer": 2.2},
]
BILDER = ["station", "station", "kratzer", "bootshaus", "krabbe"]
OBJ = {"station": ("insel", 585, 460), "kratzer": ("spieler", 360, 975), "bootshaus": ("tresor", 525, 945), "krabbe": ("monster", 565, 600)}
def hv(n, wort, art="puls", glanz=MAG):
    m, x, y = OBJ[n]
    return hervorheben(x, y, maske=M(m), art=art, glanz=glanz, wort=wort) if hat(m) else ""
UEBER = [
    hv("station", "monster"),
    hv("station", "antennen", "blink", CYAN),
    hv("kratzer", "geritzt"),
    hv("bootshaus", "tresor", "blink", CYAN),
    beben(1.1, .5, wort="krabbe") + hv("krabbe", "riesige"),
]
FX = [
    [fx_farbschnitte(["GELD", "WAFFE", "MONSTER"], wort="drinnen", dauer=1.4)],
    [],
    [fx_streifen("CLEAVES", wort="passwort", dauer=1.4)],
    [fx_punkte("0072", unter="TRESOR", wort="tresor")],
    [fx_streifen("RIESENKRABBE!", wort="krabbe", dauer=1.3)],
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
    "titel": "Wo findet man die geheime Forschungsstation in GTA 6?", "datei": "gta6-forschung",
    "stil": {"bg1": "#06140e", "bg2": "#2a1a08", "akzent": MAG, "text": "#ffffff", "form": CYAN},
    "cover": {"titel": "GTA 6: <b>Geheime Station</b>", "szene": 0},
    "hook": {"text": "GTA 6<br><b>GEHEIM-LABOR</b>", "dauer": 1.3},
    "musik": "spannend",
    "emojis": {"forschungsstation": "🧪", "boot": "🚤", "passwort": "🔑", "tresor": "💰", "krabbe": "🦀", "monster": "👹"},
    "szenen": szenen,
}
(HIER / "projekt.json").write_text(json.dumps(projekt, ensure_ascii=False, indent=1))
print("ok")
