import json
def T(t, y, size=80, color="white", at=0.0, font="black"): return {"type": "text", "t": t, "y": y, "size": size, "color": color, "at": at, "font": font}

# 12:00 — países + manejar (11ª vez): velocidad MÍNIMA en autopista.
# Florida: Fla. Stat. 316.183(2) (flsenate.gov 2025): interestatales de 4+ carriles mínimo 40 mph; donde la máxima es 70 mph (≈113 km/h),
# la mínima es 50 mph (≈80 km/h); (7) infracción de tránsito no penal, "moving violation". Cronista (15/12/2026) lo repite.
# España: RGC art. 49 (RD 1428/2003, tuteorica) + RACE (25/11/2026): autopistas y autovías mínimo 60 km/h; grave, 200 €.
# Argentina: Ley 24.449 art. 52 a) 1: en autopistas la mitad del máximo (máxima 130 → 65; 130 verificado 16/12).
# Uruguay: Ley 18.191 art. 15 num. 3 (impo): sin número; no se puede ir tan lento que obstruya el tránsito.
s1 = {"slug": "pixel_curioso_velocidad_minima", "bg_tags": ["autopista", "manejo"], "scenes": [
 {"say": "En la Florida de GTA 6, en la autopista te multan por ir despacio.", "noauto": True, "one_clip": True, "clip": "c230.mp4",
  "els": [T("TE MULTAN", 440, 160, "white"), T("POR IR LENTO", 620, 140, "orange", 0.2), T("en la Florida de GTA 6", 790, 62, "white", 0.4, "bold")]},
 {"say": "Si la máxima es ciento trece por hora, no podés ir a menos de ochenta.", "bg": "dark", "noauto": True,
  "els": [{"type": "versus", "title": "AUTOPISTA EN FLORIDA", "a": {"label": "Máxima", "val": "113", "sub": "km/h"}, "b": {"label": "Mínima", "val": "80", "sub": "km/h"}, "at": 0.2}]},
 {"say": "En Argentina, la mínima en autopista es sesenta y cinco, y en España, sesenta.", "bg": "dark", "noauto": True,
  "els": [T("VELOCIDAD MÍNIMA", 380, 70, "white", 0.0, "bold"),
          {"type": "bar", "label": "Florida", "val": 80, "max": 90, "y": 520, "color": "orange", "at": 0.0, "suffix": " km/h", "dec": 0, "dur": 1.0},
          {"type": "bar", "label": "Argentina", "val": 65, "max": 90, "y": 720, "color": "teal", "at": 0.4, "suffix": " km/h", "dec": 0, "dur": 1.0},
          {"type": "bar", "label": "España", "val": 60, "max": 90, "y": 920, "color": "teal", "at": 2.2, "suffix": " km/h", "dec": 0, "dur": 1.0}]},
 {"say": "Y en Uruguay no hay un número: solo no podés trabar el tránsito.", "bg": "dark", "noauto": True,
  "els": [{"type": "flag", "codes": ["uy"], "at": 0.3, "x": 540, "y": 470, "w": 240}, T("SIN NÚMERO", 720, 140, "orange", 0.9), T("no trabes el tránsito", 880, 70, "white", 2.0, "bold")]},
 {"say": "¿Y en tu país, hay velocidad mínima? Decime de dónde sos.", "noauto": True, "clip": "c861.mp4",
  "els": [T("¿Y EN TU PAÍS?", 470, 130, "teal", 0.1), T("¿HAY MÍNIMA?", 640, 140, "orange", 0.6), T("decime de dónde sos", 800, 66, "white", 1.4, "bold")]},
]}

# 17:00 — frase sin terminar + secreto visual y fresco (19–24/12): ruinas bajo el mar que los jugadores llaman "la Atlántida".
# theclick.gg 24/12 (Leonida Bay, cerca de una isla con un faro; losas, pilares, escalones de piedra; entrada que no se puede pasar; sin recompensa;
# Rockstar no la nombró Atlantis), gamingdeputy 23/12 (faro aislado; pasaje derrumbado sin paso; equipo de buceo; "Atlantis" es apodo de la comunidad),
# journaldugeek 19/12 (pilares y escaleras; un derrumbe corta el paso; equipo de buceo). Rockstar no dijo nada → así se dice.
s2 = {"slug": "pixel_curioso_ruinas_mar", "bg_tags": ["agua", "nadar", "playa"], "scenes": [
 {"say": "GTA 6 tiene unas ruinas bajo el mar. Pero no podés entrar.", "noauto": True, "one_clip": True, "clip": "c336.mp4",
  "els": [T("RUINAS", 440, 190, "teal"), T("BAJO EL MAR", 630, 140, "white", 0.15), T("PERO NO PODÉS ENTRAR...", 800, 68, "orange", 2.0, "bold")]},
 {"say": "Bajás con equipo de buceo, cerca de un faro, y aparecen columnas y escaleras de piedra.", "noauto": True, "one_clip": True, "clip": "c466.mp4",
  "els": [T("EQUIPO DE BUCEO", 450, 110, "white", 0.1), T("COLUMNAS", 630, 150, "teal", 2.6), T("y escaleras de piedra", 790, 70, "white", 3.4, "bold")]},
 {"say": "Hay una entrada, pero está derrumbada, y nadie pudo pasar todavía.", "bg": "dark", "noauto": True,
  "els": [{"type": "timeline", "items": [["1", "Faro"], ["2", "Columnas"], ["3", "Derrumbe"]], "at": 0.2}]},
 {"say": "Los jugadores la llaman la Atlántida. Y Rockstar no dijo nada.", "noauto": True, "one_clip": True, "clip": "c817.mp4",
  "els": [T("¿LA ATLÁNTIDA?", 470, 130, "teal", 0.2), T("Rockstar no dijo nada", 640, 70, "white", 1.8, "bold")]},
 {"say": "¿Qué creés que hay del otro lado? Comentá.", "noauto": True, "clip": "c341.mp4",
  "els": [T("¿QUÉ HAY", 470, 150, "teal", 0.1), T("DEL OTRO LADO?", 640, 120, "orange", 0.6), T("comentá", 800, 70, "white", 1.4, "bold")]},
]}
for s in (s1, s2):
    json.dump(s, open(f"../specs/{s['slug'].replace('pixel_curioso_', '')}.json", "w"), ensure_ascii=False, indent=1)
print("ok")
