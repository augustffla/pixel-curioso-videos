import json
def T(t, y, size=80, color="white", at=0.0, font="black"): return {"type": "text", "t": t, "y": y, "size": size, "color": color, "at": at, "font": font}
def P(t, y, at=0.1, size=100): return {"type": "pop", "t": t, "y": y, "at": at, "size": size}
def C(to, y, at=0.6, suffix="", prefix="", size=130, color="orange", dur=1.4): return {"type": "count", "to": to, "y": y, "at": at, "suffix": suffix, "prefix": prefix, "size": size, "color": color, "dur": dur}
s1 = {"slug": "pixel_curioso_33mil_personajes", "bg_tags": ["calle", "caminar", "barrio", "negocios"], "scenes": [
 {"say": "Si saludaras a un personaje distinto de GTA 6 por día, tardarías más de noventa años en conocerlos a todos.",
  "els": [T("1 PERSONAJE POR DÍA", 440, 92, "white"), T("TARDÁS", 590, 80, "teal", 0, "black"), T("+90 AÑOS", 740, 150, "orange")]},
 {"say": "Porque GTA 6 tiene más de treinta y tres mil personajes únicos.",
  "els": [T("PERSONAJES ÚNICOS", 440, 88, "teal", 0.1), C(33000, 630, 0.6, "", "+", 160)]},
 {"say": "Y uno de sus creadores dijo esto: no hay personajes de fondo. Cada uno es el protagonista de su propia historia.",
  "els": [P("\"NO HAY PERSONAJES", 470, 0.3, 84), P("DE FONDO\"", 590, 0.9, 84), T("cada uno tiene su propia historia", 760, 58, "white", 3.0, "bold")]},
 {"say": "Además, hay más de mil edificios en los que podés entrar, y más de cien bares.",
  "els": [C(1000, 440, 0.4, " EDIFICIOS", "+", 110), T("en los que podés entrar", 580, 62, "white", 1.6, "bold"), T("+100 BARES", 730, 110, "teal", 3.4)]},
 {"say": "Si entraras a un edificio distinto por día, tardarías casi tres años.",
  "els": [T("1 EDIFICIO POR DÍA", 450, 92, "white", 0.1), T("CASI 3 AÑOS", 640, 130, "orange", 1.6)]},
 {"say": "¿Cuál es el personaje más raro que te cruzaste? Comentá.",
  "els": [T("¿Y VOS?", 450, 130, "teal", 0.1), T("¿el personaje más raro", 610, 70, "white", 0.5, "bold"), T("que te cruzaste?", 700, 70, "white", 0.5, "bold"), T("comentá", 810, 62, "dim", 1.0, "bold")]},
]}
s2 = {"slug": "pixel_curioso_rof_fuente_juventud", "bg_tags": ["playa", "naturaleza", "agua", "atardecer"], "scenes": [
 {"say": "¿Real o falso? En GTA 6 hay una Fuente de la Juventud.", "cd": True,
  "els": [T("¿REAL O FALSO?", 440, 116, "orange"), T("En GTA 6 hay una", 600, 72, "white", 0, "bold"), T("FUENTE DE LA JUVENTUD", 720, 90, "teal", 0)]},
 {"say": "Real. Está en un parque de Capri, y la piedra dice: Fuente de la Eterna Juventud.",
  "els": [P("REAL", 440, 0.1, 110), T("en un parque de Capri", 610, 72, "white", 1.0, "bold"), T("\"FUENTE DE LA ETERNA JUVENTUD\"", 730, 62, "orange", 2.6)]},
 {"say": "Si tomás un trago, te suben la salud, la resistencia y la concentración. Pero solo por un rato.",
  "els": [T("UN TRAGO Y SUBEN:", 430, 84, "teal", 0.1), T("SALUD", 560, 84, "orange", 1.4), T("RESISTENCIA", 660, 84, "orange", 2.0), T("CONCENTRACIÓN", 760, 84, "orange", 2.8), T("solo por un rato", 880, 60, "dim", 4.2, "bold")]},
 {"say": "Es un guiño a una leyenda de la Florida real: dicen que Ponce de León buscaba esa fuente.",
  "els": [T("LA LEYENDA REAL", 450, 100, "teal", 0.1), T("Ponce de León", 610, 90, "orange", 1.6), T("buscaba esa fuente en Florida", 740, 62, "white", 2.6, "bold")]},
 {"say": "Pero los historiadores dicen que es un mito. En sus papeles, nunca menciona ninguna fuente.",
  "els": [P("¿MITO?", 450, 0.1, 120), T("en sus papeles", 620, 70, "white", 1.6, "bold"), T("NUNCA LA MENCIONA", 730, 96, "orange", 2.6)]},
 {"say": "¿Vos tomarías? Comentá sí o no.",
  "els": [T("¿VOS TOMARÍAS?", 470, 110, "teal", 0.1), T("comentá sí o no", 630, 66, "white", 0.6, "bold")]},
]}
s1["scenes"][0]["clip"] = "c551.mp4"; s1["scenes"][1]["clip"] = "c734.mp4"  # los otros tenían subtítulos quemados
del s2["scenes"][2]  # sin la escena de stats: el Short quedaba en 40 s
s2["scenes"][0]["clip"] = "c466.mp4"; s2["scenes"][2]["clip"] = "c567.mp4"; s2["scenes"][3]["clip"] = "c445.mp4"
for s, f in ((s1, "specs/personajes33mil.json"), (s2, "specs/rof_fuente.json")): json.dump(s, open(f, "w"), ensure_ascii=False, indent=1)
print("ok")
