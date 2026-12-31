import json
def T(t, y, size=80, color="white", at=0.2, font="black"):
    return {"type": "text", "t": t, "y": y, "size": size, "color": color, "at": at, "font": font}
def tag(t): return {"type": "tag", "t": t, "at": 0.1}
def pop(t, y=700, at=1.0, size=60): return {"type": "pop", "t": t, "y": y, "at": at, "size": size}
def S(say, els, mn=5.0, **k): return {"say": say, "els": els, "min": mn, **k}
def D(say, n, big, small=None, p=None, col="teal", a2=1.4, a3=3.5):
    e = [tag(f"PUESTO {n}"), T(big, 280, 120, col, 0.1)]
    if small: e.append(T(small, 450, 70, "white", a2, "bold"))
    if p: e.append(pop(p, 640, a3, 62))
    return S(say, e, 5.0)
def H(say, n, titulo, cap):
    return S(say, [T(f"#{n}", 300, 260, "orange", 0.0), T(titulo, 560, 92, "white", 0.6)], 4.5, chapter=cap)
OPS = ["A · VIDA", "B · AGUANTE", "C · CONCENTRACIÓN"]
def Q3(say, n, l1, opts=OPS):
    return S(say, [tag(f"PUESTO {n}"), T(l1, 280, 90, "orange", 0.1)] + [T(o, 420 + 110 * i, 70, "white", 1.0 + .5 * i, "bold") for i, o in enumerate(opts)], 4.0, cd=True, cd_y=820)

