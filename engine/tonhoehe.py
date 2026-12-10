#!/usr/bin/env python3
"""Tonhöhe (Median F0) je Szene; WARNUNG, wenn eine Szene > 35 % über dem Anfang liegt (Stimme schreit).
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
for i, f in enumerate(f0s):
    if basis and f > basis * 1.35:
        print(f"WARNUNG: Szene {i+1} liegt {f/basis*100-100:.0f} % höher als der Anfang – klingt wahrscheinlich geschrien. Satz ruhiger formulieren (kein „!“) und neu erzeugen.")
