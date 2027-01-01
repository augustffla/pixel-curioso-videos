import json
def T(t, y, size=80, color="white", at=0.0, font="black"): return {"type": "text", "t": t, "y": y, "size": size, "color": color, "at": at, "font": font}

# 12:00 (31/12, se publica el mismo día) — países: fuegos artificiales.
# Florida: Fla. Stat. 791.08 (flsenate 2024; s. 1, ch. 2020-11): "This chapter does not prohibit the use of fireworks solely and
#   exclusively during a designated holiday" = 1 de enero, 4 de julio y 31 de diciembre. 791.02: el resto del tiempo es ilegal usarlos
#   (salvo bengalitas aprobadas y novedades). No anula reglas locales → se dice "la ley del estado" implícito, sin multas.
# Uruguay: Ley 20.246 (impo; promulgada 29/12/2023): prohíbe importar, fabricar, vender y almacenar pirotecnia "de estruendo" (>110 dB,
#   105 dB a los 2 años); quedan los fuegos "esencialmente lumínicos". → "no se puede vender la pirotecnia que hace mucho ruido".
# Chile: Ley 19.680 (2000, reforma Ley 17.798; chile.justia): "Prohíbese la fabricación, importación, comercialización, distribución,
#   venta ... y uso de fuegos artificiales" (grupos 1 y 2); Minsal 04/12/2025 "prohíbe la comercialización, distribución y uso".
s1 = {"slug": "pixel_curioso_fuegos_hoy", "bg_tags": ["noche", "skyline"], "scenes": [
 {"say": "Hoy, en la Florida de GTA 6, tirar fuegos artificiales es legal.", "noauto": True, "clip": "c354.mp4", "stock_video": "fireworks",
  "els": [T("HOY", 430, 200, "orange"), T("ES LEGAL", 620, 150, "white", 0.15), T("tirar fuegos artificiales en la Florida de GTA 6", 790, 54, "white", 0.4, "bold")]},
 {"say": "Pero solo tres días al año: hoy, mañana, y el cuatro de julio. El resto del año, no.", "bg": "dark", "noauto": True,
  "els": [T("SOLO 3 DÍAS", 380, 100, "teal", 0.0),
          T("31 DIC", 560, 120, "white", 0.9), T("1 ENE", 720, 120, "white", 1.5), T("4 JUL", 880, 120, "white", 2.2),
          T("el resto: NO", 1060, 80, "orange", 3.4, "bold")]},
 {"say": "En Uruguay, desde dos mil veintitrés, no se puede vender la pirotecnia que hace mucho ruido.", "bg": "dark", "noauto": True,
  "els": [{"type": "flag", "codes": ["uy"], "at": 0.2, "x": 540, "y": 470, "w": 240}, T("ESTRUENDO", 720, 130, "orange", 1.2), T("prohibido venderla", 880, 70, "white", 2.0, "bold")]},
 {"say": "Y en Chile, comprarlos y usarlos está prohibido desde el año dos mil.", "bg": "dark", "noauto": True,
  "els": [{"type": "flag", "codes": ["cl"], "at": 0.2, "x": 540, "y": 470, "w": 240}, T("PROHIBIDOS", 720, 130, "orange", 0.9), T("desde el 2000", 880, 70, "white", 1.6, "bold")]},
 {"say": "¿Y en tu país, esta noche se pueden tirar? Decime de dónde sos.", "noauto": True, "one_clip": True, "clip": "c401.mp4",
  "els": [T("¿Y EN TU PAÍS?", 470, 130, "teal", 0.1), T("¿ESTA NOCHE SÍ?", 640, 120, "orange", 0.6), T("decime de dónde sos", 800, 66, "white", 1.4, "bold")]},
]}

# 17:00 — frase sin terminar + secreto (vuelve el mecanismo de "nieve", el mejor Short del canal: ~119 % de duración media).
# Miami: NWS Miami (SnowSouthFlorida45th.pdf): nieve "for the first time in recorded history on January 19th, 1977", copos (flurries)
#   en Broward y Dade, "as far south as Homestead and even on Miami Beach"; no hay otra nevada registrada (CBS Miami: la única).
# GTA 6: Dexerto 07/12, ssbcrack 22/12, IBTimes 18/12: nieve en los archivos, apagada; el modder Nima la activó con un mod menu
#   (05/12); huellas y marcas de ruedas; Rockstar no confirmó nieve para GTA 6 (el evento de nieve es solo de GTA Online).
s2 = {"slug": "pixel_curioso_nieve_miami", "bg_tags": ["playa", "skyline"], "scenes": [
 {"say": "En Miami nevó una sola vez desde que hay registros.", "noauto": True, "one_clip": True, "clip": "c230.mp4",
  "els": [T("NEVÓ", 440, 200, "teal"), T("EN MIAMI", 630, 150, "white", 0.15), T("UNA SOLA VEZ", 800, 100, "orange", 0.35)]},
 {"say": "Fue el diecinueve de enero de mil novecientos setenta y siete. Unos copos, que llegaron hasta la playa.", "noauto": True, "bg_tags": ["playa"],
  "els": [T("19 / 01 / 1977", 420, 110, "white", 0.2), {"type": "photo", "q": "snowflakes", "cap": "Copos de nieve", "at": 2.6, "until": 5.6}]},
 {"say": "Y GTA 6, que se inspira en esa ciudad, también tiene nieve. Pero escondida.", "bg": "dark", "noauto": True,
  "els": [{"type": "versus", "title": "NIEVE", "a": {"label": "Miami real", "val": "1977", "sub": "una vez"}, "b": {"label": "GTA 6", "val": "?", "sub": "escondida"}, "at": 0.2}]},
 {"say": "Está en los archivos del juego, apagada. Un jugador la prendió con un mod, y las ruedas dejan marcas en la nieve.", "noauto": True, "one_clip": True, "clip": "c351.mp4",
  "els": [T("EN LOS ARCHIVOS", 430, 100, "white", 0.1), T("APAGADA", 600, 140, "teal", 1.2), T("un jugador la prendió", 780, 66, "orange", 3.0, "bold")]},
 {"say": "Rockstar no dijo nada. ¿Vos qué decís: algún día va a nevar en GTA 6?", "noauto": True, "one_clip": True, "clip": "c861.mp4",
  "els": [T("¿VA A NEVAR", 470, 130, "teal", 0.1), T("EN GTA 6?", 640, 140, "orange", 0.6), T("decime sí o no", 800, 66, "white", 1.4, "bold")]},
]}
for s in (s1, s2):
    json.dump(s, open(f"../specs/{s['slug'].replace('pixel_curioso_', '')}.json", "w"), ensure_ascii=False, indent=1)
print("ok")
