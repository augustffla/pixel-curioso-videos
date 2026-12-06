"""Genera 3 miniaturas distintas (1280x720) para la prueba A/B de YouTube.
Uso: python3 miniaturas.py mini.json carpeta_salida
mini.json = {"bg_tags": ["deportivo","atardecer","skyline"],            # un clip de fondo por miniatura (clips_h)
  "A": {"lines": [["16 DATOS DE GTA 6",140,"white"]], "pills": [["REAL","teal"],["FALSO","pink"]], "bottom": ["¿CUÁNTOS ACERTÁS?",100,"orange"]},
  "B": {"lines": [["¿REAL O FALSO?",170,"orange"],["GTA 6 tiene un solo protagonista",80,"white"]], "pills": [["?","pink"]]},
  "C": {"lines": [["4 SUELDOS",200,"pink"],["para jugar GTA 6",90,"white"]], "pills": [], "bottom": ["¿Y en tu país?",90,"teal"]}}
Colores: white, orange, teal, pink, dim. Máx. ~4 palabras grandes por línea: se leen en el celular.
"""
import sys, os, json, subprocess, numpy as np
from PIL import Image, ImageDraw
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import engine_wide as E
CL = E.CLIPS
cfg_dark = 1.0

def bg(tag, k):
    idx = json.load(open(os.path.join(CL, "index.json")))
    pool = [e for e in idx if tag in e["tags"] and "interfaz" not in e["tags"] and "sensible" not in e["tags"]] or \
           [e for e in idx if "interfaz" not in e["tags"] and "sensible" not in e["tags"]]
    f = pool[k % len(pool)]["file"]
    subprocess.run(["ffmpeg", "-v", "error", "-y", "-ss", "3", "-i", os.path.join(CL, f), "-frames:v", "1",
                    "-vf", "crop=iw*0.84:ih*0.84:iw*0.08:0,scale=1920:1080", "/tmp/_bgf.png"], check=True)
    a = np.array(Image.open("/tmp/_bgf.png").convert("RGB")).astype(np.float32); g = a.mean(axis=2, keepdims=True); a = (g + (a - g) * 1.4) * 1.05
    return Image.fromarray(np.clip(a, 0, 255).astype(np.uint8)).convert("RGBA")

def big(d, t, y, size, col):
    while size > 40 and E.F(size).getlength(t) > 1780: size -= 4
    f = E.F(size); sw = max(6, size // 9)
    d.text((960 + 10, y + 12), t, font=f, fill=(0, 0, 0, 170), anchor="mm", stroke_width=sw, stroke_fill=(0, 0, 0, 170))
    d.text((960, y), t, font=f, fill=tuple(col) + (255,), anchor="mm", stroke_width=sw, stroke_fill=(0, 0, 0, 255))

def pill(d, txt, cx, cy, col, size=130):
    f = E.F(size); w = f.getlength(txt) + 90
    d.rounded_rectangle([cx - w / 2, cy - size * 0.62, cx + w / 2, cy + size * 0.62], 40, fill=E.C[col] + (240,))
    d.text((cx, cy), txt, font=f, fill=(255, 255, 255, 255), anchor="mm")

def make(cfg, tag, k, out):
    im = bg(tag, k); ov = Image.new("RGBA", im.size, (0, 0, 0, 0)); d = ImageDraw.Draw(ov)
    y = 190
    for t, size, col in cfg.get("lines", []):
        big(d, t, y, size, E.C[col]); y += int(size * 1.15)
    pills = cfg.get("pills", [])
    if pills:
        py = max(y + 110, 520); n = len(pills)
        for i, (t, col) in enumerate(pills): pill(d, t, int(1920 * (i + 1) / (n + 1)), py, col)
        y = py + 150
    if cfg.get("bottom"):
        t, size, col = cfg["bottom"]; big(d, t, max(y + 40, 820), size, E.C[col])
    im.alpha_composite(ov); im.convert("RGB").resize((1280, 720)).save(out, quality=92)

if __name__ == "__main__":
    cfg = json.load(open(sys.argv[1])); od = sys.argv[2]; os.makedirs(od, exist_ok=True)
    tags = cfg.get("bg_tags", ["manejo", "atardecer", "skyline"])
    for i, k in enumerate("ABC"):
        if k in cfg: make(cfg[k], tags[i % len(tags)], 2 + i * 3, os.path.join(od, f"miniatura_{k}.jpg"))
    print("ok")
