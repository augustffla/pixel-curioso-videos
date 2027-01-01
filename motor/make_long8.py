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
X = lambda l1, l2, l3=None, a3=4.5: [tag("DATO EXTRA"), T(l1, 260, 96, "teal", 0.1), T(l2, 430, 70, "white", 1.5, "bold")] + ([pop(l3, 640, a3, 62)] if l3 else [])
OPS = ["GTA 5", "GTA 6"]
# (capítulo, pregunta voz, línea pregunta pantalla, ganador 0/1/None=ninguno, revelación voz, línea pantalla, [extras])
R = [
 ("Fácil", "Arrancamos fácil. ¿Cuál de los dos tiene una protagonista mujer? ¿GTA cinco, o GTA 6?",
  "¿Cuál tiene una protagonista mujer?", 1,
  "GTA 6. Lucía es una de las dos protagonistas, junto a Yéison. En GTA cinco, los tres protagonistas eran hombres.", "Lucía · GTA 5: tres hombres", []),
 (None, "¿Cuál se inspira en la ciudad real con más habitantes? Los Santos, de GTA cinco, sale de Los Ángeles. Váis Síti, de GTA 6, sale de Miami.",
  "¿Cuál ciudad real tiene más gente?", 0,
  "GTA cinco, y por paliza. Los Ángeles tiene casi tres millones novecientos mil habitantes. La ciudad de Miami, unos cuatrocientos cuarenta mil.", "Los Ángeles ≈ 3,9 M · Miami ≈ 440 mil",
  [S("O sea: en Los Ángeles vive casi nueve veces más gente que en Miami. Eso sí: Váis Síti es solo una parte del mapa de GTA 6, que es todo un estado.",
     X("CASI 9 VECES MÁS", "Los Ángeles vs Miami", "VICE CITY ES SOLO UNA PARTE DE LEONIDA"), 6.0)]),
 (None, "¿Cuál se inspira en la ciudad real más calurosa? ¿Los Ángeles, de GTA cinco, o Miami, de GTA 6?",
  "¿Cuál ciudad real es más calurosa?", 1,
  "GTA 6. En Miami, la temperatura promedio del año está cerca de los veinticinco grados. En Los Ángeles, ronda los diecinueve.", "Miami ≈ 25 °C · Los Ángeles ≈ 19 °C",
  [S("Por eso en GTA 6 casi todo pasa en la playa, en el agua o bajo el sol. Miami tiene clima tropical, y en verano llueve casi todas las tardes.",
     X("CLIMA TROPICAL", "sol, playa y lluvia de tarde", "COMO EN LEONIDA"), 6.0)]),
 (None, "¿Cuál vendió más copias hasta hoy? ¿GTA cinco, o GTA 6?",
  "¿Cuál vendió más copias hasta hoy?", 0,
  "GTA cinco. Ya vendió casi doscientos treinta y cinco millones de copias. Lleva trece años a la venta, y GTA 6 recién arranca.", "GTA 5 ≈ 235 millones",
  [S("Y sumando todos los GTA, la saga ya está cerca de los cuatrocientos ochenta millones de copias. Casi la mitad es de GTA cinco.",
     [tag("DATO EXTRA"), T("TODA LA SAGA GTA", 250, 90, "teal", 0.1), C(480, 440, 1.5, suffix=" MILLONES", prefix="≈ "), T("casi la mitad es GTA 5", 620, 64, "white", 5.0, "bold")], 6.0)]),
 ("Medio", "Ahora se pone más difícil. ¿Cuál se retrasó más veces antes de salir?",
  "¿Cuál se retrasó más veces?", 1,
  "GTA 6. Primero iba a salir en otoño del dos mil veinticinco. Lo pasaron a mayo del dos mil veintiséis, y después a noviembre. Dos retrasos.", "GTA 6: dos retrasos",
  [S("GTA cinco se retrasó una sola vez. Iba a salir en la primavera del dos mil trece, y terminó saliendo en septiembre.",
     X("GTA 5: UN SOLO RETRASO", "de primavera a septiembre de 2013"), 5.0),
   S("Y en el segundo retraso de GTA 6, Rockstar hasta pidió disculpas. Dijo que necesitaba esos meses extra para pulir el juego.",
     X("ROCKSTAR PIDIÓ PERDÓN", "meses extra para pulir el juego"), 5.0)]),
 (None, "¿Cuál llegó más rápido a los mil millones de dólares en ventas?",
  "¿Cuál llegó antes a US$ 1.000 millones?", 1,
  "GTA 6. Lo pasó en su primer día. GTA cinco tardó tres días, y en ese momento ya fue un récord en todo el entretenimiento.", "GTA 6: 1 día · GTA 5: 3 días", []),
 (None, "Esta tiene trampa. ¿Cuál salió para computadora el mismo día que en consolas?",
  "¿Cuál salió en PC el primer día?", None,
  "Ninguno de los dos. GTA cinco llegó a computadora en abril del dos mil quince, un año y medio después que en consolas.", "ninguno",
  [S("Y GTA 6 todavía no tiene versión para computadora. Rockstar no anunció ni fecha, ni requisitos.",
     X("¿GTA 6 EN PC?", "sin fecha y sin requisitos", "NADA ANUNCIADO"), 5.0)]),
 (None, "¿Cuál hizo esperar más años desde el juego anterior?",
  "¿Cuál tardó más desde el GTA anterior?", 1,
  "GTA 6, y por mucho. Entre GTA cuatro y GTA cinco pasaron cinco años. Entre GTA cinco y GTA 6, trece.", "5 años vs 13 años",
  [S("Y es el salto más largo de toda la saga. Entre GTA tres y GTA cuatro, por ejemplo, pasaron unos seis años y medio. Ni la mitad.",
     X("EL SALTO MÁS LARGO", "GTA 3 → GTA 4: unos 6 años y medio", "GTA 5 → GTA 6: 13 AÑOS"), 6.0)]),
 ("Difícil", "Las cuatro más difíciles. ¿Cuál tenía la edición de coleccionista más cara?",
  "¿Cuál edición de coleccionista era más cara?", 1,
  "GTA 6. Cuesta cuatrocientos dólares. Y atención: no trae el juego. La de GTA cinco costaba unos ciento cincuenta, y con el juego adentro.", "GTA 6: US$ 400 · sin el juego",
  [S("¿Y qué trae? Un caimán de juguete, anteojos de sol, una gorra, un bolso, pines, calcomanías y un póster con el mapa. Pero para jugar, tenés que comprar el juego aparte.",
     X("¿QUÉ TRAE?", "un caimán, anteojos, gorra, bolso, pines…", "EL JUEGO, APARTE", 7.0), 7.0)]),
 (None, "¿De cuál de los dos va a guardar sus archivos de creación la Biblioteca Nacional de Francia?",
  "¿Cuál va a la Biblioteca Nacional de Francia?", 1,
  "GTA 6. Rockstar le entregó bocetos y versiones de trabajo del juego que nunca se mostraron. Y desde principios del dos mil veintisiete, los investigadores van a poder verlos.", "bocetos nunca vistos",
  [S("Esa biblioteca guarda unos cuarenta millones de objetos, y junta videojuegos desde mil novecientos noventa y dos. Ya tiene unos veinticinco mil.",
     [tag("DATO EXTRA"), T("BIBLIOTECA NACIONAL DE FRANCIA", 250, 72, "teal", 0.1), C(25000, 440, 1.5, suffix=" VIDEOJUEGOS", prefix="≈ ", size=120), T("y unos 40 millones de objetos", 620, 64, "white", 5.0, "bold")], 6.0)]),
 (None, "¿Cuál tardó más en salir desde su primer tráiler?",
  "¿Cuál tardó más desde su primer tráiler?", 1,
  "GTA 6. Su primer tráiler salió en diciembre del dos mil veintitrés, y el juego casi tres años después. GTA cinco tardó menos de dos años.", "casi 3 años vs menos de 2",
  [S("Y ese primer tráiler de GTA 6 salió un día antes de lo planeado. Se filtró en internet, y Rockstar decidió publicarlo igual esa misma noche.",
     X("SALIÓ UN DÍA ANTES", "se filtró y lo publicaron igual", "DICIEMBRE DE 2023"), 6.0)]),
 (None, "Y la última, la que todavía no está decidida. ¿Cuál ganó el premio al juego del año?",
  "¿Cuál ganó el premio al juego del año?", 0,
  "GTA cinco. Lo ganó en diciembre del dos mil trece, en la entrega de premios de la tele de Estados Unidos que después se convirtió en la más grande de los videojuegos.", "GTA 5: juego del año 2013",
  [S("¿Y GTA 6? Está nominado a juego del año, y se define este jueves diez de diciembre. Si gana, empatan. ¿Vos qué decís: gana o no gana?",
     [tag("SE DEFINE EL JUEVES"), T("GTA 6 · NOMINADO", 260, 100, "teal", 0.1), T("jueves 10 de diciembre", 430, 74, "white", 2.5, "bold"), pop("¿GANA O NO GANA?", 640, 6.5, 66)], 6.0)]),
]
N = len(R)
sc = [
 S("GTA cinco contra GTA 6. Te hago doce preguntas, y en cada una tenés que adivinar cuál gana. Y la última todavía no está decidida: se define este jueves.",
   [T("GTA 5 vs GTA 6", 250, 140, "orange", 0.0), T("12 rondas · ¿cuál gana?", 420, 80, at=0.0, font="bold"),
    pop("LA ÚLTIMA SE DEFINE EL JUEVES", 640, 6.5, 62)], 5.0, chapter="Intro"),
 S("Tenés tres segundos en cada ronda. Anotá tus aciertos, y al final te digo qué tan bien conocés la saga.",
   [T("3 SEGUNDOS POR RONDA", 300, 100, at=0.1), T("anotá tus aciertos", 460, 80, "teal", 2.4, "bold")], 4.0),
]
score = [0, 0]
for i, (cap, q, l1, ok, rev, fin, extra) in enumerate(R, 1):
    t = f"RONDA {i} DE {N}"
    oe = [T(f"{'AB'[k]}  {o}", 450 + k * 150, 96, "white", 0.5 + 0.4 * k, "black", x=640, anchor="lm") for k, o in enumerate(OPS)]
    s = S(q, [tag(t), T(l1, 260, 76, "orange", 0.1)] + oe, 4.0, cd=True)
    if cap: s["chapter"] = cap
    sc.append(s)
    if ok is not None: score[ok] += 1
    head = f"{'AB'[ok]}: {OPS[ok]}" if ok is not None else "¡NINGUNO!"
    re_ = [T(f"{'AB'[k]}  {o}", 450 + k * 150, 96, "teal" if k == ok else "dim", 0.0, "black", x=640, anchor="lm") for k, o in enumerate(OPS)]
    sc.append(S(rev, [tag(t), pop(head, 250, 0.1, 80)] + re_ + [T(fin, 790, 64, "orange", 1.6, "bold")], 5.0))
    for e in extra: sc.append(e)
    if i == 7:
        sc.append(S("Vamos por la mitad. ¿Cuántas llevás? Y por ahora, ¿quién va ganando: el cinco, o el 6?",
                    [T("MITAD DEL CAMINO", 300, 120, "orange", 0.1), T("¿cuántas llevás?", 470, 84, at=1.8, font="bold")], 3.5))
