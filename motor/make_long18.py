import json
def T(t, y, size=80, color="white", at=0.2, font="black"):
    return {"type": "text", "t": t, "y": y, "size": size, "color": color, "at": at, "font": font}
def tag(t): return {"type": "tag", "t": t, "at": 0.1}
def pop(t, y=700, at=1.0, size=60): return {"type": "pop", "t": t, "y": y, "at": at, "size": size}
def S(say, els, mn=5.0, **k): return {"say": say, "els": els, "min": mn, **k}
OP = "¿DÓNDE ESTÁ LA CLAVE?"
def Q(say, n, l1, op=OP):  # pregunta con cuenta 3-2-1
    return S(say, [tag(f"PUESTO {n}"), T(l1, 300, 92, "orange", 0.1), T(op, 460, 74, "white", 1.0, "bold")], 4.0, cd=True)
def D(say, n, big, small=None, p=None, col="teal", a2=1.4, a3=3.5):
    e = [tag(f"PUESTO {n}"), T(big, 280, 120, col, 0.1)]
    if small: e.append(T(small, 450, 70, "white", a2, "bold"))
    if p: e.append(pop(p, 640, a3, 62))
    return S(say, e, 5.0)
def H(say, n, titulo, cap):
    return S(say, [T(f"#{n}", 300, 260, "orange", 0.0), T(titulo, 560, 92, "white", 0.6)], 4.5, chapter=cap)
def Q3(say, n, l1, opts):  # pregunta de opción múltiple con cuenta 3-2-1
    return S(say, [tag(f"PUESTO {n}"), T(l1, 280, 90, "orange", 0.1)] + [T(o, 420 + 110 * i, 70, "white", 1.0 + .5 * i, "bold") for i, o in enumerate(opts)], 4.0, cd=True, cd_y=820)

