import json
def T(t, y, size=80, color="white", at=0.0, font="black"): return {"type": "text", "t": t, "y": y, "size": size, "color": color, "at": at, "font": font}
def P(t, y, at=0.1, size=100): return {"type": "pop", "t": t, "y": y, "at": at, "size": size}

# 12:00 — países: la ciudad real de GTA 6 (Miami) contra las ciudades del público
s1 = {"slug": "pixel_curioso_miami_vs_tu_ciudad", "bg_tags": ["skyline", "noche", "ciudad"], "scenes": [
 {"say": "La ciudad real de GTA 6 tiene menos gente que Montevideo.", "noauto": True, "clip": "c350.mp4",
  "els": [T("MIAMI", 450, 210, "orange"), T("MENOS GENTE", 640, 130, "white"), T("QUE MONTEVIDEO", 800, 130, "teal")]},
 {"say": "La ciudad de Miami tiene casi quinientas mil personas. Montevideo, casi tres veces más.", "bg": "dark", "noauto": True,
  "els": [{"type": "versus", "title": "Habitantes", "a": {"label": "Miami", "val": "487 mil", "sub": "Vice City real"}, "b": {"label": "Montevideo", "val": "1,3 M", "sub": "casi x3"}, "at": 0.2}]},
 {"say": "Buenos Aires, más de seis veces. Madrid, más de siete. Y la Ciudad de México, casi diecinueve veces.", "noauto": True, "clip": "c354.mp4",
  "els": [{"type": "flag", "codes": ["ar"], "at": 0.1, "until": 1.9, "x": 540, "y": 1330}, T("BUENOS AIRES x6", 450, 100, "white", 0.1),
          {"type": "flag", "codes": ["es"], "at": 2.0, "until": 3.6, "x": 540, "y": 1330}, T("MADRID x7", 610, 110, "teal", 2.0),
          {"type": "flag", "codes": ["mx"], "at": 3.7, "x": 540, "y": 1330}, T("CDMX x19", 780, 140, "orange", 3.7)]},
 {"say": "¿Tu ciudad le gana a la de GTA 6? Decime de dónde sos.", "noauto": True, "clip": "c341.mp4",
  "els": [T("¿TU CIUDAD", 470, 130, "teal", 0.1), T("LE GANA?", 640, 150, "orange", 0.3), T("decime de dónde sos", 800, 66, "white", 0.8, "bold")]},
]}

# (se sacó la escena "con alrededores, +6 M" para bajar de 29 a 24 s, reusando el audio)

# 20:00 — real o falso de 1 dato: el huevo desde la torre
s2 = {"slug": "pixel_curioso_rof_huevo_torre", "bg_tags": ["avion", "naturaleza", "techo"], "scenes": [
 {"say": "¿Real o falso? En GTA 6, desde la torre más alta, le tirás un huevo a un auto.", "noauto": True, "clip": "c344.mp4",
  "els": [T("¿REAL O FALSO?", 420, 100, "white"), T("UN HUEVO", 590, 170, "orange"), T("DESDE LA TORRE", 770, 120, "teal")]},
 {"say": "Real. Subís unos siete minutos de escaleras, y casi arriba hay un nido con huevos de colores.", "noauto": True, "clip": "c510.mp4",
  "els": [P("REAL", 400, 0.1, 150), T("7 MINUTOS", 600, 120, "orange", 1.0), T("DE ESCALERAS", 740, 90, "white", 1.3)]},
 {"say": "Agarrás uno, lo tirás por la baranda, y se estrella en el parabrisas de un auto que pasa abajo.", "bg": "dark", "noauto": True,
  "els": [{"type": "timeline", "items": [["1", "subís"], ["2", "el nido"], ["3", "¡PLAF!"]], "at": 0.2}]},
 {"say": "¿A quién le tirarías el huevo vos? Comentá.", "noauto": True, "clip": "c334.mp4",
  "els": [T("¿A QUIÉN", 470, 140, "teal", 0.1), T("SE LO TIRÁS?", 640, 120, "orange", 0.4), T("comentá", 800, 70, "white", 0.8, "bold")]},
]}
# 11/12: escena 0 regrabada (Gemini dijo "podéis"); se sacó la escena del conductor para bajar a ~23 s
for s, f in ((s1, "specs/miami_ciudades.json"), (s2, "specs/rof_huevo.json")):
    json.dump(s, open("../" + f, "w"), ensure_ascii=False, indent=1)
print("ok")
