import json
def T(t, y, size=80, color="white", at=0.0, font="black"): return {"type": "text", "t": t, "y": y, "size": size, "color": color, "at": at, "font": font}
def P(t, y, at=0.1, size=100): return {"type": "pop", "t": t, "y": y, "at": at, "size": size}
def B(label, val, y, color="teal", at=0.2): return {"type": "bar", "label": label, "val": val, "max": 140, "y": y, "color": color, "at": at, "suffix": " km/h", "dec": 0, "dur": 1.0}

# 12:00 — países: velocidad máxima en autopista. Florida 70 mph = 112,7 km/h (Florida Statutes 316.187(2)(a));
# Argentina 130 (autopistas, livianos), Chile 120, España 120 (DGT vía Mapfre), México 110, Uruguay 110 (Billiken 2024, DatosMundial, Wikipedia)
s1 = {"slug": "pixel_curioso_velocidad_maxima", "bg_tags": ["deportivo", "playa"], "scenes": [
 {"say": "En Argentina podés manejar más rápido que en la Florida de GTA 6.", "noauto": True, "clip": "c225.mp4",
  "els": [T("ARGENTINA", 420, 160, "teal"), T("MÁS RÁPIDO", 590, 140, "orange"), T("QUE GTA 6", 750, 130, "white"),
          {"type": "flag", "codes": ["ar"], "at": 1.2, "x": 540, "y": 1000, "w": 260}]},
 {"say": "En las autopistas de Florida, la máxima es de unos ciento trece kilómetros por hora. En Argentina, ciento treinta.", "bg": "dark", "noauto": True,
  "els": [{"type": "versus", "title": "MÁXIMA EN AUTOPISTA", "a": {"label": "Florida", "val": "113", "sub": "km/h (70 millas)"},
           "b": {"label": "Argentina", "val": "130", "sub": "km/h"}, "at": 0.2}]},
 {"say": "España y Chile, ciento veinte. Uruguay y México, ciento diez: ahí se maneja más lento que en Florida.", "bg": "dark", "noauto": True,
  "els": [T("MÁXIMA EN AUTOPISTA", 380, 70, "white", 0.0, "bold"), B("Argentina", 130, 470, "teal", 0.1), B("España", 120, 630, "teal", 0.3),
          B("Chile", 120, 790, "teal", 0.6), B("Florida", 113, 950, "orange", 0.9), B("México", 110, 1110, "teal", 2.6), B("Uruguay", 110, 1270, "teal", 2.9)]},
 {"say": "¿Y en tu país, cuál es la máxima? Decime de dónde sos.", "noauto": True, "clip": "c224.mp4",
  "els": [T("¿Y EN TU PAÍS?", 470, 130, "teal", 0.1), T("¿CUÁNTO?", 640, 120, "orange", 0.3), T("decime de dónde sos", 800, 66, "white", 0.8, "bold")]},
]}

# 20:00 — real o falso de 1 dato: "la mujer fantasma" (los jugadores le dicen La Llorona). Lummox County, 1 a 4 de la mañana,
# solo (sin pareja); el auto falla, una mujer cruza gateando; si te bajás y la llamás llora la radio; al volver a subir, otro susto
# (GTA BOOM 30/11, Critical Hits 24/11, GamePro 03/12, Shazoo/IGN 01/12)
s3 = {"slug": "pixel_curioso_rof_llorona", "bg_tags": ["naturaleza", "atardecer", "noche"], "scenes": [
 {"say": "¿Real o falso? En GTA 6 te aparece La Llorona.", "noauto": True, "clip": "c176.mp4",
  "els": [T("¿REAL O FALSO?", 420, 100, "white"), T("LA LLORONA", 590, 150, "orange"), T("EN GTA 6", 770, 130, "teal")]},
 {"say": "Real. De madrugada, manejando solo por una ruta del campo, el auto empieza a fallar. Y una mujer cruza la ruta gateando.", "noauto": True, "clip": "c294.mp4",
  "els": [P("REAL", 400, 0.1, 150), T("DE MADRUGADA", 600, 105, "white", 0.9), T("EL AUTO FALLA", 760, 105, "teal", 3.0), T("Y CRUZA GATEANDO", 920, 95, "orange", 4.8)]},
 {"say": "Si te bajás y la llamás, se escucha llorar en la radio. Y cuando volvés a subir, ojo con el asiento de al lado.", "bg": "dark", "noauto": True,
  "els": [{"type": "timeline", "items": [["1", "Te bajás"], ["2", "Llora la radio"], ["3", "¿El asiento?"]], "at": 0.2}]},
 {"say": "Los jugadores ya la llaman La Llorona. ¿Vos manejarías solo por ahí? Comentá.", "noauto": True, "clip": "c346.mp4",
  "els": [T("¿MANEJARÍAS", 470, 130, "teal", 0.1), T("SOLO?", 640, 140, "orange", 0.3), T("comentá", 800, 70, "white", 0.8, "bold")]},
]}

for s, f in ((s1, "specs/velocidad_maxima.json"), (s3, "specs/rof_llorona.json")):
    json.dump(s, open("../" + f, "w"), ensure_ascii=False, indent=1)
print("ok")
