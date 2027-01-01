"""Pixel Curioso video engine.
Usage: python3 engine.py spec.json outdir
Spec: {"slug": str, "scenes": [{"say": narration, "els": [elements...]}]}
Element types (all have "at": seconds after scene start):
  text: {"type":"text","t":str,"y":int,"size":int,"color":"white|teal|orange|pink|dim","font":"black|bold","glow":bool}
  count: {"type":"count","to":float,"prefix":str,"suffix":str,"dec":int,"y":int,"size":int,"color":..,"dur":sec}
  bar: {"type":"bar","label":str,"val":float,"max":float,"y":int,"color":"teal|pink|orange","fmt":"{:.0f}","prefix":"","suffix":"","dur":sec}
  pop: {"type":"pop","t":str,"y":int,"size":int}   (pink pill that pops in)
  icons: {"type":"icons","n":int,"lit":int,"y":int,"label_on":str,"label_off":str}
Narration text: write numbers in words, avoid English titles, write "Pléistéishon".
"""
import sys, os, json, math, subprocess, re
from concurrent.futures import ProcessPoolExecutor
import numpy as np
from PIL import Image, ImageDraw, ImageFont

W, H, FPS = 1080, 1920, 30
_FD = os.path.join(os.path.dirname(os.path.abspath(__file__)), "fonts")
FB = os.path.join(_FD, "Inter-Black.otf")
FBO = os.path.join(_FD, "Inter-Bold.otf")
C = {"pink": (255, 61, 139), "orange": (255, 170, 60), "teal": (46, 230, 214),
     "white": (255, 255, 255), "dim": (190, 180, 220)}
TTS_DIR = os.environ.get("PC_TTS", "/home/claude/tts")
_fc = {}
def F(size, bold=False):
    k = (size, bold)
    if k not in _fc: _fc[k] = ImageFont.truetype(FBO if bold else FB, size)
    return _fc[k]
def clamp(x, a=0.0, b=1.0): return max(a, min(b, x))
def ease(x): x = clamp(x); return 1 - (1 - x) ** 3
def back(x):
    x = clamp(x); c = 1.70158
    return 1 + (c + 1) * (x - 1) ** 3 + c * (x - 1) ** 2

def make_bg():
    y = np.linspace(0, 1, H)[:, None]
    top = np.array([13, 10, 32]); mid = np.array([40, 14, 70]); bot = np.array([120, 30, 90])
    c = np.where(y < 0.6, top + (mid - top) * (y / 0.6), mid + (bot - mid) * ((y - 0.6) / 0.4))
    img = np.repeat(c[:, None, :], W, axis=1).reshape(H, W, 3)
    yy, xx = np.mgrid[0:H, 0:W]
    d = np.sqrt((xx - W / 2) ** 2 + ((yy - 1440) * 1.3) ** 2)
    img = img + (np.clip(1 - d / 700, 0, 1) ** 2)[..., None] * np.array([255, 90, 120]) * 0.55
    return Image.fromarray(np.clip(img, 0, 255).astype(np.uint8))
BG = None

def draw_bg(t):
    global BG
    if BG is None: BG = make_bg()
    im = BG.copy(); d = ImageDraw.Draw(im, "RGBA")
    cx, cy, r = W // 2, 1440, 230
    for i in range(r * 2):
        yy = cy - r + i
        if yy > 1500: break
        if (yy - 1340) > 0 and int((yy - 1340) / 22) % 2 == 1: continue
        half = math.sqrt(max(0, r * r - (yy - cy) ** 2)); f = i / (2 * r)
        col = tuple(int(C["orange"][k] + (C["pink"][k] - C["orange"][k]) * f) for k in range(3))
        d.line([(cx - half, yy), (cx + half, yy)], fill=col + (235,))
    hy = 1500; d.rectangle([0, hy, W, H], fill=(18, 6, 34, 255))
    off = (t * 0.9) % 1.0
    for i in range(14):
        p = (i + off) / 14; yy = hy + (H - hy) * p ** 2.2
        d.line([(0, yy), (W, yy)], fill=C["pink"] + (int(60 + 160 * p),), width=2 + int(3 * p))
    for i in range(-10, 11):
        d.line([(W / 2 + i * 40, hy), (W / 2 + i * 260, H)], fill=C["pink"] + (140,), width=2)
    d.line([(0, hy), (W, hy)], fill=C["teal"] + (255,), width=4)
    return im

