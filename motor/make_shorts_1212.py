import json
def T(t, y, size=80, color="white", at=0.0, font="black"): return {"type": "text", "t": t, "y": y, "size": size, "color": color, "at": at, "font": font}
def P(t, y, at=0.1, size=100): return {"type": "pop", "t": t, "y": y, "at": at, "size": size}
def B(label, val, y, color="teal", at=0.2): return {"type": "bar", "label": label, "val": val, "max": 30, "y": y, "color": color, "at": at, "suffix": "°", "dur": 1.2}

# 12:00 — frase sin terminar: GTA 6 ganó el juego del año... pero perdió contra Zelda (premios del 10/12)
s1 = {"slug": "pixel_curioso_premios_zelda", "bg_tags": ["avion", "atardecer", "skyline"], "scenes": [
 {"say": "GTA 6 ganó el juego del año. Pero perdió contra Zelda.", "noauto": True, "clip": "c343.mp4",
  "els": [T("GANÓ CASI TODO", 470, 130, "orange"), T("MENOS", 650, 150, "white"), T("ESTO", 810, 170, "teal")]},
 {"say": "El premio a mejor dirección de arte se lo llevó el Zelda de la ocarina.", "bg": "dark", "noauto": True,
  "els": [{"type": "versus", "title": "Premios", "a": {"label": "GTA VI", "val": "Juego del año", "sub": "ganó"}, "b": {"label": "Zelda", "val": "Arte", "sub": "le ganó"}, "at": 0.2}]},
 {"say": "Es la versión nueva de un juego que salió en mil novecientos noventa y ocho.", "noauto": True, "clip": "c336.mp4",
  "els": [T("VERSIÓN NUEVA", 460, 110, "white", 0.1), T("DE UN JUEGO", 610, 110, "white", 0.4), T("DE 1998", 790, 170, "orange", 0.8)]},
 {"say": "¿Para vos, cuál se ve mejor? Comentá: ¿GTA o Zelda?", "noauto": True, "clip": "c349.mp4",
  "els": [T("¿CUÁL SE VE", 470, 130, "teal", 0.1), T("MEJOR?", 640, 160, "orange", 0.3), T("GTA o Zelda", 800, 70, "white", 0.8, "bold")]},
]}

# 17:00 — países: calor de diciembre, tu ciudad vs la ciudad real de GTA 6 (Miami)
s2 = {"slug": "pixel_curioso_calor_diciembre", "bg_tags": ["playa", "agua", "atardecer"], "scenes": [
 {"say": "En diciembre, Buenos Aires tiene más calor que la ciudad de GTA 6.", "noauto": True, "clip": "c226.mp4",
  "els": [T("BUENOS AIRES", 440, 110, "white"), T("MÁS CALOR", 610, 160, "orange"), T("QUE GTA 6", 780, 150, "teal")]},
 {"say": "En Miami, el máximo promedio de diciembre es de veintiséis grados. En Buenos Aires y en Santiago, veintiocho.", "bg": "dark", "noauto": True,
  "els": [T("MÁXIMA DE DICIEMBRE", 400, 70, "white", 0.0, "bold"), B("Miami (GTA 6)", 26, 520, "orange", 0.3), B("Buenos Aires", 28, 760, "teal", 2.6), B("Santiago", 28, 1000, "teal", 3.8)]},
 {"say": "Montevideo, veintisiete. En cambio, Lima y Bogotá son más frescas que Miami.", "noauto": True, "clip": "c775.mp4",
  "els": [{"type": "flag", "codes": ["uy"], "at": 0.1, "until": 1.8, "x": 540, "y": 1330}, T("MONTEVIDEO 27°", 450, 110, "white", 0.1),
          {"type": "flag", "codes": ["pe", "co"], "at": 1.9, "x": 540, "y": 1330}, T("LIMA 24°", 620, 110, "teal", 1.9), T("BOGOTÁ 20°", 780, 110, "orange", 2.6)]},
 {"say": "¿Tu ciudad es más calurosa que GTA 6? Decime de dónde sos.", "noauto": True, "clip": "c685.mp4",
  "els": [T("¿Y EN", 450, 130, "teal", 0.1), T("TU CIUDAD?", 620, 150, "orange", 0.3), T("decime de dónde sos", 790, 66, "white", 0.8, "bold")]},
]}

# 20:00 — real o falso de 1 dato: pistas de Liberty City (descubrimiento de jugadores)
s3 = {"slug": "pixel_curioso_rof_postal_liberty", "bg_tags": ["agua", "muelle", "avion"], "scenes": [
 {"say": "¿Real o falso? GTA 6 esconde una postal de la ciudad de GTA 4.", "noauto": True, "clip": "c333.mp4",
  "els": [T("¿REAL O FALSO?", 420, 100, "white"), T("UNA POSTAL", 590, 160, "orange"), T("DE GTA 4", 770, 150, "teal")]},
 {"say": "Real. Está en la recepción de un motel, entre otras postales. Y dice Líberti Síti.", "noauto": True, "bg_tags": ["interior", "barrio"],
  "els": [P("REAL", 400, 0.1, 150), T("EN UN MOTEL", 600, 110, "white", 1.0), T("LIBERTY CITY", 760, 120, "orange", 3.0)]},
 {"say": "Y en un barco de carga aparece el mapa de esa ciudad, con un número escrito encima.", "noauto": True, "bg_tags": ["muelle", "agua"],
  "els": [T("UN BARCO", 450, 130, "white", 0.1), T("290428", 650, 170, "orange", 2.4)]},
 {"say": "Algunos jugadores lo leen como una fecha: el veintinueve de abril de dos mil veintiocho, veinte años de GTA 4.", "bg": "dark", "noauto": True,
  "els": [{"type": "timeline", "items": [["2008", "GTA 4"], ["2026", "GTA 6"], ["2028", "¿20 años?"]], "at": 0.2}, T("solo una teoría", 1150, 60, "white", 3.0, "bold")]},
 {"say": "¿Vos creés que vuelve Líberti Síti? Comentá.", "noauto": True, "clip": "c338.mp4",
  "els": [T("¿VUELVE", 470, 140, "teal", 0.1), T("LIBERTY CITY?", 640, 120, "orange", 0.4), T("comentá", 800, 70, "white", 0.8, "bold")]},
]}

# 12/12: se sacó la escena de la teoría (fecha 2028) para bajar de 28,6 a ~22 s, reusando el audio (v_4 -> v_3); textos del barco ajustados en el spec
for s, f in ((s1, "specs/premios_zelda.json"), (s2, "specs/calor_diciembre.json"), (s3, "specs/rof_postal_liberty.json")):
    json.dump(s, open("../" + f, "w"), ensure_ascii=False, indent=1)
print("ok")
