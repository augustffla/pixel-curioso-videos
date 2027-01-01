"""Referencias visuales con imágenes reales, sin recargar:
- Bandera real del país cuando la voz lo nombra (img/flags, de flag-icons, licencia MIT).
- Lugares y vehículos: NO van tarjetas automáticas (imagen del juego sobre imagen del juego queda pobre); en su lugar,
  el fondo de esa escena tiene que mostrar lo que se nombra (elegir el clip por etiqueta o con "clip").
- La tarjeta manual {"type": "card"} queda disponible solo para casos puntuales.
Máximo 1 referencia por escena; hasta 2 banderas juntas.
NO usar logos oficiales (GTA, Rockstar, PlayStation, Xbox): son marcas registradas.
En el spec: "noauto": true en una escena para que no ponga nada; o a mano
{"type": "flag", "codes": ["uy", "ar"], "at": 1.0} / {"type": "card", "tag": "avion", "cap": "Aeropuerto", "at": 1.0}."""
import os, re, json, hashlib, subprocess
from PIL import Image, ImageDraw
HERE = os.path.dirname(os.path.abspath(__file__)); ROOT = os.path.dirname(HERE)
_cache = {}
FLAGS = [("uruguay", "uy"), ("argentin", "ar"), ("méxico", "mx"), ("mexic", "mx"), ("chile", "cl"), ("españa", "es"), ("perú", "pe"),
         ("colombia", "co"), ("brasil", "br"), ("estados unidos", "us"), ("japón", "jp"), ("venezuela", "ve"), ("paraguay", "py"),
         ("bolivia", "bo"), ("ecuador", "ec"), ("francia", "fr"), ("reino unido", "gb"), ("inglaterra", "gb"), ("alemania", "de"),
         ("italia", "it"), ("canadá", "ca"), ("costa rica", "cr"), ("guatemala", "gt"), ("panamá", "pa"), ("puerto rico", "pr")]
CARDS = [("avión", "avion", "Avión"), ("aviones", "avion", "Aviones"), ("aeropuerto", "avion", "Aeropuerto"),
         ("playa", "playa", "Playa"), ("moto", "moto", "Moto"), ("lancha", "agua", "Lancha"), ("barco", "agua", "Barco"),
         ("pantano", "naturaleza", "Pantanos"), ("caimán", "naturaleza", "Pantanos de Leonida"), ("cocodrilo", "naturaleza", "Pantanos de Leonida"),
         ("vice city", "skyline", "Vice City"), ("váis síti", "skyline", "Vice City"), ("miami", "skyline", "Vice City"),
         ("mapa", "skyline", "Leonida"), ("leonida", "skyline", "Leonida"), ("noche", "noche", "De noche"),
         ("auto deportivo", "deportivo", "Autos"), ("autos", "deportivo", "Autos"), ("camión", "camion", "Camión")]
GTA = re.compile(r"\bgta\s*(6|vi|seis)\b", re.I)

def _round(im, r):
    m = Image.new("L", im.size, 0); ImageDraw.Draw(m).rounded_rectangle([0, 0, im.size[0] - 1, im.size[1] - 1], r, fill=255)
    im = im.convert("RGBA"); im.putalpha(m); return im

def flag_img(code, w):
    k = ("f", code, w)
    if k not in _cache:
        im = Image.open(f"{HERE}/img/flags/{code}.png").convert("RGB"); h = int(w * 3 / 4)
        _cache[k] = _round(im.resize((w, h), Image.LANCZOS), int(w * .06))
    return _cache[k]

def frame_img(tag, w, h):
    k = ("c", tag, w, h)
    if k not in _cache:
        idx = json.load(open(f"{ROOT}/clips_h/index.json"))
        pool = [e for e in idx if tag in e["tags"] and "sensible" not in e["tags"] and "interfaz" not in e["tags"]] or \
               [e for e in idx if "skyline" in e["tags"] and "sensible" not in e["tags"] and "interfaz" not in e["tags"]]
        e = pool[int(hashlib.md5(tag.encode()).hexdigest(), 16) % len(pool)]
        out = f"/tmp/_card_{tag}.png"
        subprocess.run(["ffmpeg", "-v", "error", "-y", "-ss", "3", "-i", f"{ROOT}/clips_h/{e['file']}", "-frames:v", "1",
                        "-vf", f"crop=iw*0.84:ih*0.80:iw*0.08:0,scale={w}:{h}:force_original_aspect_ratio=increase,crop={w}:{h}", out], check=True)
        im = Image.open(out).convert("RGB")
        _cache[k] = _round(im, int(w * .05))
    return _cache[k]

