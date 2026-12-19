#!/usr/bin/env python3
"""Wie kam Pepsi an 17 sowjetische U-Boote?"""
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
    {"kopf": "Pepsi hatte<br><b>U-Boote?!</b>",
     "text": "Wie kam Pepsi an siebzehn U-Boote? Kein Witz. Neunzehnhundertneunundachtzig gehörte der Limo-Firma plötzlich eine ganze Flotte."},
    {"kopf": "Geklaut oder <b>bezahlt?</b>",
     "text": "Was glaubst du, geklaut oder als Bezahlung bekommen? Schreib's in die Kommentare, bevor ich es auflöse."},
    {"kopf": "Rubel <b>wertlos</b>", "label": "FAKT 1/3",
     "text": "Pepsi wurde in der Sowjetunion verkauft. Aber der Rubel war im Ausland so gut wie nichts wert."},
    {"kopf": "Bezahlt mit <b>Waren</b>", "label": "FAKT 2/3",
     "text": "Also zahlten die Sowjets mit Waren. Erst mit Wodka. Dann mit siebzehn alten U-Booten und drei Kriegsschiffen."},
    {"kopf": "Ab zum <b>Schrott</b>", "label": "FAKT 3/3",
     "text": "Pepsi verkaufte die Schiffe sofort als Schrott weiter. Der Chef soll gewitzelt haben: Wir rüsten die Sowjetunion schneller ab als ihr."},
    {"kopf": "Limo-Firma mit <b>Flotte</b>",
     "text": "So wurde eine Limo-Firma kurz Besitzer von siebzehn U-Booten."},
    {"kopf": "Speichern & <b>folgen</b>",
     "text": "Speicher dir das und folg für mehr!", "min_dauer": 2.2},
]
BILDER = ["uboote", "deal", "deal", "wodka", "schrott", "uboote"]
OBJN = ["uboote", "haende", "geld", "wodka", "schrott", "uboote"]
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
    hv("uboote", "u-boote"),
    hv("haende", "bezahlung", "blink", CYAN),
    hv("geld", "rubel"),
    hv("wodka", "wodka", "blink", CYAN),
    beben(1.0, .5, wort="schrott") + hv("schrott", "schrott"),
    hv("uboote", "besitzer", "blink", CYAN),
]
FX = [
    [fx_farbschnitte(["LIMO", "GEGEN", "U-BOOTE"], wort="flotte", dauer=1.4)],
    [],
    [],
    [fx_explosion(17, von=0, wort="siebzehn", nach=" U-BOOTE")],
    [fx_streifen("ALLES SCHROTT", wort="schrott")],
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
    "titel": "Wie kam Pepsi an 17 U-Boote?", "datei": "pepsi-uboote",
    "stil": {"bg1": "#0c0e10", "bg2": "#1c2630", "akzent": MAG, "text": "#ffffff", "form": CYAN},
    "cover": {"titel": "Pepsi hatte<br><b>U-Boote?!</b>", "szene": 5},
    "hook": {"text": "PEPSI HATTE<br><b>17 U-BOOTE</b>", "dauer": 1.3},
    "musik": "spannend",
    "emojis": {"u-boote": "🚢", "wodka": "🍾", "rubel": "💸", "schrott": "🔧", "limo": "🥤", "kriegsschiffen": "⚓"},
    "szenen": szenen,
}
(HIER / "projekt.json").write_text(json.dumps(projekt, ensure_ascii=False, indent=1))
print("ok")
