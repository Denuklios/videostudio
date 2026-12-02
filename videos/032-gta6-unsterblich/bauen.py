#!/usr/bin/env python3
"""GTA 6: Kann man den unsterblichen NPC doch töten? (Immortal Man) – Suchfrage-Format, Trend #gta6."""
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
    {"kopf": "Unsterblicher <b>NPC?!</b>",
     "text": "In GTA 6 gibt es einen NPC, den man nicht töten kann. Aber vielleicht doch."},
    {"kopf": "Der <b>Funkturm</b>", "label": "SCHRITT 1/3",
     "text": "Klettere auf den Funkturm bei Jasons Haus in Key Lento. Oben liegen ein Scharfschützengewehr und ein Fallschirm."},
    {"kopf": "Er schaut <b>zurück</b>", "label": "SCHRITT 2/3",
     "text": "Beobachte die Leute unten durchs Zielfernrohr. Bis einer zurückstarrt und sich mit dem Finger über den Hals fährt."},
    {"kopf": "Nicht <b>wegschauen!</b>",
     "text": "Ab jetzt nicht wegschauen! Sonst steht er plötzlich hinter dir und tötet dich mit einem Schlag."},
    {"kopf": "Der <b>Trick</b>", "label": "SCHRITT 3/3",
     "text": "Spieler berichten: Spring mit dem Fallschirm vom Turm, während er hochklettert. Dann kannst du ihn erwischen."},
    {"kopf": "Speichern & <b>folgen</b>",
     "text": "Speicher dir das und folg für mehr!", "min_dauer": 2.2},
]
BILDER = ["turm", "turm", "scope", "hinter", "sprung"]
OBJ = {"turm": ("turm", 540, 1000), "scope": ("npc", 540, 950), "hinter": ("killer", 540, 1000), "sprung": ("fallschirm", 540, 900)}
def hv(n, wort, art="puls", glanz=MAG):
    m, x, y = OBJ[n]
    return hervorheben(x, y, maske=M(m), art=art, glanz=glanz, wort=wort) if hat(m) else ""
UEBER = [
    hv("turm", "nicht"),
    hv("turm", "funkturm", "blink", CYAN),
    hv("scope", "zurückstarrt"),
    hv("hinter", "hinter", "blink", CYAN) + beben(1.1, .5, wort="tötet"),
    hv("sprung", "fallschirm"),
]
FX = [
    [fx_farbschnitte(["UNSTERBLICH", "ODER", "NICHT?"], wort="vielleicht", dauer=1.4)],
    [],
    [],
    [fx_streifen("NICHT WEGSCHAUEN", wort="wegschauen", dauer=1.6)],
    [fx_streifen("SPRINGEN, WÄHREND ER KLETTERT", wort="springen", dauer=1.8)],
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
    "titel": "Kann man den unsterblichen NPC in GTA 6 töten?", "datei": "gta6-unsterblich",
    "stil": {"bg1": "#0a0418", "bg2": "#2a0a3a", "akzent": MAG, "text": "#ffffff", "form": CYAN},
    "cover": {"titel": "Unsterblicher <b>NPC?!</b>", "szene": 0},
    "hook": {"text": "UNSTERBLICHER<br><b>NPC?!</b>", "dauer": 1.3},
    "musik": "spannend",
    "emojis": {"töten": "💀", "funkturm": "📡", "zielfernrohr": "🎯", "wegschauen": "👀", "fallschirm": "🪂"},
    "szenen": szenen,
}
(HIER / "projekt.json").write_text(json.dumps(projekt, ensure_ascii=False, indent=1))
print("ok")
