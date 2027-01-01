"""Acorta la voz de Gemini ya verificada SIN pedir audio nuevo (paso del 14/12, ahora en script).
Recorta los silencios internos a 0,22 s y sube el tempo 8 % (atempo 1.08) en cada out/X/v_*.wav.
La caché (v_*.txt / v_*.gemini) queda igual, así el render siguiente usa esta voz.
Uso: python3 acortar_voz.py ../out/X  (una sola vez por video: deja la marca out/X/voz_acortada)"""
import sys, os, glob, subprocess
import numpy as np, soundfile as sf
d = sys.argv[1]
if os.path.exists(f"{d}/voz_acortada"): sys.exit("ya estaba acortada")
for f in sorted(glob.glob(f"{d}/v_*.wav")):
    a, sr = sf.read(f, dtype="float32")
    win = int(sr * 0.02); n = len(a) // win
    loud = np.array([np.abs(a[i * win:(i + 1) * win]).max() > 0.01 for i in range(n)])
    keep = int(0.22 * sr / win); out = []; i = 0
    while i < n:
        j = i
        while j < n and loud[j] == loud[i]: j += 1
        seg = a[i * win:j * win]
        if not loud[i] and 0 < i and j < n and (j - i) > keep: seg = seg[:keep * win]
        out.append(seg); i = j
    out.append(a[n * win:])
    b = np.concatenate(out); tmp = f + ".tmp.wav"; sf.write(tmp, b, sr)
    subprocess.run(["ffmpeg", "-y", "-loglevel", "error", "-i", tmp, "-filter:a", "atempo=1.08", f], check=True); os.remove(tmp)
    print(os.path.basename(f), f"{len(a) / sr:.2f}s -> {sf.info(f).duration:.2f}s")
open(f"{d}/voz_acortada", "w").write("ok")
