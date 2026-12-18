#!/usr/bin/env python3
"""Hat Coca-Cola den Weihnachtsmann rot gemacht?"""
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
    {"kopf": "Cola hat ihn <b>rot gemacht?</b>",
     "text": "Hat Coca-Cola den Weihnachtsmann rot gemacht? Nein. Das ist einer der größten Weihnachtsmythen."},
    {"kopf": "Vorher schon <b>rot?</b>",
     "text": "Was glaubst du, war er vor der Cola-Werbung schon rot? Ja oder nein? Schreib's in die Kommentare, bevor ich es auflöse."},
    {"kopf": "Früher <b>ganz anders</b>", "label": "FAKT 1/3",
     "text": "Früher sah er ganz anders aus. Mal klein wie ein Zwerg, mal in Grün, Braun oder Blau."},
    {"kopf": "Schon <b>um 1900 rot</b>", "label": "FAKT 2/3",
     "text": "Aber schon um neunzehnhundert trug er auf Postkarten und Zeitschriften einen roten Mantel. Mit weißem Bart und dickem Bauch."},
    {"kopf": "Cola kam <b>erst 1931</b>", "label": "FAKT 3/3",
     "text": "Coca-Cola startete seine Weihnachtswerbung erst neunzehnhunderteinunddreißig. Und die Firma sagt sogar selbst, rot war er schon vorher."},
    {"kopf": "Nur <b>berühmt gemacht</b>",
     "text": "Die Werbung hat ihn nur auf der ganzen Welt berühmt gemacht. Rot gemacht hat Coca-Cola den Weihnachtsmann also nicht."},
    {"kopf": "Speichern & <b>folgen</b>",
     "text": "Speicher dir das und folg für mehr!", "min_dauer": 2.2},
]
BILDER = ["santa", "altsanta", "altsanta", "postkarte", "maler", "santa"]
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
    hv("santa", "weihnachtsmann"),
    hv("altsanta", "rot", "blink", CYAN),
    hv("altsanta", "grün"),
    hv("postkarte", "postkarten", "blink", CYAN),
    beben(1.0, .5, wort="selbst") + hv("maler", "werbung"),
    hv("santa", "berühmt", "blink", CYAN),
]
FX = [
    [fx_farbschnitte(["COLA?", "NEIN!", "MYTHOS"], wort="nein", dauer=1.4)],
    [],
    [],
    [fx_streifen("SCHON VORHER ROT", wort="roten")],
    [fx_explosion(1931, von=1880, wort="neunzehnhunderteinunddreißig")],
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
    "titel": "Hat Coca-Cola den Weihnachtsmann rot gemacht?", "datei": "cola-weihnachtsmann",
    "stil": {"bg1": "#140608", "bg2": "#3a0c10", "akzent": MAG, "text": "#ffffff", "form": CYAN},
    "cover": {"titel": "Hat Cola ihn <b>rot gemacht?</b>", "szene": 0},
    "hook": {"text": "COLA-MYTHOS<br><b>WIDERLEGT</b>", "dauer": 1.3},
    "musik": "spannend",
    "emojis": {"weihnachtsmann": "🎅", "rot": "🔴", "grün": "🟢", "postkarten": "💌", "werbung": "📺", "mythen": "🤯", "bart": "🧔"},
    "szenen": szenen,
}
(HIER / "projekt.json").write_text(json.dumps(projekt, ensure_ascii=False, indent=1))
print("ok")
