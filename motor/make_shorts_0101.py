import json
def T(t, y, size=80, color="white", at=0.0, font="black"): return {"type": "text", "t": t, "y": y, "size": size, "color": color, "at": at, "font": font}

# 12:00 (1/1) — países + manejar: manejar por la playa.
# Florida: Daytona Beach CVB (daytonabeach.com, "Driving on the Beach"): autos permitidos en zonas marcadas de la playa de la salida a la
#   puesta del sol (según la marea), 10 mph; primeras carreras de autos y motos en la playa en 1902. Volusia County (volusia.org beach rules):
#   "The 10 mph speed limit is strictly enforced" (multa desde US$ 116). 10 mph = 16 km/h.
# Uruguay: Ley 16.736 art. 452 (impo): vehículos que invadan zonas de playa o anteplaya donde está prohibido el tránsito no autorizado →
#   25 UR (+50 % por reincidencia) y se puede incautar el vehículo; gub.uy Presidencia (12/01/2018): "normativa que prohíbe el ingreso de
#   vehículos a las playas", multa 5 a 25 UR, incautación. Hosteltur 04/01/2017: misma ley.
# España: Ley 22/1988 de Costas art. 33.5 (iberley; RACE 10/12/2026): "Quedarán prohibidos el estacionamiento y la circulación no
#   autorizada de vehículos". Monto de multa: solo RACE → no se dice.
s1 = {"slug": "pixel_curioso_auto_playa", "bg_tags": ["playa", "deportivo"], "scenes": [
 {"say": "En la Florida de GTA 6, podés manejar por la playa.", "noauto": True, "one_clip": True, "clip": "c225.mp4",
  "els": [T("EN AUTO", 430, 150, "white"), T("POR LA PLAYA", 610, 140, "orange", 0.15), T("y en la Florida de GTA 6 es legal", 780, 56, "white", 0.4, "bold")]},
 {"say": "En Daytona Beach se puede, de día, y a no más de dieciséis kilómetros por hora.", "bg": "dark", "noauto": True,
  "els": [T("DAYTONA BEACH", 400, 100, "teal", 0.0), T("DE DÍA", 600, 130, "white", 1.4), T("16 km/h", 800, 150, "orange", 2.6), T("como máximo", 950, 66, "white", 3.0, "bold")]},
 {"say": "Es una costumbre de más de cien años: ahí corrían carreras de autos en la arena.", "noauto": True, "one_clip": True, "clip": "c230.mp4",
  "els": [T("DESDE 1902", 440, 140, "orange", 0.3), T("carreras en la arena", 620, 70, "white", 1.6, "bold")]},
 {"say": "Pero en Uruguay y en España, entrar con el auto a la arena está prohibido. En Uruguay, te multan y te pueden llevar el auto.", "bg": "dark", "noauto": True,
  "els": [{"type": "flag", "codes": ["uy", "es"], "at": 0.3, "x": 540, "y": 470, "w": 220}, T("PROHIBIDO", 720, 140, "orange", 1.4),
          T("multa + te llevan el auto", 900, 64, "white", 4.0, "bold")]},
 {"say": "¿Y en tu país se puede entrar a la playa con el auto? Decime de dónde sos.", "noauto": True, "one_clip": True, "clip": "c223.mp4",
  "els": [T("¿Y EN TU PAÍS?", 470, 130, "teal", 0.1), T("¿SE PUEDE?", 640, 140, "orange", 0.6), T("decime de dónde sos", 800, 66, "white", 1.4, "bold")]},
]}
for s in (s1,):
    json.dump(s, open(f"../specs/{s['slug'].replace('pixel_curioso_', '')}.json", "w"), ensure_ascii=False, indent=1)
print("ok")
