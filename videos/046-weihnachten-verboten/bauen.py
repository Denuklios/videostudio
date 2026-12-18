#!/usr/bin/env python3
"""War Weihnachten früher verboten?"""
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
    {"kopf": "Weihnachten <b>verboten?!</b>",
     "text": "War Weihnachten früher verboten? Ja. Wer gefeiert hat, musste Strafe zahlen."},
    {"kopf": "England oder <b>Amerika?</b>",
     "text": "Was glaubst du, wo war das? In England oder in Amerika? Schreib's in die Kommentare, bevor ich es auflöse."},
    {"kopf": "Das <b>Gesetz</b>", "label": "FAKT 1/3",
     "text": "Amerika, im Jahr sechzehnhundertneunundfünfzig. Die Puritaner in Massachusetts machten ein Gesetz gegen Weihnachten."},
    {"kopf": "<b>5 Schilling</b> Strafe", "label": "FAKT 2/3",
     "text": "Wer feierte, frei nahm oder ein Festessen machte, zahlte fünf Schilling. Für sie stand das Fest nicht in der Bibel."},
    {"kopf": "Auch in <b>England!</b>", "label": "FAKT 3/3",
     "text": "Und die Auflösung: beides. Denn in England hatte das Parlament Weihnachten schon Jahre vorher verboten."},
    {"kopf": "<b>22 Jahre</b> lang",
     "text": "In Massachusetts hielt das Verbot zweiundzwanzig Jahre. So lange war Weihnachten dort wirklich verboten."},
    {"kopf": "Speichern & <b>folgen</b>",
     "text": "Speicher dir das und folg für mehr!", "min_dauer": 2.2},
]
BILDER = ["puritaner", "fest", "gesetz", "fest", "england", "puritaner"]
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
    hv("puritaner", "strafe"),
    hv("fest", "england", "blink", CYAN),
    hv("gesetz", "gesetz"),
    beben(1.0, .5, wort="fünf") + hv("fest", "festessen", "blink", CYAN),
    hv("england", "parlament"),
    hv("puritaner", "zweiundzwanzig", "blink", CYAN),
]
FX = [
    [fx_farbschnitte(["WEIHNACHTEN", "WAR", "VERBOTEN"], wort="verboten", dauer=1.4)],
    [],
    [fx_explosion(1659, von=1600, wort="sechzehnhundertneunundfünfzig")],
    [],
    [fx_streifen("BEIDES!", wort="beides")],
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
    "titel": "War Weihnachten früher verboten?", "datei": "weihnachten-verboten",
    "stil": {"bg1": "#0d0f14", "bg2": "#2a1a10", "akzent": MAG, "text": "#ffffff", "form": CYAN},
    "cover": {"titel": "War Weihnachten <b>verboten?</b>", "szene": 0},
    "hook": {"text": "WEIHNACHTEN<br><b>VERBOTEN?!</b>", "dauer": 1.3},
    "musik": "spannend",
    "emojis": {"weihnacht": "🎄", "strafe": "💰", "gesetz": "📜", "england": "🇬🇧", "amerika": "🇺🇸", "festessen": "🍗", "bibel": "📖"},
    "szenen": szenen,
}
(HIER / "projekt.json").write_text(json.dumps(projekt, ensure_ascii=False, indent=1))
print("ok")
