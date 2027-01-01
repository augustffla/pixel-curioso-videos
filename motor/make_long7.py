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
X = lambda l1, l2, l3=None: [tag("DATO EXTRA"), T(l1, 260, 96, "teal", 0.1), T(l2, 430, 70, "white", 1.5, "bold")] + ([pop(l3, 640, 4.5, 62)] if l3 else [])
# (capítulo, afirmación voz, línea 1, línea 2 pantalla, real?, revelación voz, línea revelación, [extras])
R = [
 ("Fácil", "Arrancamos fácil. GTA 6 ya tiene fecha oficial para su modo online. ¿Real o falso?",
  "GTA 6 YA TIENE FECHA", "para su modo online", False,
  "Falso. Rockstar no anunció ninguna fecha. Es más: todavía ni siquiera presentó oficialmente el modo online.", "sin fecha · ni anuncio oficial", []),
 (None, "GTA 6 también salió para la Nintendo Switch dos. ¿Real o falso?",
  "GTA 6 SALIÓ", "también en Nintendo Switch 2", False,
  "Falso. Por ahora, GTA 6 está solo en Pléistéishon cinco y en Équis Box Series. No hay ninguna versión anunciada para Nintendo.", "solo PS5 y Xbox Series", []),
 (None, "Las críticas le dieron a GTA 6 un noventa y nueve sobre cien. Y con eso, pasó a ser el juego mejor puntuado de la historia, solo, sin empate. ¿Real o falso?",
  "99 SOBRE 100", "el mejor puntuado, sin empate", False,
  "Falso, pero por poco. Tiene noventa y nueve, sí. Pero empata con un clásico: el Zelda de la Nintendo sesenta y cuatro, de mil novecientos noventa y ocho.", "99 · empata con Zelda (1998)",
  [S("Pensalo: tuvieron que pasar veintiocho años para que otro juego llegara a esa nota. Y no lo superó, lo igualó.",
     X("28 AÑOS DESPUÉS", "otro juego llega a 99", "EMPATE, NO RÉCORD"), 6.0)]),
 (None, "La revista que todos los años elige a la persona del año, eligió a GTA 6 como el mejor videojuego de dos mil veintiséis. ¿Real o falso?",
  "LA REVISTA DE LA", "\"persona del año\" lo eligió el mejor de 2026", True,
  "Real. Lo puso en el puesto número uno de su lista de los diez mejores juegos del año, que salió el primero de diciembre.", "número 1 del año", []),
 ("Medio", "Ahora se pone más difícil. En Japón, la semana que salió GTA 6, se vendieron más Pléistéishon cinco que Nintendo Switch dos. ¿Real o falso?",
  "EN JAPÓN", "más PS5 que Switch 2 esa semana", True,
  "Real. Unas cuarenta y un mil Pléistéishon cinco contra unas treinta y seis mil Switch dos. En Japón, eso casi nunca pasa.", "PS5 41.472 · Switch 2 36.817", []),
 (None, "Y en esa misma semana, en Japón, GTA 6 vendió más de un millón de copias en caja. ¿Real o falso?",
  "EN JAPÓN, EN CAJA", "más de 1 millón la primera semana", False,
  "Falso. Vendió unas doscientas mil copias en caja. Igual quedó primero, lejos de todos.", "≈ 200.000 copias · nº 1", []),
 (None, "El treinta de noviembre salió un parche que arregló más de cien errores de una sola vez. ¿Real o falso?",
  "UN SOLO PARCHE", "arregló más de 100 errores", True,
  "Real. Fueron unos ciento diecisiete arreglos. Y en Pléistéishon cinco pesaba poco más de un giga.", "≈ 117 arreglos",
  [S("Pero hay un truco de plata que no arreglaron: el del bolso. Los jugadores lo siguen usando para llenarse de dinero sin hacer nada.",
     X("LO QUE NO ARREGLARON", "el truco del bolso de plata", "SIGUE FUNCIONANDO"), 6.0)]),
 (None, "En GTA 6 podés sacar el efecto de bordes oscuros que tiene la pantalla. ¿Real o falso?",
  "PODÉS SACAR", "los bordes oscuros de la pantalla", False,
  "Falso. Rockstar dice que es una decisión artística, y por ahora no hay ninguna opción para sacarlo.", "decisión artística · sin opción", []),
 (None, "El mapa de papel, que en los GTA viejos venía gratis en la caja, ahora se vende aparte. ¿Real o falso?",
  "EL MAPA DE PAPEL", "ahora se vende aparte", True,
  "Real. No viene en la caja. En la tienda de Rockstar sale noventa y nueve centavos de dólar, o te lo regalan si comprás otra cosa.", "US$ 0,99 en la tienda", []),
 ("Difícil", "Las cinco más difíciles. Rockstar hizo borrar de internet miles de proyectos que intentaban pasar GTA 6 a computadora. ¿Real o falso?",
  "MILES DE PROYECTOS", "borrados de internet", True,
  "Real. Primero fueron unos tres mil. Y en diciembre, en una segunda tanda, unos siete mil ochocientos más.", "≈ 3.000 + ≈ 7.800",
  [S("Y ojo: GTA 6 todavía no tiene versión oficial para computadora. Ni fecha, ni requisitos. Nada anunciado.",
     X("¿Y LA VERSIÓN PARA PC?", "sin fecha · sin requisitos", "NADA ANUNCIADO"), 6.0)]),
 (None, "Según una estimación, desde que salió GTA 6, la gente juega mucho menos a los otros juegos de Pléistéishon. Casi cuatro de cada diez jugadores menos. ¿Real o falso?",
  "LOS OTROS JUEGOS", "casi 4 de cada 10 jugadores menos", True,
  "Real, según esa estimación. Los demás juegos de Pléistéishon perdieron cerca de un treinta y ocho por ciento de jugadores por día. En Équis Box, un veinticinco.", "PS ≈ -38% · Xbox ≈ -25%",
  [S("Y según esa misma estimación, GTA 6 ya habría juntado unos cuatro mil ochocientos millones de dólares, contando las reservas. Es una estimación, no un número oficial.",
     [tag("DATO EXTRA"), T("ESTIMACIÓN, NO OFICIAL", 250, 80, "teal", 0.1), C(4.8, 430, 1.2, suffix=" MIL MILLONES", prefix="≈ US$ ", dec=1, size=120)], 6.0)]),
 (None, "Al principio, Rockstar pensó en hacer GTA 6 con tres protagonistas. ¿Real o falso?",
  "AL PRINCIPIO", "GTA 6 iba a tener 3 protagonistas", True,
  "Real. Uno de sus creadores contó que primero pensaron en tres, después en uno solo, y al final se quedaron con la pareja: Yéison y Lucía.", "3 → 1 → Jason y Lucía",
  [S("Y en otra entrevista, meses antes, Rockstar había contado que hasta llegó a pensar en cuatro protagonistas. Pero le preocupaba que cada uno tuviera muy poco tiempo de juego.",
     X("¿Y CUATRO?", "también lo pensaron", "MUY POCO TIEMPO PARA CADA UNO"), 6.0)]),
 (None, "La música de GTA 6 se va a tocar en vivo en la entrega de premios más grande de los videojuegos. ¿Real o falso?",
  "LA MÚSICA DE GTA 6", "en vivo en los premios del año", True,
  "Real. Es el diez de diciembre. Y GTA 6 llega como el juego con más nominaciones: ocho.", "10 de diciembre · 8 nominaciones",
  [S("Compite en juego del año, dirección, historia, dirección de arte, música, sonido, actuación, y acción y aventura. Ocho premios posibles en una sola noche.",
     [tag("DATO EXTRA"), C(8, 260, 0.5, suffix=" NOMINACIONES", size=110), T("juego del año · historia · música · arte…", 430, 62, "white", 2.0, "bold"), pop("¿CUÁNTOS GANA?", 640, 6.0, 64)], 6.0)]),
 (None, "Y la última, el récord que ningún videojuego había logrado. El disco con la música de GTA 6 llegó al número uno del ranking de álbumes de Estados Unidos. Por encima de todos los cantantes. ¿Real o falso?",
  "EL DISCO DE GTA 6", "nº 1 de álbumes en EE. UU.", True,
  "Real. Es el primer disco de un videojuego en la historia que llega al número uno de ese ranking.", "primer juego en la historia",
  [S("Vendió ciento sesenta y cinco mil unidades en su primera semana. Y cincuenta y siete mil fueron en vinilo. Hasta ahí, el mejor puesto de un disco de videojuego había sido el veintiséis.",
     [tag("DATO EXTRA"), C(165000, 270, 0.8, suffix=" UNIDADES", size=120), T("57.000 en vinilo", 440, 80, "teal", 4.0), pop("RÉCORD ANTERIOR: PUESTO 26", 640, 7.0, 62)], 7.0)]),
]
N = len(R)
sc = [
 S("Te traigo catorce noticias de GTA 6. Algunas son reales, y otras me las inventé. ¿Las detectás? Y la última es un récord que ningún videojuego había logrado en la historia.",
   [T("¿REAL O FALSO?", 250, 140, "orange", 0.0), T("14 noticias de GTA 6", 420, 80, at=0.0, font="bold"),
    pop("LA ÚLTIMA: UN RÉCORD HISTÓRICO", 640, 6.5, 62)], 5.0, chapter="Intro"),
 S("Tenés tres segundos para cada una. Anotá cuántas acertás, y al final te digo qué tan informado estás.",
   [T("3 SEGUNDOS CADA UNA", 300, 100, at=0.1), T("anotá tus aciertos", 460, 80, "teal", 2.4, "bold")], 4.0),
]
for i, (cap, q, l1, l2, real, rev, fin, extra) in enumerate(R, 1):
    t = f"NOTICIA {i} DE {N}"
    s = S(q, [tag(t), T("¿REAL O FALSO?", 230, 90, "orange", 0.1), T(l1, 420, 96, "white", 0.4), T(l2, 560, 68, "teal", 1.0, "bold")], 4.0, cd=True)
    if cap: s["chapter"] = cap
    sc.append(s)
    sc.append(S(rev, [tag(t), pop("REAL" if real else "FALSO", 260, 0.1, 110), T(l1, 470, 70, "dim", 0.0), T(fin, 640, 74, "orange" if real else "teal", 1.6, "bold")], 5.0))
    for e in extra: sc.append(e)
    if i == 7:
        sc.append(S("Vamos por la mitad. ¿Cuántas llevás? Las que vienen son más difíciles.",
                    [T("MITAD DEL CAMINO", 300, 120, "orange", 0.1), T("¿cuántas llevás?", 470, 84, at=1.8, font="bold")], 3.5))