# Ranking "¿de qué es?": 9 referencias a películas, series y juegos famosos que NO son de Rockstar (título con nombres famosos = más clics).
# Sin los ya usados (grep en specs/ y make_long*.py el 29/12). Cada puesto en 2+ fuentes (leídas el 29/12). Rockstar no confirmó ninguno: son parodias con nombres cambiados.
# 9 Duro de matar: empresa de ductos de ventilación "McClane", con gorras McClane, cerca de Hamlet (KeenGamer 22/12, Beebom).
# 8 Final Fantasy VII: publicidad en la red social del juego de las zapatillas "Eris Strife" (Aerith + Cloud Strife); sin premio (KeenGamer, gtascoop).
# 7 Tiburón: trabajos de buceo de tesoros con tiburones cerca de Key Lento; trofeo "This Was No Boat Accident", frase de la película (vgtimes 09/12, KeenGamer).
# 6 Náufrago: lápida "Wilson 1999" con una pelota de vóley que podés agarrar y tirar, en un cementerio (games.gg 30/11, vicecitydb). Qué cementerio: no coinciden → no se dice.
# 5 Bonnie y Clyde: cabaña de la pareja de forajidos Martha y Lyle cerca de Moreau (Lummox), auto de escape en un garaje, armas únicas (KeenGamer, vgtimes, vicecitydb).
# 4 Looney Tunes: túnel pintado en una pared sólida al costado de una calle de Vice City; si entrás, chocás; sin premio (GameStar 26/11, KeenGamer, gtaculture). Barrio: no coinciden → "en Vice City".
# 3 Call of Duty: publicidad en la radio de "Righteous Slaughter", juego de guerra; chiste: una enfermedad hace que los soldados quieran armar un sindicato (Kotaku 21/11, vgtimes 22/11).
# 2 Barbie: casa rosa con flamencos al sur de Waning Sands; en el garaje, por la puerta del costado, Albany Devanity '59 rosa "Cotton Candy" con alarma y rastreador; registrarlo 21.750 (Gfinity 07/12, KeenGamer; GTA BOOM 18/12 lugar y costo).
# 1 Volver al futuro: Dinka Blista '85 plateado con patente FLX PWRD (condensador de flujo), en una mansión frente a la playa al lado de la fuente; se abre y se registra,
#   pero al registrarlo cambia la patente; NO hay DeLorean y el "truco del 1985" es mentira (games.gg 19/12, gtascoop, thebestmods 13/12). Barrio: no coinciden → no se dice.
OP = "¿DE QUÉ ES?"
sc = [
 S("Nueve películas y juegos famosos escondidos en GTA 6. Uno es la casa de Barbie. Y el número uno es el auto más famoso del cine. Pero no es el que pensás.",
   [T("9 FAMOSOS", 250, 170, "white", 0.0), T("escondidos en GTA 6", 420, 96, "orange", 0.0), pop("la casa de Barbie", 610, 3.2, 64), pop("el #1: el auto del cine", 760, 5.6, 60)], 6.0, chapter="Intro"),
 S("En cada puesto te doy una pista y tres segundos. Vos adiviná de qué película o juego es, y contá cuántas acertás.",
   [T("¿DE QUÉ ES?", 300, 130, "teal", 0.1), T("tenés 3 segundos", 470, 84, "white", 1.6, "bold"), pop("contá tus aciertos", 660, 4.0, 60)], 5.0),
 # 9
 H("Puesto nueve. Los ductos de ventilación.", 9, "LOS DUCTOS", "#9 Los ductos"),
 Q3("Cerca de Hamlet hay una empresa que limpia ductos de ventilación, y regala gorras con su nombre: McClane. ¿De qué película es?", 9, "EMPRESA McCLANE",
    ["A · Duro de matar", "B · Rambo", "C · Arma mortal"]),
 D("Duro de matar. John McClane es el policía que se pasa media película arrastrándose por los ductos de ventilación de un edificio. Rockstar le puso su nombre a una empresa que se dedica justo a eso.", 9, "DURO DE MATAR", "John McClane", "y los ductos del edificio"),
 # 8
 H("Puesto ocho. Las zapatillas.", 8, "LAS ZAPATILLAS", "#8 Las zapatillas"),
 Q3("En la red social del juego aparece la publicidad de unas zapatillas que se llaman Eris Strife. ¿De qué juego es?", 8, "ZAPATILLAS ERIS STRIFE",
    ["A · Final Fantasy", "B · Pokémon", "C · Zelda"]),
 D("Final Fantasy siete. Eris es por Aerith, y Strife es el apellido de Cloud, el protagonista. Son los dos personajes más famosos de ese juego, metidos en una marca de zapatillas.", 8, "FINAL FANTASY VII", "Aerith + Cloud Strife", "en una publicidad", "orange"),
 # 7
 H("Puesto siete. Los tiburones.", 7, "LOS TIBURONES", "#7 Los tiburones"),
 D("Cerca de Key Lento hay trabajos de buceo para buscar tesoros en el fondo del mar. Y mientras buscás, te rodean los tiburones.", 7, "BUCEO CON TIBURONES", "cerca de Key Lento", None, "teal"),
 Q3("Cuando los terminás, te dan un trofeo que se llama: esto no fue un accidente de barco. ¿De qué película es esa frase?", 7, "«NO FUE UN ACCIDENTE»",
    ["A · Titanic", "B · Tiburón", "C · Piratas del Caribe"]),
 D("Tiburón, la de mil novecientos setenta y cinco. Es lo que dice el científico cuando se da cuenta de que no fue un barco: fue un tiburón. Una frase de hace cincuenta años, como nombre de un trofeo.", 7, "TIBURÓN", "la de 1975", "la frase del científico", "orange"),
 # 6
 H("Puesto seis. La pelota.", 6, "LA PELOTA", "#6 La pelota"),
 Q3("En un cementerio hay una lápida que dice Wilson, mil novecientos noventa y nueve. Y al lado, una pelota de vóley. ¿De qué película es?", 6, "WILSON · 1999",
    ["A · Náufrago", "B · Forrest Gump", "C · Toy Story"]),
 D("Náufrago. Wilson es la pelota que se hace amiga de Tom Hanks en la isla. Y acá la podés agarrar y tirar. Lo único que le falta es la cara pintada.", 6, "NÁUFRAGO", "Wilson, la pelota", "la podés agarrar", "teal"),
 # 5
 H("Puesto cinco. La pareja de ladrones.", 5, "LOS LADRONES", "#5 La pareja"),
 D("Cerca de Moreau hay una cabaña escondida. Es de una pareja de ladrones, Martha y Lyle, que vivían escapando de la policía.", 5, "UNA CABAÑA", "Martha y Lyle", "escapaban de la policía", "teal"),
 Q3("Adentro hay armas únicas, y en un garaje, su auto para escapar. ¿A qué pareja famosa te hacen acordar?", 5, "¿QUÉ PAREJA ES?",
    ["A · Romeo y Julieta", "B · Bonnie y Clyde", "C · Mickey y Minnie"]),
 D("Bonnie y Clyde, la pareja de ladrones más famosa de la historia. Y tiene sentido: Jason y Lucía son justo eso, una pareja que roba junta. Esta cabaña es como un aviso de cómo puede terminar.", 5, "BONNIE Y CLYDE", "como Jason y Lucía", "armas únicas", "orange"),
 S("Vamos por la mitad. ¿Cuántas llevás? Si acertaste las cinco, sos de los que ven mucho cine. Pero las que vienen son las más famosas.",
   [T("MITAD DEL CAMINO", 300, 120, "orange", 0.1), T("¿cuántas llevás?", 470, 84, at=1.8, font="bold"), pop("ahora, las más famosas", 660, 3.6, 60)], 4.5),
 # 4
 H("Puesto cuatro. El túnel.", 4, "EL TÚNEL", "#4 El túnel"),
 Q3("En una calle de Váis Síti hay un túnel pintado en una pared. Si intentás entrar, te la das de frente. ¿De qué dibujo animado es?", 4, "UN TÚNEL PINTADO",
    ["A · Los Simpson", "B · Bob Esponja", "C · El Correcaminos"]),
 D("El Correcaminos. Es la trampa que el Coyote pinta en una roca, y en la que siempre termina chocando él. Acá el Coyote sos vos: no hay premio, solo el golpe.", 4, "EL CORRECAMINOS", "la trampa del Coyote", "el Coyote sos vos", "teal"),
 # 3
 H("Puesto tres. La radio.", 3, "LA RADIO", "#3 La radio"),
 D("Si escuchás la radio un rato, entre canción y canción, pasan la publicidad de un videojuego de guerra.", 3, "UNA PUBLICIDAD", "de un juego de guerra", None, "orange"),
 Q3("El juego se llama Righteous Slaughter, y se burla del juego de guerra más vendido. ¿De cuál?", 3, "¿QUÉ JUEGO ES?",
    ["A · Call of Duty", "B · Fortnite", "C · Halo"]),
 D("Call of Duty. Y el chiste es buenísimo: en la publicidad, los soldados se contagian una enfermedad rarísima. ¿El síntoma? Les dan ganas de armar un sindicato.", 3, "CALL OF DUTY", "los soldados se contagian", "ganas de un sindicato", "teal"),
 S("Antes del podio, un dato: Rockstar no confirmó ninguno de estos. Todos tienen los nombres cambiados. Pero cuando los ves, no hay mucha duda.",
   [T("NOMBRES CAMBIADOS", 300, 110, "teal", 0.1), T("Rockstar no lo confirmó", 470, 80, "white", 2.0, "bold"), pop("pero no hay duda", 660, 5.0, 60)], 5.0),
 # 2
 H("Puesto dos. La casa rosa.", 2, "LA CASA ROSA", "#2 La casa rosa"),
 D("Al sur de Waning Sands hay una casa toda rosa, con flamencos en el jardín. La gente le dice la casa de Barbie.", 2, "UNA CASA ROSA", "con flamencos", "«la casa de Barbie»", "orange"),
 Q3("Entrás al garaje por la puerta del costado. ¿Qué hay adentro?", 2, "¿QUÉ HAY EN EL GARAJE?",
    ["A · una moto rosa", "B · un auto rosa de 1959", "C · un caballo"]),
 D("Un auto rosa de mil novecientos cincuenta y nueve, como el de Barbie. Pero ojo: tiene alarma y rastreador, y para quedártelo tenés que pagar más de veinte mil dólares. Ser Barbie sale caro.", 2, "UN AUTO DE 1959", "rosa, como el de Barbie", "más de 20 mil para quedártelo"),
 # 1
 H("Y el puesto uno. El auto más famoso del cine.", 1, "EL AUTO DEL CINE", "#1 El auto del cine"),
 D("En una mansión frente a la playa, al lado de la fuente, hay un auto plateado de mil novecientos ochenta y cinco. Parece un auto común.", 1, "UN AUTO PLATEADO", "de 1985", "parece común", "teal"),
 Q3("Pero mirale la patente: dice F L X, P W R D. ¿De qué película es?", 1, "PATENTE «FLX PWRD»",
    ["A · Rápido y furioso", "B · Volver al futuro", "C · Cars"]),
 D("Volver al futuro. FLX PWRD es flux powered: funciona con el condensador de flujo, la pieza que hace viajar en el tiempo al auto de Doc. Y mil novecientos ochenta y cinco es el año en que empieza la película.", 1, "VOLVER AL FUTURO", "el condensador de flujo", "1985: el año de la peli", "orange"),
 D("Ahora, lo que no te cuentan: no es un DeLorean, y el truco de escribir mil novecientos ochenta y cinco para viajar en el tiempo es mentira. Y un consejo: si lo registrás, le cambian la patente. Sacale una foto antes.", 1, "NO ES UN DeLOREAN", "el truco del 1985 es mentira", "sacale foto antes", "teal"),
 # cierre
 S("Y ahora, decime la verdad: ¿cuántas de las nueve adivinaste? Y si conocés otra película escondida en GTA 6, contámela.",
   [T("¿CUÁNTAS ADIVINASTE?", 220, 110, "orange", at=0.1), T("de 0 a 9", 380, 96, "white", 2.0), pop("comentalo", 600, 4.5, 66)], 6.0, chapter="La pregunta final"),
 S("Dejalo en los comentarios. Suscribite a Píxel Curioso: todos los días hay secretos nuevos de GTA.",
   [T("DEJÁ TU RESPUESTA", 260, 120, "teal", 0.1), pop("EN LOS COMENTARIOS", 460, 1.5, 70), T("PIXEL CURIOSO · suscribite", 650, 68, at=4.0, font="bold")], 6.0),
]
CLIPS = ["h463.mp4", "h742.mp4", "h806.mp4", "h275.mp4", "h521.mp4", "h502.mp4", "h555.mp4", "h175.mp4", "h396.mp4", "h237.mp4", "h146.mp4", "h378.mp4", "h791.mp4", "h174.mp4", "h273.mp4", "h751.mp4", "h206.mp4", "h837.mp4", "h118.mp4", "h229.mp4", "h851.mp4", "h283.mp4", "h483.mp4", "h663.mp4", "h661.mp4", "h701.mp4", "h474.mp4", "h519.mp4", "h278.mp4", "h341.mp4", "h233.mp4", "h388.mp4", "h484.mp4", "h214.mp4", "h513.mp4", "h096.mp4", "h090.mp4", "h172.mp4", "h607.mp4", "h043.mp4", "h093.mp4", "h173.mp4", "h610.mp4"]
CLIPS = CLIPS[31:] + CLIPS[:31]  # los 43 revisados el 9/12, en otro orden que el 25/12
CLIPS = CLIPS[15:] + CLIPS[:15]  # otro orden que el 28/12
for i_, c_ in enumerate(sc): c_["clip"] = CLIPS[i_ % len(CLIPS)]
json.dump({"slug": "pixel_curioso_9_famosos_volver_al_futuro", "bg_tags": ["ciudad", "playa", "casas", "atardecer"], "scenes": sc},
          open("../specs/long18.json", "w"), ensure_ascii=False, indent=1)
json.dump({"bg_tags": ["playa", "atardecer", "noche"],
 "A": {"lines": [["¿DE QUÉ", 210, "white"], ["PELI ES?", 210, "orange"]], "pills": [], "bottom": ["9 escondidas en GTA 6", 96, "teal"]},
 "B": {"lines": [["FLX PWRD", 230, "teal"], ["la patente secreta", 110, "white"]], "pills": [], "bottom": ["¿la reconocés?", 100, "orange"]},
 "C": {"lines": [["¿CUÁNTAS", 220, "pink"], ["ADIVINÁS?", 200, "white"]], "pills": [["9", "orange"]], "bottom": ["tenés 3 segundos", 100, "teal"]}},
 open("../specs/long18_mini.json", "w"), ensure_ascii=False, indent=1)
print(len(sc), "escenas,", sum(len(s["say"].split()) for s in sc), "palabras")
