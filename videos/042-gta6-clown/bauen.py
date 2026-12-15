#!/usr/bin/env python3
"""GTA 6: Wo findet man den Horror-Clown?"""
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
    {"kopf": "GTA 6: <b>Horror-Clown</b>",
     "text": "Wo findet man den Horror-Clown in GTA 6? Er wartet nachts in einem Aufzug in Vice Beach. Und nur wenige haben ihn gesehen."},
    {"kopf": "Das <b>Haymarket</b>", "label": "SCHRITT 1/3",
     "text": "Fahr zum Haymarket in Ocean Beach, ganz im Westen an der Bucht. Geh durch den Haupteingang und dann links zu den Aufzügen."},
    {"kopf": "Der <b>rote Ballon</b>", "label": "SCHRITT 2/3",
     "text": "Komm nachts, am besten zwischen Mitternacht und zwei Uhr. Dann hängt am linken Aufzug ein Schild, außer Betrieb, und ein roter Ballon."},
    {"kopf": "Voller <b>Ballons</b>", "label": "SCHRITT 3/3",
     "text": "Ruf den anderen Aufzug. Er kommt voller bunter Luftballons. Steig ein, drück auf Dach, und warte."},
    {"kopf": "Licht <b>aus</b>",
     "text": "Das Licht flackert, alles wird dunkel, und plötzlich steht ein Clown mit Machete vor dir. Er tut dir nichts. Danach liegt vor dem Aufzug ein Gutschein für eine frische Unterhose."},
    {"kopf": "Speichern & <b>folgen</b>",
     "text": "Speicher dir das und folg für mehr!", "min_dauer": 2.2},
]
BILDER = ["clown", "hotel", "lobby", "ballons", "clown"]
OBJ = {"hotel": ("gebaeude", 705, 645), "lobby": ("ballon", 155, 545), "ballons": ("luft", 530, 830), "clown": ("figur", 540, 710)}
def hv(n, wort, art="puls", glanz=MAG):
    m, x, y = OBJ[n]
    return hervorheben(x, y, maske=M(m), art=art, glanz=glanz, wort=wort) if hat(m) else ""
UEBER = [
    hv("clown", "clown"),
    hv("hotel", "haymarket", "blink", CYAN),
    hv("lobby", "ballon"),
    hv("ballons", "luftballons", "blink", CYAN),
    beben(1.1, .5, wort="plötzlich") + hv("clown", "machete"),
]
FX = [
    [fx_farbschnitte(["NACHTS", "IM", "AUFZUG"], wort="nachts", dauer=1.4)],
    [],
    [fx_uhr("0–2 UHR", wort="mitternacht")],
    [],
    [fx_streifen("LICHT AUS", wort="dunkel", dauer=1.3)],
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
    "titel": "Wo findet man den Horror-Clown in GTA 6?", "datei": "gta6-clown",
    "stil": {"bg1": "#0a1420", "bg2": "#3a0a10", "akzent": MAG, "text": "#ffffff", "form": CYAN},
    "cover": {"titel": "GTA 6: <b>Horror-Clown</b>", "szene": 0},
    "hook": {"text": "GTA 6<br><b>HORROR-CLOWN?!</b>", "dauer": 1.3},
    "musik": "spannend",
    "emojis": {"clown": "🤡", "aufzug": "🛗", "ballon": "🎈", "luftballons": "🎈", "dunkel": "🌑", "unterhose": "🩲"},
    "szenen": szenen,
}
(HIER / "projekt.json").write_text(json.dumps(projekt, ensure_ascii=False, indent=1))
print("ok")