def fit(s, size, bold, maxw=960):
    while size > 20 and F(size, bold).getlength(s) > maxw: size -= 2
    return size

def text(d, s, y, size, fill, t, bold=False, glow=True, x=None, anchor="mm", maxw=960):
    a = int(255 * clamp(t))
    if a <= 0: return
    size = fit(s, size, bold, maxw if x is None else 420) if anchor == "mm" else size
    dy = (1 - ease(t)) * 60; f = F(size, bold); xx = W // 2 if x is None else x
    if glow:  # sombra dura + contorno negro grueso: se lee sobre fondo brillante
        d.text((xx + 6, y + dy + 8), s, font=f, fill=(0, 0, 0, int(a * .6)), anchor=anchor, stroke_width=max(4, size // 11), stroke_fill=(0, 0, 0, int(a * .6)))
    d.text((xx, y + dy), s, font=f, fill=fill + (a,), anchor=anchor, stroke_width=max(4, size // 11), stroke_fill=(0, 0, 0, a))

def fmtnum(v, dec=0):
    s = f"{v:,.{dec}f}".replace(",", "X").replace(".", ",").replace("X", ".")
    return s

def draw_el(d, e, t):
    if t > e.get("until", 1e9): return
    import anim
    if e["type"] in anim.TYPES:
        anim.draw(d._image, e, t, W, H, F, C, lambda dd, s, y, size, fill, tt, bold=False, x=None: text(dd, s, y, size, fill, tt, bold=bold, x=x)); return
    if e["type"] in ("flag", "card", "photo"):
        import visuales
        if t < e.get("at", 0): return
        k = back(clamp((t - e["at"]) / 0.35)) * clamp((e.get("until", 1e9) - t) / 0.25)
        if e["type"] == "flag": visuales.draw_flag(d._image, e["codes"], e["x"], e["y"], e.get("w", 300), k, F)
        elif e["type"] == "photo": visuales.draw_photo(d._image, e["_file"], e.get("cap", ""), e.get("x", W // 2), e.get("y", 1280), e.get("w", 640), k, F, C)
        else: visuales.draw_card(d._image, e["tag"], e.get("cap", ""), e["x"], e["y"], e.get("w", 560), k, F, C)
        return
    lt = lambda dur=0.35: clamp((t - e.get("at", 0)) / dur)
    typ = e["type"]; col = C.get(e.get("color", "white"), C["white"])
    if typ == "text":
        bold = e.get("font", "black") == "bold"
        text(d, e["t"], e["y"], e.get("size", 80), col, lt(), bold=bold, glow=e.get("glow", not bold))
    elif typ == "count":
        if t < e.get("at", 0): return
        v = e["to"] * ease((t - e["at"]) / e.get("dur", 2.2))
        s = e.get("prefix", "") + fmtnum(v, e.get("dec", 0)) + e.get("suffix", "")
        text(d, s, e["y"], e.get("size", 140), col, lt(0.2))
    elif typ == "bar":
        y = e["y"]; tt = lt()
        text(d, e["label"], y, 50, C["white"], tt, bold=True, glow=False)
        p = clamp((t - e.get("at", 0) - 0.3) / e.get("dur", 1.5))
        x0, x1 = 120, W - 120; w = (x1 - x0) * e["val"] / e["max"] * ease(p)
        if tt > 0: d.rounded_rectangle([x0, y + 50, x1, y + 150], 24, fill=(255, 255, 255, int(30 * tt)))
        if w > 30: d.rounded_rectangle([x0, y + 50, x0 + w, y + 150], 24, fill=col + (255,))
        if p > 0.05:
            s = e.get("prefix", "") + fmtnum(e["val"] * ease(p), e.get("dec", 0)) + e.get("suffix", "")
            text(d, s, y + 100, 54, C["white"], 1, glow=False, x=x0 + 30, anchor="lm")
    elif typ == "pop":
        if t < e.get("at", 0): return
        k = back(lt(0.4)); s = e.get("size", 70)
        f = F(max(10, int(s * k))); tw = f.getlength(e["t"]) + 80 * k
        if tw > 20:
            d.rounded_rectangle([W / 2 - tw / 2, e["y"] - 70 * k, W / 2 + tw / 2, e["y"] + 70 * k], int(70 * k), fill=C["pink"] + (235,))
            d.text((W / 2, e["y"]), e["t"], font=f, fill=(255, 255, 255, 255), anchor="mm")
    elif typ == "icons":
        n = e["n"]; gap = min(220, 900 // n)
        for i in range(n):
            k = back(clamp((t - e.get("at", 0) - i * 0.2) / 0.35))
            if k <= 0: continue
            cx = W / 2 + (i - (n - 1) / 2) * gap; r = int(gap * 0.36 * k)
            on = (i in e["lit_idx"]) if "lit_idx" in e else i < e.get("lit", 0)
            d.rounded_rectangle([cx - r, e["y"] - r, cx + r, e["y"] + r], int(r * .3), fill=(C["pink"] if on else (90, 80, 120)) + (255,))
            lab = e["labels"][i] if "labels" in e else e.get("label_on" if on else "label_off", "")
            if r > 30 and lab: d.text((cx, e["y"]), lab, font=F(int(r * 0.7)), fill=(255, 255, 255, 255), anchor="mm")

def vid_bg(raw):
    a = np.frombuffer(raw, np.uint8).reshape(H, W, 3).astype(np.float32)
    y = np.linspace(0, 1, H)[:, None, None]
    # 06/12: fondo brillante y saturado (antes 0.42 + violeta: se veía apagado y la gente deslizaba)
    g = a.mean(axis=2, keepdims=True); a = g + (a - g) * 1.35          # más saturación
    shade = 0.92 - 0.30 * np.clip(np.abs(y - 0.40) - 0.15, 0, 1)     # apenas oscurece bordes
    a = a * shade * 1.06
    return Image.fromarray(np.clip(a, 0, 255).astype(np.uint8))

def frame(scene, t, gt, dur, bg=None):
    im = (bg if bg is not None else draw_bg(gt)).convert("RGBA")
    ov = Image.new("RGBA", (W, H), (0, 0, 0, 0)); d = ImageDraw.Draw(ov)
    first = abs(gt - t) < 1e-6  # this is the first scene
    for e in scene["els"]:
        hook = first and e.get("at", 0) < 1.0  # hook text visible from frame 1
        draw_el(d, e, max(t, e.get("at", 0) + 1.0) if hook else t)
    a = min(1.0 if first else clamp(t / 0.25), clamp((dur - t) / 0.2))
    if a < 1:
        arr = np.array(ov); arr[..., 3] = (arr[..., 3] * a).astype(np.uint8); ov = Image.fromarray(arr)
    im.alpha_composite(ov); return im.convert("RGB")

def render_scene(args):
    scene, dur, start, out = args
    n = int(round(dur * FPS)); tmp = out.replace(".mp4", ".tmp.mp4")
    p = subprocess.Popen(["ffmpeg", "-y", "-loglevel", "error", "-f", "rawvideo", "-pix_fmt", "rgb24", "-s", f"{W}x{H}",
                          "-r", str(FPS), "-i", "-", "-c:v", "libx264", "-crf", "18", "-preset", "veryfast",
                          "-pix_fmt", "yuv420p", tmp], stdin=subprocess.PIPE)
    rd = None
    src = scene.get("_bg")
    if src and scene.get("bg") != "dark" and dur > 2.8 and scene.get("_alts") and not scene.get("one_clip"):
        seg = 2.0; files = [src] + scene["_alts"]; ins = []; fc = ""
        for j, f in enumerate(files):
            ins += ["-i", f]; fc += f"[{j}:v]trim=0:{seg},setpts=PTS-STARTPTS,scale={W}:{H}:flags=bicubic,fps={FPS},setsar=1[v{j}];"
        fc += "".join(f"[v{j}]" for j in range(len(files))) + f"concat=n={len(files)}:v=1:a=0[o]"
        mixed = out.replace(".mp4", ".bgmix.mp4")
        subprocess.run(["ffmpeg", "-v", "error", "-y"] + ins + ["-filter_complex", fc, "-map", "[o]", "-an", "-c:v", "libx264", "-preset", "veryfast", "-crf", "20", mixed], check=True)
        src = mixed
    if src and scene.get("bg") != "dark":
        rd = subprocess.Popen(["ffmpeg", "-v", "error", "-stream_loop", "-1", "-i", src, "-vf", f"scale={W}:{H}:flags=bicubic,fps={FPS}",
                               "-f", "rawvideo", "-pix_fmt", "rgb24", "-"], stdout=subprocess.PIPE)
    for i in range(n):
        t = i / FPS; bg = vid_bg(rd.stdout.read(W * H * 3)) if rd else None
        if scene.get("bg") == "dark":
            import anim; bg = anim.dark_bg(start + t, W, H)
        if bg is not None and start == 0 and t < 0.6:  # golpe de zoom en el primer segundo
            z = 1 + 0.14 * (1 - ease(t / 0.6)); cw, ch = int(W / z), int(H / z)
            bg = bg.crop(((W - cw) // 2, (H - ch) // 2, (W + cw) // 2, (H + ch) // 2)).resize((W, H))
        p.stdin.write(frame(scene, t, start + t, dur, bg).tobytes())
    if rd: rd.kill()
    p.stdin.close()
    if p.wait() == 0: os.replace(tmp, out)
    return out

def tts(lines, outdir):
    import soundfile as sf
    import gemini_tts
    from engine_wide import norm
    if gemini_tts.synth(lines, outdir, norm):
        return [len(sf.read(f"{outdir}/v_{i}.wav")[0]) / 24000 for i in range(len(lines))]
    from kokoro_onnx import Kokoro
    k = Kokoro(f"{TTS_DIR}/kokoro-v1.0.onnx", f"{TTS_DIR}/voices-v1.0.bin")
    st = k.get_voice_style("am_adam") * .5 + k.get_voice_style("em_alex") * .5
    durs = []
    for i, l in enumerate(lines):
        s, sr = k.create(l, voice=st, speed=1.08, lang="es"); sf.write(f"{outdir}/v_{i}.wav", s, sr)
        durs.append(len(s) / sr)
    return durs

def verify(lines, outdir):
    from faster_whisper import WhisperModel
    import soundfile as sf
    m = WhisperModel("small", device="cpu", compute_type="int8"); res = []
    for i, l in enumerate(lines):
        a, sr = sf.read(f"{outdir}/v_{i}.wav"); a = np.interp(np.arange(0, len(a), sr / 16000), np.arange(len(a)), a).astype(np.float32)
        res.append(" ".join(x.text for x in m.transcribe(a, language="es")[0]).strip())
    return res

def music(dur, path):
    SR = 44100; n = int(SR * dur); out = np.zeros(n); rng = np.random.default_rng(1); beat = 60 / 118
    def add(sig, s):
        i = int(s * SR); j = min(n, i + len(sig))
        if i < n: out[i:j] += sig[: j - i]
    kx = np.arange(int(SR * .35)) / SR
    kick = np.sin(2 * np.pi * (50 * kx + 120 * (1 - np.exp(-kx * 30)) / 30)) * np.exp(-kx * 9)
    ex = lambda L, a, dd: (lambda x: np.minimum(x / a, 1) * np.exp(-x / dd))(np.arange(int(SR * L)) / SR)
    sn = rng.standard_normal(int(SR * .2)) * ex(.2, .002, .06); hat = np.diff(rng.standard_normal(int(SR * .05)) * ex(.05, .001, .012), prepend=0)
    prog = [(57, 60, 64), (53, 57, 60), (48, 52, 55), (55, 59, 62)]; mf = lambda m: 440 * 2 ** ((m - 69) / 12)
    nb = int(dur / beat) + 1
    for b in range(nb):
        s = b * beat; intro = s < 2
        if not intro:
            add(kick * .9, s)
            if b % 2: add(sn * .35, s)
        for h in (0, .5): add(hat * (.06 if intro else .12), s + h * beat)
        ch = prog[(b // 4) % 4]
        for h in (0, .5):
            x = np.arange(int(SR * beat / 2)) / SR; f = mf(ch[0] - 24)
            add((2 * ((x * f) % 1) - 1) * np.exp(-x * 6) * (.08 if intro else .18), s + h * beat)
        for q in range(4):
            x = np.arange(int(SR * beat / 4)) / SR
            add(np.sign(np.sin(2 * np.pi * mf(ch[q % 3] + 12) * x)) * np.exp(-x * 18) * .05, s + q * beat / 4)
    for b in range(0, nb, 4):
        ch = prog[(b // 4) % 4]; L = beat * 4; x = np.arange(int(SR * L)) / SR
        sig = sum(np.sin(2 * np.pi * mf(m) * x) + .5 * np.sin(2 * np.pi * mf(m) * 1.003 * x) for m in ch)
        add(sig * np.minimum(x / .4, 1) * np.minimum((L - x) / .4, 1) * .035, b * beat)
    t = np.arange(n) / SR; out *= np.minimum(1, (dur - t) / 2.0); out /= np.max(np.abs(out)) / .8
    import wave
    pcm = (out * 32767).astype(np.int16); st = np.repeat(pcm[:, None], 2, axis=1)
    with wave.open(path, "wb") as w: w.setnchannels(2); w.setsampwidth(2); w.setframerate(SR); w.writeframes(st.tobytes())

CLIPS = os.environ.get("PC_CLIPS", os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "clips"))
def assign_clips(spec):
    """Fondo de video: spec["bg"] = "clips" (default si hay biblioteca) o "synthwave".
    spec["bg_tags"] = ["manejo", ...] prioriza clips con esas etiquetas. Cada escena usa un clip distinto."""
    import random
    idx_path = os.path.join(CLIPS, "index.json")
    if spec.get("bg", "clips") != "clips" or not os.path.exists(idx_path): return
    idx = json.load(open(idx_path)); rnd = random.Random(spec["slug"])
    want = set(spec.get("bg_tags", []))
    if "sensible" not in want: idx = [e for e in idx if "sensible" not in e["tags"] and "interfaz" not in e["tags"]]
    pool = [e for e in idx if want & set(e["tags"])] or idx
    rnd.shuffle(pool); rest = [e for e in idx if e not in pool]; rnd.shuffle(rest); pool += rest
    used = set()
    for i, sc in enumerate(spec["scenes"]):
        f = sc.get("clip")
        if not f and sc.get("bg_tags"):  # fondo que muestra lo que dice la escena
            st = set(sc["bg_tags"]); cand = [e for e in idx if st & set(e["tags"]) and e["file"] not in used]
            rnd.shuffle(cand); f = cand[0]["file"] if cand else None
        if not f: f = next((e["file"] for e in pool if e["file"] not in used), pool[i % len(pool)]["file"])
        used.add(f); sc["_bg"] = os.path.join(CLIPS, f)
        # 25/12: los virales cambian de imagen cada ~2 s → 2 clips extra del mismo tipo para cortar dentro de la escena
        tags = set(sc.get("bg_tags") or next((e["tags"] for e in idx if e["file"] == f), []))
        alts = [e["file"] for e in idx if tags & set(e["tags"]) and e["file"] not in used]
        rnd.shuffle(alts); sc["_alts"] = [os.path.join(CLIPS, a) for a in alts[:2]]; used.update(alts[:2])

def main(spec_path, outdir):
    spec = json.load(open(spec_path)); outdir = os.path.abspath(outdir); os.makedirs(outdir, exist_ok=True)
    lines = [s["say"] for s in spec["scenes"]]
    assign_clips(spec)
    durs_v = tts(lines, outdir)
    import visuales; import stock; stock.prepare(spec["scenes"], W, H, vertical=True, outdir=outdir); visuales.auto(spec["scenes"], durs_v, W, H, vertical=True)
    for s_, dv in zip(spec["scenes"], durs_v):
        if s_.get("cd"):  # cuenta regresiva 3-2-1 después de la voz (igual que engine_wide)
            for k, n_ in enumerate("321"):
                s_["els"].append({"type": "text", "t": n_, "y": s_.get("cd_y", 1060), "size": 200, "color": "orange", "at": dv + 0.35 + k, "until": dv + 1.3 + k})
            s_["min"] = dv + 3.5
    durs = [max(s.get("min", 4.0), dv + 0.75) for s, dv in zip(spec["scenes"], durs_v)]
    starts = [sum(durs[:i]) for i in range(len(durs))]; total = sum(durs)
    jobs = [(s, d, st, f"{outdir}/scene_{i}.mp4") for i, (s, d, st) in enumerate(zip(spec["scenes"], durs, starts))]
    with ProcessPoolExecutor() as ex: list(ex.map(render_scene, jobs))
    open(f"{outdir}/list.txt", "w").write("".join(f"file 'scene_{i}.mp4'\n" for i in range(len(jobs))))
    subprocess.run(["ffmpeg", "-y", "-loglevel", "error", "-f", "concat", "-safe", "0", "-i", f"{outdir}/list.txt", "-c", "copy", f"{outdir}/video_only.mp4"], check=True)
    music(total, f"{outdir}/music.wav")
    args = ["-i", f"{outdir}/music.wav"]; filt = ""
    for i, st in enumerate(starts):
        args += ["-i", f"{outdir}/v_{i}.wav"]; ms = int((st + .25) * 1000)
        filt += f"[{i+1}:a]aresample=44100,adelay={ms}|{ms},volume=0.75[v{i}];"
    vs = "".join(f"[v{i}]" for i in range(len(starts)))
    filt += f"{vs}amix=inputs={len(starts)}:normalize=0,aformat=channel_layouts=stereo[voz];[0:a]volume=0.25[m];[m][voz]amix=inputs=2:normalize=0,alimiter=limit=0.9[out]"
    subprocess.run(["ffmpeg", "-y", "-loglevel", "error"] + args + ["-filter_complex", filt, "-map", "[out]", "-t", f"{total:.2f}", f"{outdir}/mix.wav"], check=True)
    final = f"{outdir}/{spec['slug']}_1080.mp4"
    subprocess.run(["ffmpeg", "-y", "-loglevel", "error", "-i", f"{outdir}/video_only.mp4", "-i", f"{outdir}/mix.wav", "-map", "0:v", "-map", "1:a", "-c:v", "copy", "-c:a", "aac", "-b:a", "192k", "-shortest", final], check=True)
    # upload version (<3.8 MB for the Chrome extension)
    up = f"{outdir}/{spec['slug']}.mp4"; vb = int(min(560, (3.5 * 8e3 / total) - 100))
    for ps in (1, 2):
        cmd = ["ffmpeg", "-y", "-loglevel", "error", "-i", final, "-vf", "scale=720:1280:flags=lanczos", "-c:v", "libx264", "-preset", "slow",
               "-b:v", f"{vb}k", "-pass", str(ps), "-passlogfile", f"{outdir}/x264"]
        cmd += (["-an", "-f", "mp4", "/dev/null"] if ps == 1 else ["-c:a", "aac", "-b:a", "96k", "-movflags", "+faststart", up])
        subprocess.run(cmd, check=True, cwd=outdir)
    heard = verify(lines, outdir)
    for i, (l, h) in enumerate(zip(lines, heard)): print(f"[{i}] {durs[i]:.1f}s\n  dice: {l}\n  oye:  {h}")
    print("TOTAL", round(total, 1), "s; upload MB", round(os.path.getsize(up) / 1e6, 2))
    for i, st in enumerate(starts):
        tt = st + min(durs[i] - 0.3, max(e.get("at", 0) for e in spec["scenes"][i]["els"]) + 1.6)
        subprocess.run(["ffmpeg", "-y", "-loglevel", "error", "-ss", f"{tt:.2f}", "-i", final, "-frames:v", "1", "-vf", "scale=270:480", f"{outdir}/chk_{i}.jpg"])
    ims = [Image.open(f"{outdir}/chk_{i}.jpg") for i in range(len(starts))]
    sheet = Image.new("RGB", (270 * len(ims), 480)); [sheet.paste(im, (i * 270, 0)) for i, im in enumerate(ims)]
    sheet.save(f"{outdir}/check.jpg", quality=85)

if __name__ == "__main__":
    main(sys.argv[1], sys.argv[2])
