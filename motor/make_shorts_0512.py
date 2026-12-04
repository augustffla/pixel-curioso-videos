import json
def T(t, y, size=80, color="white", at=0.0, font="black"): return {"type": "text", "t": t, "y": y, "size": size, "color": color, "at": at, "font": font}
def P(t, y, at=0.1, size=100): return {"type": "pop", "t": t, "y": y, "at": at, "size": size}
def C(to, y, at=0.6, suffix="", prefix="", size=130, color="orange", dur=1.4): return {"type": "count", "to": to, "y": y, "at": at, "suffix": suffix, "prefix": prefix, "size": size, "color": color, "dur": dur}
s1 = {"slug": "pixel_curioso_primer_finde_record", "bg_tags": ["ciudad", "skyline", "autopista"], "scenes": [
 {"say": "Si jugaste GTA 6 el primer fin de semana, sos parte de un récord.",
  "els": [T("SI JUGASTE GTA 6", 440, 104, "orange"), T("el primer fin de semana", 590, 70, "white", 0, "bold"), T("SOS PARTE DE UN RÉCORD", 720, 84, "teal")]},
 {"say": "Solo en Pléistéishon cinco, jugaron más de treinta y nueve millones de personas.",
  "els": [T("SOLO EN PS5", 440, 90, "teal", 0.1), C(39, 620, 0.7, " MILLONES", "+"), T("de jugadores", 770, 62, "white", 1.6, "bold")]},
 {"say": "Es más gente que todo Perú.",
  "els": [T("MÁS QUE", 450, 100, "white", 0.1), P("TODO PERÚ", 620, 0.5, 110), T("Perú: ≈ 34 millones", 800, 58, "dim", 1.0, "bold")]},
 {"say": "Entre todos, jugaron seiscientos ochenta y tres millones de horas. Eso es casi ochenta mil años.",
  "els": [C(683, 450, 0.3, " M DE HORAS", "", 110), T("= casi", 610, 66, "white", 3.0, "bold"), T("80.000 AÑOS", 740, 130, "orange", 3.4)]},
 {"say": "En promedio, cada jugador le dio más de diecisiete horas, en solo unos días.",
  "els": [T("PROMEDIO POR JUGADOR", 440, 74, "teal", 0.1), C(17, 620, 0.8, " HORAS", "+", 150), T("en solo unos días", 780, 62, "white", 2.2, "bold")]},
 {"say": "¿Y vos, cuántas horas le diste? Comentá.",
  "els": [T("¿Y VOS?", 460, 130, "teal", 0.1), T("¿cuántas horas le diste?", 630, 70, "white", 0.6, "bold"), T("comentá", 740, 64, "dim", 1.0, "bold")]},
]}
s2 = {"slug": "pixel_curioso_rof_cartas_panini", "bg_tags": ["playa", "muelle", "atardecer"], "scenes": [
 {"say": "¿Real o falso? GTA 6 tiene sus propias cartas Panini.", "cd": True,
  "els": [T("¿REAL O FALSO?", 440, 116, "orange"), T("GTA 6 tiene sus propias", 600, 72, "white", 0, "bold"), T("CARTAS PANINI", 720, 110, "teal", 0)]},
 {"say": "Real. Panini y Rockstar las anunciaron, y salen este diciembre en Estados Unidos.",
  "els": [P("REAL", 440, 0.1, 110), T("Panini × Rockstar", 620, 86, "orange", 1.0), T("diciembre · en EE. UU.", 730, 66, "white", 2.4, "bold")]},
 {"say": "Están basadas en las cartas de deportes que se coleccionan dentro del juego.",
  "els": [T("COPIAN LAS CARTAS", 450, 88, "teal", 0.1), T("que coleccionás", 600, 74, "white", 1.0, "bold"), T("DENTRO DEL JUEGO", 720, 96, "orange", 2.0)]},
 {"say": "Y hay una carta de oro que es única. Existe una sola.",
  "els": [T("CARTA DE ORO", 450, 110, "orange", 0.1), P("1 DE 1", 640, 1.4, 120), T("existe una sola", 800, 66, "white", 2.4, "bold")]},
 {"say": "¿Las coleccionarías? Comentá sí o no.",
  "els": [T("¿LAS COLECCIONARÍAS?", 470, 92, "teal", 0.1), T("comentá sí o no", 630, 66, "white", 0.8, "bold")]},
]}
for s, f in ((s1, "specs/primer_finde.json"), (s2, "specs/rof_panini.json")): json.dump(s, open(f, "w"), ensure_ascii=False, indent=1)
print("ok")
