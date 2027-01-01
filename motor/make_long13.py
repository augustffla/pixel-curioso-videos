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

# Fuentes (verificado 17/12, 2+ sitios por puesto): GTAbase (RDR2), FandomWire (RDR y GTA viejos), Kotaku, KeenGamer (11 guiños),
# Gfinity, SVG, EGW News, The Loadout. Sin spoilers de la historia: solo cosas del mundo abierto. Se dejaron afuera: Niko (spoiler, 1 fuente),
# portal de Vice City y Pie Grande (ya usados en el largo del 9/12), postal de Liberty City (Short del 12/12), película de Michael (1 fuente con detalle).
OP = "¿GTA 5, RED DEAD O VICE CITY?"
def Q2(say, n, l1): return Q(say, n, l1, OP)
sc = [
 S("Diez cosas de otros juegos de Rockstar que están escondidas en GTA 6. A ver cuántas reconocés. Y la número uno está en la casa de Jason, y casi nadie la vio.",
   [T("10 GUIÑOS ESCONDIDOS", 250, 140, "white", 0.0), T("EN GTA 6", 420, 130, "orange", 0.0), T("¿de qué juego es?", 580, 84, "teal", 0.8, "bold"),
    pop("la #1: en la casa de Jason", 790, 6.0, 60)], 6.0, chapter="Intro"),
 S("En cada puesto te doy una pista, y vos adivinás de qué juego viene: GTA 5, Red Dead, o el Váis Síti viejo. Anotá cuántas acertás.",
   [T("ADIVINÁ EL JUEGO", 300, 120, "teal", 0.1), T("GTA 5 · RED DEAD · VICE CITY", 470, 74, "white", 1.4, "bold"), pop("anotá tu puntaje", 660, 4.5, 60)], 5.0),
 # 10
 H("Puesto diez. Las patentes.", 10, "LAS PATENTES", "#10 Las patentes"),
 Q2("Mirá las patentes de los autos que pasan por la calle. Algunas dicen: Nuevo Austin. ¿De qué juego es ese lugar?", 10, "PATENTES: NEW AUSTIN"),
 D("De Red Dead. Nuevo Austin es la región del desierto del primer Red Dead Redemption, la del Lejano Oeste. Y ahora aparece en autos al azar.", 10, "RED DEAD", "New Austin: el desierto", "en autos al azar"),
 # 9
 H("Puesto nueve. El hotel rosa.", 9, "EL HOTEL ROSA", "#9 El hotel rosa"),
 Q2("En la playa de Váis Síti hay un hotel con un cartel de neón rosa que se llama Ocean View. ¿De qué juego es?", 9, "OCEAN VIEW, NEÓN ROSA"),
 D("Del Váis Síti viejo, el de dos mil dos. Era el primer escondite de Tommy Vercetti, el protagonista. Veinticuatro años después, sigue ahí.", 9, "VICE CITY (2002)", "el primer escondite", "de Tommy Vercetti", "orange"),
 # 8
 H("Puesto ocho. La venta de garaje.", 8, "LA VENTA DE GARAJE", "#8 La venta de garaje"),
 Q2("En una venta de garaje en Port Gellhorn hay un sombrero de vaquero arriba de un estuche de guitarra. Sale treinta y cinco dólares. ¿De quién era?", 8, "SOMBRERO A 35 DÓLARES"),
 D("Es igual al sombrero de Arthur Morgan, el protagonista de Red Dead dos. Y lo podés comprar y usar.", 8, "EL DE ARTHUR MORGAN", "Red Dead 2", "lo podés comprar", "orange"),
 # 7
 H("Puesto siete. La fila del club.", 7, "LA FILA DEL CLUB", "#7 La fila del club"),
 Q2("Trabajando de seguridad en un club de Váis Síti, en la fila aparece un pibe que se hace el famoso. Si lo dejás pasar y le hablás, nombra a su papá. ¿Quién es?", 7, "EL PIBE DE LA FILA"),
 D("Es Jimmy, el hijo de Michael, de GTA 5. Ahora es influencer y se hace el millonario. Y vos decidís si entra o no. Y ojo, que no es lo único de GTA 5 que vas a ver hoy.", 7, "JIMMY DE GTA 5", "el hijo de Michael", "vos decidís si entra"),
 # mitad
 S("Vamos por la mitad. ¿Cuántas llevás? Las que vienen están todavía más escondidas.",
   [T("MITAD DEL CAMINO", 300, 120, "orange", 0.1), T("¿cuántas llevás?", 470, 84, at=1.8, font="bold")], 4.0),
 # 6
 H("Puesto seis. Los billetes.", 6, "LOS BILLETES", "#6 Los billetes"),
 Q2("Mirá bien los billetes del juego. Los presidentes que aparecen no existen en la vida real. ¿De qué juego vienen?", 6, "LOS PRESIDENTES"),
 D("De Red Dead dos. Son presidentes que se nombran en ese juego, como Thaddeus Waxman. O sea: la plata de GTA 6 tiene caras del Lejano Oeste.", 6, "RED DEAD 2", "presidentes del Oeste", "en la plata de GTA 6", "orange"),
 # 5
 H("Puesto cinco. El minigolf.", 5, "EL MINIGOLF", "#5 El minigolf"),
 Q2("En un minigolf con temática del Oeste anda suelto un chihuahua. Y arriba lleva un muñequito de vaquero, con revólver. ¿Quién es el muñeco?", 5, "UN CHIHUAHUA CON JINETE"),
 D("Arthur Morgan, otra vez. Si acariciás al perro, se anota en tu colección. Rockstar no se cansa de homenajearlo.", 5, "ARTHUR MORGAN", "en miniatura", "acaricialo y se anota"),
 S("Ojo, que las tres que siguen son las más difíciles. Si acertás dos de tres, estás entre los que más saben de Rockstar.",
   [T("LAS MÁS DIFÍCILES", 300, 120, "orange", 0.1), T("¿acertás 2 de 3?", 470, 84, at=2.0, font="bold")], 4.5),
 # 4
 H("Puesto cuatro. El cuadro del garaje.", 4, "EL CUADRO DEL GARAJE", "#4 El cuadro del garaje"),
 Q2("En un garaje de las islas Rialto hay un cuadro de un dios azteca, con una máscara de piedra verde. ¿De qué juego es?", 4, "UNA MÁSCARA VERDE"),
 D("De Red Dead, pero de la expansión de zombis. En esa historia, la máscara de jade era la que causaba la plaga. Y ahora está colgada en Leonida.", 4, "RED DEAD: ZOMBIS", "la máscara de jade", "la que causó la plaga", "orange"),
 # 3
 H("Puesto tres. El libro de la marina.", 3, "EL LIBRO", "#3 El libro de la marina"),
 Q2("En la oficina de una marina, en los cayos, hay un libro que cuenta cómo murió un pistolero llamado Flaco Hernández. ¿De qué juego es?", 3, "UN LIBRO DE PISTOLEROS"),
 D("De Red Dead dos: Flaco Hernández es uno de los forajidos que Arthur tiene que enfrentar. El libro nombra lugares de los dos Red Dead. Por eso muchos creen que es el mismo universo.", 3, "RED DEAD 2", "Flaco Hernández", "¿el mismo universo?"),
 # 2
 H("Puesto dos. El podcast.", 2, "EL PODCAST", "#2 El podcast"),
 Q2("En la radio del auto hay un podcast de crímenes. Entrevistan a un viejo conocido, que habla de sus amigos Michael, Franklin y Trevor, y de los bancos que robaron. ¿De qué juego son?", 2, "MICHAEL, FRANKLIN, TREVOR"),
 D("De GTA 5, obvio. El entrevistado es Wade, el amigo medio perdido de Trevor. Y en pleno GTA 6, se escuchan los nombres de los tres protagonistas.", 2, "GTA 5", "lo cuenta Wade", "los tres protagonistas", "orange"),
 S("Antes del uno, un dato: hay tantas cosas de Red Dead escondidas, que muchos jugadores creen que GTA 6 pasa en el mismo mundo, más de cien años después. Rockstar nunca lo confirmó, así que por ahora es solo una teoría.",
   [T("¿EL MISMO MUNDO?", 300, 120, "teal", 0.1), T("Red Dead → GTA 6", 470, 84, "white", 2.0, "bold"), pop("solo una teoría", 660, 7.0, 60)], 5.0),
 # 1
 H("Y el puesto uno. La casa de Jason.", 1, "LA CASA DE JASON", "#1 La casa de Jason"),
 Q2("Al lado de la casa de Jason, en los cayos, hay un barco viejo, oxidado. Te subís, mirás el GPS del tablero, y aparece el mapa de otra ciudad. ¿Cuál?", 1, "UN BARCO OXIDADO"),
 D("Los Santos, la ciudad de GTA 5. Y los jugadores dicen que es el barco de Michael, el que su hijo vendió en una de las primeras misiones.", 1, "LOS SANTOS", "el GPS de GTA 5", "¿el barco de Michael?", "orange"),
 D("O sea, el barco cruzó medio país y terminó en el patio de Jason. Una conexión directa entre los dos juegos, escondida a la vista de todos.", 1, "DE LOS SANTOS", "al patio de Jason", "a la vista de todos"),
 # cierre
 S("Terminamos. Si reconociste menos de cuatro, te falta jugar. De cuatro a siete, vas bien. Y de ocho a diez, sos un experto de Rockstar.",
   [T("¿CUÁNTAS ACERTASTE?", 180, 100, at=0.1), T("0 a 3 · te falta jugar", 360, 74, "dim", 2.5, "bold"),
    T("4 a 7 · vas bien", 480, 74, "teal", 4.5, "bold"), T("8 a 10 · EXPERTO DE ROCKSTAR", 610, 96, "orange", 6.5)], 6.0, chapter="Resultado"),
 S("Dejá tu puntaje en los comentarios, y contame qué personaje de otro GTA te gustaría ver en el juego. Suscribite a Píxel Curioso: todos los días hay datos nuevos de GTA.",
   [T("DEJÁ TU PUNTAJE", 260, 130, "teal", 0.1), pop("EN LOS COMENTARIOS", 460, 1.5, 70), T("PIXEL CURIOSO · suscribite", 650, 68, at=6.0, font="bold")], 6.0),
]
CLIPS = ["h463.mp4", "h742.mp4", "h806.mp4", "h275.mp4", "h521.mp4", "h502.mp4", "h555.mp4", "h175.mp4", "h396.mp4", "h237.mp4", "h146.mp4", "h378.mp4", "h791.mp4", "h174.mp4", "h273.mp4", "h751.mp4", "h206.mp4", "h837.mp4", "h118.mp4", "h229.mp4", "h851.mp4", "h283.mp4", "h483.mp4", "h663.mp4", "h661.mp4", "h701.mp4", "h474.mp4", "h519.mp4", "h278.mp4", "h341.mp4", "h233.mp4", "h388.mp4", "h484.mp4", "h214.mp4", "h513.mp4", "h096.mp4", "h090.mp4", "h172.mp4", "h607.mp4", "h043.mp4", "h093.mp4", "h173.mp4", "h610.mp4"]
CLIPS = CLIPS[29:] + CLIPS[:29]  # los 43 revisados el 9/12, en otro orden
for i_, c_ in enumerate(sc): c_["clip"] = CLIPS[i_ % len(CLIPS)]
json.dump({"slug": "pixel_curioso_10_guinos_rockstar", "bg_tags": ["ciudad", "playa", "noche", "agua"], "scenes": sc},
          open("../specs/long13.json", "w"), ensure_ascii=False, indent=1)
print(len(sc), "escenas,", sum(len(s["say"].split()) for s in sc), "palabras")
