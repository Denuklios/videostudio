#!/usr/bin/env python3
"""GTA 6: Wo findet man den Hut von Arthur Morgan?"""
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
    {"kopf": "GTA 6: <b>Arthurs Hut</b>",
     "text": "Wo findet man den Hut von Arthur Morgan in GTA 6? Den Cowboyhut aus Red Dead Redemption zwei. Und du kannst ihn für ein paar Dollar kaufen."},
    {"kopf": "Port <b>Gellhorn</b>", "label": "SCHRITT 1/3",
     "text": "Fahr nach Port Gellhorn, ganz in den Süden. In der Orchard Avenue steht ein blaues Haus mit Flagge und Luftballons."},
    {"kopf": "Nur <b>morgens</b>", "label": "SCHRITT 2/3",
     "text": "Komm morgens. Nur dann ist dort ein Flohmarkt in der Einfahrt. Und erst ab Kapitel zwei."},
    {"kopf": "Auf dem <b>Sofa</b>", "label": "SCHRITT 3/3",
     "text": "Ganz hinten liegt der Hut auf einem Gitarrenkoffer, auf einem weißen Sofa. Er kostet nur ungefähr fünfunddreißig Dollar."},
    {"kopf": "Wie <b>Arthur</b>",
     "text": "Danach ist er im Kleiderschrank von Jason und Lucia. Brauner Lederhut mit geknotetem Band, genau wie bei Arthur."},
    {"kopf": "Speichern & <b>folgen</b>",
     "text": "Speicher dir das und folg für mehr!", "min_dauer": 2.2},
]
BILDER = ["hut", "stadt", "haus", "hut", "spieler"]
OBJ = {"stadt": ("kran", 760, 330), "haus": ("blauhaus", 705, 520), "hut": ("cowboyhut", 585, 765), "spieler": ("figur", 440, 1260)}
def hv(n, wort, art="puls", glanz=MAG):
    m, x, y = OBJ[n]
    return hervorheben(x, y, maske=M(m), art=art, glanz=glanz, wort=wort) if hat(m) else ""
UEBER = [
    hv("hut", "cowboyhut"),
    hv("stadt", "süden", "blink", CYAN),
    hv("haus", "flohmarkt"),
    hv("hut", "gitarrenkoffer", "blink", CYAN),
    beben(1.1, .5, wort="genau") + hv("spieler", "lederhut"),
]
FX = [
    [fx_farbschnitte(["RED DEAD", "IN", "GTA 6"], wort="red", dauer=1.4)],
    [],
    [fx_uhr("MORGENS", wort="morgens")],
    [fx_explosion(35, nach=" $", wort="ungefähr")],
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
    "titel": "Wo findet man den Hut von Arthur Morgan in GTA 6?", "datei": "gta6-cowboyhut",
    "stil": {"bg1": "#0a1420", "bg2": "#3a240a", "akzent": MAG, "text": "#ffffff", "form": CYAN},
    "cover": {"titel": "GTA 6: <b>Arthurs Hut</b>", "szene": 0},
    "hook": {"text": "GTA 6<br><b>ARTHURS HUT?!</b>", "dauer": 1.3},
    "musik": "spannend",
    "emojis": {"cowboyhut": "🤠", "flohmarkt": "🏷️", "morgens": "🌅", "dollar": "💵", "kleiderschrank": "👕", "arthur": "🤠"},
    "szenen": szenen,
}
(HIER / "projekt.json").write_text(json.dumps(projekt, ensure_ascii=False, indent=1))
print("ok")
