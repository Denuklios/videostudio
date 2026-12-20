#!/usr/bin/env python3
"""Wie landete ein 18-Jähriger auf dem Roten Platz?"""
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
    {"kopf": "18 Jahre.<br><b>Roter Platz.</b>",
     "text": "Ein achtzehnjähriger Deutscher landete mit einem kleinen Flugzeug mitten in Moskau. Neunzehnhundertsiebenundachtzig, mitten im Kalten Krieg."},
    {"kopf": "Abgeschossen <b>oder nicht?</b>",
     "text": "Was glaubst du, wurde er abgeschossen oder nicht? Schreib's in die Kommentare, bevor ich es auflöse."},
    {"kopf": "Start in <b>Helsinki</b>", "label": "FAKT 1/3",
     "text": "Mathias Rust startete in Helsinki. Er hatte nur rund fünfzig Flugstunden und schaltete das Funkgerät aus."},
    {"kopf": "Keiner <b>schoss</b>", "label": "FAKT 2/3",
     "text": "Das Radar sah ihn, aber niemand schoss. Nach über fünf Stunden landete er direkt neben dem Roten Platz."},
    {"kopf": "Minister <b>gefeuert</b>", "label": "FAKT 3/3",
     "text": "Die Folgen waren riesig. Der Verteidigungsminister der Sowjetunion wurde entlassen, dazu viele hohe Offiziere."},
    {"kopf": "Vier Jahre <b>Lager</b>",
     "text": "Rust bekam vier Jahre Lagerhaft. Nach rund vierzehn Monaten durfte er nach Hause. Und das alles wegen einem Flug mit achtzehn."},
    {"kopf": "Speichern & <b>folgen</b>",
     "text": "Speicher dir das und folg für mehr!", "min_dauer": 2.2},
]
BILDER = ["landung", "radar", "cockpit", "radar", "offizier", "landung"]
OBJN = ["flugzeug", "radar", "pilot", "radar", "offizier", "flugzeug"]
OBJ = {}
try:
    OBJ.update(json.loads((HIER / "obj.json").read_text()))
except Exception:
    pass
def hv(n, wort, art="puls", glanz=MAG):
    if n not in OBJ:
        return ""
    m, x, y = OBJ[n]
    return hervorheben(x, y, maske=M(m), art=art, glanz=glanz, wort=wort) if hat(m) else ""
UEBER = [
    hv("flugzeug", "flugzeug"),
    hv("radar", "abgeschossen", "blink", CYAN),
    hv("pilot", "funkgerät"),
    beben(1.0, .5, wort="niemand") + hv("radar", "radar", "blink", CYAN),
    hv("offizier", "entlassen"),
    hv("flugzeug", "achtzehn", "blink", CYAN),
]
FX = [
    [fx_farbschnitte(["18 JAHRE", "1 FLUGZEUG", "MOSKAU"], wort="moskau", dauer=1.4)],
    [],
    [fx_explosion(50, von=0, wort="fünfzig", nach=" STUNDEN")],
    [fx_streifen("KEINER SCHOSS", wort="niemand")],
    [],
    [],
]
for i, sz in enumerate(szenen[:-1]):
    sz["foto"] = f"bilder/{BILDER[i]}.png"
    sz["ueber"] = UEBER[i]
    sz["fx"] = FX[i]
    if OBJN[i] in OBJ:
        m, x, y = OBJ[OBJN[i]]
        if hat(m):
            sz["objekt"] = {"maske": M(m), "x": x, "y": y}
szenen[-1]["foto"] = "../../kanal/schluss.png"
szenen[-1]["ueber"] = hervorheben(540, 860, maske=str(HIER.parents[1] / "kanal/maske_logo.png"),
                                  art="puls", glanz=MAG, halten=None, wort="folg")
szenen[-1]["fx"] = [fx_strahlen(dauer=3.0)]
for sz in szenen:
    sz["bild"] = ""
projekt = {
    "titel": "Wie landete ein 18-Jähriger auf dem Roten Platz?", "datei": "roter-platz",
    "stil": {"bg1": "#0e0c0c", "bg2": "#2a1c1c", "akzent": MAG, "text": "#ffffff", "form": CYAN},
    "cover": {"titel": "18 Jahre.<br><b>Roter Platz.</b>", "szene": 5},
    "hook": {"text": "18 JAHRE ALT<br><b>LANDET IN MOSKAU</b>", "dauer": 1.3},
    "musik": "spannend",
    "emojis": {"flugzeug": "✈️", "moskau": "🇷🇺", "radar": "📡", "funkgerät": "📻", "entlassen": "💥", "lagerhaft": "🔒"},
    "szenen": szenen,
}
(HIER / "projekt.json").write_text(json.dumps(projekt, ensure_ascii=False, indent=1))
print("ok")
