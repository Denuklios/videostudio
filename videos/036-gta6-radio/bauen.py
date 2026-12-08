#!/usr/bin/env python3
"""GTA 6: Wie schaltet man die geheimen Radiosender frei?"""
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
    {"kopf": "GTA 6: <b>Geheime Sender</b>",
     "text": "Wie schaltet man die geheimen Radiosender in GTA 6 frei? Es gibt zwei. Und einen davon moderiert Kodak Black."},
    {"kopf": "The <b>Vault</b>", "label": "SENDER 1/2",
     "text": "Geh in den Nachtclub The Vault in Downtown Vice City. Scann mit dem Handy das rote Poster neben dem Geldautomaten."},
    {"kopf": "Nur das <b>rote</b> Poster!",
     "text": "Achtung, nicht das türkise daneben! Ein Scan reicht, und der Sender läuft ab jetzt im Autoradio."},
    {"kopf": "Vier <b>Flyer</b>", "label": "SENDER 2/2",
     "text": "Für den zweiten brauchst du vier Flyer. Drei hängen in La Perle, in einem Restaurant, einem Tattoo-Studio und einem Laden."},
    {"kopf": "Kodak Black <b>On Demand</b>",
     "text": "Der vierte hängt im Club Jack of Hearts, erst ab Kapitel drei. Dann hörst du das Mixtape unter On Demand. Und beide zählen für hundert Prozent."},
    {"kopf": "Speichern & <b>folgen</b>",
     "text": "Speicher dir das und folg für mehr!", "min_dauer": 2.2},
]
BILDER = ["club", "club", "radio", "viertel", "flyer"]
OBJ = {"club": ("poster", 715, 465), "radio": ("display", 862, 1170), "viertel": ("spieler", 487, 1335), "flyer": ("plakat", 412, 712)}
def hv(n, wort, art="puls", glanz=MAG):
    m, x, y = OBJ[n]
    return hervorheben(x, y, maske=M(m), art=art, glanz=glanz, wort=wort) if hat(m) else ""
UEBER = [
    "",
    hv("club", "poster", "blink", CYAN),
    hv("radio", "autoradio") + beben(1.1, .5, wort="achtung"),
    hv("viertel", "flyer", "blink", CYAN),
    hv("flyer", "mixtape"),
]
FX = [
    [fx_farbschnitte(["2 SENDER", "GEHEIM", "GRATIS"], wort="zwei", dauer=1.4)],
    [],
    [fx_streifen("NUR ROT!", wort="achtung", dauer=1.3)],
    [fx_punkte("4", unter="FLYER", wort="vier")],
    [fx_streifen("100 %", wort="hundert", dauer=1.4)],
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
    "titel": "Wie schaltet man die geheimen Radiosender in GTA 6 frei?", "datei": "gta6-radio",
    "stil": {"bg1": "#0a0418", "bg2": "#2a0a3a", "akzent": MAG, "text": "#ffffff", "form": CYAN},
    "cover": {"titel": "GTA 6: <b>Geheime Sender</b>", "szene": 0},
    "hook": {"text": "GTA 6<br><b>GEHEIM-RADIO</b>", "dauer": 1.3},
    "musik": "spannend",
    "emojis": {"radiosender": "📻", "handy": "📱", "poster": "🎵", "flyer": "📄", "mixtape": "🎧", "hundert": "💯"},
    "szenen": szenen,
}
(HIER / "projekt.json").write_text(json.dumps(projekt, ensure_ascii=False, indent=1))
print("ok")
