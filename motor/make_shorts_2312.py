import json
def T(t, y, size=80, color="white", at=0.0, font="black"): return {"type": "text", "t": t, "y": y, "size": size, "color": color, "at": at, "font": font}

# 12:00 — países + manejar (5ª vez, lo que más rinde en TikTok): cinturón en el asiento de atrás.
# Florida: Fla. Stat. 316.614 (2025, flsenate.gov) + FDOT FAQ: obligatorio conductor y TODOS los de adelante; los menores de 18,
# en cualquier asiento; los mayores de 18 atrás NO están obligados (FLHSMV dice lo mismo: "all drivers, all front seat passengers and
# all passengers under the age of 18"). Uruguay: Ley 18.191 art. 31 (impo.com.uy): también los pasajeros de los asientos traseros.
# España: traseros obligatorios desde 1992 (Mapfre, DGT). Argentina: Ley 24.449, "todos tienen que llevar puesto el cinturón"
# (argentina.gob.ar Derecho Fácil). Chile fuera (atrás solo autos de 2002 en adelante, 1 fuente); México fuera (cambia por estado).
s1 = {"slug": "pixel_curioso_cinturon_atras", "bg_tags": ["manejo", "deportivo"], "scenes": [
 {"say": "En la Florida de GTA 6, si vas atrás, no tenés que usar cinturón.", "noauto": True, "clip": "c230.mp4",
  "els": [T("ATRÁS", 440, 200, "orange"), T("SIN CINTURÓN", 630, 130, "white", 0.2), T("en la Florida de GTA 6", 790, 66, "white", 0.4, "bold")]},
 {"say": "Adelante es obligatorio para todos. Atrás, solo para los menores de dieciocho.", "bg": "dark", "noauto": True,
  "els": [{"type": "versus", "title": "¿CINTURÓN OBLIGATORIO?", "a": {"label": "Adelante", "val": "SÍ", "sub": "todos"},
           "b": {"label": "Atrás", "val": "NO", "sub": "si sos mayor"}, "at": 0.2}]},
 {"say": "En Uruguay, en Argentina y en España, es obligatorio en todos los asientos.", "noauto": True, "clip": "c858.mp4",
  "els": [{"type": "flag", "codes": ["uy", "ar", "es"], "at": 0.3, "x": 540, "y": 430, "w": 240}, T("OBLIGATORIO", 680, 140, "teal", 1.2), T("ATRÁS TAMBIÉN", 850, 110, "orange", 2.6)]},
 {"say": "Ojo: abrochate igual. ¿Y en tu país, es obligatorio atrás? Decime de dónde sos.", "noauto": True, "clip": "c225.mp4",
  "els": [T("¿Y EN TU PAÍS?", 470, 130, "teal", 0.1), T("¿ATRÁS TAMBIÉN?", 640, 110, "orange", 1.6), T("decime de dónde sos", 800, 66, "white", 2.4, "bold")]},
]}

# 20:00 — "vos / código para anotar" (el del 092319 tuvo 34 s de media en un Short de ~24 s: >100 %, el mejor en retención, y
# 671 en TikTok). Janjak's Garage, La Perle (Vice City): caja fuerte con código 4444, en un papelito de la heladera de la oficina
# (VGC, Beebom, KeenGamer, Dexerto: los 4 coinciden en 4444 y la heladera). Adentro: plata (monto solo en Beebom → no se dice).
# En el taller: un auto rosa (Declasse Gin Tulip; VGC y Beebom). Lo cuida una banda (VGC) → no se dice en el video (violencia).
# Loop nuevo: la pregunta del final no es el número (4444 es fácil) sino DÓNDE estaba escrito.
s2 = {"slug": "pixel_curioso_caja_4444", "bg_tags": ["ciudad", "noche"], "scenes": [
 {"say": "Anotá este número: cuatro, cuatro, cuatro, cuatro. Abre una caja fuerte en GTA 6.", "noauto": True, "clip": "c337.mp4",
  "els": [T("ANOTÁ ESTO", 440, 120, "white"), T("4444", 640, 220, "teal"), T("ABRE UNA CAJA FUERTE", 820, 96, "orange", 2.8)]},
 {"say": "Es en un taller de autos de Váis Síti. La clave está en un papelito, en la heladera de la oficina.", "noauto": True, "clip": "c734.mp4",
  "els": [T("UN TALLER", 450, 140, "white", 0.1), T("EN VICE CITY", 620, 120, "teal", 1.0), T("LA HELADERA", 800, 120, "orange", 3.4)]},
 {"say": "Abrís la caja, y hay plata. Y en el taller te espera un auto rosa.", "noauto": True, "clip": "c356.mp4",
  "els": [T("PLATA", 450, 170, "teal", 0.1), T("Y UN AUTO", 630, 130, "white", 2.0), T("ROSA", 800, 160, "pink", 2.4)]},
 {"say": "Taller, heladera, caja fuerte. Y listo.", "bg": "dark", "noauto": True,
  "els": [{"type": "timeline", "items": [["1", "Taller"], ["2", "Heladera"], ["3", "Caja"]], "at": 0.2}]},
 {"say": "¿Te acordás dónde estaba la clave? Comentalo sin mirar.", "noauto": True, "clip": "c354.mp4",
  "els": [T("¿DÓNDE ESTABA", 470, 120, "teal", 0.1), T("LA CLAVE?", 640, 140, "orange", 0.3), T("comentalo sin mirar", 800, 66, "white", 0.8, "bold")]},
]}
for s in (s1, s2):
    json.dump(s, open(f"../specs/{s['slug'].replace('pixel_curioso_', '')}.json", "w"), ensure_ascii=False, indent=1)
print("ok")
