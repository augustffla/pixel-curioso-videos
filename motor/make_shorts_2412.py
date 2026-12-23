import json
def T(t, y, size=80, color="white", at=0.0, font="black"): return {"type": "text", "t": t, "y": y, "size": size, "color": color, "at": at, "font": font}

# 12:00 — países + manejar (6ª vez, lo que más rinde en TikTok): celular en la mano al manejar.
# Florida: Fla. Stat. 316.306 (2025, flsenate.gov): el celular en la mano está prohibido SOLO en zonas escolares y zonas de obra
# (con trabajadores); 316.305 + FLHSMV: escribir/leer mensajes prohibido (multa base US$ 30 la 1ª vez). news4jax (05/2026) dice
# "hands-free" pero no coincide con el texto de la ley → se sigue la ley. Uruguay: Ley 19.061 art. 13 (impo.com.uy), solo sin manos.
# Argentina: Ley 24.449 (BAE Negocios: "salvo con manos libres"). Chile: Ley 21.377 "No Chat" (Autofact: falta gravísima).
# España: 6 puntos y 200 € (DGT, varios medios 2026). México fuera (cambia por estado/ciudad).
s1 = {"slug": "pixel_curioso_celular_manejando", "bg_tags": ["manejo", "deportivo"], "scenes": [
 {"say": "En la Florida de GTA 6, podés manejar hablando por celular, con el celular en la mano.", "noauto": True, "clip": "c226.mp4",
  "els": [T("CELULAR", 440, 190, "orange"), T("EN LA MANO", 630, 130, "white", 0.2), T("manejando, en la Florida de GTA 6", 790, 60, "white", 0.4, "bold")]},
 {"say": "Lo que no podés es escribir mensajes. Y cerca de escuelas y de obras, tampoco en la mano.", "bg": "dark", "noauto": True,
  "els": [{"type": "versus", "title": "MANEJANDO EN FLORIDA", "a": {"label": "Hablar", "val": "SÍ", "sub": "en la mano"},
           "b": {"label": "Mensajes", "val": "NO", "sub": "nunca"}, "at": 0.2}]},
 {"say": "En Uruguay, en Argentina, en Chile y en España, con el celular en la mano te multan. Solo manos libres.", "noauto": True, "clip": "c861.mp4",
  "els": [{"type": "flag", "codes": ["uy", "ar", "cl", "es"], "at": 0.3, "x": 540, "y": 430, "w": 200}, T("TE MULTAN", 680, 140, "teal", 1.6), T("SOLO MANOS LIBRES", 850, 96, "orange", 3.2)]},
 {"say": "Ojo: mejor no lo uses. ¿Y en tu país, te multan? Decime de dónde sos.", "noauto": True, "clip": "c224.mp4",
  "els": [T("¿Y EN TU PAÍS?", 470, 130, "teal", 0.1), T("¿TE MULTAN?", 640, 120, "orange", 1.6), T("decime de dónde sos", 800, 66, "white", 2.4, "bold")]},
]}

