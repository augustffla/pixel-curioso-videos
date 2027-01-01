import json
def T(t, y, size=80, color="white", at=0.2, font="black"):
    return {"type": "text", "t": t, "y": y, "size": size, "color": color, "at": at, "font": font}
def tag(t): return {"type": "tag", "t": t, "at": 0.1}
def pop(t, y=700, at=1.0, size=60): return {"type": "pop", "t": t, "y": y, "at": at, "size": size}
def S(say, els, mn=5.0, **k): return {"say": say, "els": els, "min": mn, **k}
def Q(say, n, l1, l2=None):  # pregunta con cuenta 3-2-1
    return S(say, [tag(f"PUESTO {n}"), T(l1, 300, 92, "orange", 0.1)] + ([T(l2, 460, 74, "white", 1.0, "bold")] if l2 else []), 4.0, cd=True)
def D(say, n, big, small=None, p=None, col="teal", a2=1.4, a3=3.5):
    e = [tag(f"PUESTO {n}"), T(big, 280, 104, col, 0.1)]
    if small: e.append(T(small, 450, 70, "white", a2, "bold"))
    if p: e.append(pop(p, 640, a3, 62))
    return S(say, e, 5.0)
def H(say, n, titulo, cap):  # cabecera de cada puesto
    return S(say, [T(f"#{n}", 300, 260, "orange", 0.0), T(titulo, 560, 92, "white", 0.6)], 4.5, chapter=cap)

