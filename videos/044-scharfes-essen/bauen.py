#!/usr/bin/env python3
"""Was hilft gegen scharfes Essen?"""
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
    {"kopf": "Was hilft gegen <b>scharfes Essen?</b>",
     "text": "Was hilft gegen scharfes Essen? Wasser jedenfalls nicht. Es macht das Brennen sogar schlimmer."},
    {"kopf": "Cola oder <b>Milch?</b>",
     "text": "Was glaubst du, Cola oder Milch? Schreib's in die Kommentare, bevor ich es auflöse."},
    {"kopf": "Es brennt <b>nicht echt</b>", "label": "FAKT 1/3",
     "text": "Dein Mund brennt nicht wirklich. Der Scharfstoff aus der Chili gaukelt deinen Nerven nur Hitze vor."},
    {"kopf": "Wasser? <b>Schlimmer!</b>", "label": "FAKT 2/3",
     "text": "Dieser Stoff löst sich nicht in Wasser. Ein Schluck verteilt ihn nur im ganzen Mund. Auch Cola hilft deutlich weniger."},
    {"kopf": "Die <b>Lösung</b>", "label": "FAKT 3/3",
     "text": "In einer Studie mit zweiundsiebzig Leuten hat Milch am besten gewirkt. Ihr Eiweiß packt den Scharfstoff ein und spült ihn weg."},
    {"kopf": "Sogar <b>fettarm</b>",
     "text": "Sogar fettarme Milch klappt. Keine Milch da? Dann was Süßes. Zucker überdeckt das Brennen."},
    {"kopf": "Speichern & <b>folgen</b>",
     "text": "Speicher dir das und folg für mehr!", "min_dauer": 2.2},
]
BILDER = ["mann", "chili", "chili", "wasser", "milch", "mann"]
OBJ = {"mann": ("chilischote", 0, 0), "chili": ("schote", 0, 0), "wasser": ("glas", 0, 0), "milch": ("milchglas", 0, 0)}
try:
    OBJ.update(json.loads((HIER / "obj.json").read_text()))
except Exception:
    pass
def hv(n, wort, art="puls", glanz=MAG):
    m, x, y = OBJ[n]
    return hervorheben(x, y, maske=M(m), art=art, glanz=glanz, wort=wort) if hat(m) else ""
UEBER = [
    hv("mann", "scharfes"),
    hv("chili", "milch", "blink", CYAN),
    hv("chili", "chili"),
    beben(1.0, .5, wort="verteilt") + hv("wasser", "wasser", "blink", CYAN),
    hv("milch", "eiweiß"),
    hv("mann", "süßes", "blink", CYAN),
]
FX = [
    [fx_farbschnitte(["WASSER", "MACHT ES", "SCHLIMMER"], wort="wasser", dauer=1.4)],
    [],
    [],
    [],
    [fx_explosion(72, nach=" LEUTE", wort="zweiundsiebzig")],
    [fx_streifen("ZUCKER HILFT", wort="zucker")],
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
    "titel": "Was hilft gegen scharfes Essen?", "datei": "scharfes-essen",
    "stil": {"bg1": "#1a0a06", "bg2": "#3a1408", "akzent": MAG, "text": "#ffffff", "form": CYAN},
    "cover": {"titel": "Was hilft gegen <b>scharfes Essen?</b>", "szene": 0},
    "hook": {"text": "SCHARF?<br><b>KEIN WASSER!</b>", "dauer": 1.3},
    "musik": "spannend",
    "emojis": {"scharf": "🌶️", "wasser": "💧", "milch": "🥛", "chili": "🌶️", "zucker": "🍬", "brennt": "🔥", "cola": "🥤"},
    "szenen": szenen,
}
(HIER / "projekt.json").write_text(json.dumps(projekt, ensure_ascii=False, indent=1))
print("ok")