# 17:00 — frase sin terminar + secreto raro y VISUAL (nieve ~106 %, el mecanismo que mejor retiene).
# Leviatán: esqueleto de un monstruo marino gigante en el fondo del mar, Mariana County, ~1 km al oeste de Bobcat Key, ~20 m de
# profundidad (KeenGamer 14/12, Gfinity 02/12, VGC 15/12). "La calavera sola es más alta que Jason" y se nada entre las costillas
# (KeenGamer; Gfinity "swim right through"). Hace falta barco y equipo de buceo (KeenGamer, Gfinity). Sin recompensa de plata.
# El rugido: solo VGC → no se dice. Rockstar no confirmó nada → "nadie sabe qué era" queda como pregunta, no como dato.
s2 = {"slug": "pixel_curioso_leviatan", "bg_tags": ["agua", "nadar"], "scenes": [
 {"say": "GTA 6 tiene un monstruo marino. Pero solo quedan sus huesos.", "noauto": True, "clip": "c341.mp4",
  "els": [T("UN MONSTRUO", 440, 150, "teal"), T("MARINO", 610, 170, "white", 0.2), T("PERO...", 800, 120, "orange", 2.2)]},
 {"say": "Está en el fondo del mar, lejos de la costa, a unos veinte metros. Tenés que bajar buceando.", "noauto": True, "clip": "c466.mp4",
  "els": [T("EN EL FONDO", 450, 140, "white", 0.1), T("DEL MAR", 620, 140, "teal", 0.9), T("unos 20 metros", 790, 70, "white", 2.6, "bold")]},
 {"say": "La calavera sola es más alta que Jason. Y podés nadar entre sus costillas.", "bg": "dark", "noauto": True,
  "els": [{"type": "versus", "title": "¿QUIÉN ES MÁS ALTO?", "a": {"label": "Calavera", "val": "MÁS ALTA", "sub": "del monstruo"},
           "b": {"label": "Jason", "val": "MÁS BAJO", "sub": "el protagonista"}, "at": 0.2}]},
 {"say": "Nadie sabe qué era. ¿Vos te meterías a nadar ahí? Sí o no.", "noauto": True, "clip": "c457.mp4",
  "els": [T("¿TE METERÍAS?", 470, 130, "teal", 0.1), T("SÍ O NO", 640, 150, "orange", 1.6), T("comentalo", 800, 66, "white", 2.2, "bold")]},
]}

# 20:00 — "vos / código para anotar" (092319: ~140 % de duración media, el mejor; 727 en TikTok). Loop: "¿te acordás del número?"
# (6 cifras, difícil, como el 092319). Se descartó el hotel Marbelle (955214): ya salió en el largo del 23/12.
# Búnker del presidente Russo (presidente inventado del juego): código 010317 en la puerta del búnker de Sharktooth Island, una isla
# chica (VGC, allthings.how, GTA BOOM, GamesFuze: los 4 coinciden en 010317). Es su fecha de nacimiento, 3 de enero de 1917
# (allthings, GTA BOOM). Adentro: caja fuerte con su pistola (los 4) y una foto que es la pista para un 2º búnker (VGC, allthings,
# GamesFuze) donde hay un tanque (VGC y GamesFuze "tank" Hauners Ridgway; allthings "armored car (the 'tank')"). Si te lo quedás
# o no, no coincide → no se dice. Se empieza hablando con un viejo en un monumento de Vice City (no se dice: alarga).
s3 = {"slug": "pixel_curioso_bunker_010317", "bg_tags": ["ciudad", "noche"], "scenes": [
 {"say": "Anotá este número: cero, uno, cero, tres, uno, siete. Abre un búnker secreto en GTA 6.", "noauto": True, "clip": "c350.mp4",
  "els": [T("ANOTÁ ESTO", 440, 120, "white"), T("010317", 640, 200, "teal"), T("ABRE UN BÚNKER", 820, 110, "orange", 3.0)]},
 {"say": "Es la fecha en que nació un presidente inventado del juego. Y su búnker está en una isla chiquita.", "noauto": True, "clip": "c817.mp4",
  "els": [T("UN PRESIDENTE", 450, 130, "white", 0.1), T("INVENTADO", 620, 130, "teal", 0.6), T("EN UNA ISLA", 800, 120, "orange", 3.6)]},
 {"say": "Adentro hay una pista que te lleva a otro búnker. Y ahí te espera un tanque.", "bg": "dark", "noauto": True,
  "els": [{"type": "timeline", "items": [["1", "Isla"], ["2", "Pista"], ["3", "Tanque"]], "at": 0.2}]},
 {"say": "¿Te acordás del número? Comentalo sin mirar.", "noauto": True, "clip": "c354.mp4",
  "els": [T("¿TE ACORDÁS", 470, 120, "teal", 0.1), T("DEL NÚMERO?", 640, 130, "orange", 0.3), T("comentalo sin mirar", 800, 66, "white", 0.8, "bold")]},
]}
for s in (s1, s2, s3):
    json.dump(s, open(f"../specs/{s['slug'].replace('pixel_curioso_', '')}.json", "w"), ensure_ascii=False, indent=1)
print("ok")
