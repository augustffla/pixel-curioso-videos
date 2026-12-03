import json
def T(t, y, size=80, color="white", at=0.2, font="black", x=None, anchor=None):
    e = {"type": "text", "t": t, "y": y, "size": size, "color": color, "at": at, "font": font}
    if x is not None: e["x"] = x
    if anchor: e["anchor"] = anchor
    return e
def tag(t): return {"type": "tag", "t": t, "at": 0.1}
def pop(t, y=700, at=1.0, size=60): return {"type": "pop", "t": t, "y": y, "at": at, "size": size}
def C(to, y, at=0.6, suffix="", prefix="", dec=0, size=150, color="orange"):
    return {"type": "count", "to": to, "y": y, "at": at, "suffix": suffix, "prefix": prefix, "dec": dec, "size": size, "color": color, "dur": 1.8}
def S(say, els, mn=5.0, **k): return {"say": say, "els": els, "min": mn, **k}
LET = "ABC"
# (capítulo, pregunta voz, pregunta pantalla, opciones, correcta, revelación voz, línea pantalla, [escenas extra "en la vida real"])
R = [
 ("Vice City", "Primero, la más fácil. Váis Síti, la gran ciudad de GTA 6, ¿en qué ciudad real se inspira? ¿Miami, Orlando o Tampa?",
  "Vice City se inspira en…", ["Miami", "Orlando", "Tampa"], 0,
  "Miami. Igual que en el Váis Síti del año dos mil dos: playas, edificios de colores y neón.", "playas, colores y neón",
  [S("En la vida real, la ciudad de Miami tiene unos cuatrocientos noventa mil habitantes. Y un dato que casi nadie sabe: ya no es la ciudad más grande de Florida. Es Jacksonville.",
     [tag("EN LA VIDA REAL"), T("MIAMI · HABITANTES", 230, 70, "teal", 0.1), C(489812, 420, 0.8), pop("LA MÁS GRANDE: JACKSONVILLE", 650, 5.5, 58)], 6.0)]),
 (None, "La playa de Váis Síti, con hoteles bajitos de colores pastel, ¿qué playa real copia? ¿South Beach, Daytona o Palm Beach?",
  "La playa de Vice City copia…", ["South Beach", "Daytona Beach", "Palm Beach"], 0,
  "South Beach, en Miami Beach. Esos hoteles son puro estilo art déco.", "estilo art déco",
  [S("En la vida real, el distrito art déco de Miami Beach tiene unos ochocientos edificios históricos protegidos.",
     [tag("EN LA VIDA REAL"), T("DISTRITO ART DÉCO", 230, 80, "teal", 0.1), C(800, 430, 0.8, prefix="≈ "), T("edificios históricos", 600, 64, "white", 1.8, "bold")], 5.5)]),
 (None, "En Váis Síti hay un barrio llamado Little Cuba. ¿En qué barrio real se inspira? ¿Doral, Coral Gables o la Pequeña Habana?",
  "Little Cuba se inspira en…", ["Doral", "Coral Gables", "La Pequeña Habana"], 2,
  "La Pequeña Habana. Y su calle más famosa, en la vida real, se llama Calle Ocho.", "calle más famosa: Calle Ocho", []),
 ("Los Cayos", "Ahora salimos de la ciudad. Los Cayos de Leonida, ¿qué lugar real son? ¿Las Bahamas, los Cayos de Florida, o Puerto Rico?",
  "Los Leonida Keys son…", ["Las Bahamas", "Los Cayos de Florida", "Puerto Rico"], 1,
  "Los Cayos de Florida. Una cadena de islas unidas por una ruta sobre el mar.", "islas unidas por una ruta sobre el mar",
  [S("En la vida real, los Cayos son unas mil setecientas islas. Y la carretera que los une mide unos ciento ochenta kilómetros, con cuarenta y dos puentes.",
     [tag("EN LA VIDA REAL"), C(1700, 250, 0.6, prefix="≈ ", suffix=" ISLAS", size=120), C(180, 450, 3.0, prefix="≈ ", suffix=" KM DE RUTA", size=110, color="teal"),
      T("42 puentes", 620, 80, "white", 5.6)], 6.0)]),
 (None, "El puente más famoso de los Cayos se llama Puente de las Siete Millas. ¿Cuánto mide de verdad? ¿Siete millas exactas, menos de siete, o más de siete?",
  "El Puente de las Siete Millas mide…", ["7 millas exactas", "Menos de 7", "Más de 7"], 1,
  "Menos de siete. Mide unas seis coma ocho millas. Unos once kilómetros. El nombre redondea para arriba.", "≈ 6,8 millas · ≈ 11 km", []),
 ("El interior", "Grassrivers, el pantano gigante de Leonida, ¿en qué lugar real se inspira? ¿Los Everglades, el delta del Misisipi, o un pantano de Georgia?",
  "Grassrivers se inspira en…", ["Los Everglades", "Delta del Misisipi", "Pantano de Georgia"], 0,
  "Los Everglades. A los que en la vida real les dicen el río de pasto. Grass rivers: ríos de pasto.", "\"río de pasto\"",
  [S("En la vida real, el parque nacional de los Everglades ocupa unos seis mil cien kilómetros cuadrados. Es la zona salvaje subtropical más grande de Estados Unidos.",
     [tag("EN LA VIDA REAL"), T("PARQUE NACIONAL EVERGLADES", 230, 72, "teal", 0.1), C(6100, 420, 1.0, prefix="≈ ", suffix=" KM²"), T("la zona salvaje subtropical más grande de EE. UU.", 600, 52, "white", 3.5, "bold")], 6.0)]),
 (None, "En el sur de Florida pasa algo que no pasa en ningún otro lugar del planeta. ¿Qué? ¿Conviven caimanes y cocodrilos, hay manatíes, o hay flamencos?",
  "Solo pasa en el sur de Florida…", ["Caimanes y cocodrilos juntos", "Manatíes", "Flamencos"], 0,
  "Caimanes y cocodrilos juntos. El caimán americano y el cocodrilo americano solo conviven ahí.", "caimán y cocodrilo americano", []),
 (None, "Ambrosia, el pueblo rural de Leonida, rodeado de plantaciones y una fábrica, ¿en qué pueblo real se inspira? ¿Clewiston, Orlando o Tallahassee?",
  "Ambrosia se inspira en…", ["Clewiston", "Orlando", "Tallahassee"], 0,
  "Clewiston. Un pueblo que vive del azúcar y que se presenta como el pueblo más dulce de Estados Unidos.", "\"el pueblo más dulce de EE. UU.\"",
  [S("Está al lado del lago Okichobi: unos mil novecientos kilómetros cuadrados. El lago más grande de Florida.",
     [tag("EN LA VIDA REAL"), T("LAGO OKEECHOBEE", 230, 90, "teal", 0.1), C(1900, 420, 1.0, prefix="≈ ", suffix=" KM²"), T("el más grande de Florida", 600, 64, "white", 3.0, "bold")], 5.5)]),
 (None, "Rockstar describe a Port Gellhorn como la costa olvidada de Leonida. ¿Existe una costa olvidada en la Florida real? ¿Sí, no, o solo en el juego?",
  "¿Existe una \"costa olvidada\" real?", ["Sí", "No", "Solo en el juego"], 0,
  "Sí. Así le dicen de verdad a un tramo de la costa del golfo, cerca de Apalachicola.", "Forgotten Coast · golfo de México", []),
 ("Las más difíciles", "Las dos más difíciles. Leonida tiene un parque nacional con un monte. ¿Cuánto mide el punto más alto de la Florida real? ¿Ciento cinco metros, quinientos cuarenta, o mil doscientos?",
  "Punto más alto de la Florida real", ["105 metros", "540 metros", "1.200 metros"], 0,
  "Ciento cinco metros. Es el punto más alto más bajo de los cincuenta estados. El monte de Leonida, en la vida real, no existe en Florida.", "el más bajo de los 50 estados", []),
 (None, "Y la última, la que casi nadie acierta. ¿Qué es más grande: la Florida real o Uruguay? ¿Florida, Uruguay, o son exactamente iguales?",
  "¿Qué es más grande?", ["Florida", "Uruguay", "Exactamente iguales"], 1,
  "Uruguay, por muy poco. Florida tiene unos ciento setenta mil kilómetros cuadrados. Uruguay, unos ciento setenta y seis mil.", "casi del mismo tamaño",
  [S("Pero en Florida vive casi siete veces más gente: unos veintitrés millones y medio, contra tres millones y medio de uruguayos.",
     [tag("EN LA VIDA REAL"), {"type": "bar", "label": "Florida", "val": 23.5, "max": 24, "y": 300, "color": "pink", "at": 0.8, "dec": 1, "suffix": " M"},
      {"type": "bar", "label": "Uruguay", "val": 3.4, "max": 24, "y": 440, "color": "teal", "at": 3.0, "dec": 1, "suffix": " M"},
      pop("CASI 7 VECES MÁS GENTE", 620, 5.0, 60)], 7.0)]),
]
N = len(R)
sc = [
 S("Te muestro once lugares de GTA 6 y vos adivinás en qué lugar real se inspiran. Y la última pregunta tiene que ver con Uruguay.",
   [T("LEONIDA vs FLORIDA REAL", 250, 120, "orange", 0.0), T("11 lugares de GTA 6 · ¿cuál es el real?", 420, 72, at=0.0, font="bold"),
    pop("LA ÚLTIMA: URUGUAY", 640, 4.2, 64)], 5.0, chapter="Intro"),
 S("Cada pregunta tiene tres opciones y tres segundos. Anotá tus aciertos y al final te digo qué tan bien conocés Leonida.",
   [T("3 OPCIONES · 3 SEGUNDOS", 300, 100, at=0.1), T("anotá tus aciertos", 460, 80, "teal", 2.4, "bold")], 4.0),
]
for i, (cap, q, qs, ops, ok, rev, fin, extra) in enumerate(R, 1):
    t = f"LUGAR {i} DE {N}"
    oe = [T(f"{LET[k]}  {o}", 400 + k * 115, 72, "white", 0.5 + 0.35 * k, "black", x=560, anchor="lm") for k, o in enumerate(ops)]
    s = S(q, [tag(t), T(qs, 240, 84, "white", 0.1)] + oe, 4.0, cd=True)
    if cap: s["chapter"] = cap
    sc.append(s)
    re_ = [T(f"{LET[k]}  {o}", 400 + k * 115, 72, "teal" if k == ok else "dim", 0.0, "black", x=560, anchor="lm") for k, o in enumerate(ops)]
    sc.append(S(rev, [tag(t), pop(f"{LET[ok]}: {ops[ok].upper()}", 240, 0.1, 80)] + re_ + [T(fin, 790, 64, "orange", 1.6, "bold")], 5.0))
    for e in extra: sc.append(e)
    if i == 6:
        sc.append(S("Vamos por la mitad. ¿Cuántas llevás? Ahora nos metemos en el interior de Leonida, y se pone más difícil.",
                    [T("MITAD DEL CAMINO", 300, 120, "orange", 0.1), T("¿cuántas llevás?", 470, 84, at=1.8, font="bold")], 3.5))
