"""Animaciones propias (motion graphics) para escenas de "dato": fondo oscuro de marca + gráficos animados.
Uso en una escena del Short:  "bg": "dark"  (en vez de clip) y en "els" alguno de estos:
  {"type":"people_vs","a":{"label":"Brasil","val":213,"flag":"br"},"b":{"label":"Copias de GTA 5","val":230},"unit":10,"suf":" M","at":0.3}
      -> dos grupos de íconos que se llenan (personas vs cajas de juego), cada ícono = unit; contadores al lado.
  {"type":"money","to":3790,"pre":"US$ ","suf":" M","at":0.3,"dur":2.5}
      -> fajos de billetes que se apilan y vuelan mientras sube el contador.
  {"type":"versus","a":{"label":"GTA 5","val":"265 M"},"b":{"label":"GTA 6","val":"+1.000 M"},"title":"Costo","at":0.2}
      -> dos paneles que entran de los costados y un "VS" que golpea al medio.
  {"type":"flagfill","flag":"ar","pct":78,"label":"de los jugadores","at":0.3}
      -> bandera gigante que se va llenando de color de abajo hacia arriba hasta el %.
  {"type":"timeline","items":[["2013","GTA 5"],["2023","Tráiler 1"],["2026","GTA 6"]],"at":0.2}
      -> línea de tiempo que se dibuja con puntos que aparecen.
No dibujar logos ni personajes oficiales (marcas registradas / derechos)."""
import math, os
from PIL import Image, ImageDraw
HERE = os.path.dirname(os.path.abspath(__file__))
TYPES = {"people_vs", "money", "versus", "flagfill", "timeline", "stamp"}

def _c(x, a=0.0, b=1.0): return max(a, min(b, x))
def _ease(x): x = _c(x); return 1 - (1 - x) ** 3
def _back(x):
    x = _c(x); c1 = 1.70158; c3 = c1 + 1; return 1 + c3 * (x - 1) ** 3 + c1 * (x - 1) ** 2

def dark_bg(t, W, H):
    """Fondo oscuro de marca con brillo que respira y partículas que suben."""
    im = Image.new("RGB", (W, H), (14, 8, 28)); d = ImageDraw.Draw(im, "RGBA")
    pulse = 0.5 + 0.5 * math.sin(t * 1.6)
    for r, a in ((int(W * .9), 22), (int(W * .6), 30), (int(W * .35), 40)):
        d.ellipse([W / 2 - r, H * .42 - r, W / 2 + r, H * .42 + r], fill=(120, 40, 190, int(a * (0.7 + 0.3 * pulse))))
    for i in range(46):
        x = (i * 97.3) % W; sp = 40 + (i * 13) % 70; y = H - ((t * sp + i * 211) % (H + 40))
        s = 2 + i % 4; d.ellipse([x - s, y - s, x + s, y + s], fill=(255, 255, 255, 40 + (i * 7) % 60))
    return im

def _person(d, cx, cy, s, col):
    d.ellipse([cx - s * .28, cy - s * .62, cx + s * .28, cy - s * .06], fill=col)
    d.rounded_rectangle([cx - s * .42, cy, cx + s * .42, cy + s * .62], int(s * .2), fill=col)

def _case(d, cx, cy, s, col):
    d.rounded_rectangle([cx - s * .36, cy - s * .55, cx + s * .36, cy + s * .55], int(s * .08), fill=col)
    d.rectangle([cx - s * .36, cy - s * .55, cx + s * .36, cy - s * .38], fill=(255, 255, 255, 230))
    d.ellipse([cx - s * .16, cy - s * .05, cx + s * .16, cy + s * .27], outline=(255, 255, 255, 200), width=max(2, int(s * .05)))

def _flag(code, w):
    p = f"{HERE}/img/flags/{code}.png"
    return Image.open(p).convert("RGBA").resize((w, int(w * .75))) if os.path.exists(p) else None

def _fmt(v, dec=0):
    s = f"{v:,.{dec}f}".replace(",", "X").replace(".", ",").replace("X", "."); return s