# Fuentes (verificado 13/12): PC Gamer "15 hidden GTA 6 controls", Insider Gaming "30 things", games.gg "20 things",
# NoobFeed, FandomWire; sistema de búsqueda: BGR, VICE, GamesRadar, AllThingsHow, games.gg. Todo con 2+ fuentes.
sc = [
 S("Diez cosas que podés hacer en GTA 6, y que casi nadie sabe. Y la número uno te sirve para escaparte de la policía, sin disparar ni una bala.",
   [T("10 COSAS", 250, 160, "white", 0.0), T("QUE CASI NADIE SABE", 430, 110, "orange", 0.0), T("de GTA 6", 590, 90, "teal", 0.6), pop("el #1: escapar sin disparar", 800, 5.0, 60)], 6.0, chapter="Intro"),
 S("Contá cuántas ya sabías. Al final te digo qué tan experto sos.",
   [T("¿CUÁNTAS SABÍAS?", 330, 120, "teal", 0.1), T("anotá tu puntaje", 520, 80, "white", 1.4, "bold")], 4.5),
 # 10
 H("Puesto diez. El grito.", 10, "EL GRITO", "#10 El grito"),
 Q("Chocás con otro auto. ¿Qué podés hacer, sin bajarte?", 10, "CHOCÁS CON OTRO AUTO", "¿qué hacés sin bajarte?"),
 D("Le gritás. Apretás un botón, y tu personaje le grita de todo al otro conductor. Sirve tanto si te chocaron, como si chocaste vos.", 10, "LE GRITÁS", "apretando R3", "sin bajarte del auto"),
 # 9
 H("Puesto nueve. El portazo.", 9, "EL PORTAZO", "#9 El portazo"),
 D("Mientras manejás, podés abrir la puerta de golpe. Y si alguien pasa justo al lado, lo tirás.", 9, "LA PUERTA DE GOLPE", "mientras manejás (CUADRADO)", "y tirás al que pasa"),
 Q("¿Y para qué más sirve el portazo? Pensalo.", 9, "¿PARA QUÉ MÁS SIRVE?"),
 D("Para sacarte de encima a un policía que te quiere bajar del auto. Un portazo, y sigue la persecución.", 9, "PARA EL POLICÍA", "que te quiere bajar del auto", None, "orange"),
 # 8
 H("Puesto ocho. El motor encendido.", 8, "EL MOTOR ENCENDIDO", "#8 El motor encendido"),
 D("Si apretás dos veces rápido el botón para bajarte, salís del auto y el motor queda andando.", 8, "BAJARTE SIN APAGAR", "2 toques rápidos a TRIÁNGULO", "el motor queda encendido"),
 D("Eso te da uno o dos segundos de ventaja cuando escapás de la policía. Y si el auto venía rápido, sigue andando solo después de que te bajás.", 8, "1 O 2 SEGUNDOS", "de ventaja al escapar", "y el auto sigue solo", "orange"),
 D("Y otra que casi nadie usa: el auto tiene guiños. Tocás la flecha izquierda o la derecha, y pone el guiño de ese lado.", 8, "EL AUTO TIENE GUIÑOS", "flecha izquierda o derecha", "como en la vida real"),
 D("Y cada auto tiene su propio menú: desde ahí prendés las balizas, abrís el baúl, o bajás las ventanillas.", 8, "EL MENÚ DEL AUTO", "balizas · baúl · ventanillas", None, "orange"),
 # 7
 H("Puesto siete. El escondite.", 7, "EL ESCONDITE", "#7 El escondite"),
 Q("La policía te busca, y estás adentro de un auto. ¿Qué podés hacer?", 7, "TE BUSCA LA POLICÍA", "y estás en el auto"),
 D("Agacharte. Si mantenés apretado un botón, tu personaje se tira abajo del volante y se esconde.", 7, "TE AGACHÁS", "mantené CÍRCULO apretado", "abajo del volante"),
 D("Y no solo sirve para que no te vean: también te cubre de los disparos.", 7, "TAMBIÉN TE CUBRE", "de los disparos", None, "orange"),
 # mitad
 S("Vamos por la mitad. ¿Cuántas sabías? Las que vienen son más difíciles.",
   [T("MITAD DEL CAMINO", 300, 120, "orange", 0.1), T("¿cuántas llevás?", 470, 84, at=1.8, font="bold")], 4.0),
 # 6
 H("Puesto seis. El auto dado vuelta.", 6, "EL AUTO DADO VUELTA", "#6 El auto dado vuelta"),
 Q("Volcaste. El auto quedó patas para arriba. ¿Lo podés enderezar vos solo?", 6, "¿LO ENDEREZÁS", "vos solo?"),
 D("Sí. Te parás al lado, lo empujás, y lo das vuelta con las manos. Así no tenés que pagar para que te traigan otro.", 6, "SÍ, CON LAS MANOS", "mantené L3 y después CUADRADO", "sin pagar grúa"),
 D("Pero ojo: si el auto es muy pesado, si te quedás sin energía, o si estás en una bajada, no lo vas a poder dar vuelta. Y también sirve para una moto de agua que quedó trancada en la arena.", 6, "OJO", "muy pesado · sin energía · en bajada", "y sirve para motos de agua", "orange"),
 # 5
 H("Puesto cinco. El piloto automático.", 5, "EL PILOTO AUTOMÁTICO", "#5 El piloto automático"),
 D("Marcás un destino en el mapa, ponés la cámara de película, y aparece la opción de manejo automático. El auto te lleva solo.", 5, "EL AUTO MANEJA SOLO", "marcá un destino + cámara de cine", "y activá el manejo automático"),
 Q("¿Funciona también en barcos y en aviones?", 5, "¿BARCOS Y AVIONES?"),
 D("En barcos, sí. En aviones, no. Y para volver a manejar vos, lo apagás con el mismo botón.", 5, "BARCOS: SÍ", "aviones: no", None, "orange"),
 # 4
 H("Puesto cuatro. El escáner.", 4, "EL ESCÁNER", "#4 El escáner"),
 Q("Antes de robar un auto estacionado, ¿podés saber si tiene alarma?", 4, "¿TIENE ALARMA?", "antes de robarlo"),
 D("Sí. Con una aplicación del celular del juego, apuntás al auto, y te muestra todo: si está abierto, si tiene alarma, si tiene rastreador, y cuánto lo podés vender.", 4, "UNA APP DEL CELULAR", "alarma · rastreador · precio de venta", "antes de tocarlo"),
 D("Y los autos más caros, los que arrancan sin llave, no los podés robar hasta conseguir un aparato que copia la llave.", 4, "LOS AUTOS SIN LLAVE", "necesitan un copiador de llaves", None, "orange"),
 # 3
 H("Puesto tres. Los auriculares.", 3, "LOS AURICULARES", "#3 Los auriculares"),
 D("En GTA 6 la radio no es solo para el auto. Comprás unos auriculares en una tienda de aparatos, y escuchás la radio caminando.", 3, "LA RADIO CAMINANDO", "con auriculares", "se compran en una tienda"),
 D("Y no solo música: también podés escuchar los programas de charla de las radios, mientras paseás por Váis Síti.", 3, "MÚSICA Y PROGRAMAS", "mientras caminás por Vice City", None, "orange"),
 # 2
 H("Puesto dos. Los billetes marcados.", 2, "LOS BILLETES MARCADOS", "#2 Los billetes marcados"),
 Q("Robaste plata, y te alejás corriendo. ¿Qué puede pasar con los billetes?", 2, "¿QUÉ LE PASA", "a la plata robada?"),
 D("Pueden explotar. Algunos fajos traen una bolsita de tinta escondida, y si te alejás demasiado del lugar del robo, revienta.", 2, "EXPLOTA LA TINTA", "si te alejás del robo", "y la plata queda manchada"),
 D("Para evitarlo, hay un aparato que la bloquea. Y otro detalle: si te matan o te atrapan, perdés la plata que llevabas encima. La del banco no.", 2, "SI TE ATRAPAN", "perdés la plata que llevás", "la del banco, no", "orange"),
 # 1
 H("Y el puesto uno. Escapar sin disparar.", 1, "ESCAPAR SIN DISPARAR", "#1 Escapar sin disparar"),
 D("En GTA 6, la policía se acuerda de cómo sos. Tu cara, tu ropa, tu auto. Y abajo de las estrellas te muestra qué sabe de vos, con unos iconos.", 1, "LA POLICÍA SE ACUERDA", "tu cara · tu ropa · tu auto", "lo ves abajo de las estrellas"),
 Q("Si la policía conoce tu cara, ¿cómo hacés para que no te reconozca?", 1, "¿CÓMO TE ESCONDÉS", "si conocen tu cara?"),
 D("Te cortás el pelo, o te ponés una máscara o un casco. Si conocen tu ropa, te cambiás de ropa. Y si conocen tu auto, lo cambiás, o lo llevás a pintar.", 1, "PELO · ROPA · AUTO", "cambiá lo que conocen", "máscara o casco también sirven"),
 D("Y hay más: si te vieron con tu pareja, se separan. Si te grabó una cámara, borrás la grabación. Y si te vieron un arma, la guardás.", 1, "PAREJA · CÁMARAS · ARMA", "separarse · borrar · guardar", None, "orange"),
 D("Otro detalle: si nadie te ve, el delito ni siquiera se denuncia. Y para que dejen de buscarte, tenés que salir de la zona roja que aparece en el mapa.", 1, "SI NADIE TE VE", "ni siquiera te denuncian", "salí de la zona roja"),
 D("Así, sin disparar ni una bala, la policía te puede pasar al lado y no darse cuenta de que sos vos. Y ojo: las estrellas ahora llegan hasta seis.", 1, "TE PASAN AL LADO", "y no te reconocen", "las estrellas llegan a 6", "teal"),
 # cierre
 S("Terminamos. Si sabías menos de cuatro, te falta jugar. De cuatro a siete, sabés bastante. Y de ocho a diez, sos un experto en GTA 6.",
   [T("¿CUÁNTAS SABÍAS?", 180, 100, at=0.1), T("0 a 3 · te falta jugar", 360, 74, "dim", 2.5, "bold"),
    T("4 a 7 · sabés bastante", 480, 74, "teal", 4.5, "bold"), T("8 a 10 · EXPERTO EN GTA 6", 610, 96, "orange", 6.5)], 6.0, chapter="Resultado"),
 S("Dejá tu puntaje en los comentarios, y contame cuál te sirvió más. Suscribite a Píxel Curioso: todos los días hay datos nuevos de GTA.",
   [T("DEJÁ TU PUNTAJE", 260, 130, "teal", 0.1), pop("EN LOS COMENTARIOS", 460, 1.5, 70), T("PIXEL CURIOSO · suscribite", 650, 68, at=6.0, font="bold")], 6.0),
]
CLIPS = ["h463.mp4", "h742.mp4", "h806.mp4", "h275.mp4", "h521.mp4", "h502.mp4", "h555.mp4", "h175.mp4", "h396.mp4", "h237.mp4", "h146.mp4", "h378.mp4", "h791.mp4", "h174.mp4", "h273.mp4", "h751.mp4", "h206.mp4", "h837.mp4", "h118.mp4", "h229.mp4", "h851.mp4", "h283.mp4", "h483.mp4", "h663.mp4", "h661.mp4", "h701.mp4", "h474.mp4", "h519.mp4", "h278.mp4", "h341.mp4", "h233.mp4", "h388.mp4", "h484.mp4", "h214.mp4", "h513.mp4", "h096.mp4", "h090.mp4", "h172.mp4", "h607.mp4", "h043.mp4", "h093.mp4", "h173.mp4", "h610.mp4"]
CLIPS = CLIPS[33:] + CLIPS[:33]  # los 43 revisados el 9/12 (OCR + hoja de contacto), en otro orden
for i_, c_ in enumerate(sc): c_["clip"] = CLIPS[i_ % len(CLIPS)]
json.dump({"slug": "pixel_curioso_10_cosas_que_nadie_sabe", "bg_tags": ["ciudad", "manejo", "playa", "agua"], "scenes": sc},
          open("../specs/long11.json", "w"), ensure_ascii=False, indent=1)
print(len(sc), "escenas,", sum(len(s["say"].split()) for s in sc), "palabras")
