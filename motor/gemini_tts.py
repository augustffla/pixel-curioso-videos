"""Voz de Gemini (Orus) para los motores. Un solo pedido por video: se manda el guion entero,
se corta por escena con las marcas de tiempo de Whisper y se verifica cada escena.
Plan gratis: 3 pedidos/minuto y 10 por día -> máximo 2 intentos por video.
Si falta GEMINI_API_KEY, no hay red, se agotó la cuota o la verificación falla, devuelve False
y el motor sigue con la voz de respaldo (Kokoro). Deja el motivo en <outdir>/voz.txt."""
import os, json, base64, time, difflib, urllib.request, urllib.error
import numpy as np
VOICE = os.environ.get("PC_VOICE", "Orus")
MODEL = os.environ.get("GEMINI_TTS_MODEL", "gemini-2.5-flash-preview-tts")
SR = 24000
STYLE = ("Leé este guion en español latino neutro, como narrador de un canal de curiosidades de YouTube: "
         "con energía, ritmo ágil y entusiasmo natural, y una pausa corta entre cada línea.\n\n")
REAL = [("Pléistéishon", "PlayStation"), ("Équis Box", "Xbox"), ("Váis Síti", "Vice City"),
        ("Míster Bist", "MrBeast"), ("Yéison", "Jason")]

def speakable(l):
    for a, b in REAL: l = l.replace(a, b)
    return l

def _request(text):
    body = {"contents": [{"parts": [{"text": text}]}],
            "generationConfig": {"responseModalities": ["AUDIO"],
                                 "speechConfig": {"voiceConfig": {"prebuiltVoiceConfig": {"voiceName": VOICE}}}}}
    req = urllib.request.Request(f"https://generativelanguage.googleapis.com/v1beta/models/{MODEL}:generateContent",
                                 data=json.dumps(body).encode(),
                                 headers={"Content-Type": "application/json", "x-goog-api-key": os.environ["GEMINI_API_KEY"]})
    r = json.load(urllib.request.urlopen(req, timeout=300))
    pcm = base64.b64decode(r["candidates"][0]["content"]["parts"][0]["inlineData"]["data"])
    return np.frombuffer(pcm, np.int16).astype(np.float32) / 32768

def _split(audio, lines, norm, model):
    a16 = np.interp(np.arange(0, len(audio), SR / 16000), np.arange(len(audio)), audio).astype(np.float32)
    segs, _ = model.transcribe(a16, language="es", beam_size=5, word_timestamps=True)
    heard = []  # (token, start, end)
    for s in segs:
        for w in s.words:
            for t in norm(w.word): heard.append((t, w.start, w.end))
    script = [(t, i) for i, l in enumerate(lines) for t in norm(l)]
    sm = difflib.SequenceMatcher(None, [t for t, _ in script], [t for t, _, _ in heard], autojunk=False)
    m = {}
    for b in sm.get_matching_blocks():
        for k in range(b.size): m[b.a + k] = b.b + k
    first, last = {}, {}
    for si, (_, li) in enumerate(script):
        if si in m: first.setdefault(li, m[si]); last[li] = m[si]
    if len(first) < len(lines): return None, "faltan escenas en el audio"
    cuts = [0.0]
    for i in range(len(lines) - 1):
        e, s = heard[last[i]][2], heard[first[i + 1]][1]
        if s < e: return None, f"orden raro en escena {i}"
        cuts.append((e + s) / 2)
    cuts.append(len(audio) / SR)
    out, bad = [], []
    for i, l in enumerate(lines):
        h = [t for t, st, en in heard if cuts[i] <= (st + en) / 2 < cuts[i + 1]]
        r = difflib.SequenceMatcher(None, norm(l), h).ratio()
        if r < 0.88: bad.append(f"[{i}] {r:.2f} oye: {' '.join(h)}")
        p = audio[int(cuts[i] * SR): int(cuts[i + 1] * SR)]
        nz = np.where(np.abs(p) > 0.01)[0]
        if len(nz): p = p[max(0, nz[0] - 600): nz[-1] + 1800]
        out.append(p)
    return (None if bad else out), "; ".join(bad)

def synth(lines, outdir, norm):
    log = lambda s: open(f"{outdir}/voz.txt", "w").write(s)
    if os.environ.get("PC_VOICE") == "kokoro": return False
    if not os.environ.get("GEMINI_API_KEY"): log("respaldo: falta GEMINI_API_KEY"); return False
    import soundfile as sf
    if all(os.path.exists(f"{outdir}/v_{i}.txt") and open(f"{outdir}/v_{i}.txt").read() == l
           and os.path.exists(f"{outdir}/v_{i}.gemini") for i, l in enumerate(lines)):
        return True
    from faster_whisper import WhisperModel
    model = WhisperModel("small", device="cpu", compute_type="int8")
    text = STYLE + "\n".join(speakable(l) for l in lines)
    why = ""
    for intento in range(2):
        try:
            audio = _request(text)
        except urllib.error.HTTPError as e:
            why = f"HTTP {e.code}: {e.read()[:200]!r}"
            if e.code == 429 and intento == 0: time.sleep(65); continue
            break
        except Exception as e:
            why = f"error de conexión: {e}"; break
        parts, why = _split(audio, lines, norm, model)
        if parts:
            for i, (l, p) in enumerate(zip(lines, parts)):
                sf.write(f"{outdir}/v_{i}.wav", p, SR); open(f"{outdir}/v_{i}.txt", "w").write(l)
                open(f"{outdir}/v_{i}.gemini", "w").write(VOICE)
            log(f"Gemini {VOICE} OK (intento {intento + 1})"); return True
        time.sleep(25)
    log(f"respaldo Kokoro: {why}"); print("VOZ GEMINI FALLÓ ->", why); return False
