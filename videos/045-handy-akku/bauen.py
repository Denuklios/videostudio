#!/usr/bin/env python3
"""Darf man das Handy über Nacht laden?"""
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
    {"kopf": "Handy über Nacht <b>laden?</b>",
     "text": "Darf man das Handy über Nacht laden? Ja. Aber ein anderer Fehler macht deinen Akku viel schneller kaputt."},
    {"kopf": "Was ist <b>schlimmer?</b>",
     "text": "Was glaubst du, nachts laden oder beim Laden zocken? Schreib's in die Kommentare, bevor ich es auflöse."},
    {"kopf": "Kein <b>Überladen</b>", "label": "FAKT 1/3",
     "text": "Überladen gibt es nicht mehr. Moderne Handys hören bei voll von selbst auf zu laden."},
    {"kopf": "Lieber <b>80 %</b>", "label": "FAKT 2/3",
     "text": "Am langsamsten altert der Akku zwischen zwanzig und achtzig Prozent. Schalte optimiertes Laden ein. Dann wartet das Handy bei achtzig Prozent, bis du aufstehst."},
    {"kopf": "Der echte <b>Killer</b>", "label": "FAKT 3/3",
     "text": "Der echte Killer ist Hitze. Zocken beim Laden, das Handy unterm Kissen oder in der Sonne. Über fünfunddreißig Grad leidet der Akku."},
    {"kopf": "Hülle <b>ab</b>",
     "text": "Wird es beim Laden warm, nimm die Hülle ab. Das rät sogar Apple."},
    {"kopf": "Speichern & <b>folgen</b>",
     "text": "Speicher dir das und folg für mehr!", "min_dauer": 2.2},
]
BILDER = ["nacht", "zocken", "kabel", "nacht", "sonne", "kabel"]
OBJ = {"nacht": ("handy", 0, 0), "zocken": ("spielhandy", 0, 0), "kabel": ("stecker", 0, 0), "sonne": ("heisshandy", 0, 0)}
try:
    OBJ.update(json.loads((HIER / "obj.json").read_text()))
except Exception:
    pass
def hv(n, wort, art="puls", glanz=MAG):
    m, x, y = OBJ[n]
    return hervorheben(x, y, maske=M(m), art=art, glanz=glanz, wort=wort) if hat(m) else ""
UEBER = [
    hv("nacht", "nacht"),
    hv("zocken", "zocken", "blink", CYAN),
    hv("kabel", "überladen"),
    hv("nacht", "optimiertes", "blink", CYAN),
    beben(1.0, .5, wort="killer") + hv("sonne", "sonne"),
    hv("kabel", "hülle", "blink", CYAN),
]
FX = [
    [fx_farbschnitte(["NACHTS", "LADEN", "OK?"], wort="darf", dauer=1.4)],
    [],
    [],
    [fx_explosion(80, nach=" %", wort="achtzig")],
    [fx_streifen("HITZE = KILLER", wort="hitze")],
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
    "titel": "Darf man das Handy über Nacht laden?", "datei": "handy-akku",
    "stil": {"bg1": "#0a0f1a", "bg2": "#1a1408", "akzent": MAG, "text": "#ffffff", "form": CYAN},
    "cover": {"titel": "Handy über Nacht <b>laden?</b>", "szene": 0},
    "hook": {"text": "AKKU<br><b>KAPUTT?!</b>", "dauer": 1.3},
    "musik": "spannend",
    "emojis": {"handy": "📱", "akku": "🔋", "laden": "🔌", "hitze": "🔥", "sonne": "☀️", "zocken": "🎮", "prozent": "🔋"},
    "szenen": szenen,
}
(HIER / "projekt.json").write_text(json.dumps(projekt, ensure_ascii=False, indent=1))
print("ok")
