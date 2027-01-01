"""Pixel Curioso — horizontal (16:9) engine for long videos.
Usage:
  python3 engine_wide.py spec.json outdir --voice   # only TTS + voice check (fast)
  python3 engine_wide.py spec.json outdir           # full render (reuses cached voice)
Same spec format as engine.py. Extra: text/count accept "x" and "anchor" ("mm" center, "lm" left).
Element "tag": small dim label top-left (section name).
Voice: each sentence is synthesized separately and joined with short pauses.
"""
import sys, os, json, math, subprocess, re, unicodedata, difflib
from concurrent.futures import ProcessPoolExecutor
import numpy as np
from PIL import Image, ImageDraw
from engine import F, C, clamp, ease, back, fmtnum, music, TTS_DIR

W, H, FPS = 1920, 1080, 30
HY, SUN_Y, SUN_R = 900, 860, 130

def make_bg():
    y = np.linspace(0, 1, H)[:, None]
    top = np.array([13, 10, 32]); mid = np.array([38, 14, 68]); bot = np.array([110, 28, 86])
    c = np.where(y < 0.6, top + (mid - top) * (y / 0.6), mid + (bot - mid) * ((y - 0.6) / 0.4))
    img = np.repeat(c[:, None, :], W, axis=1).reshape(H, W, 3)
    yy, xx = np.mgrid[0:H, 0:W]
    d = np.sqrt(((xx - W / 2) * 0.7) ** 2 + ((yy - SUN_Y) * 1.4) ** 2)
    img = img + (np.clip(1 - d / 650, 0, 1) ** 2)[..., None] * np.array([255, 90, 120]) * 0.5
    im = Image.fromarray(np.clip(img, 0, 255).astype(np.uint8)); dr = ImageDraw.Draw(im, "RGBA")
    cx, cy, r = W // 2, SUN_Y, SUN_R
    for i in range(r * 2):
        yy_ = cy - r + i
        if yy_ > HY: break
        if (yy_ - (cy - 40)) > 0 and int((yy_ - (cy - 40)) / 14) % 2 == 1: continue
        half = math.sqrt(max(0, r * r - (yy_ - cy) ** 2)); f = i / (2 * r)
        col = tuple(int(C["orange"][k] + (C["pink"][k] - C["orange"][k]) * f) for k in range(3))
        dr.line([(cx - half, yy_), (cx + half, yy_)], fill=col + (230,))
    return im
BG = None

def draw_bg(t):
    global BG
    if BG is None: BG = make_bg()
    im = BG.copy(); d = ImageDraw.Draw(im, "RGBA")
    d.rectangle([0, HY, W, H], fill=(18, 6, 34, 255))
    off = (t * 0.6) % 1.0
    for i in range(10):
        p = (i + off) / 10; yy = HY + (H - HY) * p ** 2.2
        d.line([(0, yy), (W, yy)], fill=C["pink"] + (int(50 + 150 * p),), width=1 + int(3 * p))
    for i in range(-16, 17):
        d.line([(W / 2 + i * 50, HY), (W / 2 + i * 330, H)], fill=C["pink"] + (120,), width=2)
    d.line([(0, HY), (W, HY)], fill=C["teal"] + (255,), width=3)
    return im

def fit(s, size, bold, maxw=W - 260):
    while size > 20 and F(size, bold).getlength(s) > maxw: size -= 2
    return size

def text(d, s, y, size, fill, t, bold=False, glow=True, x=None, anchor="mm"):
    a = int(255 * clamp(t))
    if a <= 0: return
    if anchor == "mm": size = fit(s, size, bold)
    dy = (1 - ease(t)) * 40; f = F(size, bold); xx = W // 2 if x is None else x
    if glow:
        for o in (6, 4): d.text((xx + o, y + dy + o), s, font=f, fill=C["pink"] + (int(a * .5),), anchor=anchor)
    d.text((xx, y + dy), s, font=f, fill=fill + (a,), anchor=anchor)

