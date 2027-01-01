import json
def T(t, y, size=80, color="white", at=0.2, font="black"):
    return {"type": "text", "t": t, "y": y, "size": size, "color": color, "at": at, "font": font}
def tag(t): return {"type": "tag", "t": t, "at": 0.1}
def pop(t, y=700, at=1.0, size=60): return {"type": "pop", "t": t, "y": y, "at": at, "size": size}
def S(say, els, mn=5.0, **k): return {"say": say, "els": els, "min": mn, **k}
OP = "¿SERIE, PELI O JUEGO?"
def Q(say, n, l1):  # pregunta con cuenta 3-2-1
    return S(say, [tag(f"PUESTO {n}"), T(l1, 300, 92, "orange", 0.1), T(OP, 460, 74, "white", 1.0, "bold")], 4.0, cd=True)
def D(say, n, big, small=None, p=None, col="teal", a2=1.4, a3=3.5):
    e = [tag(f"PUESTO {n}"), T(big, 280, 104, col, 0.1)]
    if small: e.append(T(small, 450, 70, "white", a2, "bold"))
    if p: e.append(pop(p, 640, a3, 62))
    return S(say, e, 5.0)
def H(say, n, titulo, cap):
    return S(say, [T(f"#{n}", 300, 260, "orange", 0.0), T(titulo, 560, 92, "white", 0.6)], 4.5, chapter=cap)

