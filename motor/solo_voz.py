"""Pide/corta la voz de un Short (Gemini, con caché) y muestra dice/oye, sin renderizar.
Uso: python3 solo_voz.py ../specs/X.json ../out/X"""
import sys, json, os
import engine
spec = json.load(open(sys.argv[1])); out = os.path.abspath(sys.argv[2]); os.makedirs(out, exist_ok=True)
lines = [s["say"] for s in spec["scenes"]]
durs = engine.tts(lines, out)
print("VOZ:", open(f"{out}/voz.txt").read() if os.path.exists(f"{out}/voz.txt") else "(caché)")
for i, (l, h) in enumerate(zip(lines, engine.verify(lines, out))):
    print(f"[{i}] {durs[i]:.1f}s\n  dice: {l}\n  oye:  {h}")
print("voz total", round(sum(durs), 1))
