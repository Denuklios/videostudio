#!/usr/bin/env python3
"""Haben Soldaten 1914 an Weihnachten Fußball gespielt?"""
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
    {"kopf": "Feinde feiern <b>zusammen</b>",
     "text": "Mitten im Ersten Weltkrieg haben Feinde zusammen Weihnachten gefeiert. Kein Film, das ist wirklich passiert."},
    {"kopf": "Auch <b>Fußball?</b>",
     "text": "Was glaubst du, haben sie auch Fußball gespielt? Ja oder nein? Schreib's in die Kommentare, bevor ich es auflöse."},
    {"kopf": "Heiligabend <b>1914</b>", "label": "FAKT 1/3",
     "text": "Heiligabend neunzehnhundertvierzehn. Deutsche Soldaten stellten Weihnachtsbäume mit Kerzen auf ihre Gräben und sangen Stille Nacht."},
    {"kopf": "Raus ins <b>Niemandsland</b>", "label": "FAKT 2/3",
     "text": "Die Briten sangen zurück. Dann kletterten beide Seiten aus den Gräben, gaben sich die Hand und tauschten Zigaretten und Essen."},
    {"kopf": "Ja, <b>Fußball!</b>", "label": "FAKT 3/3",
     "text": "Und ja, an manchen Stellen wurde wirklich Fußball gespielt. Das steht in Briefen und Tagebüchern von Soldaten."},
    {"kopf": "Danach <b>verboten</b>",
     "text": "Die Generäle verboten so etwas danach. So einen großen Weihnachtsfrieden mitten im Krieg gab es nie wieder."},
    {"kopf": "Speichern & <b>folgen</b>",
     "text": "Speicher dir das und folg für mehr!", "min_dauer": 2.2},
]
BILDER = ["handschlag", "fussball", "graben", "handschlag", "fussball", "brief"]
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
    hv("handschlag", "feinde"),
    hv("fussball", "fußball", "blink", CYAN),
    hv("graben", "weihnachtsbäume"),
    hv("handschlag", "hand", "blink", CYAN),
    beben(1.0, .5, wort="wirklich") + hv("fussball", "fußball"),
    hv("brief", "nie", "blink", CYAN),
]
FX = [
    [fx_farbschnitte(["KRIEG", "PAUSE", "WEIHNACHTEN"], wort="weihnachten", dauer=1.4)],
    [],
    [fx_explosion(1914, von=1880, wort="neunzehnhundertvierzehn")],
    [],
    [fx_streifen("ES GAB FUSSBALL", wort="fußball")],
    [],
]
for i, sz in enumerate(szenen[:-1]):
    sz["foto"] = f"bilder/{BILDER[i]}.png"
    sz["ueber"] = UEBER[i]
    sz["fx"] = FX[i]
    if BILDER[i] in OBJ:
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
    "titel": "Haben Soldaten 1914 an Weihnachten Fußball gespielt?", "datei": "weihnachtsfrieden-1914",
    "stil": {"bg1": "#0e0e0c", "bg2": "#2a2418", "akzent": MAG, "text": "#ffffff", "form": CYAN},
    "cover": {"titel": "Fußball im <b>Krieg?</b>", "szene": 0},
    "hook": {"text": "FEINDE<br><b>FEIERN ZUSAMMEN</b>", "dauer": 1.3},
    "musik": "episch",
    "emojis": {"weihnachtsbäume": "🎄", "fußball": "⚽", "kerzen": "🕯️", "zigaretten": "🚬", "briefen": "✉️", "hand": "🤝", "krieg": "💥"},
    "szenen": szenen,
}
(HIER / "projekt.json").write_text(json.dumps(projekt, ensure_ascii=False, indent=1))
print("ok")
