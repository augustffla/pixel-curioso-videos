import json
def T(t, y, size=80, color="white", at=0.2, font="black", x=None, anchor=None):
    e = {"type": "text", "t": t, "y": y, "size": size, "color": color, "at": at, "font": font}
    if x is not None: e["x"] = x
    if anchor: e["anchor"] = anchor
    return e
def tag(t): return {"type": "tag", "t": t, "at": 0.1}
def pop(t, y=700, at=1.0, size=60): return {"type": "pop", "t": t, "y": y, "at": at, "size": size}
def S(say, els, mn=5.0, **k): return {"say": say, "els": els, "min": mn, **k}
# (pregunta voz, pregunta pantalla, opciones, índice correcto, revelación voz, línea final pantalla)
Q = [
 ("Liberty City, la ciudad de GTA 4, ¿en qué ciudad real está basada? ¿Chicago, Nueva York o Boston?", "Liberty City está basada en…", ["Chicago", "Nueva York", "Boston"], 1,
  "Nueva York. Liberty City es la versión de Rockstar de la Gran Manzana.", "la Gran Manzana, versión Rockstar"),
 ("En San Andreas, Los Santos está inspirada en… ¿Los Ángeles, San Diego o Houston?", "Los Santos está inspirada en…", ["Los Ángeles", "San Diego", "Houston"], 0,
  "Los Ángeles. Y sigue siendo la ciudad de GTA 5.", "también es la ciudad de GTA 5"),
 ("¿Cuántos protagonistas jugables tenía GTA 5? ¿Uno, dos o tres?", "Protagonistas jugables de GTA 5", ["Uno", "Dos", "Tres"], 2,
  "Tres. Y podías saltar de uno a otro cuando no estabas en una misión.", "Michael · Trevor · Franklin"),
 ("Y Las Venturas, la ciudad de los casinos de San Andreas, ¿en cuál se inspira? ¿Las Vegas, Reno o Atlantic City?", "Las Venturas se inspira en…", ["Las Vegas", "Reno", "Atlantic City"], 0,
  "Las Vegas. Casinos, luces y desierto.", "casinos, luces y desierto"),
 ("El primer GTA, ¿cómo se veía? ¿En primera persona, desde arriba, o de costado?", "¿Cómo se veía el primer GTA?", ["En primera persona", "Desde arriba", "De costado"], 1,
  "Desde arriba. Veías la ciudad como un mapa, con los autos desde el techo.", "vista desde arriba, como un mapa"),
 ("¿Cuál fue el primer GTA en tres dimensiones? ¿GTA 2, GTA 3 o Váis Síti?", "El primer GTA en 3D fue…", ["GTA 2", "GTA 3", "Vice City"], 1,
  "GTA 3, en el año dos mil uno. Ahí la saga cambió para siempre.", "GTA III · 2001"),
 ("¿En qué año salió el primer GTA? ¿Mil novecientos noventa y uno, noventa y siete, o dos mil uno?", "El primer GTA salió en…", ["1991", "1997", "2001"], 1,
  "Mil novecientos noventa y siete. En noviembre, para computadora.", "noviembre de 1997, en PC"),
 ("La historia de Váis Síti, el juego del dos mil dos, ¿en qué año transcurre? ¿Mil novecientos setenta y ocho, ochenta y seis, o noventa y cuatro?", "¿En qué año transcurre Vice City?", ["1978", "1986", "1994"], 1,
  "Mil novecientos ochenta y seis. Pura estética de los años ochenta.", "pura estética ochentosa"),
 ("¿Y San Andreas? ¿En qué año transcurre su historia? ¿Mil novecientos ochenta y ocho, noventa y dos, o noventa y nueve?", "¿En qué año transcurre San Andreas?", ["1988", "1992", "1999"], 1,
  "Mil novecientos noventa y dos. Doce años antes de que saliera el juego.", "el juego salió en 2004"),
 ("GTA 4 salió en abril de… ¿dos mil seis, dos mil ocho, o dos mil diez?", "GTA IV salió en abril de…", ["2006", "2008", "2010"], 1,
  "Dos mil ocho. Cinco años antes que GTA 5.", "abril de 2008"),
 ("¿En qué año empezó GTA Online? ¿Dos mil trece, dos mil quince, o dos mil diecisiete?", "GTA Online empezó en…", ["2013", "2015", "2017"], 0,
  "Dos mil trece. El primero de octubre, dos semanas después de GTA 5.", "1 de octubre de 2013"),
 ("¿En cuántas generaciones de consolas salió GTA 5? ¿Una, dos o tres?", "Generaciones de consolas con GTA 5", ["Una", "Dos", "Tres"], 2,
  "Tres. Pléistéishon tres, cuatro y cinco. Y también en tres generaciones de Équis Box.", "PS3 · PS4 · PS5"),
 ("¿Cuál es el juego más vendido de la historia de la Pléistéishon dos? ¿San Andreas, Gran Turismo tres, o un juego de fútbol?", "El más vendido de la PlayStation 2", ["San Andreas", "Gran Turismo 3", "Un juego de fútbol"], 0,
  "San Andreas. Más de diecisiete millones de copias, solo en esa consola.", "+17 millones solo en PS2"),
 ("¿En qué país nació la saga GTA? ¿Estados Unidos, Canadá o Escocia?", "La saga GTA nació en…", ["Estados Unidos", "Canadá", "Escocia"], 2,
  "Escocia. Lo creó un estudio de la ciudad de Dundee. Hoy Rockstar North está en Edimburgo.", "Dundee, Escocia"),
 ("Al principio, en el primer GTA, ibas a jugar como… ¿un ladrón, un policía, o un taxista?", "Al principio, ibas a jugar como…", ["Un ladrón", "Un policía", "Un taxista"], 1,
  "Un policía. Perseguías criminales. Les pareció aburrido, y lo dieron vuelta: ahora el criminal sos vos.", "les pareció aburrido"),
 ("Por eso, antes de llamarse GTA, el juego tenía otro nombre. ¿Cuál? ¿Carrera y persecución, Ciudad sin ley, o Ruedas de fuego?", "Antes de llamarse GTA se llamaba…", ["Carrera y persecución", "Ciudad sin ley", "Ruedas de fuego"], 0,
  "Carrera y persecución. Bueno, en inglés. Por suerte lo cambiaron.", "nombre original, en inglés"),
 ("Hubo un GTA que no pasaba en Estados Unidos. ¿En qué ciudad? ¿Londres, Tokio o París?", "Un GTA fuera de Estados Unidos", ["Londres", "Tokio", "París"], 0,
  "Londres. Una expansión del año mil novecientos noventa y nueve, ambientada en los años sesenta.", "London 1969 · año 1999"),
 ("GTA Chinatown Wars, del dos mil nueve, salió primero para una consola portátil. ¿Cuál? ¿Nintendo DS, Game Boy, o Pléistéishon Vita?", "Chinatown Wars salió primero en…", ["Nintendo DS", "Game Boy", "PS Vita"], 0,
  "Nintendo DS. Un GTA con lápiz táctil.", "un GTA con lápiz táctil"),
 ("GTA 5 llegó a los mil millones de dólares en ventas en… ¿tres días, tres semanas, o tres meses?", "GTA 5 llegó a US$ 1.000 millones en…", ["3 días", "3 semanas", "3 meses"], 0,
  "Tres días. Fue lo más rápido de todo el entretenimiento en lograrlo, películas incluidas.", "récord en todo el entretenimiento"),
 ("Última, la más difícil. ¿Cuántos récords Guinness rompió GTA 5 en una sola tanda? ¿Tres, siete, o doce?", "Récords Guinness de GTA 5 de una vez", ["3", "7", "12"], 1,
  "Siete récords Guinness. De una sola vez.", "7 récords Guinness"),
]
NIV = {1: "Nivel fácil", 7: "Nivel medio", 14: "Nivel experto"}
N = len(Q); LET = "ABC"
sc = [
 S("¿Cuánto sabés de la saga GTA? Veinte preguntas, de fácil a imposible. Y la última casi nadie la acierta.",
   [T("¿CUÁNTO SABÉS DE GTA?", 250, 130, "orange", 0.0), T("20 preguntas · de fácil a imposible", 420, 80, at=0.0, font="bold"),
    pop("LA ÚLTIMA CASI NADIE LA ACIERTA", 640, 3.6, 60)], 5.0, chapter="Intro"),
 S("Cada pregunta tiene tres opciones y tres segundos. Anotá tus aciertos: al final te digo qué nivel tenés.",
   [T("3 OPCIONES · 3 SEGUNDOS", 300, 100, at=0.1), T("anotá tus aciertos", 460, 80, "teal", 2.4, "bold")], 4.0),
]
for i, (q, qs, ops, ok, rev, fin) in enumerate(Q, 1):
    lvl = [k for k in NIV if k <= i][-1]; t = f"PREGUNTA {i} DE {N} · {NIV[lvl].upper()}"
    if i in NIV:
        sc.append(S(f"{NIV[i]}.", [T(NIV[i].upper(), 360, 160, "orange", 0.0)], 2.2, chapter=NIV[i]))
    oe = [T(f"{LET[k]}  {o}", 400 + k * 115, 72, "white", 0.5 + 0.35 * k, "black", x=640, anchor="lm") for k, o in enumerate(ops)]
    sc.append(S(q, [tag(t), T(qs, 240, 84, "white", 0.1)] + oe, 4.0, cd=True))
    re = [T(f"{LET[k]}  {o}", 400 + k * 115, 72, "teal" if k == ok else "dim", 0.0, "black", x=640, anchor="lm") for k, o in enumerate(ops)]
    sc.append(S(rev, [tag(t), pop(f"{LET[ok]}: {ops[ok].upper()}", 240, 0.1, 80)] + re + [T(fin, 790, 64, "orange", 1.6, "bold")], 5.0))
    if i == 10:
        sc.append(S("Vamos por la mitad. ¿Cuántas llevás? Lo que viene es mucho más difícil.",
                    [T("MITAD DEL CAMINO", 300, 120, "orange", 0.1), T("¿cuántas llevás?", 470, 84, at=1.8, font="bold")], 3.5))
