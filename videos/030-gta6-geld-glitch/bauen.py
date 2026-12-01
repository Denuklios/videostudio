#!/usr/bin/env python3
"""GTA 6: Geld-Glitch funktioniert noch nach dem Update (Stash-Bag-Duplizierung) – Trend #gta6."""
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
    {"kopf": "GTA 6: <b>Geld-Glitch!</b>",
     "text": "Dieser GTA 6 Geld-Glitch funktioniert immer noch. Sogar nach dem neuen Update."},
    {"kopf": "1 Million in <b>Minuten</b>",
     "text": "Spieler machen damit über eine Million in wenigen Minuten. So geht's."},
    {"kopf": "Tasche + <b>Hocke</b>", "label": "SCHRITT 1/3",
     "text": "Hol dir eine volle Beute-Tasche. Dann geh in die Hocke."},
    {"kopf": "Linken Stick <b>nicht</b> anfassen", "label": "SCHRITT 2/3",
     "text": "Wirf die Tasche über das Waffenrad ab. Und jetzt ganz wichtig: Den linken Stick nicht anfassen!"},
    {"kopf": "Aufheben = <b>mehr Geld</b>", "label": "SCHRITT 3/3",
     "text": "Heb die Tasche sofort wieder auf. Ihr Wert steigt jedes Mal. Nach etwa zehn Runden ist Schluss."},
    {"kopf": "Schnell <b>sein!</b>",
     "text": "Rockstar kann das jederzeit fixen. Also sei schnell!"},
    {"kopf": "Speichern & <b>folgen</b>",
     "text": "Speicher dir das und folg für mehr!", "min_dauer": 2.2},
]
BILDER = ["tasche", "geld", "hocke", "controller", "tasche", "geld"]
OBJ = {"tasche": ("tasche", 530, 1150), "geld": ("geld", 540, 1220), "hocke": ("person", 600, 1050), "controller": ("controller", 540, 1150)}
def hv(n, wort, art="puls", glanz=MAG):
    m, x, y = OBJ[n]
    return hervorheben(x, y, maske=M(m), art=art, glanz=glanz, wort=wort) if hat(m) else ""
UEBER = [
    hv("tasche", "geld-glitch") + beben(1.1, .5, wort="immer"),
    "",
    hv("hocke", "hocke", "blink", CYAN),
    hv("controller", "linken"),
    hv("tasche", "steigt", "blink", CYAN),
    "",
]
FX = [
    [],
    [fx_explosion(1000000, vor="", nach=" $", unter="IN MINUTEN", wort="million", plus=-.3, dauer=2.0)],
    [],
    [fx_streifen("LINKEN STICK NICHT ANFASSEN", wort="wichtig", dauer=1.8)],
    [fx_farbschnitte(["AUFHEBEN", "MEHR", "GELD"], wort="steigt", dauer=1.4)],
    [fx_streifen("BEVOR ES GEFIXT WIRD", wort="fixen", dauer=1.6)],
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
    "titel": "GTA 6 Geld-Glitch nach Update", "datei": "gta6-geld-glitch",
    "stil": {"bg1": "#0a0418", "bg2": "#2a0a3a", "akzent": MAG, "text": "#ffffff", "form": CYAN},
    "cover": {"titel": "GTA 6: <b>Geld-Glitch!</b>", "szene": 0},
    "hook": {"text": "GTA 6<br><b>GELD-GLITCH</b>", "dauer": 1.3},
    "musik": "spannend",
    "emojis": {"geld-glitch": "💰", "million": "🤑", "hocke": "🧎", "linken": "🎮", "steigt": "📈", "schnell": "⏰"},
    "szenen": szenen,
}
(HIER / "projekt.json").write_text(json.dumps(projekt, ensure_ascii=False, indent=1))
print("ok")
