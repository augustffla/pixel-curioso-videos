import json
def T(t, y, size=80, color="white", at=0.0, font="black"): return {"type": "text", "t": t, "y": y, "size": size, "color": color, "at": at, "font": font}
def P(t, y, at=0.1, size=100): return {"type": "pop", "t": t, "y": y, "at": at, "size": size}
s1 = {"slug": "pixel_curioso_rof_vaciar_lago", "bg_tags": ["agua", "nadar", "avion"], "scenes": [
 {"say": "¿Real o falso? En GTA 6 podés vaciar un lago entero.", "cd": True,
  "els": [T("¿REAL O FALSO?", 420, 104, "white"), T("VACIAR", 590, 170, "orange"), T("UN LAGO ENTERO", 750, 120, "teal")]},
 {"say": "Real. Entrás por el techo de la represa, bajás el agua al mínimo, y en unos días del juego, el lago se seca.",
  "els": [P("REAL", 440, 0.1, 120), T("AGUA AL MÍNIMO", 620, 96, "white", 1.4), T("5 a 7 días del juego", 760, 70, "teal", 4.0, "bold")]},
 {"say": "Y en el fondo aparecen un auto hundido, un sombrero... y un meteorito.",
  "els": [T("EN EL FONDO:", 440, 100, "white", 0.1), T("un auto hundido", 600, 80, "teal", 1.0, "bold"), T("un sombrero", 700, 80, "teal", 2.2, "bold"), T("¡UN METEORITO!", 840, 110, "orange", 3.4)]},
 # (escena GTA 5 sacada para bajar a ~26 s)
 {"say": "¿Vos qué buscarías en el fondo del lago? Comentá.",
  "els": [T("¿QUÉ BUSCARÍAS?", 470, 112, "teal", 0.1), T("comentá", 630, 66, "white", 0.6, "bold")]},
]}
s2 = {"slug": "pixel_curioso_descarga_pais", "bg_tags": ["noche", "avion", "deportivo"], "scenes": [
 {"say": "GTA 6 pesa doscientos doce gigas. ¿Cuánto tarda en bajar en tu país?",
  "els": [T("212 GB", 470, 200, "orange"), T("¿CUÁNTO TARDA", 660, 100, "white"), T("EN TU PAÍS?", 790, 100, "teal")]},
 {"say": "En Uruguay, con el internet típico del país, unas dos horas y media.",
  "els": [T("URUGUAY", 450, 120, "white", 0.1), T("≈ 2 h 36 min", 630, 140, "orange", 1.0), T("estimación", 780, 62, "dim", 1.0, "bold")]},
 {"say": "En Chile, el más rápido, una hora y veinticuatro. Y en España, una hora cuarenta y dos.",
  "els": [T("CHILE", 430, 96, "white", 0.1), T("1 h 24 min", 560, 120, "teal", 0.4), T("ESPAÑA", 740, 96, "white", 3.0), T("1 h 42 min", 870, 120, "teal", 3.2)]},
 {"say": "Pero en Argentina, más de cuatro horas. Y en México, cuatro horas y media.",
  "els": [T("ARGENTINA", 430, 96, "white", 0.1), T("4 h 13 min", 560, 120, "orange", 0.4), T("MÉXICO", 740, 96, "white", 2.4), T("4 h 31 min", 870, 120, "orange", 2.6)]},
 {"say": "¿Y a vos cuánto te tardó? Decime de dónde sos.",
  "els": [T("¿Y A VOS?", 470, 120, "teal", 0.1), T("decime de dónde sos", 630, 66, "white", 0.6, "bold")]},
]}
for k, c in enumerate(["c466.mp4", "c470.mp4", "c463.mp4", "c333.mp4"]): s1["scenes"][k]["clip"] = c
for k, c in enumerate(["c346.mp4", "c354.mp4", "c740.mp4", "c677.mp4", "c345.mp4"]): s2["scenes"][k]["clip"] = c
for s, f in ((s1, "specs/rof_lago.json"), (s2, "specs/descarga_pais.json")): json.dump(s, open(f, "w"), ensure_ascii=False, indent=1)
print("ok")