def draw(ov, e, t, W, H, F, C, text_fn):
    lt = t - e.get("at", 0)
    if lt < 0: return
    d = ImageDraw.Draw(ov); typ = e["type"]
    if typ == "stamp": return _stamp(ov, e, lt, W, H, F, C)
    if typ == "people_vs":
        unit = e.get("unit", 10); suf = e.get("suf", "")
        cols = 4; s = 74; gx = 92
        for side, key, x0, col, icon in ((0, "a", W * .27, C["teal"], _person), (1, "b", W * .73, C["orange"], _case)):
            g = e[key]; n = math.ceil(g["val"] / unit); dl = side * 0.9
            k = _ease((lt - dl) / 0.4)
            if k <= 0: continue
            if g.get("flag"):
                fl = _flag(g["flag"], 170)
                if fl: ov.alpha_composite(fl, (int(x0 - 85), int(420 - 64 + (1 - k) * 40)))
            text_fn(d, g["label"], 560, 54, (255, 255, 255), k, bold=True, x=x0)
            shown = int(n * _c((lt - dl - 0.3) / 1.6)); rows = math.ceil(n / cols)
            for i in range(shown):
                r, c_ = divmod(i, cols)
                cx = x0 + (c_ - (cols - 1) / 2) * gx; cy = 680 + r * gx
                icon(d, cx, cy, s, col + (255,))
            v = g["val"] * _ease((lt - dl - 0.3) / 1.6)
            text_fn(d, _fmt(v) + suf, 680 + rows * gx + 40, 96, col, k, x=x0)
        if lt > 3.2:
            k = _back((lt - 3.2) / 0.4); win = "a" if e["a"]["val"] > e["b"]["val"] else "b"
            x = W * (.27 if win == "a" else .73); fy = 680 + math.ceil(max(e["a"]["val"], e["b"]["val"]) / unit / cols) * gx + 150
            text_fn(d, "GANA", fy, int(80 * k) + 1, C["pink"], 1, x=x)
        text_fn(d, f"cada ícono = {unit}{suf}", H - 300, 44, (200, 190, 230), _c(lt / 0.5), bold=True)
    elif typ == "money":
        dur = e.get("dur", 2.5); p = _ease(lt / dur); to = e["to"]
        n = int(26 * p) + 1; base = 1260
        for i in range(n):
            y = base - i * 26; x = W / 2 + math.sin(i * 1.7) * 40
            d.rounded_rectangle([x - 230, y - 22, x + 230, y + 22], 8, fill=(46, 150, 80, 255), outline=(20, 70, 35, 255), width=4)
            d.ellipse([x - 26, y - 16, x + 26, y + 16], outline=(200, 255, 200, 220), width=3)
        for j in range(6):  # billetes volando
            ph = (lt * 1.3 + j * .37) % 1.0
            if lt > 0.3:
                x = W / 2 + (j - 2.5) * 150 + math.sin(ph * 6 + j) * 50; y = 1150 - ph * 450
                d.rounded_rectangle([x - 70, y - 30, x + 70, y + 30], 6, fill=(60, 170, 95, int(230 * (1 - ph))))
        text_fn(d, e.get("pre", "") + _fmt(to * p, e.get("dec", 0)) + e.get("suf", ""), 470, 130, C["orange"], _c(lt / 0.3))
    elif typ == "versus":
        k1 = _ease(lt / 0.45); k2 = _ease((lt - 0.25) / 0.45)
        if e.get("title"): text_fn(d, e["title"], 330, 80, (255, 255, 255), k1, bold=True)
        for key, k, x0, col, dirx in (("a", k1, W * .27, C["teal"], -1), ("b", k2, W * .73, C["orange"], 1)):
            x = x0 + dirx * (1 - k) * 600; g = e[key]
            d.rounded_rectangle([x - 225, 480, x + 225, 1130], 40, fill=col + (235,))
            text_fn(d, g["label"], 600, 72, (255, 255, 255), 1, x=x)
            text_fn(d, g["val"], 820, 74, (255, 255, 255), _c((lt - 0.6) / 0.3), x=x)
            if g.get("sub"): text_fn(d, g["sub"], 960, 46, (255, 255, 255), _c((lt - 0.8) / 0.3), bold=True, x=x)
        kv = _back((lt - 0.55) / 0.35)
        if kv > 0:
            r = int(110 * kv); d.ellipse([W / 2 - r, 1250 - r, W / 2 + r, 1250 + r], fill=C["pink"] + (255,), outline=(255, 255, 255, 255), width=8)
            if r > 30: d.text((W / 2, 1252), "VS", font=F(int(r * .9)), fill=(255, 255, 255, 255), anchor="mm")
    elif typ == "flagfill":
        w = 820; fl = _flag(e["flag"], w)
        if fl is None: return
        h = fl.size[1]; x, y = int(W / 2 - w / 2), 520; k = _ease(lt / 0.4)
        gray = fl.convert("LA").convert("RGBA"); gray.putalpha(int(110 * k))
        ov.alpha_composite(gray, (x, y))
        p = _ease((lt - 0.4) / 1.8) * e["pct"] / 100; cut = int(h * (1 - p))
        if p > 0: ov.alpha_composite(fl.crop((0, cut, w, h)), (x, y + cut))
        d.rounded_rectangle([x - 6, y - 6, x + w + 6, y + h + 6], 18, outline=(255, 255, 255, int(255 * k)), width=6)
        text_fn(d, f"{int(round(100 * p))} %", y + h + 130, 150, C["orange"], k)
        if e.get("label"): text_fn(d, e["label"], y + h + 260, 62, (255, 255, 255), _c((lt - 1.0) / 0.4), bold=True)
    elif typ == "timeline":
        items = e["items"]; n = len(items); x0, x1, y = 140, W - 140, 960
        p = _ease(lt / (0.5 + 0.55 * n))
        d.line([(x0, y), (x0 + (x1 - x0) * p, y)], fill=(255, 255, 255, 220), width=10)
        for i, (yr, lab) in enumerate(items):
            fx = x0 + (x1 - x0) * (i / max(1, n - 1))
            k = _back((lt - 0.3 - i * 0.55) / 0.35)
            if k <= 0: continue
            r = int(34 * k); col = C["orange"] if i == n - 1 else C["teal"]
            d.ellipse([fx - r, y - r, fx + r, y + r], fill=col + (255,), outline=(255, 255, 255, 255), width=6)
            up = i % 2 == 0
            text_fn(d, yr, y - 150 if up else y + 150, 84, col, min(1, k), x=fx)
            text_fn(d, lab, y - 70 if up else y + 230, 50, (255, 255, 255), min(1, k), bold=True, x=fx)

