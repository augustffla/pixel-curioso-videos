import json
def T(t, y, size=80, color="white", at=0.0, font="black"): return {"type": "text", "t": t, "y": y, "size": size, "color": color, "at": at, "font": font}

# 17:00 — países + manejar (9ª vez): matrícula adelante.
# Florida: Fla. Stat. 316.605(1) (flsenate.gov 2025): la matrícula va "one on the rear and, if two, the other on the front";
# FLHSMV RS-01: "the license plate is displayed on the rear of the vehicle" (a los autos se les da una sola); Jalopnik (09/2025): Florida
# está entre los 21 estados que solo exigen la de atrás. Uruguay: Ley 18.191 art. 28 num. 4 (impo.com.uy): "Todo vehículo automotor deberá
# identificarse mediante dos placas, delantera y trasera". España: Reglamento General de Vehículos, anexo XVIII III.1 (iberley):
# "Los automóviles ... deberán llevar dos placas de matrícula ... Una se colocará en la parte delantera". Argentina/Chile/México no verificados → afuera.
s1 = {"slug": "pixel_curioso_matricula_adelante", "bg_tags": ["manejo", "playa"], "scenes": [
 {"say": "En la Florida de GTA 6, los autos no llevan matrícula adelante.", "noauto": True, "one_clip": True, "clip": "c225.mp4",
  "els": [T("SIN MATRÍCULA", 440, 140, "orange"), T("ADELANTE", 620, 170, "white", 0.2), T("en la Florida de GTA 6", 790, 62, "white", 0.4, "bold")]},
 {"say": "Llevan una sola, atrás. Adelante, nada.", "noauto": True, "clip": "c733.mp4",
  "els": [T("UNA SOLA", 450, 160, "teal", 0.1), T("ATRÁS", 630, 150, "orange", 0.8), T("matrícula · placa · patente", 800, 62, "white", 1.4, "bold")]},
 {"say": "Pero en Uruguay y en España son obligatorias dos: una adelante y otra atrás.", "bg": "dark", "noauto": True,
  "els": [{"type": "flag", "codes": ["uy", "es"], "at": 0.3, "x": 540, "y": 470, "w": 220}, T("DOS", 720, 190, "teal", 1.6), T("ADELANTE Y ATRÁS", 900, 100, "orange", 2.6)]},
 {"say": "¿Y en tu país, cuántas lleva el auto? Decime de dónde sos.", "noauto": True, "clip": "c294.mp4",
  "els": [T("¿Y EN TU PAÍS?", 470, 130, "teal", 0.1), T("¿UNA O DOS?", 640, 140, "orange", 1.2), T("decime de dónde sos", 800, 66, "white", 1.8, "bold")]},
]}
for s in (s1,):
    json.dump(s, open(f"../specs/{s['slug'].replace('pixel_curioso_', '')}.json", "w"), ensure_ascii=False, indent=1)
print("ok")
