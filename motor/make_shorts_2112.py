import json
def T(t, y, size=80, color="white", at=0.0, font="black"): return {"type": "text", "t": t, "y": y, "size": size, "color": color, "at": at, "font": font}

# 12:00 — países + manejar (lo que más rinde en TikTok): casco en moto. Florida: Fla. Stat. 316.211(3)(b) (2026 Florida Statutes,
# flsenate.gov) y FDOT: mayores de 21 pueden andar sin casco si tienen un seguro con al menos 10.000 dólares de beneficios médicos;
# menores de 21, casco siempre. Uruguay: obligatorio para conductor y acompañante (UNASEV, gub.uy). España: obligatorio desde 1992
# (Mapfre). Argentina, Chile y México fuera (no se verificó con fuente; México varía por estado según El Orden Mundial/OMS).
# Los clips de moto (c855–c862) muestran a Jason SIN casco: la referencia visual es exacta.
s1 = {"slug": "pixel_curioso_moto_sin_casco", "bg_tags": ["moto", "autopista"], "scenes": [
 {"say": "En la Florida de GTA 6, podés andar en moto sin casco.", "noauto": True, "clip": "c861.mp4",
  "els": [T("SIN CASCO", 450, 190, "orange"), T("EN MOTO", 640, 130, "white", 0.2), T("en la Florida de GTA 6", 800, 66, "white", 0.4, "bold")]},
 {"say": "Si tenés más de veintiún años y un seguro médico de diez mil dólares, el casco es opcional.", "bg": "dark", "noauto": True,
  "els": [{"type": "versus", "title": "¿CASCO OBLIGATORIO?", "a": {"label": "Menos de 21", "val": "SÍ", "sub": "siempre"},
           "b": {"label": "Más de 21", "val": "NO", "sub": "con seguro"}, "at": 0.2}]},
 {"say": "En Uruguay y en España, no hay seguro que te salve: el casco es obligatorio siempre.", "noauto": True, "clip": "c858.mp4",
  "els": [{"type": "flag", "codes": ["uy", "es"], "at": 0.3, "x": 540, "y": 430}, T("OBLIGATORIO", 680, 140, "teal", 1.2), T("SIEMPRE", 850, 120, "orange", 2.4)]},
 {"say": "Ojo: usalo igual. ¿Y en tu país, es obligatorio? Decime de dónde sos.", "noauto": True, "clip": "c855.mp4",
  "els": [T("¿Y EN TU PAÍS?", 470, 130, "teal", 0.1), T("¿ES OBLIGATORIO?", 640, 110, "orange", 1.4), T("decime de dónde sos", 800, 66, "white", 2.0, "bold")]},
]}

# 20:00 — "vos" + secreto raro y visual: el bloque de Mario. Ruinas de piedra en el bosque de Lummox County (suroeste de Moreau,
# al norte de Vice City); un bloque casi invisible flotando arriba; golpeándolo desde abajo se rompe con un sonido tipo Mario y caen
# dos gorras: J para Jason y L para Lucía (Kotaku 23/11, Nintendo Life 23/11, Nintendo Wire 23/11, Gfinity 26/11). Colores: las fuentes
# no coinciden → no se dicen. Que haga falta fumar antes (Gfinity, Nintendo Wire) no lo dicen Kotaku ni Nintendo Life → no se usa.
s2 = {"slug": "pixel_curioso_bloque_mario", "bg_tags": ["naturaleza", "agua"], "scenes": [
 {"say": "En GTA 6 hay un bloque de Mario escondido.", "noauto": True, "clip": "c470.mp4",
  "els": [T("UN BLOQUE", 440, 150, "white"), T("DE MARIO", 620, 170, "orange"), T("escondido en GTA 6", 790, 70, "white", 0.3, "bold")]},
 {"say": "Está arriba de unas ruinas, en un bosque al norte de Váis Síti. Y es casi invisible.", "noauto": True, "clip": "c482.mp4",
  "els": [T("UNAS RUINAS", 450, 130, "white", 0.1), T("EN EL BOSQUE", 620, 120, "teal", 1.6), T("CASI INVISIBLE", 790, 110, "orange", 3.6)]},
 {"say": "Saltás, le pegás desde abajo, y se rompe. Como en Mario.", "bg": "dark", "noauto": True,
  "els": [T("SALTÁS", 440, 150, "white", 0.1), T("¡PUM!", 650, 220, "orange", 1.4), T("como en Mario", 860, 80, "teal", 2.6, "bold")]},
 {"say": "Y caen dos gorras: una con la jota, para Jason, y otra con la ele, para Lucía.", "bg": "dark", "noauto": True,
  "els": [{"type": "versus", "title": "DOS GORRAS", "a": {"label": "Jason", "val": "J", "sub": "gorra"},
           "b": {"label": "Lucía", "val": "L", "sub": "gorra"}, "at": 0.2}]},
 {"say": "¿Te animás a buscarlo? Sí o no.", "noauto": True, "clip": "c465.mp4",
  "els": [T("¿TE ANIMÁS", 470, 130, "teal", 0.1), T("A BUSCARLO?", 640, 130, "orange", 0.4), T("sí o no", 800, 80, "white", 1.2, "bold")]},
]}
for s in (s1, s2):
    json.dump(s, open(f"../specs/{s['slug'].replace('pixel_curioso_', '')}.json", "w"), ensure_ascii=False, indent=1)
print("ok")
