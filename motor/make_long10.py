import json
def T(t, y, size=80, color="white", at=0.2, font="black"):
    return {"type": "text", "t": t, "y": y, "size": size, "color": color, "at": at, "font": font}
def tag(t): return {"type": "tag", "t": t, "at": 0.1}
def pop(t, y=700, at=1.0, size=60): return {"type": "pop", "t": t, "y": y, "at": at, "size": size}
def C(to, y, at=0.6, suffix="", prefix="", dec=0, size=150, color="orange"):
    return {"type": "count", "to": to, "y": y, "at": at, "suffix": suffix, "prefix": prefix, "dec": dec, "size": size, "color": color, "dur": 1.8}
def S(say, els, mn=5.0, **k): return {"say": say, "els": els, "min": mn, **k}
X = lambda l1, l2, l3=None: [tag("DATO EXTRA"), T(l1, 260, 96, "teal", 0.1), T(l2, 430, 70, "white", 1.5, "bold")] + ([pop(l3, 640, 4.0, 62)] if l3 else [])
# (capítulo, afirmación, línea 1, línea 2, real?, revelación, línea revelación, [extras])
R = [
 ("Fácil", "Arrancamos fácil. GTA 6 tiene trucos, como los GTA de siempre. ¿Real o falso?",
  "GTA 6 TIENE TRUCOS", "como los GTA de siempre", True,
  "Real. Son sesenta y uno en total. Hay trucos de jugador, de armas, de vehículos, de clima, y hasta filtros que cambian cómo se ve todo el juego.", "61 trucos en total",
  [S("Diez del jugador, once de combate, veintiún vehículos, tres del ambiente, y dieciséis filtros de pantalla.",
     [tag("DATO EXTRA"), C(61, 250, 0.3, suffix=" TRUCOS", size=130), T("10 jugador · 11 combate · 21 vehículos", 430, 62, "white", 1.5, "bold"), T("3 ambiente · 16 filtros", 540, 62, "teal", 3.5, "bold")], 6.0)]),
 (None, "Los trucos se ponen marcando un número en el celular del juego, como en GTA cuatro. ¿Real o falso?",
  "MARCANDO UN NÚMERO", "en el celular, como en GTA 4", False,
  "Falso. Abrís el celular, mantenés apretado un botón de arriba del control, apretás el otro, y metés una combinación con las flechas.", "celular + 2 botones + flechas",
  [S("Y como son solo flechas, la combinación es la misma en Pléistéishon y en Équis Box.",
     X("LA MISMA COMBINACIÓN", "en PS5 y en Xbox Series"), 4.5)]),
 (None, "Podés usar los trucos desde la primera misión. ¿Real o falso?",
  "DESDE LA PRIMERA", "misión del juego", False,
  "Falso. Primero tenés que terminar toda la historia principal. Y después, cada truco se desbloquea con su propio desafío.", "primero: terminar la historia",
  [S("Ojo: aunque sepas la combinación, si ese truco no está desbloqueado, no pasa nada.",
     X("SI NO ESTÁ DESBLOQUEADO", "la combinación no hace nada"), 4.5)]),
 (None, "Si usás un truco, se apagan los trofeos y no podés guardar la partida. ¿Real o falso?",
  "SIN TROFEOS", "y sin guardar la partida", True,
  "Real. Hasta que salgas del juego, no ganás trofeos ni podés guardar. Por eso conviene guardar antes de probar cualquier truco.", "guardá antes de usarlos",
  [S("Pero no es para siempre: si volvés a cargar una partida guardada de antes del truco, los trofeos vuelven.",
     X("NO ES PARA SIEMPRE", "cargá una partida de antes", "Y LOS TROFEOS VUELVEN"), 5.0),
   S("Y hay dos trucos para el reloj: uno adelanta la hora y otro la congela. Se desbloquean juntando relojes escondidos por el mapa.",
     X("ADELANTAR O CONGELAR", "la hora del juego", "JUNTANDO RELOJES ESCONDIDOS"), 5.5)]),
 ("Medio", "Ahora se pone más difícil. En GTA 6 hay un truco de dinero infinito. ¿Real o falso?",
  "DINERO INFINITO", "con un truco", False,
  "Falso. Hay un solo truco de plata, y te da doscientos cincuenta mil dólares al instante.", "un solo truco: US$ 250.000",
  [S("Y es de los pocos que ya están listos apenas terminás la historia, sin ningún desafío extra.",
     [tag("DATO EXTRA"), C(250000, 260, 0.4, prefix="US$ ", size=130), T("listo al terminar la historia", 450, 70, "white", 2.0, "bold")], 5.0)]),
 (None, "Hay un truco para ser invencible. ¿Real o falso?",
  "UN TRUCO", "para ser invencible", False,
  "Falso. No hay truco de invencibilidad, ni de vida infinita. Lo más parecido es un chaleco antibalas, y otro para que no te lastimes en las caídas.", "sin invencibilidad · sin vida infinita",
  [S("El chaleco se desbloquea haciendo cien ejercicios. Y el de las caídas, sobreviviendo veinte veces a una caída de más de doce metros.",
     X("CHALECO: 100 EJERCICIOS", "caídas: 20 de más de 12 metros"), 5.5)]),
 (None, "Hay un truco para emborracharte, a vos y a tu pareja. ¿Real o falso?",
  "UN TRUCO PARA", "emborracharte (y a tu pareja)", True,
  "Real. Y para desbloquearlo, tenés que gastar dos mil quinientos dólares en alcohol, dentro del juego.", "desbloqueo: US$ 2.500 en alcohol", []),
 (None, "Hay un truco que se desbloquea caminando de la mano con tu pareja durante cuatro horas. ¿Real o falso?",
  "4 HORAS DE LA MANO", "para desbloquear un truco", True,
  "Real. Te da un filtro que pinta todo el juego de dorado, como un atardecer de película.", "filtro dorado de atardecer",
  [S("Y hay quince filtros más. Uno lo pone todo pixelado, otro en blanco y negro como una tele vieja, y otro como un video casero.",
     X("16 FILTROS", "pixelado · tele vieja · video casero", "CAMBIAN TODO EL JUEGO"), 6.0)]),
 ("Difícil", "Las más difíciles. En GTA 6 hay un truco para volar con una mochila cohete. ¿Real o falso?",
  "LA MOCHILA COHETE", "el famoso jetpack", False,
  "Falso. No está en la lista de los sesenta y uno. Tampoco hay un truco para tener todas las armas de una vez.", "no está en los 61",
  [S("Lo más parecido a volar es un paracaídas. Y para tenerlo con un truco, primero hacé cincuenta saltos en paracaídas.",
     X("LO MÁS PARECIDO", "un paracaídas", "DESPUÉS DE 50 SALTOS"), 5.0)]),
 (None, "Hay un truco que pone todo el mundo patas para arriba. ¿Real o falso?",
  "EL MUNDO", "patas para arriba", True,
  "Real. Es un filtro que da vuelta la imagen y la pone oscura. Y para conseguirlo tenés que vender autos por quinientos mil dólares.", "desbloqueo: vender US$ 500.000 en autos",
  [S("Y hay filtros todavía más raros. Uno se desbloquea pescando cien peces, y te pone la imagen como si miraras por un ojo de pez.",
     X("100 PECES PESCADOS", "filtro ojo de pez", "SÍ, EN SERIO"), 5.5)]),
 (None, "Podés hacer aparecer un tanque de guerra. ¿Real o falso?",
  "UN TANQUE", "de la nada", True,
  "Real. Pero no es fácil: tenés que completar todos los desafíos de supervivencia.", "todos los desafíos de supervivencia",
  [S("Y hay más de veinte vehículos que podés hacer aparecer con trucos. Desde un taxi, hasta un flamenco inflable.",
     X("21 VEHÍCULOS", "taxi · ambulancia · bulldozer", "Y UN FLAMENCO INFLABLE"), 6.0)]),
 (None, "Hay un truco que hace explotar las pelotas de deporte. ¿Real o falso?",
  "PELOTAS", "que explotan", True,
  "Real. Las pelotas explotan cuando pegan contra algo. Y hay otro truco que hace explotar las botellas.", "pelotas y botellas explosivas",
  [S("Y si querés más caos, hay otro truco: cuando chocás con el auto, todo lo que golpeás sale volando.",
     X("MÁS CAOS", "chocás y todo sale volando"), 5.0)]),
 (None, "Los trucos de GTA 6 también funcionan en computadora. ¿Real o falso?",
  "EN COMPUTADORA", "también funcionan", False,
  "Falso. GTA 6 todavía no salió para computadora. Por ahora, los trucos son solo para Pléistéishon cinco y Équis Box Series.", "solo PS5 y Xbox Series",
  [S("Y la versión para computadora no tiene fecha, ni requisitos. Rockstar no anunció nada.",
     X("¿Y LA VERSIÓN PARA PC?", "sin fecha · sin requisitos"), 4.5)]),
 (None, "Y la última, el truco más difícil de todo el juego. Te da un avión de combate. Pero para desbloquearlo, tenés que completar todos los desafíos del juego. Todos. ¿Real o falso?",
  "UN AVIÓN DE COMBATE", "si completás TODOS los desafíos", True,
  "Real. Es el premio final para los que hicieron absolutamente todo en Leonida.", "el premio final",
  [S("¿Vos lo vas a intentar? Yo te aviso: son un montón de desafíos.",
     X("¿LO VAS A INTENTAR?", "todos los desafíos del juego"), 4.5)]),
]
N = len(R)
sc = [
 S("Te traigo catorce cosas sobre los trucos de GTA 6. Algunas son reales, y otras me las inventé. ¿Las detectás? Y la última es el truco más difícil de conseguir de todo el juego.",
   [T("¿REAL O FALSO?", 250, 140, "orange", 0.0), T("los trucos de GTA 6", 420, 84, at=0.0, font="bold"),
    pop("LA ÚLTIMA: EL TRUCO MÁS DIFÍCIL", 640, 6.5, 62)], 5.0, chapter="Intro"),
 S("Tenés tres segundos para cada una. Anotá cuántas acertás, y al final te digo tu puntaje.",
   [T("3 SEGUNDOS CADA UNA", 300, 100, at=0.1), T("anotá tus aciertos", 460, 80, "teal", 2.4, "bold")], 4.0),
]
for i, (cap, q, l1, l2, real, rev, fin, extra) in enumerate(R, 1):
    t = f"TRUCO {i} DE {N}"
    s = S(q, [tag(t), T("¿REAL O FALSO?", 230, 90, "orange", 0.1), T(l1, 420, 96, "white", 0.4), T(l2, 560, 68, "teal", 1.0, "bold")], 4.0, cd=True)
    if cap: s["chapter"] = cap
    sc.append(s)
    sc.append(S(rev, [tag(t), pop("REAL" if real else "FALSO", 260, 0.1, 110), T(l1, 470, 70, "dim", 0.0), T(fin, 640, 74, "orange" if real else "teal", 1.6, "bold")], 5.0))
    for e in extra: sc.append(e)
    if i == 7:
        sc.append(S("Vamos por la mitad. ¿Cuántas llevás? Las que vienen son más difíciles.",
                    [T("MITAD DEL CAMINO", 300, 120, "orange", 0.1), T("¿cuántas llevás?", 470, 84, at=1.8, font="bold")], 3.5))
