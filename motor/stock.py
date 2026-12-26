"""Fotos y videos REALES (gratis, uso libre) para mostrar lo que se nombra: "limones" → limones.
Proveedor: Pixabay con PIXABAY_API_KEY (dominios pixabay.com y cdn.pixabay.com), o Pexels con PEXELS_API_KEY
(api.pexels.com, images.pexels.com, videos.pexels.com). Pexels pausó las claves nuevas en dic/2026: hoy va Pixabay.
Sin clave o sin red: no rompe nada, simplemente no pone el recurso (y lo anota en stock.txt).

En el spec (buscar SIEMPRE en inglés, 1–3 palabras concretas):
- Foto que entra de golpe con borde:  {"type": "photo", "q": "lemons", "cap": "Limones", "at": 1.2, "until": 3.0}
  (opcional "x", "y", "w"; por defecto centrada arriba del texto)
- Clip de video real como uno de los cortes de fondo de la escena:  "stock_video": "flamingo"  (a nivel de escena)
Reglas: solo cosas del mundo real (animales, comida, lugares, plata, objetos). Nada de logos, marcas ni personas famosas.
Máximo 1 recurso por escena, y no en todas las escenas."""
import os, json, random, urllib.request, urllib.parse, hashlib
HERE = os.path.dirname(os.path.abspath(__file__)); CACHE = os.environ.get("PC_STOCK", "/tmp/pc_stock")
API = "https://api.pexels.com/v1"; _log = []

def _get(url, key=None):
    req = urllib.request.Request(url, headers={"Authorization": key} if key else {"User-Agent": "pixel-curioso"})
    with urllib.request.urlopen(req, timeout=40) as r: return r.read()

def _save(url, ext):
    os.makedirs(CACHE, exist_ok=True)
    p = os.path.join(CACHE, hashlib.md5(url.encode()).hexdigest()[:16] + ext)
    if not os.path.exists(p): open(p, "wb").write(_get(url))
    return p

PXB = "https://pixabay.com/api/"

def _pxb(kind, q):
    key = os.environ["PIXABAY_API_KEY"]
    qs = {"key": key, "q": q, "safesearch": "true", "per_page": 12}
    if kind == "photo": qs.update(image_type="photo", orientation="horizontal")
    return json.loads(_get((PXB if kind == "photo" else PXB + "videos/") + "?" + urllib.parse.urlencode(qs))).get("hits", [])

def photo(q, vertical=True, used=None):
    if os.environ.get("PIXABAY_API_KEY"):
        try:
            hs = [h for h in _pxb("photo", q) if h["id"] not in (used or set())][:4]
            if not hs: _log.append(f"sin resultados de foto para '{q}'"); return None
            h = random.choice(hs); (used or set()).add(h["id"])
            return _save(h.get("largeImageURL") or h["webformatURL"], ".jpg")
        except Exception as ex: _log.append(f"foto '{q}': {ex}"); return None
    key = os.environ.get("PEXELS_API_KEY")
    if not key: _log.append(f"sin PIXABAY_API_KEY ni PEXELS_API_KEY: foto '{q}' omitida"); return None
    try:
        d = json.loads(_get(f"{API}/search?" + urllib.parse.urlencode({"query": q, "per_page": 8, "orientation": "landscape"}), key))
        ph = [p for p in d.get("photos", []) if p["id"] not in (used or set())][:4]
        if not ph: _log.append(f"sin resultados de foto para '{q}'"); return None
        p = random.choice(ph); (used or set()).add(p["id"])
        return _save(p["src"]["large"], ".jpg")
    except Exception as ex: _log.append(f"foto '{q}': {ex}"); return None

def video(q, vertical=True, used=None):
    if os.environ.get("PIXABAY_API_KEY"):
        try:
            hs = [h for h in _pxb("video", q) if h["id"] not in (used or set()) and h.get("duration", 0) >= 3]
            if vertical: hs.sort(key=lambda h: h["videos"]["medium"]["height"] < h["videos"]["medium"]["width"])  # verticales primero
            hs = hs[:4]
            if not hs: _log.append(f"sin resultados de video para '{q}'"); return None
            h = random.choice(hs); (used or set()).add(h["id"])
            v = h["videos"]; f = v.get("large") if v.get("large", {}).get("url") else v["medium"]
            return _save(f["url"], ".mp4")
        except Exception as ex: _log.append(f"video '{q}': {ex}"); return None
    key = os.environ.get("PEXELS_API_KEY")
    if not key: _log.append(f"sin PIXABAY_API_KEY ni PEXELS_API_KEY: video '{q}' omitido"); return None
    try:
        d = json.loads(_get(f"{API}/videos/search?" + urllib.parse.urlencode(
            {"query": q, "per_page": 8, "orientation": "portrait" if vertical else "landscape"}), key))
        vs = [v for v in d.get("videos", []) if v["id"] not in (used or set()) and v.get("duration", 0) >= 3][:4]
        if not vs: _log.append(f"sin resultados de video para '{q}'"); return None
        v = random.choice(vs); (used or set()).add(v["id"])
        target = 1920 if vertical else 1080
        fs = [f for f in v["video_files"] if f.get("file_type") == "video/mp4" and f.get("height")]
        fs.sort(key=lambda f: (f["height"] > target * 1.2, abs(f["height"] - target)))
        return _save(fs[0]["link"], ".mp4") if fs else None
    except Exception as ex: _log.append(f"video '{q}': {ex}"); return None

def prepare(scenes, W, H, vertical=True, outdir=None):
    """Baja lo que pide el spec. Fotos → e["_file"]; videos → segundo corte del fondo de la escena."""
    used = set()
    for sc in scenes:
        for e in list(sc.get("els", [])):
            if e.get("type") != "photo": continue
            f = e.get("file") or photo(e.get("q", ""), vertical, used)
            if f: e["_file"] = f
            else: sc["els"].remove(e)
        q = sc.get("stock_video")
        if q and sc.get("bg") != "dark":
            f = video(q, vertical, used)
            if f:
                if vertical: sc["_alts"] = [f] + sc.get("_alts", [])[:1]   # entra como 2.º corte (segundos 2–4)
                else: sc["_bg"] = f
    if outdir and _log: open(os.path.join(outdir, "stock.txt"), "w").write("\n".join(_log) + "\n")
