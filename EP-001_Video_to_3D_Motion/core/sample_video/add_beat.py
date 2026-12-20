"""Adds our own simple beat to the silent exercise sample: one soft drum each second and a tick between. Made by maths, so nobody else owns it. (c) 2026 Anergy Academy, MIT.
usage: add_beat.py <silent.mp4> <out.mp4>"""
import subprocess, sys, tempfile, wave
from pathlib import Path
import numpy as np
R = 48000; n = 10 * R; t = np.arange(n) / R; y = np.zeros(n)
for k in range(20):
    s = t - k * 0.5; on = s >= 0
    if k % 2 == 0: y += on * 0.5 * np.exp(-s.clip(0) * 14) * np.sin(2 * np.pi * (60 * s + 3 * (1 - np.exp(-s.clip(0) * 30))))
    else: y += on * 0.12 * np.exp(-s.clip(0) * 60) * np.sin(2 * np.pi * 1800 * s)
with tempfile.TemporaryDirectory() as d:
    f = Path(d) / "b.wav"
    with wave.open(str(f), "wb") as w: w.setnchannels(1); w.setsampwidth(2); w.setframerate(R); w.writeframes((y.clip(-1, 1) * 32000).astype("<i2").tobytes())
    subprocess.run(["ffmpeg", "-y", "-v", "error", "-i", sys.argv[1], "-i", str(f), "-map", "0:v", "-map", "1:a", "-c:v", "copy", "-c:a", "aac", "-b:a", "96k", "-movflags", "+faststart", sys.argv[2]], check=True)