sc += [
 S("Terminamos. Si acertaste menos de ocho, te falta jugar. De ocho a catorce, sabés bastante. Y de quince a veinte, sos un experto en GTA.",
   [T("¿CUÁNTAS ACERTASTE?", 180, 100, at=0.1), T("0 a 7 · te falta jugar", 360, 74, "dim", 2.5, "bold"),
    T("8 a 14 · sabés bastante", 480, 74, "teal", 4.8, "bold"), T("15 a 20 · EXPERTO", 610, 100, "orange", 7.0)], 6.0, chapter="Resultado"),
 S("Dejá tu puntaje en los comentarios. Y suscribite a Píxel Curioso: todos los días hay datos nuevos de GTA.",
   [T("DEJÁ TU PUNTAJE", 260, 130, "teal", 0.1), pop("EN LOS COMENTARIOS", 460, 1.5, 70), T("PIXEL CURIOSO · suscribite", 650, 68, at=4.0, font="bold")], 6.0),
]
json.dump({"slug": "pixel_curioso_cuanto_sabes_saga", "bg_tags": ["ciudad", "noche", "calle", "skyline", "manejo", "barrio", "industrial", "techo"], "scenes": sc},
          open("specs/long4.json", "w"), ensure_ascii=False, indent=1)
print(len(sc), "escenas,", sum(len(s["say"].split()) for s in sc), "palabras")
