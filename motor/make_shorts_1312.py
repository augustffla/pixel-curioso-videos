import json
def T(t, y, size=80, color="white", at=0.0, font="black"): return {"type": "text", "t": t, "y": y, "size": size, "color": color, "at": at, "font": font}
def P(t, y, at=0.1, size=100): return {"type": "pop", "t": t, "y": y, "at": at, "size": size}
def B(label, val, y, color="teal", at=0.2): return {"type": "bar", "label": label, "val": val, "max": 17, "y": y, "color": color, "at": at, "suffix": "", "dur": 1.0}

# 12:00 — real o falso de 1 dato: el payaso del ascensor (descubrimiento de jugadores)
s1 = {"slug": "pixel_curioso_rof_payaso_ascensor", "bg_tags": ["noche", "ciudad", "interior"], "scenes": [
 {"say": "¿Real o falso? En GTA 6, en un ascensor, te aparece un payaso.", "noauto": True, "clip": "c354.mp4",
  "els": [T("¿REAL O FALSO?", 420, 100, "white"), T("UN PAYASO", 590, 160, "orange"), T("EN EL ASCENSOR", 770, 110, "teal")]},
 {"say": "Real. Está en un edificio de Váis Síti, de noche. Un globo rojo marca un ascensor que no anda.", "noauto": True, "clip": "c398.mp4",
  "els": [P("REAL", 400, 0.1, 150), T("DE NOCHE", 600, 120, "white", 1.2), T("UN GLOBO ROJO", 770, 110, "orange", 3.0)]},
 {"say": "Te subís al de al lado. Se llena de globos, la luz parpadea, y aparece un payaso con un cuchillo enorme.", "bg": "dark", "noauto": True,
  "els": [{"type": "timeline", "items": [["1", "Globos"], ["2", "Luz"], ["3", "Payaso"]], "at": 0.2}, T("EL ASCENSOR", 420, 100, "white", 0.0)]},
 {"say": "¿Vos te subirías a ese ascensor? Comentá.", "noauto": True, "clip": "c354.mp4",
  "els": [T("¿TE SUBIRÍAS?", 500, 130, "teal", 0.1), T("comentá", 680, 70, "white", 0.6, "bold")]},
]}

# 17:00 — países: Uruguay es más grande que Florida (el estado que inspira GTA 6); cuántas Floridas entran en cada país
s2 = {"slug": "pixel_curioso_floridas_por_pais", "bg_tags": ["avion", "playa", "skyline"], "scenes": [
 {"say": "Uruguay es más grande que la Florida, el estado que inspira GTA 6.", "noauto": True, "clip": "c345.mp4",
  "els": [T("URUGUAY", 440, 150, "teal"), T("MÁS GRANDE", 610, 140, "white"), T("QUE FLORIDA", 780, 140, "orange")]},
 {"say": "Florida, contando el agua, ocupa el noventa y siete por ciento de Uruguay.", "bg": "dark", "noauto": True,
  "els": [T("FLORIDA ENTRA EN", 380, 80, "white", 0.0, "bold"), {"type": "flagfill", "flag": "uy", "pct": 97, "label": "del tamaño de Uruguay", "at": 0.3}]},
 {"say": "¿Cuántas Floridas entran en cada país? En España, casi tres. En Chile, más de cuatro. En México, más de once. Y en Argentina, más de dieciséis.", "bg": "dark", "noauto": True,
  "els": [T("¿CUÁNTAS FLORIDAS?", 380, 76, "white", 0.0, "bold"), B("España", 3, 500, "teal", 2.4), B("Chile", 4, 720, "teal", 3.6), B("México", 11, 940, "orange", 4.9), B("Argentina", 16, 1160, "orange", 6.2)]},
 {"say": "¿Y en tu país, cuántas entran? Decime de dónde sos.", "noauto": True, "clip": "c778.mp4",
  "els": [T("¿Y EN", 450, 130, "teal", 0.1), T("TU PAÍS?", 620, 150, "orange", 0.3), T("decime de dónde sos", 790, 66, "white", 0.8, "bold")]},
]}

# 20:00 — secreto / frase sin terminar: la nieve escondida en los archivos de GTA 6
s3 = {"slug": "pixel_curioso_nieve_escondida", "bg_tags": ["playa", "atardecer", "autopista"], "scenes": [
 {"say": "GTA 6 tiene nieve. Pero vos no la podés ver.", "noauto": True, "clip": "c223.mp4",
  "els": [T("GTA 6 TIENE", 450, 120, "white"), T("NIEVE", 640, 190, "teal"), T("PERO...", 820, 130, "orange")]},
 {"say": "Está escondida en los archivos del juego, apagada.", "bg": "dark", "noauto": True,
  "els": [{"type": "versus", "title": "GTA 6", "a": {"label": "Lo que jugás", "val": "Sol", "sub": "y playa"}, "b": {"label": "Los archivos", "val": "Nieve", "sub": "apagada"}, "at": 0.2}]},
 {"say": "Un jugador la activó modificando el juego. Y se ve Váis Síti blanca, con las marcas de las ruedas en la nieve.", "noauto": True, "clip": "c606.mp4",
  "els": [T("LA ACTIVARON", 450, 120, "white", 0.1), T("VICE CITY", 620, 130, "teal", 2.6), T("BLANCA", 780, 160, "white", 3.0)]},
 {"say": "Rockstar todavía no dijo nada. ¿Vos querés nieve en GTA 6? Comentá sí o no.", "noauto": True, "clip": "c676.mp4",
  "els": [T("¿NIEVE", 470, 150, "teal", 0.1), T("EN GTA 6?", 640, 140, "orange", 0.4), T("sí o no", 800, 70, "white", 0.9, "bold")]},
]}

# 13/12: se sacó la escena "se abren las puertas" (clip con aviso SIT) para bajar de 30 a ~26 s, reusando el audio (v_4 -> v_3)
for s, f in ((s1, "specs/rof_payaso_ascensor.json"), (s2, "specs/floridas_por_pais.json"), (s3, "specs/nieve_escondida.json")):
    json.dump(s, open("../" + f, "w"), ensure_ascii=False, indent=1)
print("ok")
