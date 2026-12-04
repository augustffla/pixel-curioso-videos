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
LET = "ABC"
LET = "AB"
# (capítulo, pregunta voz, opciones, correcta, revelación voz, línea pantalla, [extras])
R = [
 ("Fácil", "Arrancamos fácil. ¿Qué salió primero? ¿El primer GTA, o Pokémon Rojo y Verde?",
  ["El primer GTA", "Pokémon Rojo y Verde"], 1,
  "Pokémon. Salió en Japón en febrero de mil novecientos noventa y seis. El primer GTA llegó casi dos años después, a fines de mil novecientos noventa y siete.", "Pokémon 1996 · GTA 1997",
  [S("Y ese primer GTA no se parecía en nada a GTA 6. Se veía desde arriba, como un mapa, con autitos chiquitos. Casi treinta años después, mirá dónde estamos.",
     [tag("DATO EXTRA"), T("GTA 1 · 1997", 260, 110, "teal", 0.1), T("se jugaba visto desde arriba", 430, 72, "white", 1.5, "bold"), pop("CASI 30 AÑOS DESPUÉS: GTA 6", 640, 6.0, 60)], 6.0)]),
 (None, "¿Qué existió primero? ¿El primer GTA, o Google?",
  ["El primer GTA", "Google"], 0,
  "El primer GTA. Google se fundó en septiembre de mil novecientos noventa y ocho, casi un año después.", "GTA 1997 · Google 1998", []),
 (None, "¿Qué salió primero? ¿GTA dos, o la Pléistéishon dos?",
  ["GTA 2", "PlayStation 2"], 0,
  "GTA dos. Salió en octubre de mil novecientos noventa y nueve, y para la Pléistéishon uno. La dos llegó a Japón en marzo del dos mil.", "GTA 2 1999 · PS2 2000", []),
 (None, "¿Qué llegó primero? ¿La red social Facebook, o el juego Váis Síti?",
  ["Facebook", "GTA Vice City"], 1,
  "Váis Síti, en octubre del dos mil dos. Facebook abrió recién en febrero del dos mil cuatro.", "Vice City 2002 · Facebook 2004", []),
 (None, "¿Qué salió primero? ¿GTA cuatro, o el primer iPhone?",
  ["GTA IV", "El primer iPhone"], 1,
  "El iPhone. Salió en junio del dos mil siete. GTA cuatro llegó en abril del dos mil ocho, casi un año después.", "iPhone 2007 · GTA IV 2008",
  [S("Y ojo: ese primer iPhone ni siquiera tenía tienda de aplicaciones. La App Store llegó en julio del dos mil ocho, después de GTA cuatro.",
     [tag("DATO EXTRA"), T("PRIMER iPHONE", 260, 100, "teal", 0.1), T("sin tienda de aplicaciones", 430, 72, "white", 1.5, "bold"), pop("APP STORE: JULIO 2008", 640, 5.0, 64)], 6.0)]),
 ("Medio", "Ahora se pone más difícil. ¿Qué salió primero? ¿GTA tres, o la primera Équis Box?",
  ["GTA III", "La primera Xbox"], 0,
  "GTA tres, por menos de un mes. Salió el veintidós de octubre del dos mil uno, y la Équis Box el quince de noviembre.", "por menos de un mes", []),
 (None, "¿Qué fue primero? ¿San Andreas, o el primer video de YouTube?",
  ["GTA San Andreas", "El primer video de YouTube"], 0,
  "San Andreas, en octubre del dos mil cuatro. El primer video de YouTube se subió en abril del dos mil cinco.", "San Andreas 2004 · YouTube 2005",
  [S("Ese primer video dura diecinueve segundos y se llama Yo en el zoológico. Para entonces, San Andreas ya llevaba seis meses a la venta.",
     [tag("DATO EXTRA"), T("PRIMER VIDEO DE YOUTUBE", 260, 84, "teal", 0.1), T("\"Me at the zoo\" · abril 2005", 430, 70, "white", 1.5, "bold"),
      pop("SAN ANDREAS YA TENÍA 6 MESES", 640, 4.5, 60)], 6.0)]),
 (None, "¿Qué pasó primero? ¿Uruguay campeón de la Copa América dos mil once, o Minecraft versión final?",
  ["Uruguay campeón de América", "Minecraft 1.0"], 0,
  "Uruguay. Le ganó tres a cero a Paraguay en la final, en julio del dos mil once. Minecraft salió de la beta en noviembre de ese año.", "Uruguay jul 2011 · Minecraft nov 2011",
  [S("Con esa copa, Uruguay llegó a quince títulos de América. En ese momento, era el máximo ganador de la historia del torneo.",
     [tag("DATO EXTRA"), T("URUGUAY 2011", 260, 110, "teal", 0.1), C(15, 450, 1.5, suffix=" COPAS AMÉRICA"), T("récord del torneo en ese momento", 620, 64, "white", 4.0, "bold")], 6.0)]),
 (None, "¿Qué salió primero? ¿GTA cinco, o la Pléistéishon cuatro?",
  ["GTA V", "PlayStation 4"], 0,
  "GTA cinco. Salió en septiembre del dos mil trece para la Pléistéishon tres. La cuatro llegó dos meses después.", "GTA V sep 2013 · PS4 nov 2013",
  [S("Y GTA cinco terminó saliendo en tres generaciones de Pléistéishon: la tres, la cuatro y la cinco. Pocos juegos duraron tanto.",
     [tag("DATO EXTRA"), T("GTA V EN 3 GENERACIONES", 260, 90, "teal", 0.1), T("PS3 · PS4 · PS5", 450, 110, "orange", 1.8)], 6.0)]),
 (None, "¿Qué pasó primero? ¿Que Rockstar confirmara que estaba haciendo GTA 6, o Argentina campeona del mundo en Catar?",
  ["Rockstar confirma GTA 6", "Argentina campeona"], 0,
  "Rockstar. Lo confirmó en febrero del dos mil veintidós. La final contra Francia fue en diciembre de ese año: tres a tres, y Argentina ganó por penales.", "feb 2022 · dic 2022", []),
 (None, "¿Qué salió primero? ¿ChatGPT, o el primer tráiler de GTA 6?",
  ["ChatGPT", "Tráiler 1 de GTA 6"], 0,
  "ChatGPT, a fines de noviembre del dos mil veintidós. El tráiler llegó un año después, en diciembre del dos mil veintitrés.", "ChatGPT 2022 · tráiler 2023",
  [S("Y ese tráiler hizo historia. Tuvo más de noventa y tres millones de vistas en veinticuatro horas. Un récord en YouTube para un video que no es de música. Y este mes cumple tres años.",
     [tag("DATO EXTRA"), T("TRÁILER 1 · EN 24 HORAS", 250, 80, "teal", 0.1), C(93, 440, 1.5, suffix=" MILLONES", prefix="+"),
      T("récord para un video que no es de música", 620, 58, "white", 5.0, "bold")], 7.0)]),
 ("Difícil", "Las tres más difíciles. ¿Qué salió primero? ¿El segundo tráiler de GTA 6, o la Nintendo Switch dos?",
  ["Tráiler 2 de GTA 6", "Nintendo Switch 2"], 0,
  "El tráiler dos, el seis de mayo del dos mil veinticinco. La Switch dos salió justo un mes después, el cinco de junio.", "por un mes",
  [S("Y la Switch dos salió a unos cuatrocientos cincuenta dólares en Estados Unidos. GTA 6, por ahora, no está en ninguna consola de Nintendo.",
     [tag("DATO EXTRA"), T("SWITCH 2 · EE. UU.", 260, 90, "teal", 0.1), C(450, 450, 1.2, prefix="≈ US$ "), T("GTA 6: no está en Nintendo", 620, 64, "white", 5.0, "bold")], 6.0)]),
 (None, "Esta es durísima. ¿Qué salió primero? ¿El primer tráiler de GTA cinco, o Minecraft versión final?",
  ["Tráiler 1 de GTA V", "Minecraft 1.0"], 0,
  "El tráiler de GTA cinco, el dos de noviembre del dos mil once. Minecraft salió de la beta el dieciocho de noviembre. Dieciséis días después.", "por 16 días",
  [S("Rockstar había anunciado GTA cinco el veinticinco de octubre, y una semana después soltó el tráiler. Para cuando Minecraft salió de la beta, el tráiler ya estaba en todos lados.",
     [tag("DATO EXTRA"), T("25/10/2011 · ANUNCIO", 260, 90, "teal", 0.1), T("2/11/2011 · TRÁILER 1", 420, 90, "orange", 3.0), T("18/11/2011 · MINECRAFT 1.0", 580, 80, "white", 5.5)], 6.0)]),
 (None, "Y la última, la que se define por diez días. ¿Qué pasó primero? ¿El debut oficial de Messi en el Barcelona, o la salida de San Andreas?",
  ["Debut de Messi en el Barça", "GTA San Andreas"], 0,
  "Messi. Debutó el dieciséis de octubre del dos mil cuatro, contra el Espanyol. San Andreas salió diez días después, el veintiséis de octubre.", "por 10 días",
  [S("Messi entró en el minuto ochenta y dos, reemplazando a Deco. Y diez días después, medio mundo estaba jugando San Andreas.",
     [tag("DATO EXTRA"), T("16/10/2004 · DEBUT DE MESSI", 260, 80, "teal", 0.1), T("entró en el minuto 82 por Deco", 430, 70, "white", 1.5, "bold"),
      pop("26/10/2004 · SAN ANDREAS", 640, 5.0, 64)], 6.0)]),
]
N = len(R)
sc = [
 S("¿Qué salió primero? ¿GTA, o Pokémon? Te hago catorce preguntas así. Y la última se define por diez días, y tiene que ver con Messi.",
   [T("¿QUÉ SALIÓ PRIMERO?", 250, 130, "orange", 0.0), T("GTA vs la historia · 14 rondas", 420, 72, at=0.0, font="bold"),
    pop("LA ÚLTIMA: MESSI", 640, 6.0, 64)], 5.0, chapter="Intro"),
 S("Cada ronda tiene dos opciones y tres segundos. Anotá tus aciertos, y al final te digo qué tan bien sabés la historia de GTA.",
   [T("2 OPCIONES · 3 SEGUNDOS", 300, 100, at=0.1), T("anotá tus aciertos", 460, 80, "teal", 2.4, "bold")], 4.0),
]
for i, (cap, q, ops, ok, rev, fin, extra) in enumerate(R, 1):
    t = f"RONDA {i} DE {N}"
    oe = [T(f"{LET[k]}  {o}", 420 + k * 140, 80, "white", 0.5 + 0.4 * k, "black", x=520, anchor="lm") for k, o in enumerate(ops)]
    s = S(q, [tag(t), T("¿QUÉ SALIÓ PRIMERO?", 240, 90, "orange", 0.1)] + oe, 4.0, cd=True)
    if cap: s["chapter"] = cap
    sc.append(s)
    re_ = [T(f"{LET[k]}  {o}", 420 + k * 140, 80, "teal" if k == ok else "dim", 0.0, "black", x=520, anchor="lm") for k, o in enumerate(ops)]
    sc.append(S(rev, [tag(t), pop(f"{LET[ok]}: {ops[ok].upper()}", 240, 0.1, 76)] + re_ + [T(fin, 790, 66, "orange", 1.6, "bold")], 5.0))
    for e in extra: sc.append(e)
    if i == 7:
        sc.append(S("Vamos por la mitad. ¿Cuántas llevás? Lo que viene es más moderno, pero no más fácil.",
                    [T("MITAD DEL CAMINO", 300, 120, "orange", 0.1), T("¿cuántas llevás?", 470, 84, at=1.8, font="bold")], 3.5))
