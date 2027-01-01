import json
def T(t, y, size=80, color="white", at=0.0, font="black"): return {"type": "text", "t": t, "y": y, "size": size, "color": color, "at": at, "font": font}

# 12:00 — países + "vos": edad mínima para comprar alcohol. Florida (EE. UU.) 21 (ley nacional de 1984; El Orden Mundial, WorldAtlas,
# Billiken). Uruguay, Argentina, Chile, México y España 18 (WorldAtlas; Argentina también Billiken). Giro con el dato verificado el 17/12:
# en Florida se puede empezar a manejar a los 15 con permiso de aprendiz (Fla. Stat. 322.1615) → 6 años antes de poder comprar una cerveza.
s1 = {"slug": "pixel_curioso_edad_cerveza", "bg_tags": ["playa", "deportivo"], "scenes": [
 {"say": "En la Florida de GTA 6, hasta los veintiuno no te venden ni una cerveza.", "noauto": True, "clip": "c230.mp4",
  "els": [T("21 AÑOS", 450, 190, "teal"), T("PARA UNA CERVEZA", 640, 100, "orange", 0.2), T("en la Florida de GTA 6", 800, 66, "white", 0.4, "bold")]},
 {"say": "En Uruguay, Argentina, Chile, México y España, alcanza con dieciocho.", "bg": "dark", "noauto": True,
  "els": [{"type": "versus", "title": "EDAD PARA COMPRAR ALCOHOL", "a": {"label": "Florida", "val": "21", "sub": "años"},
           "b": {"label": "Latinoamérica", "val": "18", "sub": "y España"}, "at": 0.2}]},
 {"say": "Pero en Florida podés empezar a manejar a los quince. Manejás seis años antes de poder comprar una cerveza.", "bg": "dark", "noauto": True,
  "els": [{"type": "timeline", "items": [["15", "Manejar"], ["18", "Votar"], ["21", "Cerveza"]], "at": 0.2}]},
 {"say": "Ojo: si tomás, no manejes. ¿Y en tu país, a qué edad? Decime de dónde sos.", "noauto": True, "clip": "c226.mp4",
  "els": [T("¿Y EN TU PAÍS?", 470, 130, "teal", 0.1), T("¿A QUÉ EDAD?", 640, 130, "orange", 1.6), T("decime de dónde sos", 800, 66, "white", 2.0, "bold")]},
]}

# 17:00 — frase sin terminar / secreto (mecanismo de "nieve"): el vecino que sabe que está en un videojuego.
# Casa amarilla en Belville (Leonard County); se entra levantando el portón del garaje; tablero con notas: "IT'S A SIMULATION",
# "140 identical people", "Why can't I leave Leonida?", "Who is L, who is J?" (PC Gamer 20/11, KeenGamer 02/12, Power Up Gaming 06/12,
# Dexerto 19/11). Rockstar no dijo nada. Que L y J sean Lucía y Jason es interpretación de los sitios → en el video solo la pregunta.
s2 = {"slug": "pixel_curioso_vecino_simulacion", "bg_tags": ["casas", "barrio"], "scenes": [
 {"say": "Un vecino de GTA 6 sabe que está en un videojuego.", "noauto": True, "clip": "c345.mp4",
  "els": [T("UN VECINO", 440, 140, "white"), T("SABE QUE ES", 620, 130, "teal"), T("UN JUEGO", 800, 150, "orange")]},
 {"say": "En Belville hay una casa amarilla. Abrís el garaje, y adentro hay un tablero lleno de notas.", "noauto": True, "clip": "c199.mp4",
  "els": [T("UNA CASA", 450, 130, "white", 0.1), T("EL GARAJE", 620, 130, "teal", 1.8), T("NOTAS", 790, 150, "orange", 3.6)]},
 {"say": "Dicen: es una simulación. Hay ciento cuarenta personas iguales. ¿Por qué no puedo salir de Leonida?", "bg": "dark", "noauto": True,
  "els": [T("ES UNA", 420, 120, "white", 0.1), T("SIMULACIÓN", 580, 140, "orange", 0.3), T("140 PERSONAS IGUALES", 760, 80, "teal", 1.6),
          T("¿POR QUÉ NO PUEDO SALIR?", 900, 70, "white", 3.4, "bold")]},
 {"say": "Y la nota más rara pregunta: ¿quién es ele, y quién es jota?", "bg": "dark", "noauto": True,
  "els": [T("¿QUIÉN ES", 470, 130, "white", 0.1), T("L", 660, 200, "teal", 2.0), T("Y QUIÉN ES J?", 850, 110, "orange", 2.6)]},
 {"say": "¿Y si el vecino tiene razón? Comentá.", "noauto": True, "clip": "c351.mp4",
  "els": [T("¿Y SI TIENE", 470, 120, "teal", 0.1), T("RAZÓN?", 640, 150, "orange", 0.3), T("comentá", 800, 70, "white", 0.8, "bold")]},
]}

# 20:00 — vos + orden: la casa de Navidad todo el año en Key Lento (Gfinity 01/12, Insider Gaming 01/12, The Click 04/12).
# Casa sobre pilotes con rayas rojas y blancas, Papá Noel y renos en el techo, cientos de luces (de día apagadas → mejor de noche);
# lancha "Rudolph Tao" con nariz de reno roja; caniche navideño que podés acariciar; cerca de la casa de Jason en Key Lento.
s3 = {"slug": "pixel_curioso_casa_navidad", "bg_tags": ["casas", "agua"], "scenes": [
 {"say": "En GTA 6 hay una casa donde es Navidad todo el año.", "noauto": True, "clip": "c350.mp4",
  "els": [T("EN GTA 6", 440, 110, "white"), T("NAVIDAD", 620, 180, "teal"), T("TODO EL AÑO", 800, 120, "orange")]},
 {"say": "Está en Key Lento, cerca de la casa de Jason. Tiene rayas rojas y blancas, y un Papá Noel en el techo.", "noauto": True, "clip": "c010.mp4",
  "els": [T("KEY LENTO", 450, 130, "white", 0.1), T("ROJA Y BLANCA", 620, 110, "teal", 2.2), T("PAPÁ NOEL", 790, 130, "orange", 4.0)]},
 {"say": "Andá de noche: se prenden cientos de luces. Y afuera hay una lancha con nariz de reno.", "noauto": True, "clip": "c354.mp4",
  "els": [T("DE NOCHE", 450, 130, "white", 0.1), T("CIENTOS DE LUCES", 620, 100, "teal", 1.0), T("NARIZ DE RENO", 790, 110, "orange", 3.2)]},
 {"say": "Y hay un caniche navideño, que podés acariciar.", "bg": "dark", "noauto": True,
  "els": [{"type": "timeline", "items": [["1", "Casa"], ["2", "Lancha"], ["3", "Caniche"]], "at": 0.2}]},
 {"say": "¿La encontraste? Sí o no.", "noauto": True, "clip": "c349.mp4",
  "els": [T("¿YA LA", 470, 140, "teal", 0.1), T("ENCONTRASTE?", 640, 120, "orange", 0.3), T("sí o no", 800, 70, "white", 0.8, "bold")]},
]}

for s, f in ((s1, "specs/edad_cerveza.json"), (s2, "specs/vecino_simulacion.json"), (s3, "specs/casa_navidad.json")):
    json.dump(s, open("../" + f, "w"), ensure_ascii=False, indent=1)
print("ok")