# Ranking "¿qué te sube?": 7 secretos que suben para siempre la vida, el aguante o la concentración (búsqueda común: "mejoras permanentes GTA 6").
# Fuentes leídas el 31/12: GamesRadar (16/12), Push Square (09/12), GTABase, AlcastHQ (18/12). Ninguna da cuánto sube cada uno → se dice.
# 7 Campos de tiro: oro en todos los recorridos de los 2 campos → concentración (GamesRadar, GTABase).
# 6 Frutilla mutante: granja McKittrick, fumigar los cultivos, llevar la camioneta con químicos, comer la primera frutilla → aguante; cap. 2 (las 4).
# 5 Base de radar abandonada (Mill Station): guardias, sustancia experimental junto a un sillón grande, caja fuerte → vida (GamesRadar, Push Square, Alcast).
# 4 Contenedor del lago Tallaloko (norte de Millport): comés un paquete con signos de pregunta → carrera de obstáculos rarísima → aguante (las 4). Color del contenedor no coincide → no se dice.
# 3 Satanás: garaje con luz roja en Port Gellhorn, de noche (hora no coincide), solo (GTABase, Alcast), aceptás la invitación y peleás contra el diablo → vida; premio escopeta (GR, GTB, ALC); cap. 2.
# 2 El baño (The Final Flush): cartel en un baño de Corsair Key (GR, GTB, ALC), lo escaneás con la app del celular, respondés TRUTH, un doctor raro, una cámara → aguante (las 4). Desde el cap. 1 (GTB, ALC).
# 1 Ovni: auto abandonado con las luces titilando en un camino de tierra cerca de Port Gellhorn, de noche, desde el cap. 2 → vida, aguante y concentración (las 4). Ya contado en Shorts 19/12 y 28/12; acá solo como el único que sube las tres.
# Sin usar a propósito: lavado de cerebro / búnker de Russo (Short 24/12), concurso de iguanas (tiro a animales).
sc = [
 S("Siete secretos de GTA 6 que te hacen más fuerte para siempre. Uno es pelear contra el diablo. Y el número uno es el único que te sube todo de una.",
   [T("7 SECRETOS", 250, 170, "white", 0.0), T("que te hacen más fuerte", 420, 92, "orange", 0.0), pop("pelear contra el diablo", 610, 3.4, 64), pop("el #1 te sube TODO", 760, 6.0, 60)], 6.0, chapter="Intro"),
 S("En GTA 6 tenés tres barras: la vida, el aguante para correr y nadar, y la concentración para apuntar en cámara lenta.",
   [T("3 BARRAS", 260, 140, "teal", 0.1), T("VIDA", 440, 90, "white", 1.2), T("AGUANTE", 560, 90, "white", 2.4), T("CONCENTRACIÓN", 680, 90, "white", 4.0)], 5.0),
 S("Y quedate hasta el final, porque el número uno es el secreto más famoso de todo el juego.",
   [T("HASTA EL FINAL", 300, 120, "orange", 0.1), pop("el #1 es el más famoso", 520, 2.0, 64)], 4.0),
 S("En cada puesto te cuento el secreto, y vos adiviná qué barra te sube. Tenés tres segundos. Contá cuántas acertás.",
   [T("¿QUÉ TE SUBE?", 300, 130, "orange", 0.1), T("tenés 3 segundos", 470, 84, "white", 1.8, "bold"), pop("contá tus aciertos", 660, 4.2, 60)], 5.0),
 # 7
 H("Puesto siete. Los campos de tiro.", 7, "LOS CAMPOS DE TIRO", "#7 Los campos de tiro"),
 D("Hay dos campos de tiro con recorridos de práctica. Si sacás medalla de oro en todos los recorridos, el juego te da un premio que se queda para siempre.", 7, "MEDALLA DE ORO", "en todos los recorridos", "premio para siempre", "teal"),
 Q3("Pensalo: es un campo de tiro. ¿Qué barra te sube?", 7, "¿QUÉ TE SUBE?"),
 D("La concentración. La que usás para apuntar mejor, con todo en cámara lenta. Tiene lógica: practicás puntería, mejorás la puntería.", 7, "CONCENTRACIÓN", "para apuntar mejor", None, "orange"),
 S("Ojo: son dos campos de tiro distintos, y cada uno cuenta por separado. O sea, si querés todo, tenés que ganar en los dos.",
   [T("SON DOS", 300, 140, "teal", 0.1), T("cada uno cuenta aparte", 470, 80, "white", 1.6, "bold"), pop("ganá en los dos", 660, 4.0, 60)], 5.0),
 # 6
 H("Puesto seis. La frutilla.", 6, "LA FRUTILLA", "#6 La frutilla"),
 D("En la granja McKittrick, un granjero te pide ayuda. Primero fumigás sus cultivos desde una avioneta. Después le llevás una camioneta llena de químicos.", 6, "LA GRANJA McKITTRICK", "fumigás desde una avioneta", "una camioneta con químicos", "teal"),
 Q3("Al final, te convida la primera frutilla de la cosecha. Te la comés. ¿Qué te sube?", 6, "TE COMÉS UNA FRUTILLA"),
 D("El aguante. Corrés y nadás más tiempo sin cansarte. Así que en GTA 6, comer una frutilla con químicos es buena idea. En la vida real, no lo intentes. Este se abre desde el capítulo dos.", 6, "AGUANTE", "correr y nadar más", "desde el capítulo 2", "orange"),
 # 5
 H("Puesto cinco. La base abandonada.", 5, "LA BASE ABANDONADA", "#5 La base abandonada"),
 D("En una vieja base de radar, rodeada de rejas, hay guardias armados. Si los pasás y entrás, encontrás un laboratorio escondido.", 5, "UNA BASE DE RADAR", "con guardias armados", "un laboratorio escondido", "teal"),
 Q3("Adentro, al lado de un sillón enorme, hay una sustancia experimental. La usás. ¿Qué te sube?", 5, "SUSTANCIA EXPERIMENTAL"),
 D("La vida. Tu barra de salud queda más larga para siempre. Y antes de irte, abrí la caja fuerte que está ahí mismo.", 5, "VIDA", "más larga para siempre", "abrí la caja fuerte", "orange"),
 S("Un dato antes de seguir: ninguna guía dice cuánto sube exactamente cada barra. Lo que sí está claro es que no se pierde nunca.",
   [T("¿CUÁNTO SUBE?", 300, 120, "teal", 0.1), T("nadie lo sabe exacto", 470, 80, "white", 1.8, "bold"), pop("pero no se pierde nunca", 660, 4.4, 60)], 5.0),
 S("Un consejo: los guardias disparan. Andá con la vida llena, y si podés, con un buen arma.",
   [T("UN CONSEJO", 300, 130, "orange", 0.1), T("los guardias disparan", 470, 80, "white", 1.4, "bold"), pop("andá con la vida llena", 660, 3.2, 60)], 4.5),
 # 4
 H("Puesto cuatro. El contenedor del lago.", 4, "EL CONTENEDOR", "#4 El contenedor"),
 D("A orillas del lago Tallaloko, al norte de Millport, hay un contenedor abierto. Adentro, un paquete misterioso, con signos de pregunta.", 4, "UN CONTENEDOR", "en el lago Tallaloko", "un paquete con «???»", "teal"),
 Q3("Te lo comés, y todo se vuelve una carrera de obstáculos rarísima. Si llegás al final, ¿qué te sube?", 4, "UNA CARRERA RARÍSIMA"),
 D("El aguante, otra vez. Y es uno de los más fáciles: no hay que pelear con nadie, solo llegar al final sin perderte.", 4, "AGUANTE", "uno de los más fáciles", "sin pelear con nadie", "orange"),
 S("Vamos por la mitad. ¿Cuántas llevás? Si acertaste las cuatro, vas muy bien. Pero ahora vienen los tres más raros.",
   [T("MITAD DEL CAMINO", 300, 120, "orange", 0.1), T("¿cuántas llevás?", 470, 84, at=1.8, font="bold"), pop("ahora, los más raros", 660, 3.8, 60)], 4.5),
 # 3
 H("Puesto tres. El garaje rojo.", 3, "EL GARAJE ROJO", "#3 El garaje rojo"),
 D("En Port Gellhorn, de noche, hay un garaje abierto con una luz roja adentro. Tenés que ir solo, sin tu pareja.", 3, "UNA LUZ ROJA", "de noche, en Port Gellhorn", "tenés que ir solo", "teal"),
 D("Te invitan a pasar. Aceptás. Y de repente estás peleando contra el mismísimo diablo.", 3, "CONTRA EL DIABLO", "sí: el diablo", None, "orange"),
 Q3("Si le ganás, te llevás una escopeta, y algo más. ¿Qué barra te sube?", 3, "SI LE GANÁS AL DIABLO"),
 D("La vida. Así que en GTA 6, para tener más salud, hay que ganarle al diablo. Y este también se abre desde el capítulo dos.", 3, "VIDA", "y una escopeta", "desde el capítulo 2", "teal"),
 S("Antes del podio: la mayoría de estos secretos se abren en los primeros capítulos. O sea, podés hacerte más fuerte antes de las misiones difíciles.",
   [T("ANTES DEL PODIO", 300, 120, "teal", 0.1), T("los primeros capítulos", 470, 80, "white", 2.0, "bold"), pop("antes de lo difícil", 660, 5.0, 60)], 5.0),
 # 2
 H("Puesto dos. El baño.", 2, "EL BAÑO", "#2 El baño"),
 D("En un baño público de Corsair Key hay un cartel raro en la pared. Lo escaneás con la aplicación del celular, y te piden que respondas una palabra.", 2, "UN CARTEL RARO", "en un baño de Corsair Key", "escanealo con el celular", "teal"),
 D("Respondés, y aparece un doctor muy extraño, que te termina metiendo en una cámara secreta.", 2, "UN DOCTOR EXTRAÑO", "y una cámara secreta", None, "orange"),
 Q3("Salís de la cámara distinto. ¿Qué te sube?", 2, "¿QUÉ TE SUBE?"),
 D("El aguante. Y lo mejor: este se puede hacer desde el capítulo uno, casi apenas empezás el juego.", 2, "AGUANTE", "desde el capítulo 1", "casi apenas empezás", "teal"),
 S("Si llegaste hasta acá con seis de seis, sos un experto en GTA 6. Pero el último es el más famoso de todos.",
   [T("¿SEIS DE SEIS?", 300, 130, "teal", 0.1), T("sos un experto", 470, 84, "white", 1.8, "bold"), pop("falta el más famoso", 660, 4.4, 60)], 5.0),
 # 1
 H("Y el puesto uno. El único que te sube todo.", 1, "EL QUE SUBE TODO", "#1 El que sube todo"),
 D("De noche, en un camino de tierra cerca de Port Gellhorn, hay un auto abandonado, con las luces titilando. Si te acercás, empieza el secreto más famoso de GTA 6.", 1, "UN AUTO ABANDONADO", "de noche, luces titilando", "el secreto más famoso", "orange"),
 Q3("Te secuestra un ovni. Y si terminás toda la historia, ¿qué te sube?", 1, "TE SECUESTRA UN OVNI", ["A · solo VIDA", "B · solo AGUANTE", "C · LAS TRES"]),
 D("Las tres. Vida, aguante y concentración, de una sola vez. Es el único secreto que te sube todo. Se abre desde el capítulo dos.", 1, "¡LAS TRES!", "vida, aguante y concentración", "desde el capítulo 2", "teal"),
 S("Hacerlo entero es largo: hay un sueño, un código que cambia en cada partida, y un búnker escondido. Pero es el que más te da de todos.",
   [T("ES LARGO", 300, 130, "orange", 0.1), T("un sueño · un código · un búnker", 470, 70, "white", 1.6, "bold"), pop("el que más te da", 660, 5.0, 60)], 5.0),
 # cierre
 S("Ahora, decime la verdad: ¿cuántas de las siete adivinaste? Y si encontraste otro secreto que te haga más fuerte, contámelo.",
   [T("¿CUÁNTAS ADIVINASTE?", 220, 110, "orange", at=0.1), T("de 0 a 7", 380, 96, "white", 2.0), pop("comentalo", 600, 4.5, 66)], 6.0, chapter="La pregunta final"),
 S("Dejalo en los comentarios. Suscribite a Píxel Curioso: todos los días hay secretos nuevos de GTA.",
   [T("DEJÁ TU RESPUESTA", 260, 120, "teal", 0.1), pop("EN LOS COMENTARIOS", 460, 1.5, 70), T("PIXEL CURIOSO · suscribite", 650, 68, at=4.0, font="bold")], 6.0),
]
CLIPS = ["h463.mp4", "h742.mp4", "h806.mp4", "h275.mp4", "h521.mp4", "h502.mp4", "h555.mp4", "h175.mp4", "h396.mp4", "h237.mp4", "h146.mp4", "h378.mp4", "h791.mp4", "h174.mp4", "h273.mp4", "h751.mp4", "h206.mp4", "h837.mp4", "h118.mp4", "h229.mp4", "h851.mp4", "h283.mp4", "h483.mp4", "h663.mp4", "h661.mp4", "h701.mp4", "h474.mp4", "h519.mp4", "h278.mp4", "h341.mp4", "h233.mp4", "h388.mp4", "h484.mp4", "h214.mp4", "h513.mp4", "h096.mp4", "h090.mp4", "h172.mp4", "h607.mp4", "h043.mp4", "h093.mp4", "h173.mp4", "h610.mp4"]
CLIPS = CLIPS[22:] + CLIPS[:22]  # otro orden que los días anteriores
for i_, c_ in enumerate(sc): c_["clip"] = CLIPS[i_ % len(CLIPS)]
json.dump({"slug": "pixel_curioso_7_secretos_mas_fuerte", "bg_tags": ["ciudad", "playa", "noche", "atardecer"], "scenes": sc},
          open("../specs/long19.json", "w"), ensure_ascii=False, indent=1)
json.dump({"bg_tags": ["noche", "ciudad", "playa"],
 "A": {"lines": [["MÁS VIDA", 230, "orange"], ["PARA SIEMPRE", 150, "white"]], "pills": [], "bottom": ["7 secretos de GTA 6", 96, "teal"]},
 "B": {"lines": [["¿EL DIABLO?", 220, "pink"], ["te da más vida", 120, "white"]], "pills": [], "bottom": ["en GTA 6", 110, "orange"]},
 "C": {"lines": [["VIDA AL MÁXIMO", 170, "teal"]], "pills": [["7", "orange"]], "bottom": ["¿los conocés?", 110, "white"]}},
 open("../specs/long19_mini.json", "w"), ensure_ascii=False, indent=1)
print(len(sc), "escenas,", sum(len(s["say"].split()) for s in sc), "palabras")
