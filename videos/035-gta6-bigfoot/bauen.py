#!/usr/bin/env python3
"""GTA 6: Wo findet man Bigfoot (Skunk Ape)?"""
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
    {"kopf": "<b>Bigfoot</b> in GTA 6",
     "text": "Wo findet man Bigfoot in GTA 6? Er versteckt sich im Sumpf. Und kaum einer hat ihn gesehen."},
    {"kopf": "Der <b>Sumpf</b>", "label": "SCHRITT 1/3",
     "text": "Fahr in die Sümpfe südlich von Hamlet. Rund um den großen See, wo die Bäume mitten im Wasser stehen."},
    {"kopf": "Hör <b>genau</b> hin", "label": "SCHRITT 2/3",
     "text": "Steig aus und sei ganz leise. Hörst du ein tiefes Knurren, folg sofort dem Geräusch."},
    {"kopf": "Da <b>rennt</b> er!", "label": "SCHRITT 3/3",
     "text": "Dann siehst du ihn zwischen den Bäumen rennen. Groß, haarig und verdammt schnell."},
    {"kopf": "Spar dir die <b>Munition</b>",
     "text": "Schieß nicht! Er rennt sowieso weg. Und das Beste: Das geht schon nach der allerersten Mission. Ohne Zeitlimit."},
    {"kopf": "Speichern & <b>folgen</b>",
     "text": "Speicher dir das und folg für mehr!", "min_dauer": 2.2},
]
BILDER = ["bigfoot", "sumpf", "lauschen", "bigfoot", "flucht"]
OBJ = {"bigfoot": ("affe", 470, 900), "sumpf": ("spieler", 465, 1155), "lauschen": ("spieler2", 495, 1050), "flucht": ("affe2", 680, 630)}
def hv(n, wort, art="puls", glanz=MAG):
    m, x, y = OBJ[n]
    return hervorheben(x, y, maske=M(m), art=art, glanz=glanz, wort=wort) if hat(m) else ""
UEBER = [
    hv("bigfoot", "bigfoot") + beben(1.1, .5, wort="sumpf"),
    hv("sumpf", "sümpfe", "blink", CYAN),
    hv("lauschen", "knurren"),
    hv("bigfoot", "rennen", "blink", CYAN) + beben(1.1, .5, wort="schnell"),
    hv("flucht", "schieß"),
]
FX = [
    [fx_farbschnitte(["SUMPF", "KNURREN", "BIGFOOT"], wort="sumpf", dauer=1.4)],
    [],
    [fx_streifen("PSSST!", wort="leise", dauer=1.2)],
    [],
    [fx_streifen("NICHT SCHIESSEN", wort="schieß", dauer=1.6)],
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
    "titel": "Wo findet man Bigfoot in GTA 6?", "datei": "gta6-bigfoot",
    "stil": {"bg1": "#06100a", "bg2": "#1c2a1a", "akzent": MAG, "text": "#ffffff", "form": CYAN},
    "cover": {"titel": "<b>Bigfoot</b> in GTA 6", "szene": 0},
    "hook": {"text": "GTA 6<br><b>BIGFOOT?!</b>", "dauer": 1.3},
    "musik": "spannend",
    "emojis": {"bigfoot": "🦍", "sumpf": "🐊", "knurren": "👂", "schnell": "💨", "schieß": "🔫"},
    "szenen": szenen,
}
(HIER / "projekt.json").write_text(json.dumps(projekt, ensure_ascii=False, indent=1))
print("ok")
