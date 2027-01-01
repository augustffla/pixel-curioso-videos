"""Corta TODOS los audios crudos de Gemini guardados (gemini_raw_*.wav) y se queda con la mejor versión de cada escena (largo).
Uso: python3 cortar_mejor.py ../specs/X.json ../out/X [--write]   (sin pedir audio nuevo; las que no pasan 0,88 se listan y no se escriben)"""
import sys, json, glob, os, difflib, re
sys.path.insert(0, '.')
import numpy as np, soundfile as sf
import engine_wide as EW, gemini_tts as G
from faster_whisper import WhisperModel
spec = json.load(open(sys.argv[1])); out = sys.argv[2]
lines = [s["say"] for s in spec["scenes"]]
model = WhisperModel("small", device="cpu", compute_type="int8")
best = {}
for raw in sorted(glob.glob(f"{out}/gemini_raw_*.wav")):
    audio = sf.read(raw, dtype="float32")[0]
    # copia de _split pero devolviendo partes y ratio por escena
    a16 = np.interp(np.arange(0, len(audio), G.SR / 16000), np.arange(len(audio)), audio).astype(np.float32)
    segs, _ = model.transcribe(a16, language="es", beam_size=5, word_timestamps=True)
    words = []
    for s in segs:
        for w in s.words:
            if words and re.match(r"^[\.,]?\d{3}\b", w.word.strip()) and re.search(r"\d$", words[-1][0].strip()):
                p_ = words[-1]; words[-1] = (p_[0].strip() + w.word.strip().lstrip(".,"), p_[1], w.end)
            else: words.append((w.word, w.start, w.end))
    heard = []
    for i_, (ww, st, en) in enumerate(words):
        prev = words[i_ - 1][0].strip().lower() if i_ else ""
        toks = EW.norm(("gta " if prev == "gta" else "") + ww)[1 if prev == "gta" else 0:]
        for t in toks: heard.append((t, st, en))
    script = [(t, i) for i, l in enumerate(lines) for t in EW.norm(l)]
    sm = difflib.SequenceMatcher(None, [t for t, _ in script], [t for t, _, _ in heard], autojunk=False)
    m = {}
    for b in sm.get_matching_blocks():
        for k in range(b.size): m[b.a + k] = b.b + k
    first, last = {}, {}
    for si, (_, li) in enumerate(script):
        if si in m: first.setdefault(li, m[si]); last[li] = m[si]
    if len(first) < len(lines): print(raw, "faltan escenas"); continue
    cuts = [0.0]; ok = True
    for i in range(len(lines) - 1):
        e, s = heard[last[i]][2], heard[first[i + 1]][1]
        if s < e: ok = False; break
        cuts.append((e + s) / 2)
    if not ok: print(raw, "orden raro"); continue
    cuts.append(len(audio) / G.SR)
    for i, l in enumerate(lines):
        h = [t for t, st, en in heard if cuts[i] <= (st + en) / 2 < cuts[i + 1]]
        r = difflib.SequenceMatcher(None, EW.norm(l), h).ratio()
        p = audio[int(cuts[i] * G.SR): int(cuts[i + 1] * G.SR)]
        nz = np.where(np.abs(p) > 0.01)[0]
        if len(nz): p = p[max(0, nz[0] - 600): nz[-1] + 1800]
        if i not in best or r > best[i][0]: best[i] = (r, p, os.path.basename(raw), " ".join(h))
bad = []
for i, l in enumerate(lines):
    r, p, src, h = best[i]
    if r < 0.88: bad.append(i); print(f"MAL [{i}] {r:.2f} {src}\n  dice: {l}\n  oye:  {h}")
if "--write" in sys.argv:
    for i, l in enumerate(lines):
        if i in bad: continue
        sf.write(f"{out}/v_{i}.wav", best[i][1], G.SR); open(f"{out}/v_{i}.txt", "w").write(l); open(f"{out}/v_{i}.gemini", "w").write(G.VOICE)
    print("escritas", len(lines) - len(bad), "de", len(lines))
print("min ratios:", sorted((round(best[i][0], 2), i) for i in best)[:6])
