import json
def T(t, y, size=80, color="white", at=0.0, font="black"): return {"type": "text", "t": t, "y": y, "size": size, "color": color, "at": at, "font": font}

# 12:00 — países + manejar (12ª vez): un nene en el asiento de adelante.
# Florida: Fla. Stat. 316.613(1)(a) (flsenate 2025): sillita/booster aprobado hasta los 5 años; la ley no dice nada de adelante/atrás.
#   FDOT Occupant Protection FAQ: "Passengers under the age of 18 must be belted in either the front or back seat".
# Uruguay: Ley 19.061 art. 1 (impo): de 0 a 12 años, asientos traseros (y menores de 18 de menos de 1,50 m).
# Argentina: Ley 24.449 art. 40 g) (argentina.gob.ar): menores de 10 años, asiento trasero.
# Chile: ChileAtiende (ley de sillas infantiles): menores de 12 años, siempre atrás.
# España: RGC art. 117 (RD 667/2015, BOE): 135 cm o menos, atrás con sistema de retención (con excepciones).
# México fuera (federal solo en carreteras federales: menores de 7 atrás; cambia por estado).
s1 = {"slug": "pixel_curioso_nene_adelante", "bg_tags": ["manejo", "playa"], "scenes": [
 {"say": "En la Florida de GTA 6, un nene puede ir en el asiento de adelante.", "noauto": True, "one_clip": True, "clip": "c224.mp4",
  "els": [T("UN NENE", 440, 170, "white"), T("ADELANTE", 620, 160, "orange", 0.2), T("es legal en la Florida de GTA 6", 790, 60, "white", 0.4, "bold")]},
 {"say": "La ley pide sillita hasta los cinco años. Pero dónde se sienta, no lo dice.", "bg": "dark", "noauto": True,
  "els": [{"type": "versus", "title": "LA LEY EN FLORIDA", "a": {"label": "Sillita", "val": "5", "sub": "años"}, "b": {"label": "¿Atrás?", "val": "NO", "sub": "dice nada"}, "at": 0.2}]},
 {"say": "Pero hasta los doce años, en Uruguay y en Chile, van atrás. Y en Argentina, hasta los diez.", "bg": "dark", "noauto": True,
  "els": [T("ATRÁS HASTA LOS...", 380, 70, "white", 0.0, "bold"),
          {"type": "bar", "label": "Uruguay", "val": 12, "max": 14, "y": 520, "color": "teal", "at": 0.6, "suffix": " años", "dec": 0, "dur": 1.0},
          {"type": "bar", "label": "Chile", "val": 12, "max": 14, "y": 720, "color": "teal", "at": 1.4, "suffix": " años", "dec": 0, "dur": 1.0},
          {"type": "bar", "label": "Argentina", "val": 10, "max": 14, "y": 920, "color": "orange", "at": 3.0, "suffix": " años", "dec": 0, "dur": 1.0}]},
 {"say": "Y en España, si medís menos de un metro treinta y cinco, vas atrás.", "bg": "dark", "noauto": True,
  "els": [{"type": "flag", "codes": ["es"], "at": 0.3, "x": 540, "y": 470, "w": 240}, T("1,35 m", 720, 170, "orange", 1.0), T("o menos: atrás", 880, 70, "white", 2.0, "bold")]},
 {"say": "¿Y vos, a qué edad pasaste adelante? Decime de dónde sos.", "noauto": True, "clip": "c861.mp4",
  "els": [T("¿Y VOS?", 470, 150, "teal", 0.1), T("¿A QUÉ EDAD?", 640, 140, "orange", 0.6), T("decime de dónde sos", 800, 66, "white", 1.4, "bold")]},
]}
for s in (s1,):
    json.dump(s, open(f"../specs/{s['slug'].replace('pixel_curioso_', '')}.json", "w"), ensure_ascii=False, indent=1)
print("ok")
