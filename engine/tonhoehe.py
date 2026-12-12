#!/usr/bin/env python3
"""Tonhöhe (Median F0) je Szene; WARNUNG, wenn eine Szene über 240 Hz oder > 35 % über dem Anfang liegt (Stimme schreit).
Aufruf (qwen-venv, hat librosa): python tonhoehe.py szene_00.wav szene_01.wav …"""
import sys, warnings
import numpy as np, librosa
warnings.filterwarnings("ignore")
f0s = []
for p in sys.argv[1:]:
    y, sr = librosa.load(p, sr=16000, mono=True)
    f0, _, _ = librosa.pyin(y, fmin=70, fmax=500, sr=sr)
    f0s.append(float(np.nanmedian(f0)) if np.any(~np.isnan(f0)) else 0.0)
basis = np.median([f for f in f0s[:2] if f > 0]) if any(f0s[:2]) else 0
print("Tonhöhe je Szene (Hz):", " ".join(f"{i+1}:{f:.0f}" for i, f in enumerate(f0s)))
GRENZE = 240   # normale Lage der Design-Stimme ~160–190 Hz; darüber klingt es aufgedreht/geschrien (040: 278–327 Hz)
for i, f in enumerate(f0s):
    if f > GRENZE:
        print(f"WARNUNG: Szene {i+1} liegt bei {f:.0f} Hz (über {GRENZE} Hz) – Stimme klingt aufgedreht/geschrien. Text ruhiger formulieren (kein „!“, nichts „Lustiges/Krasses“ ankündigen) und neu erzeugen.")
    elif basis and f > basis * 1.35:
        print(f"WARNUNG: Szene {i+1} liegt {f/basis*100-100:.0f} % höher als der Anfang – klingt wahrscheinlich geschrien. Satz ruhiger formulieren (kein „!“) und neu erzeugen.")