sc += [
 S("Terminamos. Si acertaste menos de cinco, no te creas todo lo que leés. De cinco a diez, estás bastante informado. Y de once a catorce, sos un experto en GTA 6.",
   [T("¿CUÁNTAS ACERTASTE?", 180, 100, at=0.1), T("0 a 4 · ojo con lo que leés", 360, 74, "dim", 2.5, "bold"),
    T("5 a 10 · bastante informado", 480, 74, "teal", 4.8, "bold"), T("11 a 14 · EXPERTO EN GTA 6", 610, 96, "orange", 7.0)], 6.0, chapter="Resultado"),
 S("Dejá tu puntaje en los comentarios, y contame qué noticia te sorprendió más. Suscribite a Píxel Curioso: todos los días hay datos nuevos de GTA.",
   [T("DEJÁ TU PUNTAJE", 260, 130, "teal", 0.1), pop("EN LOS COMENTARIOS", 460, 1.5, 70), T("PIXEL CURIOSO · suscribite", 650, 68, at=6.0, font="bold")], 6.0),
]
CLIPS = ["h463.mp4", "h742.mp4", "h806.mp4", "h275.mp4", "h521.mp4", "h502.mp4", "h555.mp4", "h013.mp4", "h396.mp4", "h237.mp4", "h146.mp4", "h378.mp4", "h791.mp4", "h357.mp4", "h273.mp4", "h751.mp4", "h206.mp4", "h837.mp4", "h118.mp4", "h229.mp4", "h851.mp4", "h283.mp4", "h483.mp4", "h663.mp4", "h661.mp4", "h701.mp4", "h474.mp4", "h519.mp4", "h278.mp4", "h341.mp4", "h233.mp4", "h388.mp4", "h484.mp4", "h214.mp4", "h513.mp4", "h039.mp4", "h606.mp4", "h090.mp4", "h172.mp4", "h607.mp4"]  # 40 fondos revisados con OCR + hoja de contacto: sin subtítulos ni avisos
for i_, c_ in enumerate(CLIPS): sc[i_]["clip"] = c_
json.dump({"slug": "pixel_curioso_noticias_real_o_falso", "bg_tags": ["ciudad", "skyline", "playa", "puente", "autopista", "atardecer", "agua", "muelle"], "scenes": sc},
          open("specs/long7.json", "w"), ensure_ascii=False, indent=1)
print(len(sc), "escenas,", sum(len(s["say"].split()) for s in sc), "palabras")
