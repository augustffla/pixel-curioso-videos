import json
def T(t, y, size=80, color="white", at=0.0, font="black"): return {"type": "text", "t": t, "y": y, "size": size, "color": color, "at": at, "font": font}
def P(t, y, at=0.1, size=100): return {"type": "pop", "t": t, "y": y, "at": at, "size": size}

# 12:00 — real o falso de 1 dato (premios de esta noche)
s1 = {"slug": "pixel_curioso_rof_zelda_1998", "bg_tags": ["noche", "skyline", "deportivo"], "scenes": [
 {"say": "¿Real o falso? Esta noche, GTA 6 compite contra un juego de mil novecientos noventa y ocho.", "noauto": True,
  "els": [T("¿REAL O FALSO?", 420, 100, "white"), T("VS UN JUEGO", 590, 140, "teal"), T("DE 1998", 760, 180, "orange")]},
 {"say": "Real, a medias. Es el Zelda de la ocarina: salió en el noventa y ocho, y este año volvió en versión nueva.", "bg": "dark", "noauto": True,
  "els": [P("REAL… A MEDIAS", 380, 0.1, 96),
          {"type": "timeline", "items": [["1998", "original"], ["2026", "versión nueva"], ["HOY", "premios"]], "at": 1.2}]},
 {"say": "Y pelean por el juego del año. GTA 6 tiene ocho nominaciones. Zelda, cuatro.", "bg": "dark", "noauto": True,
  "els": [{"type": "versus", "title": "Nominaciones", "a": {"label": "GTA VI", "val": "8", "sub": "premios"}, "b": {"label": "Zelda", "val": "4", "sub": "premios"}, "at": 0.2}]},
 {"say": "¿Quién gana esta noche? Comentá: ¿GTA o Zelda?", "noauto": True,
  "els": [T("¿QUIÉN GANA?", 480, 130, "teal", 0.1), T("GTA o ZELDA", 650, 90, "white", 0.6)]},
]}

# 17:00 — países (reservas vs población)
s2 = {"slug": "pixel_curioso_reservas_paises", "bg_tags": ["avion", "playa", "skyline"], "scenes": [
 {"say": "Antes de salir, GTA 6 ya había vendido treinta y dos millones y medio de copias.", "noauto": True,
  "els": [T("32,5 M", 480, 210, "orange"), T("ANTES DE SALIR", 680, 110, "white")]},
 {"say": "Eso es más que toda la gente de Chile, Uruguay y Paraguay juntos.", "bg": "dark", "noauto": True,
  "els": [{"type": "people_vs", "a": {"label": "Chile + Uruguay + Paraguay", "val": 28, "flag": "cl"}, "b": {"label": "Reservas de GTA 6", "val": 32.5}, "unit": 4, "suf": " M", "at": 0.2}]},
 {"say": "En Uruguay serían nueve copias por persona. En Argentina, siete de cada diez. Y en México, uno de cada cuatro.", "noauto": True,
  "els": [{"type": "flag", "codes": ["uy"], "at": 0.1, "until": 2.4, "x": 540, "y": 1330}, T("URUGUAY", 430, 96, "white", 0.1), T("9 POR PERSONA", 560, 110, "orange", 0.4),
          {"type": "flag", "codes": ["ar"], "at": 2.5, "until": 4.6, "x": 540, "y": 1330}, T("ARGENTINA: 7 de 10", 730, 84, "teal", 2.5),
          {"type": "flag", "codes": ["mx"], "at": 4.7, "x": 540, "y": 1330}, T("MÉXICO: 1 de 4", 860, 84, "teal", 4.7)]},
 {"say": "¿Vos lo reservaste o lo compraste después? Decime de dónde sos.", "noauto": True,
  "els": [T("¿LO RESERVASTE?", 480, 116, "teal", 0.1), T("decime de dónde sos", 640, 66, "white", 0.6, "bold")]},
]}

# 20:00 — "vos"/curiosidad (la actriz de Lucía, premios de esta noche)
s3 = {"slug": "pixel_curioso_actriz_lucia", "bg_tags": ["playa", "atardecer", "ciudad"], "scenes": [
 {"say": "Rockstar nunca dijo quién hace de Lucía. Pero los premios la delataron.", "noauto": True,
  "els": [T("¿QUIÉN ES", 470, 150, "white"), T("LUCÍA?", 640, 190, "orange")]},
 {"say": "En la lista de mejor actuación apareció Manni Pérez, por GTA 6. La única del juego en esa categoría.", "noauto": True,
  "els": [T("MEJOR ACTUACIÓN", 430, 96, "white", 0.1), T("MANNI L. PEREZ", 590, 110, "orange", 1.2), T("por GTA VI", 730, 72, "teal", 2.0, "bold")]},
 {"say": "Los fans sospechaban de ella hace rato. Y ella siempre esquivó las preguntas.", "noauto": True,
  "els": [T("LOS FANS", 450, 120, "white", 0.1), T("YA SOSPECHABAN", 610, 110, "teal", 0.8)]},
 {"say": "Esta noche compite contra otros cuatro actores. ¿Gana Lucía? Comentá.", "bg": "dark", "noauto": True,
  "els": [{"type": "versus", "title": "Mejor actuación", "a": {"label": "Lucía", "val": "1", "sub": "GTA VI"}, "b": {"label": "Rivales", "val": "4", "sub": "otros juegos"}, "at": 0.2},
          T("¿GANA LUCÍA?", 1500, 100, "teal", 2.2)]},
]}
s1["scenes"][0]["clip"] = "c337.mp4"; s2["scenes"][0]["clip"] = "c339.mp4"
for k, c in enumerate(["c225.mp4", "c294.mp4", "c354.mp4"]): s3["scenes"][k]["clip"] = c
for s, f in ((s1, "specs/rof_zelda.json"), (s2, "specs/reservas_paises.json"), (s3, "specs/actriz_lucia.json")):
    json.dump(s, open("../" + f, "w"), ensure_ascii=False, indent=1)
print("ok")