assert score == [3, 8], score
sc += [
 S("Resultado final: GTA 6 gana ocho rondas, GTA cinco gana tres, y en una no ganó ninguno. Aunque la última todavía puede cambiar el jueves.",
   [T("RESULTADO FINAL", 200, 110, "orange", 0.1), T("GTA 6 · 8 rondas", 380, 96, "teal", 2.0), T("GTA 5 · 3 rondas", 510, 96, "white", 3.5), T("1 ronda sin ganador", 640, 70, "dim", 5.5, "bold")], 6.0, chapter="Resultado"),
 S("¿Y vos? Si acertaste menos de cuatro, te toca repasar. De cuatro a ocho, conocés bien la saga. Y de nueve a doce, sos un experto en GTA.",
   [T("¿CUÁNTAS ACERTASTE?", 180, 100, at=0.1), T("0 a 3 · a repasar", 360, 74, "dim", 2.5, "bold"),
    T("4 a 8 · conocés la saga", 480, 74, "teal", 4.6, "bold"), T("9 a 12 · EXPERTO EN GTA", 610, 96, "orange", 6.8)], 6.0),
 S("Dejá tu puntaje en los comentarios, y decime cuál te gusta más: GTA cinco, o GTA 6. Suscribite a Píxel Curioso: todos los días hay datos nuevos de GTA.",
   [T("¿CUÁL TE GUSTA MÁS?", 260, 120, "teal", 0.1), pop("GTA 5 o GTA 6 · comentá", 460, 1.5, 70), T("PIXEL CURIOSO · suscribite", 650, 68, at=6.0, font="bold")], 6.0),
]
CLIPS = ["h463.mp4", "h742.mp4", "h806.mp4", "h275.mp4", "h521.mp4", "h502.mp4", "h555.mp4", "h013.mp4", "h396.mp4", "h237.mp4", "h146.mp4", "h378.mp4", "h791.mp4", "h357.mp4", "h273.mp4", "h751.mp4", "h206.mp4", "h837.mp4", "h118.mp4", "h229.mp4", "h851.mp4", "h283.mp4", "h483.mp4", "h663.mp4", "h661.mp4", "h701.mp4", "h474.mp4", "h519.mp4", "h278.mp4", "h341.mp4", "h233.mp4", "h388.mp4", "h484.mp4", "h214.mp4", "h513.mp4", "h039.mp4", "h606.mp4", "h090.mp4", "h172.mp4", "h607.mp4", "h043.mp4", "h093.mp4", "h173.mp4", "h610.mp4"]
CLIPS = CLIPS[20:] + CLIPS[:20]  # otro orden que ayer; todos ya revisados (OCR + hoja de contacto)
for i_, c_ in enumerate(sc): c_["clip"] = CLIPS[i_ % len(CLIPS)]
for i_, c_ in ((15, "h175.mp4"), (31, "h096.mp4"), (37, "h174.mp4")): sc[i_]["clip"] = c_  # h039 (GPS), h013 (cartel de básquet), h357 (mapa) cambiados
json.dump({"slug": "pixel_curioso_gta5_vs_gta6", "bg_tags": ["ciudad", "skyline", "playa", "autopista"], "scenes": sc},
          open("specs/long8.json", "w"), ensure_ascii=False, indent=1)
print(len(sc), "escenas,", sum(len(s["say"].split()) for s in sc), "palabras")