def _place(ov, im, cx, cy, k):
    if k <= 0.02: return
    w, h = max(4, int(im.size[0] * k)), max(4, int(im.size[1] * k)); im2 = im.resize((w, h))
    d = ImageDraw.Draw(ov); x, y = int(cx - w / 2), int(cy - h / 2); b = max(3, int(8 * k))
    d.rounded_rectangle([x - b + 10, y - b + 14, x + w + b + 10, y + h + b + 14], int(w * .06), fill=(0, 0, 0, 120))
    d.rounded_rectangle([x - b, y - b, x + w + b, y + h + b], int(w * .06), fill=(255, 255, 255, 255))
    ov.alpha_composite(im2, (x, y)); return (x, y, w, h)

def draw_flag(ov, codes, cx, cy, w, k, font_fn):
    gap = int(w * 1.15); n = len(codes)
    for i, c in enumerate(codes):
        _place(ov, flag_img(c, w), cx + (i - (n - 1) / 2) * gap, cy, k)

def draw_card(ov, tag, cap, cx, cy, w, k, font_fn, colors):
    h = int(w * 9 / 16); r = _place(ov, frame_img(tag, w, h), cx, cy, k)
    if r and cap and k > 0.5:
        x, y, ww, hh = r; f = font_fn(int(w * 0.075)); tw = f.getlength(cap) + 50
        d = ImageDraw.Draw(ov); yy = y + hh + int(w * 0.02)
        d.rounded_rectangle([cx - tw / 2, yy, cx + tw / 2, yy + int(w * 0.11)], int(w * .05), fill=colors["pink"] + (255,))
        d.text((cx, yy + int(w * 0.055)), cap, font=f, fill=(255, 255, 255, 255), anchor="mm")

def auto(scenes, durs_voice, W, H, vertical=True):
    cx, cy = (W // 2, int(H * 0.72)) if vertical else (int(W * 0.80), int(H * 0.40))
    prev = False; gta_done = False
    for sc, dv in zip(scenes, durs_voice):
        if sc.get("noauto") or sc.get("bg") == "dark" or any(e["type"] in ("flag", "card", "photo") for e in sc["els"]): prev = True; continue
        say = sc["say"]; low = say.lower(); n = max(1, len(say))
        flags = []
        for k, c in FLAGS:
            i = low.find(k)
            if i >= 0 and c not in [x[1] for x in flags]: flags.append((i, c))
        flags.sort()
        if flags:
            t = 0.25 + dv * flags[0][0] / n
            sc["els"].append({"type": "flag", "codes": [c for _, c in flags[:2]], "at": round(t, 2), "until": round(min(t + 2.6, dv + 0.6), 2), "x": cx, "y": cy})
            prev = True; continue
        prev = False

def draw_photo(ov, path, cap, cx, cy, w, k, font_fn, colors):
    key = ("p", path, w)
    if key not in _cache:
        im = Image.open(path).convert("RGB"); h = int(w * 3 / 4)
        r = max(w / im.size[0], h / im.size[1]); im = im.resize((int(im.size[0] * r) + 1, int(im.size[1] * r) + 1), Image.LANCZOS)
        l, t = (im.size[0] - w) // 2, (im.size[1] - h) // 2
        _cache[key] = _round(im.crop((l, t, l + w, t + h)), int(w * .05))
    r = _place(ov, _cache[key], cx, cy, k)
    if r and cap and k > 0.5:
        x, y, ww, hh = r; f = font_fn(int(w * 0.075)); tw = f.getlength(cap) + 50
        d = ImageDraw.Draw(ov); yy = y + hh + int(w * 0.02)
        d.rounded_rectangle([cx - tw / 2, yy, cx + tw / 2, yy + int(w * 0.11)], int(w * .05), fill=colors["pink"] + (255,))
        d.text((cx, yy + int(w * 0.055)), cap, font=f, fill=(255, 255, 255, 255), anchor="mm")