def _stamp(ov, e, lt, W, H, F, C):
    """Sello REAL / FALSO que golpea girado, con sacudida."""
    word = e.get("t", "REAL"); col = C["teal"] if word.upper().startswith("REAL") else C["pink"]
    k = _c(lt / 0.22); sc = 1.9 - 0.9 * _ease(k)
    if k <= 0: return
    size = int(e.get("size", 200) * sc); f = F(size)
    w = int(f.getlength(word) + size * .7); h = int(size * 1.45)
    im = Image.new("RGBA", (w + 40, h + 40), (0, 0, 0, 0)); d = ImageDraw.Draw(im)
    d.rounded_rectangle([20, 20, w + 20, h + 20], int(size * .18), outline=col + (255,), width=max(6, size // 12))
    d.text(((w + 40) / 2, (h + 40) / 2 + 4), word, font=f, fill=col + (255,), anchor="mm")
    im = im.rotate(e.get("rot", -10), expand=True, resample=Image.BICUBIC)
    a = int(255 * min(1, k * 1.5)); im.putalpha(im.getchannel("A").point(lambda v: v * a // 255))
    shake = int(18 * math.sin(lt * 60) * max(0, 1 - lt / 0.4)) if lt > 0.2 else 0
    ov.alpha_composite(im, (int(e.get("x", W / 2) - im.size[0] / 2 + shake), int(e.get("y", H * .42) - im.size[1] / 2)))