sc += [
 S("Terminamos. Si acertaste menos de cinco, te falta jugar. De cinco a diez, sabés bastante. Y de once a catorce, sos un experto en GTA 6.",
   [T("¿CUÁNTAS ACERTASTE?", 180, 100, at=0.1), T("0 a 4 · te falta jugar", 360, 74, "dim", 2.5, "bold"),
    T("5 a 10 · sabés bastante", 480, 74, "teal", 4.5, "bold"), T("11 a 14 · EXPERTO EN GTA 6", 610, 96, "orange", 6.5)], 6.0, chapter="Resultado"),
 S("Dejá tu puntaje en los comentarios, y contame qué truco te sorprendió más. Suscribite a Píxel Curioso: todos los días hay datos nuevos de GTA.",
   [T("DEJÁ TU PUNTAJE", 260, 130, "teal", 0.1), pop("EN LOS COMENTARIOS", 460, 1.5, 70), T("PIXEL CURIOSO · suscribite", 650, 68, at=6.0, font="bold")], 6.0),
]
CLIPS = ["h463.mp4", "h742.mp4", "h806.mp4", "h275.mp4", "h521.mp4", "h502.mp4", "h555.mp4", "h175.mp4", "h396.mp4", "h237.mp4", "h146.mp4", "h378.mp4", "h791.mp4", "h174.mp4", "h273.mp4", "h751.mp4", "h206.mp4", "h837.mp4", "h118.mp4", "h229.mp4", "h851.mp4", "h283.mp4", "h483.mp4", "h663.mp4", "h661.mp4", "h701.mp4", "h474.mp4", "h519.mp4", "h278.mp4", "h341.mp4", "h233.mp4", "h388.mp4", "h484.mp4", "h214.mp4", "h513.mp4", "h096.mp4", "h090.mp4", "h172.mp4", "h607.mp4", "h043.mp4", "h093.mp4", "h173.mp4", "h610.mp4"]
CLIPS = CLIPS[22:] + CLIPS[:22]  # los 43 revisados el 9/12 (OCR + hoja de contacto), en otro orden
for i_, c_ in enumerate(sc): c_["clip"] = CLIPS[i_ % len(CLIPS)]
json.dump({"slug": "pixel_curioso_trucos_real_o_falso", "bg_tags": ["ciudad", "skyline", "playa", "agua"], "scenes": sc},
          open("../specs/long10.json", "w"), ensure_ascii=False, indent=1)
print(len(sc), "escenas,", sum(len(s["say"].split()) for s in sc), "palabras")
