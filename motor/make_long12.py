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

# Fuentes (verificado 15/12, 2+ sitios por puesto): FandomWire (08/12), Netflix Junkie (23/11), Critical Hits (25/11), Omelete (24/11),
# GameGPU (26/11), Deník, Vice Times, GTA Scoop, GTA BOOM, Journal du Geek (08/12), Alcast, iGeeks, Dread Central.
# Sin spoilers de la historia: solo cosas del mundo abierto y eventos al azar.
sc = [
 S("Diez películas y series que Rockstar escondió en GTA 6. A ver cuántas reconocés. Y la número uno es la película más famosa que pasa en Miami.",
   [T("10 PELÍCULAS", 250, 160, "white", 0.0), T("ESCONDIDAS EN GTA 6", 430, 110, "orange", 0.0), T("¿cuántas reconocés?", 590, 84, "teal", 0.8, "bold"),
    pop("la #1: la más famosa de Miami", 800, 5.5, 60)], 6.0, chapter="Intro"),
 S("En cada una te doy una pista, y vos adivinás de qué película es. Anotá cuántas acertás.",
   [T("ADIVINÁ LA PELÍCULA", 330, 115, "teal", 0.1), T("anotá tu puntaje", 520, 80, "white", 1.4, "bold")], 4.5),
 # 10
 H("Puesto diez. Las alcantarillas.", 10, "LAS ALCANTARILLAS", "#10 Las alcantarillas"),
 Q("En una alcantarilla de Leonida hay cuatro tortugas y una rata, juntas. ¿De qué te suena?", 10, "4 TORTUGAS + 1 RATA", "en una alcantarilla"),
 D("Las Tortugas Ninja. Cuatro tortugas, y la rata, que es el maestro Splinter. Escondidas donde casi nadie mira.", 10, "LAS TORTUGAS NINJA", "y la rata es Splinter", "abajo de la ciudad"),
 # 9
 H("Puesto nueve. Las frutillas gigantes.", 9, "LAS FRUTILLAS GIGANTES", "#9 Las frutillas gigantes"),
 Q("Un granjero cultiva frutillas enormes con un químico raro. Y un día, alguien se transforma en un monstruo rojo. ¿Qué personaje es?", 9, "UN MONSTRUO ROJO", "por un químico"),
 D("Es una referencia al Hulk rojo, el de Marvel. El monstruo ataca a todos, pero lo podés calmar, y se va de un salto.", 9, "EL HULK ROJO", "de Marvel", "lo podés calmar", "orange"),
 # 8
 H("Puesto ocho. La casa de Halloween.", 8, "LA CASA DE HALLOWEEN", "#8 La casa de Halloween"),
 D("En la zona de Capri hay una casa decorada para Halloween todo el año: un esqueleto gigante en el techo, y tumbas en el jardín.", 8, "HALLOWEEN TODO EL AÑO", "esqueleto en el techo", "tumbas en el jardín"),
 Q("En la entrada hay una camioneta vieja, pintada con fantasmas, que dice: cazadores de fantasmas. ¿Qué película es?", 8, "UNA CAMIONETA", "pintada con fantasmas"),
 D("Los Cazafantasmas. Y lo mejor: la camioneta no tiene alarma ni rastreador. Te la podés llevar sin problema.", 8, "LOS CAZAFANTASMAS", "sin alarma ni rastreador", "te la podés llevar", "orange"),
 # 7
 H("Puesto siete. El granero.", 7, "EL GRANERO", "#7 El granero"),
 Q("En un granero rojo, en el campo, hay un auto clásico de los años sesenta, abandonado. ¿De quién es?", 7, "UN CLÁSICO DEL 69", "en un granero rojo"),
 D("Es el auto de John Wick. Lo sacás del granero, lo llevás al taller, lo pintás gris oscuro con dos rayas negras, y queda igual al de la película.", 7, "EL AUTO DE JOHN WICK", "gris oscuro + dos rayas", "igual al de la película"),
 # 6
 H("Puesto seis. El auto poseído.", 6, "EL AUTO POSEÍDO", "#6 El auto poseído"),
 Q("En el garaje de una granja hay un auto rojo con techo blanco, y los faros brillan en rojo. ¿Qué película de terror es?", 6, "ROJO, TECHO BLANCO", "y faros rojos"),
 D("Christine, el auto asesino de la novela de Stephen King. Y mirá la matrícula: se lee casi como poseído, en inglés.", 6, "CHRISTINE", "el auto asesino", "matrícula: P05 ESD", "orange"),
 # mitad
 S("Vamos por la mitad. ¿Cuántas llevás? Las que vienen son más fáciles de ver, pero más difíciles de encontrar.",
   [T("MITAD DEL CAMINO", 300, 120, "orange", 0.1), T("¿cuántas llevás?", 470, 84, at=1.8, font="bold")], 4.0),
 # 5
 H("Puesto cinco. El garaje de la isla.", 5, "EL GARAJE DE VESPUCCI", "#5 El garaje de Vespucci"),
 Q("En un garaje de una casa grande, en la isla de Vespucci, hay un auto deportivo verde de los noventa. ¿De qué película es?", 5, "UN DEPORTIVO VERDE", "de los años noventa"),
 D("De Rápido y furioso. Es el auto verde que manejaba Paul Walker en la primera película. Y muchos lo toman como un homenaje a él.", 5, "RÁPIDO Y FURIOSO", "el auto de Paul Walker", "un homenaje", "orange"),
 # 4
 H("Puesto cuatro. El departamento frente al agua.", 4, "FRENTE AL AGUA", "#4 El departamento"),
 Q("En la isla Washington hay un edificio frente al agua. En la azotea, alguien dejó cuerdas, cinta y jeringas. ¿De qué serie es?", 4, "CUERDAS, CINTA, JERINGAS", "en una azotea"),
 D("De Dexter, la serie que pasaba justamente en Miami. El edificio se parece a la casa del personaje, y cerca hay un bote igual al suyo.", 4, "DEXTER", "la serie que pasaba en Miami", "y hasta su bote"),
 # 3
 H("Puesto tres. El contenedor.", 3, "EL CONTENEDOR", "#3 El contenedor"),
 Q("Vas solo por una isla, te duermen con un dardo, y te despertás encerrado en un contenedor. En una pantalla, alguien te dice que te van a cazar. ¿Qué película es?", 3, "TE DESPERTÁS", "en un contenedor"),
 D("El juego del miedo. Pasa en la isla Hyde, al norte del mapa, y solo si andás sin compañía.", 3, "EL JUEGO DEL MIEDO", "isla Hyde, al norte", "solo si vas sin compañía", "orange"),
 # 2
 H("Puesto dos. El pasajero.", 2, "EL PASAJERO", "#2 El pasajero"),
 Q("Manejás por Váis Síti, y un hombre de traje, canoso y armado, se sube a tu auto. Te obliga a manejar rápido y a pasar en rojo. ¿Qué película es?", 2, "UN HOMBRE DE TRAJE", "se sube a tu auto"),
 D("Colateral, la de Tom Cruise como asesino a sueldo. Si tocás la radio o atendés el teléfono, se enoja. Y al final, lo podés seguir hasta su escondite.", 2, "COLATERAL", "no toques la radio", "y seguilo al final"),
 # bonus
 S("Antes del uno, una mención especial, que no suma puntos. Las luces en el cielo.", [T("EXTRA", 300, 220, "orange", 0.0), T("LUCES EN EL CIELO", 560, 92, "white", 0.6)], 4.5, chapter="Mención especial"),
 Q("De noche, en los caminos de campo, aparecen luces raras en el cielo. Y si las seguís, ganás un trofeo que se llama: la verdad está ahí afuera. ¿De qué serie es esa frase?", "EXTRA", "LUCES EN EL CIELO", "la verdad está ahí afuera"),
 D("De Los expedientes secretos X, la serie de los agentes que investigaban platillos voladores. Una frase que cualquier fan reconoce.", "EXTRA", "EXPEDIENTES X", "la serie de los extraterrestres", "una frase de culto", "orange"),
 # 1
 H("Y el puesto uno. La película más famosa de Miami.", 1, "LA MÁS FAMOSA DE MIAMI", "#1 La más famosa de Miami"),
 Q("Un motel en la playa de Váis Síti, un baño con una escena de crimen, y un arma que se llama pequeño amigo. ¿Ya sabés cuál es?", 1, "UN MOTEL EN LA PLAYA", "y un arma: pequeño amigo"),
 D("Scarface, la de Al Pacino. Hay que ir al motel entre las doce y la una del mediodía, cuando la puerta del segundo piso está cerrada.", 1, "SCARFACE", "en un motel de la playa", "entre las 12 y la 1", "orange"),
 D("Bajás, das la vuelta al edificio, mirás una escena, y cuando volvés, la puerta está abierta. Adentro está el baño de la escena más famosa de la película.", 1, "LA PUERTA SE ABRE", "y adentro está el baño", "de la escena más famosa"),
 D("Y hay más: en un muelle de la isla Waxman te espera un descapotable rojo como el de Tony Montana. Igual al de la película.", 1, "EL AUTO DE TONY", "descapotable rojo", "en la isla Waxman", "orange"),
 # cierre
 S("Terminamos. Si reconociste menos de cuatro, te falta cine. De cuatro a siete, vas bien. Y de ocho a diez, sos un cinéfilo de GTA 6.",
   [T("¿CUÁNTAS ACERTASTE?", 180, 100, at=0.1), T("0 a 3 · te falta cine", 360, 74, "dim", 2.5, "bold"),
    T("4 a 7 · vas bien", 480, 74, "teal", 4.5, "bold"), T("8 a 10 · CINÉFILO DE GTA 6", 610, 96, "orange", 6.5)], 6.0, chapter="Resultado"),
 S("Dejá tu puntaje en los comentarios, y contame qué película te gustaría encontrar en el juego. Suscribite a Píxel Curioso: todos los días hay datos nuevos de GTA.",
   [T("DEJÁ TU PUNTAJE", 260, 130, "teal", 0.1), pop("EN LOS COMENTARIOS", 460, 1.5, 70), T("PIXEL CURIOSO · suscribite", 650, 68, at=6.0, font="bold")], 6.0),
]
CLIPS = ["h463.mp4", "h742.mp4", "h806.mp4", "h275.mp4", "h521.mp4", "h502.mp4", "h555.mp4", "h175.mp4", "h396.mp4", "h237.mp4", "h146.mp4", "h378.mp4", "h791.mp4", "h174.mp4", "h273.mp4", "h751.mp4", "h206.mp4", "h837.mp4", "h118.mp4", "h229.mp4", "h851.mp4", "h283.mp4", "h483.mp4", "h663.mp4", "h661.mp4", "h701.mp4", "h474.mp4", "h519.mp4", "h278.mp4", "h341.mp4", "h233.mp4", "h388.mp4", "h484.mp4", "h214.mp4", "h513.mp4", "h096.mp4", "h090.mp4", "h172.mp4", "h607.mp4", "h043.mp4", "h093.mp4", "h173.mp4", "h610.mp4"]
CLIPS = CLIPS[17:] + CLIPS[:17]  # los 43 revisados el 9/12 (OCR + hoja de contacto), en otro orden
for i_, c_ in enumerate(sc): c_["clip"] = CLIPS[i_ % len(CLIPS)]
json.dump({"slug": "pixel_curioso_10_peliculas_escondidas", "bg_tags": ["ciudad", "playa", "noche", "agua"], "scenes": sc},
          open("../specs/long12.json", "w"), ensure_ascii=False, indent=1)
print(len(sc), "escenas,", sum(len(s["say"].split()) for s in sc), "palabras")
