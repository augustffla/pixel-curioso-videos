"""Apoyos visuales automáticos: cuando la voz nombra algo, aparece un ícono (emoji tipo sticker) o un sello.
Se agregan solos a cada escena según las palabras del guion. En el spec se puede:
  - poner "noauto": true en una escena para que no agregue nada,
  - agregar a mano {"type": "emoji", "e": "🐊", "at": 1.2} o {"type": "badge", "t": "GTA VI", "at": 0.5}.
NO se usan logos oficiales (marcas registradas): para GTA VI se muestra un sello propio del canal."""
import os, re
from PIL import Image, ImageDraw, ImageFont
HERE = os.path.dirname(os.path.abspath(__file__))
_FONT = next(p for p in [f"{HERE}/fonts/NotoColorEmoji.ttf", "/usr/share/fonts/truetype/noto/NotoColorEmoji.ttf"] if os.path.exists(p))
_cache = {}

FLAGS = {"uruguay": "🇺🇾", "argentin": "🇦🇷", "méxico": "🇲🇽", "mexic": "🇲🇽", "chile": "🇨🇱", "españa": "🇪🇸", "perú": "🇵🇪",
         "colombia": "🇨🇴", "brasil": "🇧🇷", "estados unidos": "🇺🇸", "japón": "🇯🇵", "venezuela": "🇻🇪", "paraguay": "🇵🇾",
         "bolivia": "🇧🇴", "ecuador": "🇪🇨", "francia": "🇫🇷", "inglaterra": "🇬🇧", "reino unido": "🇬🇧", "alemania": "🇩🇪"}
WORDS = [  # (raíz de palabra, emoji) — el primero que aparece gana
    ("dólar", "💵"), ("dolar", "💵"), ("plata", "💸"), ("pesos", "💸"), ("sueldo", "💰"), ("salario", "💰"), ("millones", "💰"),
    ("precio", "🏷️"), ("cuesta", "🏷️"), ("vale", "🏷️"), ("récord", "🏆"), ("record", "🏆"), ("guinness", "🏆"), ("premio", "🏆"),
    ("año", "📅"), ("días", "📅"), ("horas", "⏰"), ("minuto", "⏱️"), ("segundo", "⏱️"),
    ("consola", "🎮"), ("playstation", "🎮"), ("pléistéishon", "🎮"), ("ps5", "🎮"), ("xbox", "🎮"), ("équis box", "🎮"), ("jug", "🎮"),
    ("tráiler", "🎬"), ("trailer", "🎬"), ("película", "🎬"), ("cine", "🎬"), ("vistas", "👀"), ("youtube", "▶️"),
    ("caimán", "🐊"), ("caiman", "🐊"), ("cocodrilo", "🐊"), ("tiburón", "🦈"), ("animal", "🐾"), ("perro", "🐶"),
    ("avión", "✈️"), ("aviones", "✈️"), ("auto", "🚗"), ("autos", "🚗"), ("moto", "🏍️"), ("barco", "🚤"), ("lancha", "🚤"),
    ("playa", "🏖️"), ("mapa", "🗺️"), ("ciudad", "🏙️"), ("florida", "🌴"), ("miami", "🌴"), ("vice", "🌴"),
    ("policía", "🚓"), ("policia", "🚓"), ("música", "🎵"), ("canción", "🎵"), ("radio", "📻"), ("celular", "📱"), ("teléfono", "📱"),
    ("internet", "🌐"), ("mundo", "🌎"), ("planeta", "🌎"), ("personas", "👥"), ("gente", "👥"), ("habitantes", "👥"), ("jugadores", "👥"),
    ("falso", "❌"), ("mentira", "❌"), ("real", "✅"), ("verdad", "✅"), ("secreto", "🤫"), ("increíble", "🤯"), ("locura", "🤯"),
    ("comida", "🍔"), ("fútbol", "⚽"), ("futbol", "⚽"), ("messi", "⚽"), ("tenis", "🎾"), ("golf", "⛳"),
]
GTA = re.compile(r"\bgta\s*(6|vi|seis)\b", re.I)

def emoji_img(ch, px):
    key = (ch, px)
    if key not in _cache:
        f = ImageFont.truetype(_FONT, 109)
        im = Image.new("RGBA", (160, 160), (0, 0, 0, 0))
        ImageDraw.Draw(im).text((80, 80), ch, font=f, embedded_color=True, anchor="mm")
        bb = im.getbbox() or (0, 0, 160, 160)
        _cache[key] = im.crop(bb).resize((px, px), Image.LANCZOS)
    return _cache[key]

def sticker(ov, ch, cx, cy, size, k):
    """Emoji sobre un círculo blanco con sombra, con rebote k (0..1+)."""
    if k <= 0.02: return
    r = int(size * 0.62 * k); d = ImageDraw.Draw(ov)
    d.ellipse([cx - r + 8, cy - r + 12, cx + r + 8, cy + r + 12], fill=(0, 0, 0, 110))
    d.ellipse([cx - r, cy - r, cx + r, cy + r], fill=(255, 255, 255, 245))
    px = max(8, int(size * 0.82 * k)); im = emoji_img(ch, px)
    ov.alpha_composite(im, (int(cx - px / 2), int(cy - px / 2)))

def badge(ov, txt, cx, cy, size, k, font_fn, colors):
    if k <= 0.02: return
    d = ImageDraw.Draw(ov); f = font_fn(max(10, int(size * k)))
    w = f.getlength(txt) + 70 * k; h = size * 1.25 * k
    d.rounded_rectangle([cx - w / 2 + 8, cy - h / 2 + 12, cx + w / 2 + 8, cy + h / 2 + 12], int(h * .3), fill=(0, 0, 0, 120))
    d.rounded_rectangle([cx - w / 2, cy - h / 2, cx + w / 2, cy + h / 2], int(h * .3), fill=colors["pink"] + (255,),
                        outline=(255, 255, 255, 255), width=max(2, int(6 * k)))
    d.text((cx, cy + 2), txt, font=f, fill=(255, 255, 255, 255), anchor="mm")

def auto(scenes, durs_voice, W, H, vertical=True):
    """Agrega elementos 'emoji'/'badge' a cada escena según el texto hablado."""
    slots = [(0.22, 0.70), (0.78, 0.70), (0.22, 0.80), (0.78, 0.80)] if vertical else [(0.12, 0.55), (0.88, 0.55), (0.12, 0.30), (0.88, 0.30)]
    for sc, dv in zip(scenes, durs_voice):
        if sc.get("noauto"): continue
        say = sc["say"]; low = say.lower(); n = max(1, len(say)); found = []
        for m in GTA.finditer(say): found.append((m.start(), "badge", "GTA VI"))
        for k, fl in FLAGS.items():
            i = low.find(k)
            if i >= 0: found.append((i, "emoji", fl))
        for k, em in WORDS:
            m = re.search(r"\b" + re.escape(k), low)
            if m: found.append((m.start(), "emoji", em))
        found.sort(); used, last, out = set(), -9, []
        for pos, typ, val in found:
            t = 0.25 + dv * pos / n
            if val in used or t - last < 1.1: continue
            used.add(val); last = t; out.append((t, typ, val))
            if len(out) >= 3: break
        for j, (t, typ, val) in enumerate(out):
            fx, fy = slots[j % len(slots)]
            el = {"type": typ, "at": round(t, 2), "until": round(t + 1.8, 2), "x": int(W * fx), "y": int(H * fy)}
            el["e" if typ == "emoji" else "t"] = val
            sc["els"].append(el)