sc += [
 S("Terminamos. Si acertaste menos de cinco, te toca repasar. De cinco a diez, sabés bastante. Y de once a catorce, sos una enciclopedia de GTA.",
   [T("¿CUÁNTAS ACERTASTE?", 180, 100, at=0.1), T("0 a 4 · a repasar", 360, 74, "dim", 2.5, "bold"),
    T("5 a 10 · sabés bastante", 480, 74, "teal", 4.6, "bold"), T("11 a 14 · ENCICLOPEDIA GTA", 610, 96, "orange", 6.8)], 6.0, chapter="Resultado"),
 S("Y una de regalo: GTA 6 salió el diecinueve de noviembre. Justo veinte años antes, ese mismo día, salía la Wii en Estados Unidos.",
   [tag("DE REGALO"), T("19 DE NOVIEMBRE", 280, 110, "orange", 0.1), T("2006 · sale la Wii en EE. UU.", 450, 72, "white", 3.5, "bold"),
    T("2026 · sale GTA 6", 560, 80, "teal", 5.5)], 6.0),
 S("Y otra más. Google arrancó en un garaje de California, en septiembre de mil novecientos noventa y ocho. Para ese momento, el primer GTA ya llevaba casi un año a la venta. Uno empezó en un garaje, y el otro en un estudio chico de Escocia.",
   [tag("DE REGALO"), T("GOOGLE · 1998", 280, 110, "teal", 0.1), T("empezó en un garaje de California", 450, 70, "white", 2.0, "bold"),
    T("GTA ya llevaba casi 1 año a la venta", 590, 70, "orange", 6.5, "bold")], 6.0),
 S("Dejá tu puntaje en los comentarios, y decime qué otra comparación querés que hagamos. Suscribite a Píxel Curioso: todos los días hay datos nuevos de GTA.",
   [T("DEJÁ TU PUNTAJE", 260, 130, "teal", 0.1), pop("EN LOS COMENTARIOS", 460, 1.5, 70), T("PIXEL CURIOSO · suscribite", 650, 68, at=6.0, font="bold")], 6.0),
]
CLIPS = ["h039.mp4", "h606.mp4", "h090.mp4", "h172.mp4", "h607.mp4", "h043.mp4", "h093.mp4", "h173.mp4", "h610.mp4", "h044.mp4", "h096.mp4", "h174.mp4", "h634.mp4", "h048.mp4", "h101.mp4", "h175.mp4", "h635.mp4", "h049.mp4", "h102.mp4", "h177.mp4", "h639.mp4", "h054.mp4", "h107.mp4", "h178.mp4", "h640.mp4", "h055.mp4", "h109.mp4", "h179.mp4", "h641.mp4", "h056.mp4", "h110.mp4", "h184.mp4", "h642.mp4", "h061.mp4", "h111.mp4", "h189.mp4", "h643.mp4", "h062.mp4", "h112.mp4", "h190.mp4", "h648.mp4", "h063.mp4", "h115.mp4", "h192.mp4"]  # 44 fondos verificados con OCR: sin subtítulos quemados
for i_, c_ in enumerate(CLIPS): sc[i_]["clip"] = c_
json.dump({"slug": "pixel_curioso_que_salio_primero", "bg_tags": ["ciudad", "noche", "calle", "manejo", "barrio", "techo", "deportivo", "moto"], "scenes": sc},
          open("specs/long6.json", "w"), ensure_ascii=False, indent=1)
print(len(sc), "escenas,", sum(len(s["say"].split()) for s in sc), "palabras")