# Ranking "¿de qué es?" con 10 referencias a series, películas y juegos que NO son de Rockstar (el ranking es el largo que más
# retiene; el título con nombres famosos fue el que más clics tuvo: "Arthur Morgan, Michael y Tommy" 59 vistas).
# Cada puesto en 2+ fuentes (leídas el 22/12):
# 10 RX-MEN: cómic en la revistería del 24/7 de Key Lento, villano Doctor Placebo, cuenta para la colección (xboxplay, Fiction Horizon, Critical Hits).
# 9 Bob Esponja: parada de bus con forma de ananá en Cicada Avenue, cerca de Bluegrass, entrás y te sentás (Dexerto FR, Mythras).
# 8 Jurassic Park: Vapid Montagne XL verde/amarilla, techo rojo, 2 focos, patente RAWWRR, patio de una casa en Millport (GTABase, NoobFeed, Vandal).
# 7 Liberen a Willy: misión de Rosebud (Dodos Rising), oceanario de Catalan Key, orca en un camión hasta el agua, sin recompensa (PowerPyx, GTA BOOM, The Tab).
# 6 The Last of Us: caja "We Came Together I, II & III Remasters of the Remakes" en Game Horde, Port Gellhorn (TheGamer, FandomWire, games.gg, NoobFeed).
# 5 The Last of Us: hongos gigantes de metal en el norte de Lummox con un escondite y una guitarra (games.gg, Insider Gaming).
# 4 Cementerio de animales: gato negro en Grayson que desaparece en humo azul, cementerio, vela, el gato Gomez revive, tatuaje de ciervo zombi (Gfinity, KeenGamer).
# 3 Stranger Things: cueva en un cañón al noreste de Port Gellhorn, bici abandonada, rayas en la pared contando días, grieta con luz blanca y azul (Gfinity, games.gg, GamePro).
# 2 Silent Hill: hotel Marbelle (Crosstown), entrás por atrás, puerta que se cierra, luces que se apagan, símbolos rojos, niebla en el techo, reloj en la caja fuerte; Rockstar no nombra Silent Hill (KeenGamer, GTA BOOM, NoobFeed).
# 1 Breaking Bad: caja de pizza en el techo de una casa verde de un piso en Ambrosia + casa con carpa de fumigación en Capri (NoobFeed, The Click, Playnews).
# Sin cifras de plata (las fuentes no coinciden). Sin los ya usados: Tortugas Ninja, Cazafantasmas, John Wick, Dexter, Scarface, It, Mario, Expedientes X.
sc = [
 S("Diez series, películas y juegos que no son de Rockstar, y que están escondidos en GTA 6. A ver cuántos reconocés. Y el número uno es una de las escenas más famosas de la tele, y está arriba de un techo.",
   [T("10 SERIES Y JUEGOS", 250, 140, "white", 0.0), T("ESCONDIDOS EN GTA 6", 420, 120, "orange", 0.0), T("¿de qué es?", 580, 84, "teal", 0.8, "bold"),
    pop("la #1: arriba de un techo", 790, 7.0, 60)], 6.0, chapter="Intro"),
 S("En cada puesto te doy una pista, y vos adivinás de qué serie, película o juego viene. Anotá cuántos acertás, y al final te digo tu nivel.",
   [T("ADIVINÁ DE QUÉ ES", 300, 120, "teal", 0.1), T("SERIE · PELI · JUEGO", 470, 80, "white", 1.4, "bold"), pop("anotá tu puntaje", 660, 4.5, 60)], 5.0),
 # 10
 H("Puesto diez. La revistería.", 10, "LA REVISTERÍA", "#10 La revistería"),
 Q("En un almacén de Key Lento, en el estante de las revistas, hay un cómic de un grupo de superhéroes. Y el villano se llama Doctor Placebo. ¿A quiénes copian?", 10, "DOCTOR PLACEBO"),
 D("A los X-Men. El nombre del cómic es un chiste de farmacia, como las recetas del médico. Lo podés leer, y cuenta para tu colección de revistas.", 10, "LOS X-MEN", "el cómic: RX-MEN", "cuenta para tu colección"),
 # 9
 H("Puesto nueve. La parada del bus.", 9, "LA PARADA DEL BUS", "#9 La parada del bus"),
 Q("Cerca de Bluegrass, al costado de una calle, hay una parada de bus con forma de ananá gigante. Amarilla, con hojas verdes y una ventana redonda. ¿De quién es esa casa?", 9, "UN ANANÁ GIGANTE"),
 D("De Bob Esponja. Es igual a su casa del fondo del mar. Podés entrar y sentarte en el banco a esperar el bus. No te da nada, pero la foto vale la pena.", 9, "BOB ESPONJA", "su casa de ananá", "entrás y te sentás", "orange"),
 # 8
 H("Puesto ocho. La camioneta del patio.", 8, "LA CAMIONETA", "#8 La camioneta del patio"),
 Q("En Millport, en el patio de una casa al lado de la ruta, hay una camioneta verde y amarilla, con el techo rojo y dos focos arriba. ¿De qué película es?", 8, "VERDE, AMARILLA Y ROJA"),
 D("De Jurassic Park. Es igual a las camionetas que recorrían el parque de los dinosaurios. Y la patente imita un rugido. Si te la llevás, es tuya.", 8, "JURASSIC PARK", "la camioneta del parque", "la patente: un rugido"),
 # 7
 H("Puesto siete. El oceanario.", 7, "EL OCEANARIO", "#7 El oceanario"),
 Q("En el oceanario de Váis Síti hay una protesta. Si ayudás a una chica del grupo, de noche entrás, subís una orca a un camión, y la llevás hasta el mar. ¿De qué película es?", 7, "UNA ORCA EN UN CAMIÓN"),
 D("De Liberen a Willy, la película de los noventa de la orca. Rockstar no la nombra, pero los jugadores la reconocieron enseguida. Y ojo: no te pagan nada. Lo hacés por la orca.", 7, "LIBEREN A WILLY", "la orca de los 90", "no te pagan nada", "orange"),
 # mitad
 S("Vamos por la mitad. ¿Cuántos llevás? Los que vienen están todavía más escondidos, y dos son del mismo juego.",
   [T("MITAD DEL CAMINO", 300, 120, "orange", 0.1), T("¿cuántos llevás?", 470, 84, at=1.8, font="bold"), pop("dos son del mismo juego", 660, 4.0, 60)], 4.5),
 # 6
 H("Puesto seis. La tienda de videojuegos.", 6, "LA TIENDA DE JUEGOS", "#6 La tienda de juegos"),
 Q("En una tienda de videojuegos de Port Gellhorn, en un estante, hay un juego que se llama We Came Together. Y abajo dice: remasters de los remakes. ¿De qué juego se burlan?", 6, "REMASTERS DE LOS REMAKES"),
 D("De The Last of Us, que tuvo un montón de versiones nuevas. Rockstar le hizo un chiste con la tapa, las letras y todo. No se puede jugar: es solo para mirar.", 6, "THE LAST OF US", "una burla en la tapa", "solo para mirar", "orange"),
 # 5
 H("Puesto cinco. Los hongos gigantes.", 5, "LOS HONGOS GIGANTES", "#5 Los hongos gigantes"),
 Q("En el norte, en medio del campo, hay unos hongos gigantes de metal. Subís a uno, y adentro hay un escondite con un colchón, una guitarra, y más hongos. ¿De qué es?", 5, "UN ESCONDITE EN UN HONGO"),
 D("Otra vez The Last of Us. Los hongos son la infección del juego, y la guitarra es un guiño a Joel. Sí: dos homenajes al mismo juego, en el mismo mapa.", 5, "THE LAST OF US", "otra vez", "la guitarra de Joel"),
 # 4
 H("Puesto cuatro. El gato negro.", 4, "EL GATO NEGRO", "#4 El gato negro"),
 Q("En el pueblo de Grayson aparece un gato negro que desaparece en humo azul. Lo seguís hasta un cementerio en el bosque, prendés una vela, y el gato vuelve a la vida. ¿De qué libro es?", 4, "UN GATO QUE REVIVE"),
 D("De Cementerio de animales, de Stephen King. El gato se llama Gomez, lo podés acariciar, y además te ganás un tatuaje de un ciervo zombi.", 4, "CEMENTERIO DE ANIMALES", "de Stephen King", "el gato se llama Gomez", "orange"),
 S("Ojo, que los tres que siguen son los más difíciles. Si acertás dos de tres, sabés más de series que la mayoría.",
   [T("LOS MÁS DIFÍCILES", 300, 120, "orange", 0.1), T("¿acertás 2 de 3?", 470, 84, at=2.0, font="bold")], 4.5),
 # 3
 H("Puesto tres. La cueva.", 3, "LA CUEVA", "#3 La cueva"),
 Q("En un cañón al noreste de Port Gellhorn hay una grieta en la roca. Entrás agachado, y adentro hay una bicicleta abandonada y rayitas en la pared, contando días. ¿De qué serie es?", 3, "RAYITAS EN LA PARED"),
 D("De Stranger Things. Los jugadores dicen que es igual a una cueva de la última temporada. Y en el piso hay una grieta con una luz blanca y azul que parpadea.", 3, "STRANGER THINGS", "la cueva de la serie", "una luz que parpadea"),
 # 2
 H("Puesto dos. El hotel abandonado.", 2, "EL HOTEL ABANDONADO", "#2 El hotel abandonado"),
 Q("En Váis Síti hay un hotel abandonado. Entrás por atrás, subís la escalera, y una puerta se cierra sola. Se apagan las luces, y aparecen símbolos rojos y susurros. ¿De qué juego de terror es?", 2, "SÍMBOLOS ROJOS"),
 D("De Silent Hill, o eso dicen los jugadores, porque Rockstar no lo nombra. Cuando salís al techo, está todo tapado de niebla. Y en la caja fuerte del hotel hay un reloj.", 2, "SILENT HILL", "niebla en el techo", "Rockstar no lo nombra", "orange"),
 S("Antes del uno, un dato: casi todas estas cosas están en el mundo abierto. No hace falta avanzar en la historia: las podés buscar desde el principio.",
   [T("SIN SPOILERS", 300, 120, "teal", 0.1), T("en el mundo abierto", 470, 84, "white", 2.0, "bold"), pop("buscalas desde el principio", 660, 5.5, 60)], 5.0),
 # 1
 H("Y el puesto uno. El techo.", 1, "EL TECHO", "#1 El techo"),
 Q("En Ambrosia, en una calle con casas, hay una casa verde de un piso. Mirás el techo, y arriba hay una caja de pizza. ¿De qué serie es?", 1, "UNA PIZZA EN EL TECHO"),
 D("De Breaking Bad. Es la escena en la que Walter White, enojado, tira una pizza entera arriba del techo de su casa. Una de las escenas más famosas de la tele.", 1, "BREAKING BAD", "la pizza de Walter White", "una escena famosa", "orange"),
 D("Y no es la única: en Capri hay una casa tapada con una carpa de fumigación verde y amarilla, igual a las de la última temporada de la serie.", 1, "Y HAY MÁS", "la casa fumigada", "en Capri"),
 # cierre
 S("Terminamos. Si reconociste menos de cuatro, te falta tele. De cuatro a siete, vas bien. Y de ocho a diez, sos un experto en series y juegos.",
   [T("¿CUÁNTOS ACERTASTE?", 180, 100, at=0.1), T("0 a 3 · te falta tele", 360, 74, "dim", 2.5, "bold"),
    T("4 a 7 · vas bien", 480, 74, "teal", 4.5, "bold"), T("8 a 10 · EXPERTO", 610, 96, "orange", 6.5)], 6.0, chapter="Resultado"),
 S("Dejá tu puntaje en los comentarios, y contame qué serie te gustaría encontrar en GTA 6. Suscribite a Píxel Curioso: todos los días hay datos nuevos de GTA.",
   [T("DEJÁ TU PUNTAJE", 260, 130, "teal", 0.1), pop("EN LOS COMENTARIOS", 460, 1.5, 70), T("PIXEL CURIOSO · suscribite", 650, 68, at=6.0, font="bold")], 6.0),
]
CLIPS = ["h463.mp4", "h742.mp4", "h806.mp4", "h275.mp4", "h521.mp4", "h502.mp4", "h555.mp4", "h175.mp4", "h396.mp4", "h237.mp4", "h146.mp4", "h378.mp4", "h791.mp4", "h174.mp4", "h273.mp4", "h751.mp4", "h206.mp4", "h837.mp4", "h118.mp4", "h229.mp4", "h851.mp4", "h283.mp4", "h483.mp4", "h663.mp4", "h661.mp4", "h701.mp4", "h474.mp4", "h519.mp4", "h278.mp4", "h341.mp4", "h233.mp4", "h388.mp4", "h484.mp4", "h214.mp4", "h513.mp4", "h096.mp4", "h090.mp4", "h172.mp4", "h607.mp4", "h043.mp4", "h093.mp4", "h173.mp4", "h610.mp4"]
CLIPS = CLIPS[7:] + CLIPS[:7]  # los 43 revisados el 9/12, en otro orden que el 18 y 21/12
for i_, c_ in enumerate(sc): c_["clip"] = CLIPS[i_ % len(CLIPS)]
json.dump({"slug": "pixel_curioso_10_series_escondidas", "bg_tags": ["ciudad", "playa", "noche", "agua"], "scenes": sc},
          open("../specs/long15.json", "w"), ensure_ascii=False, indent=1)
json.dump({"bg_tags": ["noche", "playa", "atardecer"],
 "A": {"lines": [["SERIES ESCONDIDAS", 150, "white"]], "pills": [["¿CUÁL ES?", "pink"]], "bottom": ["10 en GTA 6", 110, "orange"]},
 "B": {"lines": [["UNA PIZZA", 230, "orange"], ["EN EL TECHO", 150, "white"]], "pills": [], "bottom": ["¿de qué serie es?", 100, "teal"]},
 "C": {"lines": [["¿RECONOCÉS", 200, "pink"], ["LOS 10?", 200, "white"]], "pills": [], "bottom": ["series, pelis y juegos", 100, "teal"]}},
 open("../specs/long15_mini.json", "w"), ensure_ascii=False, indent=1)
print(len(sc), "escenas,", sum(len(s["say"].split()) for s in sc), "palabras")
