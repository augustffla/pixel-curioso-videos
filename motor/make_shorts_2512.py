import json
def T(t, y, size=80, color="white", at=0.0, font="black"): return {"type": "text", "t": t, "y": y, "size": size, "color": color, "at": at, "font": font}

# 12:00 — países + manejar (7ª vez, lo que más rinde en TikTok): doblar a la derecha con luz roja.
# Florida: Fla. Stat. 316.075(1)(c)1.a (flsenate.gov 2025): después de frenar del todo, se puede doblar a la derecha con luz roja,
# cediendo el paso a peatones y autos, salvo que un cartel lo prohíba. Uruguay: Ley 18.191 art. 36 (impo.com.uy): roja continua =
# detenerse; a la derecha solo con verde (o flecha verde). Argentina: Ley 24.449 art. 44 a)2 (argentina.gob.ar): "con luz roja,
# detenerse ... evitando luego cualquier movimiento". España: Reglamento General de Circulación art. 146 (papelea/BOE): con roja no
# se rebasa el semáforo; solo una flecha verde permite el giro. México fuera (CDMX lo prohíbe salvo cartel; cambia por estado).
s1 = {"slug": "pixel_curioso_derecha_en_rojo", "bg_tags": ["manejo", "calle"], "scenes": [
 {"say": "En la Florida de GTA 6, con el semáforo en rojo, podés doblar a la derecha.", "noauto": True, "clip": "c219.mp4",
  "els": [T("EN ROJO", 440, 200, "orange"), T("DOBLÁS", 630, 150, "white", 0.2), T("en la Florida de GTA 6", 790, 64, "white", 0.4, "bold")]},
 {"say": "Frenás del todo, dejás pasar a la gente, y doblás. Salvo que un cartel lo prohíba.", "bg": "dark", "noauto": True,
  "els": [{"type": "timeline", "items": [["1", "Frenás"], ["2", "Cedés"], ["3", "Doblás"]], "at": 0.2}]},
 {"say": "En Uruguay, en Argentina y en España, no. Con rojo, te quedás quieto hasta el verde.", "noauto": True, "clip": "c213.mp4",
  "els": [{"type": "flag", "codes": ["uy", "ar", "es"], "at": 0.3, "x": 540, "y": 430, "w": 220}, T("CON ROJO, NO", 680, 130, "teal", 1.6), T("ESPERÁS EL VERDE", 850, 96, "orange", 3.0)]},
 {"say": "¿Y en tu país, se puede? Decime de dónde sos.", "noauto": True, "clip": "c293.mp4",
  "els": [T("¿Y EN TU PAÍS?", 470, 130, "teal", 0.1), T("¿SE PUEDE?", 640, 130, "orange", 1.2), T("decime de dónde sos", 800, 66, "white", 1.8, "bold")]},
]}

# 20:00 — frase sin terminar + misterio visual (no código: el largo de hoy es de códigos).
# Gliding Man: 4 torres de vigilancia de incendios alrededor del monte Kalaga, Lummox County (Switchback, Kalaga, Stone Hills, Moreau)
# (VGC 24/12, NoobFeed, Gfinity 23/12). Libretas de guardabosques: guardabosques desaparecidos, luces raras, radio rara y un "hombre
# que planea" (los 3). Moreau está quemada (incendio a las 3 de la mañana del 16 de junio) y su radio hace ruidos de noche (VGC: después
# de las 3; Gfinity: desde las 22, más fuerte cerca de las 3) → "de noche". Cobertizo con cartel "Zone 69" y dibujo de un
# extraterrestre (NoobFeed) → no se dice (1 fuente). Sin recompensa, misterio sin resolver, Rockstar no dijo nada (los 3).
s2 = {"slug": "pixel_curioso_torre_quemada", "bg_tags": ["naturaleza", "avion"], "scenes": [
 {"say": "GTA 6 tiene una torre quemada. Y de noche, su radio hace ruidos.", "noauto": True, "clip": "c346.mp4",
  "els": [T("UNA TORRE", 440, 160, "white"), T("QUEMADA", 620, 180, "orange", 0.2), T("y su radio suena de noche", 800, 66, "white", 2.4, "bold")]},
 {"say": "Está en el bosque, en el norte. Y alrededor hay otras tres torres, con libretas de guardabosques.", "noauto": True, "clip": "c481.mp4",
  "els": [T("4 TORRES", 450, 160, "teal", 0.1), T("EN EL BOSQUE", 630, 120, "white", 0.8), T("con libretas", 800, 70, "white", 3.2, "bold")]},
 {"say": "Las libretas hablan de guardabosques que desaparecieron, de luces raras, y de un hombre que planea por el aire.", "noauto": True, "clip": "c473.mp4",
  "els": [T("DESAPARECIDOS", 450, 120, "orange", 0.2), T("LUCES RARAS", 620, 120, "white", 2.0), T("UN HOMBRE QUE PLANEA", 800, 88, "teal", 3.8)]},
 {"say": "Nadie lo resolvió. ¿Vos subirías a esa torre de noche? Sí o no.", "noauto": True, "clip": "c398.mp4",
  "els": [T("¿SUBIRÍAS", 470, 130, "teal", 0.1), T("DE NOCHE?", 640, 140, "orange", 1.4), T("sí o no", 800, 70, "white", 2.6, "bold")]},
]}
for s in (s1, s2):
    json.dump(s, open(f"../specs/{s['slug'].replace('pixel_curioso_', '')}.json", "w"), ensure_ascii=False, indent=1)
print("ok")