sc += [
 S("Terminamos. Si acertaste menos de cuatro, te falta recorrer Leonida. De cuatro a ocho, la conocés bien. Y de nueve a once, sos un guía turístico de Váis Síti.",
   [T("¿CUÁNTAS ACERTASTE?", 180, 100, at=0.1), T("0 a 3 · te falta recorrer Leonida", 360, 70, "dim", 2.5, "bold"),
    T("4 a 8 · la conocés bien", 480, 74, "teal", 4.8, "bold"), T("9 a 11 · GUÍA DE VICE CITY", 610, 96, "orange", 7.0)], 6.0, chapter="Resultado"),
 S("Dejá tu puntaje en los comentarios, y decime qué lugar de Leonida querés que comparemos con la vida real. Suscribite a Píxel Curioso: todos los días hay datos nuevos de GTA.",
   [T("DEJÁ TU PUNTAJE", 260, 130, "teal", 0.1), pop("EN LOS COMENTARIOS", 460, 1.5, 70), T("PIXEL CURIOSO · suscribite", 650, 68, at=6.0, font="bold")], 6.0),
]
json.dump({"slug": "pixel_curioso_leonida_vs_florida", "bg_tags": ["playa", "agua", "puente", "naturaleza", "atardecer", "skyline", "autopista", "muelle"], "scenes": sc},
          open("specs/long5.json", "w"), ensure_ascii=False, indent=1)
print(len(sc), "escenas,", sum(len(s["say"].split()) for s in sc), "palabras")