def draw_el(d, e, t):
    if t > e.get("until", 1e9): return
    if e["type"] in ("flag", "card", "photo"):
        import visuales
        if t < e.get("at", 0): return
        k = back(clamp((t - e["at"]) / 0.35)) * clamp((e.get("until", 1e9) - t) / 0.25)
        if e["type"] == "flag": visuales.draw_flag(d._image, e["codes"], e["x"], e["y"], e.get("w", 300), k, F)
        elif e["type"] == "photo": visuales.draw_photo(d._image, e["_file"], e.get("cap", ""), e.get("x", W // 2), e.get("y", 560), e.get("w", 820), k, F, C)
        else: visuales.draw_card(d._image, e["tag"], e.get("cap", ""), e["x"], e["y"], e.get("w", 520), k, F, C)
        return
    lt = lambda dur=0.35: clamp((t - e.get("at", 0)) / dur)
    typ = e["type"]; col = C.get(e.get("color", "white"), C["white"])
    if typ == "text":
        bold = e.get("font", "black") == "bold"
        text(d, e["t"], e["y"], e.get("size", 80), col, lt(), bold=bold, glow=e.get("glow", not bold),
             x=e.get("x"), anchor=e.get("anchor", "mm"))
    elif typ == "tag":
        text(d, e["t"], 70, 34, C["teal"], lt(), bold=True, glow=False, x=90, anchor="lm")
    elif typ == "count":
        if t < e.get("at", 0): return
        v = e["to"] * ease((t - e["at"]) / e.get("dur", 2.0))
        s = e.get("prefix", "") + fmtnum(v, e.get("dec", 0)) + e.get("suffix", "")
        text(d, s, e["y"], e.get("size", 150), col, lt(0.2))
    elif typ == "bar":
        y = e["y"]; tt = lt(); x0, x1 = 520, W - 200
        text(d, e["label"], y, 46, C["white"], tt, bold=True, glow=False, x=x0 - 40, anchor="rm")
        p = clamp((t - e.get("at", 0) - 0.25) / e.get("dur", 1.2))
        w = (x1 - x0) * e["val"] / e["max"] * ease(p)
        if tt > 0: d.rounded_rectangle([x0, y - 32, x1, y + 32], 18, fill=(255, 255, 255, int(28 * tt)))
        if w > 24: d.rounded_rectangle([x0, y - 32, x0 + w, y + 32], 18, fill=col + (255,))
        if p > 0.05:
            s = e.get("prefix", "") + fmtnum(e["val"] * ease(p), e.get("dec", 0)) + e.get("suffix", "")
            fx = x0 + w + 20 if w < 260 else x0 + 22
            text(d, s, y, 40, C["white"], 1, glow=False, x=fx, anchor="lm")
    elif typ == "pop":
        if t < e.get("at", 0): return
        k = back(lt(0.4)); s = e.get("size", 56)
        f = F(max(10, int(s * k))); tw = f.getlength(e["t"]) + 70 * k
        if tw > 20:
            d.rounded_rectangle([W / 2 - tw / 2, e["y"] - 52 * k, W / 2 + tw / 2, e["y"] + 52 * k], int(52 * k), fill=C["pink"] + (235,))
            d.text((W / 2, e["y"]), e["t"], font=f, fill=(255, 255, 255, 255), anchor="mm")

def vid_bg(raw):
    a = np.frombuffer(raw, np.uint8).reshape(H, W, 3).astype(np.float32)
    x = np.linspace(-1, 1, W)[None, :, None]; y = np.linspace(-1, 1, H)[:, None, None]
    shade = 0.46 - 0.16 * (x ** 2 + y ** 2) / 2          # viñeta suave
    a = a * shade + np.array([48, 12, 70]) * 0.28
    return Image.fromarray(np.clip(a, 0, 255).astype(np.uint8))

def frame(scene, t, gt, dur, bg=None):
    im = (bg if bg is not None else draw_bg(gt)).convert("RGBA")
    ov = Image.new("RGBA", (W, H), (0, 0, 0, 0)); d = ImageDraw.Draw(ov)
    first = abs(gt - t) < 1e-6
    for e in scene["els"]:
        hook = first and e.get("at", 0) < 1.0
        draw_el(d, e, max(t, e.get("at", 0) + 1.0) if hook else t)
    a = min(1.0 if first else clamp(t / 0.25), clamp((dur - t) / 0.2))
    if a < 1:
        arr = np.array(ov); arr[..., 3] = (arr[..., 3] * a).astype(np.uint8); ov = Image.fromarray(arr)
    im.alpha_composite(ov); return im.convert("RGB")

def render_scene(args):
    scene, dur, start, out = args
    if os.path.exists(out) and os.path.exists(out + ".key") and open(out + ".key").read() == json.dumps([scene, round(dur, 2)]):
        return out
    n = int(round(dur * FPS)); tmp = out.replace(".mp4", ".tmp.mp4")
    p = subprocess.Popen(["ffmpeg", "-y", "-loglevel", "error", "-f", "rawvideo", "-pix_fmt", "rgb24", "-s", f"{W}x{H}",
                          "-r", str(FPS), "-i", "-", "-c:v", "libx264", "-crf", "20", "-preset", "veryfast",
                          "-pix_fmt", "yuv420p", tmp], stdin=subprocess.PIPE)
    rd = None
    if scene.get("_bg"):
        rd = subprocess.Popen(["ffmpeg", "-v", "error", "-stream_loop", "-1", "-i", scene["_bg"], "-vf", f"scale={W}:{H}:flags=bicubic,fps={FPS}",
                               "-f", "rawvideo", "-pix_fmt", "rgb24", "-"], stdout=subprocess.PIPE)
    for i in range(n):
        t = i / FPS; bg = vid_bg(rd.stdout.read(W * H * 3)) if rd else None
        p.stdin.write(frame(scene, t, start + t, dur, bg).tobytes())
    if rd: rd.kill()
    p.stdin.close()
    if p.wait() == 0:
        os.replace(tmp, out); open(out + ".key", "w").write(json.dumps([scene, round(dur, 2)]))
    return out

# ---------- voice ----------
def sentences(l):
    return [s.strip() for s in re.split(r"(?<=[.!?:])\s+", l) if s.strip()]

def tts(lines, outdir):
    import soundfile as sf
    import gemini_tts
    gem = gemini_tts.synth(lines, outdir, norm)
    if not gem:
        for i in range(len(lines)):
            if os.path.exists(f"{outdir}/v_{i}.gemini"): os.remove(f"{outdir}/v_{i}.gemini"); os.remove(f"{outdir}/v_{i}.txt")
    k = None; durs = []
    for i, l in enumerate(lines):
        wav, key = f"{outdir}/v_{i}.wav", f"{outdir}/v_{i}.txt"
        if not (os.path.exists(wav) and os.path.exists(key) and open(key).read() == l):
            if k is None:
                from kokoro_onnx import Kokoro
                k = Kokoro(f"{TTS_DIR}/kokoro-v1.0.onnx", f"{TTS_DIR}/voices-v1.0.bin")
                st = k.get_voice_style("am_adam") * .5 + k.get_voice_style("em_alex") * .5
            parts = []
            for s in sentences(l):
                a, sr = k.create(s, voice=st, speed=1.05, lang="es")
                nz = np.where(np.abs(a) > 0.01)[0]
                if len(nz): a = a[max(0, nz[0] - 600): nz[-1] + 1800]
                parts += [a, np.zeros(int(sr * 0.28))]
            a = np.concatenate(parts[:-1]); sf.write(wav, a, sr); open(key, "w").write(l)
        a, sr = sf.read(wav); durs.append(len(a) / sr)
    return durs

def norm(s):
    from num2words import num2words
    s = s.lower()
    s = re.sub(r"([a-z])(\d)", r"\1 \2", s)  # "gta6" (Whisper junta) -> "gta 6"
    s = re.sub(r"(\d+)[\.\s](\d{3})\b", r"\1\2", s)
    s = s.replace("²", " cuadrados")
    s = re.sub(r"(\d+),(\d+)", lambda m: m.group(1) + " coma " + m.group(2), s)
    s = re.sub(r"\b(\d)\1{3,}\b", lambda m: " ".join(num2words(int(c), lang="es") for c in m.group()), s)  # 22/12: "4444" = dígito a dígito
    s = re.sub(r"\b0\d+\b", lambda m: " ".join(num2words(int(c), lang="es") for c in m.group()), s)  # 19/12: códigos "092319" se leen dígito a dígito
    s = re.sub(r"\b\d{5}\b", lambda m: m.group() if m.group().endswith("000") else " ".join(num2words(int(c), lang="es") for c in m.group()), s)  # 26/12: códigos de 5 cifras ("23554") dígito a dígito
    s = re.sub(r"\b\d{6}\b", lambda m: m.group() if m.group().endswith("000") else " ".join(num2words(int(c), lang="es") for c in m.group()), s)  # 24/12: códigos de 6 cifras ("955214") dígito a dígito
    s = re.sub(r"\d+", lambda m: num2words(int(m.group()), lang="es"), s)
    s = "".join(c for c in unicodedata.normalize("NFD", s) if unicodedata.category(c) != "Mn")
    for a, b in [("playstation", "pleisteishon"), ("xbox", "equis box"), ("vice city", "vais siti"),
                 ("gta iv", "gta cuatro"), ("gta iii", "gta tres"), ("chat gpt", "chatgpt"), ("yo tube", "youtube"), ("you tube", "youtube"), ("gta vi", "gta seis"), ("gta v", "gta cinco"), ("gtavi", "gta seis"), ("gtav", "gta cinco"),
                 ("jason", "yeison"), ("mrbeast", "mister bist"), ("mr beast", "mister bist"),
                 ("mini golf", "minigolf"), ("bel ville", "belville"), ("bell ville", "belville"), ("qui lento", "key lento"), ("ki lento", "key lento"), ("cay lento", "key lento"), ("papa noel", "papa noel"), ("garage", "garaje"), ("tal aloco", "tallaloko"), ("tal a loco", "tallaloko"), ("portugal horn", "port gellhorn"), ("port gelhorn", "port gellhorn"), ("port gel horn", "port gellhorn"), ("mill port", "millport"), ("%", " por ciento")]:
        s = s.replace(a, b)
    toks = re.sub(r"[^a-zñ ]", " ", s).split()
    fix = {"vice": "vais", "city": "siti", "cocodrillos": "cocodrilos", "cocodrillo": "cocodrilo", "callos": "cayos",
           "km": "kilometros", "kmdos": "kilometros cuadrados", "ardeco": "art deco", "gt": "gta", "mediomundo": "medio mundo", "aseis": "seis", "acinco": "cinco", "jota": "j", "ele": "l", "liberty": "liberti", "bellville": "belville", "belvil": "belville", "bellvil": "belville", "belvill": "belville", "kilento": "key lento", "quilento": "key lento", "cerbeza": "cerveza", "chins": "jeans", "talaloco": "tallaloko", "tallaloco": "tallaloko", "milport": "millport", "gellhorn": "gellhorn", "gelhorn": "gellhorn", "mckitrick": "mckittrick", "mackittrick": "mckittrick", "mckittrik": "mckittrick", "yins": "jeans", "llins": "jeans", "shins": "jeans"}
    out = []
    for t in toks:
        t = fix.get(t, t)
        if out and out[-1] == "gta" and t in ("vi", "v"): t = "seis" if t == "vi" else "cinco"
        if out and len(t) == 1 and t not in "aeiouy" and re.fullmatch(r"[^aeiouy ]+", out[-1]): out[-1] += t; continue  # 29/12: letras sueltas ("F L X") = "flx"
        out.append(t)
    return " ".join(out).split()

def verify(lines, outdir, thr=0.9):
    from faster_whisper import WhisperModel
    import soundfile as sf
    m = WhisperModel("small", device="cpu", compute_type="int8"); bad = []
    for i, l in enumerate(lines):
        a, sr = sf.read(f"{outdir}/v_{i}.wav"); a = np.interp(np.arange(0, len(a), sr / 16000), np.arange(len(a)), a).astype(np.float32)
        h = " ".join(x.text for x in m.transcribe(a, language="es", beam_size=5)[0]).strip()
        r = difflib.SequenceMatcher(None, norm(l), norm(h)).ratio()
        if r < thr: bad.append((i, r, l, h))
    for i, r, l, h in bad: print(f"[{i}] {r:.2f}\n  dice: {l}\n  oye:  {h}")
    print(f"VOZ: {len(lines) - len(bad)}/{len(lines)} OK")
    return bad

def level(a, rms=0.09, peak=0.85):
    r = np.sqrt(np.mean(a[np.abs(a) > 0.01] ** 2)) if np.any(np.abs(a) > 0.01) else 1
    a = a * (rms / r); m = np.abs(a).max()
    return a * (peak / m) if m > peak else a

CLIPS = os.environ.get("PC_CLIPS_H", os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "clips_h"))
def assign_clips(spec):
    import random
    ip = os.path.join(CLIPS, "index.json")
    if spec.get("bg", "clips") != "clips" or not os.path.exists(ip): return
    idx = json.load(open(ip)); rnd = random.Random(spec["slug"]); want = set(spec.get("bg_tags", []))
    if "sensible" not in want and not os.environ.get("PC_NOFILTER"): idx = [e for e in idx if "sensible" not in e["tags"] and "interfaz" not in e["tags"]]
    pool = [e for e in idx if want & set(e["tags"])] or idx[:]; rnd.shuffle(pool)
    rest = [e for e in idx if e not in pool]; rnd.shuffle(rest); pool += rest
    for i, sc in enumerate(spec["scenes"]):
        sc["_bg"] = os.path.join(CLIPS, sc.get("clip") or pool[i % len(pool)]["file"])

def main(spec_path, outdir, voice_only=False):
    spec = json.load(open(spec_path)); outdir = os.path.abspath(outdir); os.makedirs(outdir, exist_ok=True)
    lines = [s["say"] for s in spec["scenes"]]
    assign_clips(spec)
    durs_v = tts(lines, outdir)
    if voice_only:
        verify(lines, outdir); print("VOZ TOTAL", round(sum(durs_v) / 60, 2), "min"); return
    import visuales; import stock; stock.prepare(spec["scenes"], W, H, vertical=False, outdir=outdir); visuales.auto(spec["scenes"], durs_v, W, H, vertical=False)
    for s_, dv in zip(spec["scenes"], durs_v):
        if s_.get("cd"):  # cuenta regresiva 3-2-1 después de la voz
            for k, n_ in enumerate("321"):
                s_["els"].append({"type": "text", "t": n_, "y": 820, "size": 170, "color": "orange", "at": dv + 0.4 + k, "until": dv + 1.35 + k})
            s_["min"] = dv + 3.6
    durs = [max(s.get("min", 5.0), dv + 0.9) for s, dv in zip(spec["scenes"], durs_v)]
    starts = [sum(durs[:i]) for i in range(len(durs))]; total = sum(durs)
    caps = [(st, sc["chapter"]) for st, sc in zip(starts, spec["scenes"]) if sc.get("chapter")]
    if caps:
        if caps[0][0] > 0.5: caps.insert(0, (0, "Intro"))
        open(f"{outdir}/capitulos.txt", "w").write("".join(f"{int(st//60):02d}:{int(st%60):02d} {n}\n" for st, n in caps))
    jobs = [(s, d, st, f"{outdir}/scene_{i}.mp4") for i, (s, d, st) in enumerate(zip(spec["scenes"], durs, starts))]
    with ProcessPoolExecutor() as ex: list(ex.map(render_scene, jobs))
    open(f"{outdir}/list.txt", "w").write("".join(f"file 'scene_{i}.mp4'\n" for i in range(len(jobs))))
    subprocess.run(["ffmpeg", "-y", "-loglevel", "error", "-f", "concat", "-safe", "0", "-i", f"{outdir}/list.txt", "-c", "copy", f"{outdir}/video_only.mp4"], check=True)
    music(total, f"{outdir}/music.wav")
    # voice track: place each scene's voice at its start (single long track, no huge amix)
    import soundfile as sf
    SR = 24000; vt = np.zeros(int((total + 1) * SR))
    for i, st in enumerate(starts):
        a, sr = sf.read(f"{outdir}/v_{i}.wav"); a = level(a); j = int((st + 0.3) * SR); vt[j:j + len(a)] += a[: len(vt) - j]
    sf.write(f"{outdir}/voice.wav", vt, SR)
    filt = "[1:a]aresample=44100,volume=1.0,aformat=channel_layouts=stereo[v];[0:a]volume=0.16[m];[m][v]amix=inputs=2:normalize=0,alimiter=limit=0.95[out]"
    subprocess.run(["ffmpeg", "-y", "-loglevel", "error", "-i", f"{outdir}/music.wav", "-i", f"{outdir}/voice.wav", "-filter_complex", filt,
                    "-map", "[out]", "-t", f"{total:.2f}", f"{outdir}/mix.wav"], check=True)
    final = f"{outdir}/{spec['slug']}.mp4"
    subprocess.run(["ffmpeg", "-y", "-loglevel", "error", "-i", f"{outdir}/video_only.mp4", "-i", f"{outdir}/mix.wav", "-map", "0:v", "-map", "1:a",
                    "-c:v", "copy", "-c:a", "aac", "-b:a", "192k", "-movflags", "+faststart", "-shortest", final], check=True)
    print("TOTAL", round(total / 60, 2), "min;", round(os.path.getsize(final) / 1e6, 1), "MB")
    thumbs = []
    for i, st in enumerate(starts):
        tt = st + min(durs[i] - 0.3, max(e.get("at", 0) for e in spec["scenes"][i]["els"]) + 1.4)
        pth = f"{outdir}/chk_{i}.jpg"
        subprocess.run(["ffmpeg", "-y", "-loglevel", "error", "-ss", f"{tt:.2f}", "-i", final, "-frames:v", "1", "-vf", "scale=384:216", pth])
        thumbs.append(pth)
    cols = 6; rows = math.ceil(len(thumbs) / cols); sheet = Image.new("RGB", (384 * cols, 216 * rows))
    for i, p in enumerate(thumbs): sheet.paste(Image.open(p), ((i % cols) * 384, (i // cols) * 216))
    sheet.save(f"{outdir}/check.jpg", quality=80)

if __name__ == "__main__":
    main(sys.argv[1], sys.argv[2], "--voice" in sys.argv)
