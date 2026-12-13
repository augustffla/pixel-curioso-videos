import json
def T(t, y, size=80, color="white", at=0.0, font="black"): return {"type": "text", "t": t, "y": y, "size": size, "color": color, "at": at, "font": font}
def P(t, y, at=0.1, size=100): return {"type": "pop", "t": t, "y": y, "at": at, "size": size}
def B(label, val, y, color="teal", at=0.2): return {"type": "bar", "label": label, "val": val, "max": 7300, "y": y, "color": color, "at": at, "suffix": " km", "dur": 1.0}

# 12:00 — países: distancia en línea recta desde Miami (la ciudad real de GTA 6). Madrid 7.091 km y Buenos Aires 7.095 km (haversine, aprox.)
s1 = {"slug": "pixel_curioso_distancia_vice_city", "bg_tags": ["avion", "atardecer", "agua"], "scenes": [
 {"say": "Madrid y Buenos Aires están a la misma distancia de la ciudad de GTA 6.", "noauto": True, "clip": "c342.mp4",
  "els": [T("MADRID", 420, 160, "teal"), T("BUENOS AIRES", 590, 130, "orange"), T("MISMA DISTANCIA", 760, 100, "white")]},
 {"say": "Desde Miami: Madrid, a siete mil noventa y uno. Buenos Aires, a siete mil noventa y cinco.", "bg": "dark", "noauto": True,
  "els": [{"type": "versus", "title": "HASTA MIAMI", "a": {"label": "Madrid", "val": "7.091 km", "sub": "en línea recta"}, "b": {"label": "Buenos Aires", "val": "7.095 km", "sub": "en línea recta"}, "at": 0.2}]},
 {"say": "México, a dos mil. Y Montevideo, la más lejos: siete mil doscientos.", "bg": "dark", "noauto": True,
  "els": [T("¿A CUÁNTO DE MIAMI?", 380, 76, "white", 0.0, "bold"), B("México", 2065, 500, "teal", 0.3), B("Lima", 4218, 720, "teal", 1.0), B("Santiago", 6660, 940, "orange", 1.7), B("Montevideo", 7204, 1160, "orange", 2.4)]},
 {"say": "¿Y vos, a cuántos kilómetros de Miami estás? Decime de dónde sos.", "noauto": True, "clip": "c348.mp4",
  "els": [T("¿Y VOS", 450, 130, "teal", 0.1), T("A CUÁNTOS KM?", 620, 120, "orange", 0.3), T("decime de dónde sos", 790, 66, "white", 0.8, "bold")]},
]}

# 20:00 — real o falso de 1 dato: el pulpo gigante (kraken) abrazado a un barco hundido cerca de Vice City
s2 = {"slug": "pixel_curioso_rof_kraken", "bg_tags": ["agua", "nadar", "playa"], "scenes": [
 {"say": "¿Real o falso? En el fondo del mar de GTA 6 hay un pulpo gigante.", "noauto": True, "clip": "c336.mp4",
  "els": [T("¿REAL O FALSO?", 420, 100, "white"), T("UN PULPO", 590, 170, "orange"), T("GIGANTE", 770, 150, "teal")]},
 {"say": "Real. Está abrazado a un barco hundido, en el mar de Váis Síti. Bajás buceando, y podés nadar por adentro de sus tentáculos.", "noauto": True, "clip": "c457.mp4",
  "els": [P("REAL", 400, 0.1, 150), T("UN BARCO HUNDIDO", 600, 100, "white", 1.2), T("Y SUS TENTÁCULOS", 770, 100, "orange", 4.2)]},
 {"say": "Y en el Caribe real hay uno parecido: un barco hundido a propósito, con un pulpo de metal de veinticuatro metros.", "bg": "dark", "noauto": True,
  "els": [{"type": "versus", "title": "EL PULPO", "a": {"label": "GTA 6", "val": "Vice City", "sub": "barco hundido"}, "b": {"label": "Caribe real", "val": "24 m", "sub": "pulpo de metal"}, "at": 0.2}]},
 {"say": "¿Vos te animarías a bajar a verlo? Comentá.", "noauto": True, "clip": "c336.mp4",
  "els": [T("¿BAJARÍAS", 480, 140, "teal", 0.1), T("A VERLO?", 650, 140, "orange", 0.3), T("comentá", 810, 70, "white", 0.8, "bold")]},
]}

for s, f in ((s1, "specs/distancia_vice_city.json"), (s2, "specs/rof_kraken.json")):
    json.dump(s, open("../" + f, "w"), ensure_ascii=False, indent=1)
print("ok")
