#!/usr/bin/env python3
"""Qwen3-TTS: ganzer Sprechtext in EINEM Durchgang (gleichbleibende Stimme) → WAV.
Aufruf (qwen-venv): python qwen_stimme.py <eingabe.json> <ausgabe.wav>
eingabe.json: {"text": "...", "stimme": "stimme_041|design_erzaehler|design_tiktok|Ryan|Aiden"}
stimme_041 = DIE Kanalstimme (Wunsch des Nutzers 13.12.: „exakt so, kein bisschen anders“):
geklont aus kanal/stimme_vorlage.wav (Hörprobe aus videos/041-gta6-paulwalker), Modell 1.7B-Base."""
import json, sys, torch, soundfile as sf
from pathlib import Path
from qwen_tts import Qwen3TTSModel


def lokal(repo):
    """Lokale Kopie aus dem HF-Cache nehmen (sonst scheitert es, wenn huggingface.co drosselt: 429)."""
    snap = Path.home() / ".cache/huggingface/hub" / ("models--" + repo.replace("/", "--")) / "snapshots"
    if snap.is_dir():
        for d in sorted(snap.iterdir()):
            if (d / "config.json").exists():
                return str(d)
    return repo


cfg = json.load(open(sys.argv[1])); text, st = cfg["text"], cfg["stimme"]
DESIGN = {
    "design_erzaehler": "Tiefe, warme deutsche Männerstimme, Ende dreißig, wie ein spannender Doku-Erzähler, natürliches Hochdeutsch, lebendige Betonung.",
    "design_tiktok": "Junge, energiegeladene deutsche Männerstimme, schnell und begeistert wie ein TikTok-Creator, klares Hochdeutsch.",
}
KANAL = Path(__file__).resolve().parents[1] / "kanal"
VORLAGE_TEXT = (KANAL / "stimme_vorlage.txt").read_text().strip() if (KANAL / "stimme_vorlage.txt").exists() else ""
torch.manual_seed(int(cfg.get("seed", 41)))
if st == "stimme_041":
    m = Qwen3TTSModel.from_pretrained(lokal("Qwen/Qwen3-TTS-12Hz-1.7B-Base"), device_map="cpu", dtype=torch.float32)
    w, sr = m.generate_voice_clone(text=text, language="German", ref_audio=str(KANAL / "stimme_vorlage.wav"),
                                   ref_text=VORLAGE_TEXT, max_new_tokens=4096)
elif st in DESIGN:
    m = Qwen3TTSModel.from_pretrained(lokal("Qwen/Qwen3-TTS-12Hz-1.7B-VoiceDesign"), device_map="cpu", dtype=torch.float32)
    w, sr = m.generate_voice_design(text=text, language="German", instruct=DESIGN[st], max_new_tokens=4096)
else:
    m = Qwen3TTSModel.from_pretrained(lokal("Qwen/Qwen3-TTS-12Hz-0.6B-CustomVoice"), device_map="cpu", dtype=torch.float32)
    w, sr = m.generate_custom_voice(text=text, language="German", speaker=st, max_new_tokens=4096)
sf.write(sys.argv[2], w[0], sr); print("ok", len(w[0]) / sr)
