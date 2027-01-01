"""Regraba UNA escena con Gemini (1 pedido corto) y la verifica con Whisper; reusa el resto del audio.
Uso: python3 regrabar.py ../specs/X.json ../out/X <n_escena> [--wide]"""
import sys, json, os, difflib
import numpy as np, soundfile as sf
import gemini_tts as g
spec, outdir, i = sys.argv[1], sys.argv[2], int(sys.argv[3])
import engine_wide as eng
line = json.load(open(spec))["scenes"][i]["say"]
audio = g._request(g.STYLE + g.speakable(line))
sf.write(f"{outdir}/gemini_raw_escena{i}.wav", audio, g.SR)
nz = np.where(np.abs(audio) > 0.01)[0]; p = audio[max(0, nz[0] - 600): nz[-1] + 1800]
from faster_whisper import WhisperModel
m = WhisperModel("small", device="cpu", compute_type="int8")
a16 = np.interp(np.arange(0, len(p), g.SR / 16000), np.arange(len(p)), p).astype(np.float32)
heard = " ".join(s.text for s in m.transcribe(a16, language="es", beam_size=5)[0])
r = difflib.SequenceMatcher(None, eng.norm(line), eng.norm(heard)).ratio()
print(f"dice: {line}\noye:  {heard}\nratio {r:.2f}")
if r < 0.88: sys.exit("NO PASA: no se guardó")
sf.write(f"{outdir}/v_{i}.wav", p, g.SR); open(f"{outdir}/v_{i}.txt", "w").write(line); open(f"{outdir}/v_{i}.gemini", "w").write(g.VOICE)
print("guardada")
