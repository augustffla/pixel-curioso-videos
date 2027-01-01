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

sc = [
 S("Las diez cosas más raras que encontraron los jugadores en GTA 6, en su primer mes. Y la número uno necesita un truco de hace veinticuatro años.",
   [T("LAS 10 COSAS", 250, 150, "white", 0.0), T("MÁS RARAS", 430, 170, "orange", 0.0), T("de GTA 6", 610, 90, "teal", 0.6), pop("el #1: un truco de hace 24 años", 820, 4.0, 60)], 6.0),
 S("Contá cuántas ya conocías. Al final te digo qué tan fan de GTA sos.",
   [T("¿CUÁNTAS CONOCÍAS?", 330, 120, "teal", 0.1), T("anotá tu puntaje", 520, 80, "white", 1.4, "bold")], 4.5),
 # 10
 H("Puesto diez. La radio.", 10, "LA RADIO DE LOS 80", "#10 La radio de los 80"),
 Q("En GTA 6, prendés la radio de los ochenta, Váis Síti FM. ¿Quién la conduce?", 10, "¿QUIÉN CONDUCE LA RADIO?", "Vice City FM · años 80"),
 D("Uird Al Iánkovic, el rey de las canciones en parodia. Él mismo lo confirmó: es uno de los conductores de la radio.", 10, "\"WEIRD AL\" YANKOVIC", "el rey de la parodia", "lo confirmó él mismo"),
 D("Un músico famoso por hacer versiones en broma de canciones de Michael Jackson y de Madonna, ahora te pone música mientras manejás por Váis Síti.", 10, "DE PARODIAR A MICHAEL JACKSON", "a conducir en Vice City", None, "orange"),
 # 9
 H("Puesto nueve. La alcantarilla.", 9, "LA ALCANTARILLA", "#9 La alcantarilla"),
 D("En una alcantarilla hay un nido escondido. Cuatro tortuguitas, cajas de pizza, una sustancia verde que brilla... y una rata.", 9, "4 TORTUGUITAS", "pizza · sustancia verde · una rata", "¿te suena?"),
 D("Sí: es un guiño a las Tortugas Ninja. Y si escaneás la sustancia verde con el celular del juego, queda guardada como sustancia intrigante.", 9, "TORTUGAS NINJA", "la sustancia: \"intrigante\""),
 D("La publicación que mostró este hallazgo pasó los treinta mil me gusta.", 9, "+30.000 ME GUSTA", "en una sola publicación", None, "orange"),
 # 8
 H("Puesto ocho. Una misión para tirar la cadena.", 8, "TIRAR LA CADENA", "#8 Tirar la cadena"),
 D("Sí, leíste bien. El líder de un grupo que está en contra de tirar la cadena te manda a investigar una planta de tratamiento de agua.", 8, "EL GRUPO DE LOS QUE", "no tiran la cadena", "una misión entera"),
 Q("¿Y cómo termina esa misión?", 8, "¿CÓMO TERMINA?"),
 D("Apretando un botón rojo gigante. Y el premio no es chiste: más resistencia para siempre.", 8, "UN BOTÓN ROJO GIGANTE", "premio: más resistencia", "para siempre", "orange"),
 # 7
 H("Puesto siete. La vaca.", 7, "LA VACA QUE HABLA", "#7 La vaca que habla"),
 D("En el campo de Leonida se escapó una vaca de concurso. Tiene una capa roja, un sombrero de flores, y se llama Túsi.", 7, "TOOTSIE", "capa roja · sombrero de flores", "vaca de concurso"),
 Q("Si la seguís por sus mugidos y la encontrás, te dice algo. ¿Qué te dice?", 7, "¿QUÉ TE DICE LA VACA?"),
 D("Salvame. En inglés, pero clarito. Y podés dejarla libre, para que se vaya corriendo hacia el atardecer.", 7, "\"SAVE ME\"", "\"salvame\"", "y la dejás libre", "orange"),
 # 6
 H("Puesto seis. La cámara prohibida.", 6, "LA CÁMARA PROHIBIDA", "#6 La cámara prohibida"),
 D("GTA 6 no trae vista en primera persona. Pero un jugador la encontró igual, gracias a un error.", 6, "SIN PRIMERA PERSONA", "pero un error la activa"),
 D("Guardás el celular, apretás varias veces el botón de la cámara, y de golpe estás viendo por los ojos del personaje.", 6, "PRIMERA PERSONA", "con un error del juego", None, "orange"),
 D("Tiene algunos errores visuales, y para salir tenés que volver a cargar la partida. Pero funciona bastante bien.", 6, "FUNCIONA BASTANTE BIEN", "para salir: recargar la partida"),
 S("Vamos por la mitad. ¿Cuántas conocías? Lo que viene es todavía más raro.",
   [T("MITAD DEL CAMINO", 300, 120, "orange", 0.1), T("¿cuántas conocías?", 470, 84, "white", 1.8, "bold")], 4.0),
 # 5
 H("Puesto cinco. El monstruo del pantano.", 5, "EL MONSTRUO DEL PANTANO", "#5 El monstruo del pantano"),
 D("Leonida tiene su propio Pie Grande. Los vecinos le dicen Skánkeip: algo así como el mono zorrino.", 5, "SKUNKAPE", "el \"mono zorrino\"", "el Pie Grande de Leonida"),
 D("Hay carteles, sale en las noticias de la tele, y un experto te recluta para buscarlo. Pero ojo: solo con Yéison, y solo de noche.", 5, "SOLO CON JASON", "y solo de noche", None, "orange"),
 D("Y no lo inventó Rockstar: en los pantanos de la Florida real, hace años que hay gente que dice haber visto a un mono zorrino.", 5, "TAMBIÉN EN FLORIDA", "una leyenda de los pantanos reales"),
 # 4
 H("Puesto cuatro. El rescate.", 4, "EL RESCATE EN EL MAR", "#4 El rescate en el mar"),
 Q("Si nadás demasiado lejos, mar adentro, ¿quién te viene a buscar?", 4, "¿QUIÉN TE RESCATA?", "si nadás muy lejos"),
 D("Un perro. Con lentes de sol. Manejando una moto de agua.", 4, "UN PERRO", "con lentes de sol", "en moto de agua", "orange", 1.2, 2.4),
 D("Te lleva a su isla, donde podés jugar con sus amigos perros. Y si te portás bien, hasta te podés ganar sus lentes.", 4, "SU PROPIA ISLA", "y te ganás sus lentes"),
 # 3
 H("Puesto tres. El ovni.", 3, "EL OVNI DE LAS 2 AM", "#3 El ovni"),
 D("A las dos de la mañana, cerca de un motel de ruta, te pueden secuestrar unos extraterrestres. Sí: una abducción.", 3, "2:00 AM", "cerca de un motel de ruta", "abducción extraterrestre"),
 Q("Y la cosa no termina ahí: podés rescatar a un alien. ¿Qué te da por rescatarlo?", 3, "¿QUÉ TE DA EL ALIEN?"),
 D("Mejoras para siempre: más salud, más resistencia y más concentración, para los dos protagonistas.", 3, "MEJORAS PARA SIEMPRE", "salud · resistencia · concentración", "para Jason y Lucía", "orange"),
 D("Y el trofeo se llama, justamente: la verdad está ahí afuera.", 3, "\"LA VERDAD ESTÁ", "ahí afuera\""),
 # 2
 H("Puesto dos. La foto de dos mil veintiuno.", 2, "LA FOTO DE 2021", "#2 La foto de 2021"),
 D("En dos mil veintiuno, Rockstar sacó una versión renovada de GTA San Andreas. Y adentro había escondida la foto de una casa que nadie pudo ubicar.", 2, "UNA FOTO ESCONDIDA", "en San Andreas (2021)", "nadie sabía de dónde era"),
 D("Durante cinco años, nadie supo de dónde era. Hasta que salió GTA 6, y la casa apareció en Leonida.", 2, "5 AÑOS DESPUÉS", "la casa está en GTA 6", None, "orange"),
 D("En el garaje vive un hombre convencido de que su vida es un videojuego. Tiene una nota que dice: es una simulación.", 2, "\"IT'S A SIMULATION\"", "\"es una simulación\""),
 D("Y nombra a una jota y a una ele, como los únicos a los que no les aplican los límites. ¿Te suena? Yéison y Lucía.", 2, "\"J\" Y \"L\"", "¿Jason y Lucía?", None, "orange"),
 # 1
 H("Y llegamos al número uno. El portal.", 1, "EL PORTAL SECRETO", "#1 El portal secreto"),
 D("Un jugador descubrió un acertijo escondido por todo el mapa. Tenés que visitar doce subestaciones eléctricas, sin usar el viaje rápido.", 1, "12 SUBESTACIONES", "sin viaje rápido", "un acertijo en todo el mapa"),
 Q("¿Y qué forman, juntas, esas doce subestaciones?", 1, "¿QUÉ FORMAN LAS 12?"),
 D("Un truco del Váis Síti del año dos mil dos. Un código de hace veinticuatro años.", 1, "UN TRUCO DE 2002", "de hace 24 años", None, "orange"),
 D("Después vas a una central eléctrica, entre las siete de la tarde y las seis de la mañana. Y se abre un portal.", 1, "SE ABRE UN PORTAL", "de 19:00 a 06:00"),
 D("Del otro lado está el club Malibú, del Váis Síti original. Y te podés llevar la camisa y la moto de Tómi Verséti, el protagonista de aquel juego.", 1, "VICE CITY 2002", "la camisa y la moto de Tommy", "del juego original", "orange"),
 D("Varios medios lo llaman el secreto más elaborado que se encontró hasta ahora en GTA 6.", 1, "EL SECRETO MÁS ELABORADO", "de GTA 6, hasta ahora"),
 S("¿Cuántas conocías? De cero a tres, te falta explorar. De cuatro a siete, vas muy bien. Y de ocho a diez, conocés Leonida como nadie.",
   [T("¿CUÁNTAS CONOCÍAS?", 180, 100, "white", 0.1), T("0 a 3 · te falta explorar", 360, 74, "dim", 2.5, "bold"),
    T("4 a 7 · vas muy bien", 480, 74, "teal", 4.6, "bold"), T("8 a 10 · EXPERTO EN LEONIDA", 610, 92, "orange", 6.5)], 6.0, chapter="Tu puntaje"),
 S("¿Cuál te pareció la más rara? ¿Y encontraste algo que no está en la lista? Contámelo en los comentarios, y suscribite a Píxel Curioso.",
   [T("¿CUÁL ES LA MÁS RARA?", 260, 110, "teal", 0.1), pop("contámelo en los comentarios", 460, 2.0, 66), T("PIXEL CURIOSO · suscribite", 650, 68, "white", 6.0, "bold")], 6.0),
]
sc[0]["chapter"] = "Intro"
CLIPS = ["h463.mp4", "h742.mp4", "h806.mp4", "h275.mp4", "h521.mp4", "h502.mp4", "h555.mp4", "h175.mp4", "h396.mp4", "h237.mp4", "h146.mp4", "h378.mp4", "h791.mp4", "h174.mp4", "h273.mp4", "h751.mp4", "h206.mp4", "h837.mp4", "h118.mp4", "h229.mp4", "h851.mp4", "h283.mp4", "h483.mp4", "h663.mp4", "h661.mp4", "h701.mp4", "h474.mp4", "h519.mp4", "h278.mp4", "h341.mp4", "h233.mp4", "h388.mp4", "h484.mp4", "h214.mp4", "h513.mp4", "h096.mp4", "h175.mp4", "h090.mp4", "h172.mp4", "h607.mp4", "h043.mp4", "h093.mp4", "h173.mp4", "h610.mp4"]
CLIPS = CLIPS[11:] + CLIPS[:11]
for i_, c_ in enumerate(sc): c_["clip"] = CLIPS[i_ % len(CLIPS)]
json.dump({"slug": "pixel_curioso_10_cosas_raras", "bg_tags": ["ciudad", "skyline", "playa", "agua"], "scenes": sc},
          open("specs/long9.json", "w"), ensure_ascii=False, indent=1)
print(len(sc), "escenas,", sum(len(s["say"].split()) for s in sc), "palabras")
