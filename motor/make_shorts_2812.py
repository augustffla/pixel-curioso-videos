import json
def T(t, y, size=80, color="white", at=0.0, font="black"): return {"type": "text", "t": t, "y": y, "size": size, "color": color, "at": at, "font": font}

# 12:00 — países + manejar (10ª vez): viajar en la caja de una camioneta.
# Florida: Fla. Stat. 316.2015 (flsenate.gov 2026): (2)(b) prohíbe que un menor de 18 viaje en la caja abierta de una pickup en las
# autopistas de acceso limitado (salvo asientos y cinturones instalados); para mayores de edad no hay prohibición (ClickOrlando/Trooper Steve,
# drivinglaws.org, AOL/USA Today Network: adultos pueden ir sentados en la caja, sin cinturón). Uruguay: Ley 19.061 art. 14 (impo.com.uy):
# "Se prohíbe el transporte de personas en la caja de cualquier tipo de vehículo que no haya sido diseñado para tal fin."
# Argentina/Chile/España/México no verificados → afuera. Fondo de la escena 2: c802 (pickup del juego con la caja a la vista, sin subtítulos).
s1 = {"slug": "pixel_curioso_caja_camioneta", "bg_tags": ["manejo", "playa", "autopista"], "scenes": [
 {"say": "En la Florida de GTA 6, podés viajar en la caja de una camioneta.", "noauto": True, "one_clip": True, "clip": "c225.mp4",
  "els": [T("EN LA CAJA", 440, 150, "orange"), T("¡ES LEGAL!", 620, 160, "white", 0.2), T("en la Florida de GTA 6", 790, 62, "white", 0.4, "bold")]},
 {"say": "Si sos mayor de edad, vas atrás, al aire libre, y nadie te multa.", "noauto": True, "one_clip": True, "clip": "c802.mp4",
  "els": [T("MAYORES", 450, 150, "teal", 0.1), T("AL AIRE LIBRE", 630, 120, "orange", 0.9), T("sin multa", 790, 70, "white", 1.6, "bold")]},
 {"say": "Los menores de dieciocho, no: en la autopista está prohibido.", "noauto": True, "clip": "c861.mp4",
  "els": [T("MENORES", 450, 150, "orange", 0.1), T("PROHIBIDO", 630, 150, "white", 0.8), T("en la autopista", 790, 66, "white", 1.4, "bold")]},
 {"say": "Pero en Uruguay está prohibido para todos: nadie puede viajar en la caja.", "bg": "dark", "noauto": True,
  "els": [{"type": "flag", "codes": ["uy"], "at": 0.3, "x": 540, "y": 470, "w": 240}, T("PROHIBIDO", 720, 150, "orange", 1.2), T("PARA TODOS", 880, 110, "teal", 2.0)]},
 {"say": "Ojo: es peligroso. ¿Y en tu país, se puede? Decime de dónde sos.", "noauto": True, "clip": "c230.mp4",
  "els": [T("¿Y EN TU PAÍS?", 470, 130, "teal", 0.6), T("¿SE PUEDE?", 640, 150, "orange", 1.4), T("decime de dónde sos", 800, 66, "white", 2.0, "bold")]},
]}
for s in (s1,):
    json.dump(s, open(f"../specs/{s['slug'].replace('pixel_curioso_', '')}.json", "w"), ensure_ascii=False, indent=1)
print("ok")
