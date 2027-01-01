import json
def T(t, y, size=80, color="white", at=0.0, font="black"): return {"type": "text", "t": t, "y": y, "size": size, "color": color, "at": at, "font": font}
def P(t, y, at=0.1, size=100): return {"type": "pop", "t": t, "y": y, "at": at, "size": size}
def B(label, val, y, color="teal", at=0.2): return {"type": "bar", "label": label, "val": val, "max": 20, "y": y, "color": color, "at": at, "suffix": " años", "dec": 0, "dur": 1.0}

# 12:00 — países: edad para manejar. Florida: learner's license desde 15 (Fla. Stat. 322.1615(1)), acompañado por alguien de 21+.
# Uruguay 18 (gub.uy, categoría B), Argentina 17 con autorización de padres (Ley 24.449 vía Ámbito/Practicatest; varía por provincia),
# Chile 18 (excepción 17 con condiciones, REDIMIN/Practicatest), Colombia 16 particulares (Practicatest), España 18 (Your Europe, cat. B).
# México varía por estado: no se nombra.
s1 = {"slug": "pixel_curioso_edad_manejar", "bg_tags": ["deportivo", "playa"], "scenes": [
 {"say": "En la Florida de GTA 6, a los quince años ya podés manejar.", "noauto": True, "clip": "c230.mp4",
  "els": [T("15 AÑOS", 430, 190, "teal"), T("Y YA MANEJÁS", 620, 120, "white"), T("EN FLORIDA", 780, 120, "orange")]},
 {"say": "Con permiso de aprendiz y un adulto al lado, pero manejás. En Uruguay, recién a los dieciocho.", "bg": "dark", "noauto": True,
  "els": [{"type": "versus", "title": "EDAD PARA MANEJAR", "a": {"label": "Florida", "val": "15", "sub": "con un adulto"},
           "b": {"label": "Uruguay", "val": "18", "sub": "años"}, "at": 0.2}]},
 {"say": "En Colombia, dieciséis. En Argentina, diecisiete. En Chile y España, dieciocho.", "bg": "dark", "noauto": True,
  "els": [T("EDAD PARA MANEJAR", 380, 70, "white", 0.0, "bold"), B("Florida", 15, 480, "orange", 0.0), B("Colombia", 16, 640, "teal", 0.2),
          B("Argentina", 17, 800, "teal", 1.4), B("Chile", 18, 960, "teal", 2.8), B("España", 18, 1120, "teal", 3.0), B("Uruguay", 18, 1280, "teal", 3.2)]},
 {"say": "¿Y en tu país, a qué edad se puede? Decime de dónde sos.", "noauto": True, "clip": "c227.mp4",
  "els": [T("¿Y EN TU PAÍS?", 470, 130, "teal", 0.1), T("¿A QUÉ EDAD?", 640, 120, "orange", 0.3), T("decime de dónde sos", 800, 66, "white", 0.8, "bold")]},
]}

# 17:00 — frase sin terminar / secreto (el formato de "nieve", el que más retuvo): la tienda de tatuajes Electric Fang solo abre
# con la Ultimate Edition (allthings.how, GTA Boom, Dexerto, Insider Gaming); precios de lanzamiento en EE. UU.: 80 normal / 100 Ultimate.
# Hay más locales bloqueados (Dexerto: "in-game stores locked behind Ultimate Edition").
s2 = {"slug": "pixel_curioso_tienda_cerrada", "bg_tags": ["ciudad", "noche"], "scenes": [
 {"say": "GTA 6 tiene una tienda de tatuajes. Pero vos capaz no podés entrar.", "noauto": True, "clip": "c351.mp4",
  "els": [T("GTA 6 TIENE", 440, 120, "white"), T("TATUAJES", 630, 180, "teal"), T("PERO...", 810, 130, "orange")]},
 {"say": "Solo abre con la edición más cara, la de unos cien dólares. Con la normal, de ochenta, la puerta queda cerrada.", "bg": "dark", "noauto": True,
  "els": [{"type": "versus", "title": "LA TIENDA", "a": {"label": "Edición normal", "val": "80", "sub": "dólares: cerrada"},
           "b": {"label": "Edición cara", "val": "100", "sub": "dólares: abierta"}, "at": 0.2}]},
 {"say": "Y no es el único local cerrado: hay más negocios que solo abren con esa edición.", "noauto": True, "clip": "c354.mp4",
  "els": [T("NO ES EL ÚNICO", 450, 115, "white", 0.1), T("LOCAL", 620, 150, "teal", 1.0), T("CERRADO", 790, 150, "orange", 1.3)]},
 {"say": "¿Vos cuál compraste, la normal o la cara? Comentá.", "noauto": True, "clip": "c348.mp4",
  "els": [T("¿LA NORMAL", 470, 130, "teal", 0.1), T("O LA CARA?", 640, 130, "orange", 0.3), T("comentá", 800, 70, "white", 0.8, "bold")]},
]}

# 20:00 — real o falso de 1 dato con miedo + visual: faro de St. Lucia (Little Hardin Island), de noche: los fantasmas de los dos
# guardianes se pelean y uno tira al otro por el balcón; después cuchillo maldito en un barco hundido y barco fantasma con binoculares
# (GTA Boom, NoobFeed, Dexerto, xboxplay; condado y hora exacta difieren: no se dicen).
s3 = {"slug": "pixel_curioso_rof_faro_fantasmas", "bg_tags": ["agua", "atardecer"], "scenes": [
 {"say": "¿Real o falso? En un faro de GTA 6, de noche, aparecen dos fantasmas.", "noauto": True, "clip": "c341.mp4",
  "els": [T("¿REAL O FALSO?", 420, 100, "white"), T("2 FANTASMAS", 590, 150, "teal"), T("EN UN FARO", 770, 130, "orange")]},
 {"say": "Real. Son los dos guardianes del faro. Discuten, se pelean, y uno tira al otro por el balcón.", "noauto": True, "clip": "c817.mp4",
  "els": [P("REAL", 400, 0.1, 150), T("LOS GUARDIANES", 600, 100, "white", 1.0), T("SE PELEAN", 760, 120, "teal", 3.2), T("Y UNO CAE", 920, 120, "orange", 4.6)]},
 {"say": "Después buscás un cuchillo maldito en el fondo del mar. Y desde el faro, con binoculares, ves un barco fantasma.", "bg": "dark", "noauto": True,
  "els": [{"type": "timeline", "items": [["1", "Fantasmas"], ["2", "Cuchillo"], ["3", "Barco"]], "at": 0.2}]},
 {"say": "¿Vos subirías a ese faro de noche? Comentá.", "noauto": True, "clip": "c349.mp4",
  "els": [T("¿SUBIRÍAS", 470, 140, "teal", 0.1), T("DE NOCHE?", 640, 140, "orange", 0.3), T("comentá", 800, 70, "white", 0.8, "bold")]},
]}

for s, f in ((s1, "specs/edad_manejar.json"), (s2, "specs/tienda_cerrada.json"), (s3, "specs/rof_faro_fantasmas.json")):
    json.dump(s, open("../" + f, "w"), ensure_ascii=False, indent=1)
print("ok")
