#!/usr/bin/env python3
"""GTA 6: Wo findet man das echte Easter Egg?"""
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
    {"kopf": "GTA 6: <b>Das echte Ei</b>",
     "text": "Wo findet man das echte Easter Egg in GTA 6? Es ist ein richtiges Ei. Es liegt ganz oben auf einem Funkturm."},
    {"kopf": "Der <b>Funkturm</b>", "label": "SCHRITT 1/3",
     "text": "Fahr nach Bluegrass, nördlich von Hamlet. Dort steht ein riesiger rot-weißer Funkturm, der höchste weit und breit."},
    {"kopf": "7 Minuten <b>klettern</b>", "label": "SCHRITT 2/3",
     "text": "Klettere die Leiter ganz nach oben. Das dauert ungefähr sieben Minuten."},
    {"kopf": "Das <b>Nest</b>", "label": "SCHRITT 3/3",
     "text": "Oben liegt ein Vogelnest mit bunt bemalten Eiern, wie zu Ostern. Nimm eins und wirf es mit voller Kraft nach unten."},
    {"kopf": "Volltreffer!",
     "text": "Dann startet eine geheime Szene. Das Ei landet bei einem Mann im Auto auf der Windschutzscheibe. Runter kommst du am schnellsten mit dem Fallschirm."},
    {"kopf": "Speichern & <b>folgen</b>",
     "text": "Speicher dir das und folg für mehr!", "min_dauer": 2.2},
]
BILDER = ["nest", "turm", "klettern", "nest", "auto"]
OBJ = {"turm": ("mast", 540, 765), "klettern": ("spieler", 520, 930), "nest": ("eier", 705, 965), "auto": ("ei", 565, 1050)}
def hv(n, wort, art="puls", glanz=MAG):
    m, x, y = OBJ[n]
    return hervorheben(x, y, maske=M(m), art=art, glanz=glanz, wort=wort) if hat(m) else ""
UEBER = [
    hv("nest", "richtiges"),
    hv("turm", "funkturm", "blink", CYAN),
    hv("klettern", "leiter"),
    hv("nest", "vogelnest", "blink", CYAN),
    beben(1.1, .5, wort="landet") + hv("auto", "windschutzscheibe"),
]
FX = [
    [fx_farbschnitte(["EIN ECHTES", "EASTER", "EGG"], wort="ei", dauer=1.4)],
    [],
    [fx_uhr("7 MIN", wort="sieben")],
    [],
    [fx_streifen("VOLLTREFFER!", wort="landet", dauer=1.3)],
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
    "titel": "Wo findet man das echte Easter Egg in GTA 6?", "datei": "gta6-ei",
    "stil": {"bg1": "#0a1420", "bg2": "#3a1a0a", "akzent": MAG, "text": "#ffffff", "form": CYAN},
    "cover": {"titel": "GTA 6: <b>Das echte Ei</b>", "szene": 0},
    "hook": {"text": "GTA 6<br><b>ECHTES EI?!</b>", "dauer": 1.3},
    "musik": "spannend",
    "emojis": {"ei": "🥚", "funkturm": "📡", "leiter": "🧗", "vogelnest": "🪺", "auto": "🚗", "windschutzscheibe": "💥"},
    "szenen": szenen,
}
(HIER / "projekt.json").write_text(json.dumps(projekt, ensure_ascii=False, indent=1))
print("ok")
