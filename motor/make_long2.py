import json
def T(t, y, size=80, color="white", at=0.2, font="black", until=None):
    e = {"type": "text", "t": t, "y": y, "size": size, "color": color, "at": at, "font": font}
    if until: e["until"] = until
    return e
def tag(t): return {"type": "tag", "t": t, "at": 0.1}
def pop(t, y=700, at=1.0, size=60): return {"type": "pop", "t": t, "y": y, "at": at, "size": size}
def wide_lines(t):
    if len(t) <= 38: return [T(t, 320, 90, at=0.3)]
    w = t.split(); k = min(range(1, len(w)), key=lambda k: abs(len(" ".join(w[:k])) - len(" ".join(w[k:]))))
    return [T(" ".join(w[:k]), 270, 86, at=0.3), T(" ".join(w[k:]), 390, 86, at=0.3)]
def S(say, els, mn=5.0): return {"say": say, "els": els, "min": mn}

D = [  # (dicho, frase pantalla, real?, revelación voz, líneas pantalla)
 ("El primer tráiler de GTA 6 tuvo más de noventa millones de vistas en sus primeras veinticuatro horas.", "El primer tráiler tuvo +90 millones de vistas en 24 horas", True,
  "Real. Superó los noventa millones en un día y se llevó el récord Guinness del videojuego más visto en veinticuatro horas.", ["+90 millones en 24 horas", "Récord Guinness"]),
 ("GTA 6 tiene un solo protagonista.", "GTA 6 tiene un solo protagonista", False,
  "Falso. Tiene dos protagonistas: Yéison y Lucía.", ["Son dos protagonistas", "Jason y Lucía"]),
 ("GTA 6 transcurre en Los Santos.", "GTA 6 transcurre en Los Santos", False,
  "Falso. Transcurre en Váis Síti, dentro del estado ficticio de Leonida.", ["Transcurre en Vice City", "estado de Leonida"]),
 ("GTA 6 tiene caimanes en sus pantanos.", "En GTA 6 hay caimanes", True,
  "Real. Leonida está inspirada en Florida, y los pantanos tienen caimanes.", ["Sí, hay caimanes", "como en los pantanos de Florida"]),
 ("GTA 6 salió el mismo día en PC.", "GTA 6 salió el mismo día en PC", False,
  "Falso. Salió solo en Pléistéishon cinco y Équis Box Series. La versión de PC llega más adelante.", ["Solo PS5 y Xbox Series", "PC llega más adelante"]),
 ("Váis Síti está inspirada en Miami.", "Vice City está inspirada en Miami", True,
  "Real. Las playas, los neones y los puentes están inspirados en Miami.", ["Inspirada en Miami", "playas, neones y puentes"]),
 ("La edición estándar de GTA 6 cuesta cincuenta y nueve con noventa y nueve dólares.", "La edición estándar cuesta US$ 59,99", False,
  "Falso. Cuesta setenta y nueve con noventa y nueve. Veinte dólares más.", ["Cuesta US$ 79,99", "veinte dólares más"]),
 ("GTA 5 ganó más plata que cualquier película de la historia.", "GTA 5 ganó más plata que cualquier película", True,
  "Real. Para dos mil dieciocho ya había generado unos seis mil millones de dólares. Ninguna película llegó a tanto.", ["≈ US$ 6.000 millones", "más que cualquier película"]),
 ("El primer tráiler de GTA 6 salió en dos mil veintidós.", "El primer tráiler salió en 2022", False,
  "Falso. Salió en diciembre de dos mil veintitrés.", ["Salió en diciembre de 2023"]),
 ("GTA 5 vendió más de doscientos treinta millones de copias.", "GTA 5 vendió +230 millones de copias", True,
  "Real. Es uno de los videojuegos más vendidos de todos los tiempos.", ["+230 millones de copias", "de los más vendidos de la historia"]),
 ("Entre GTA 5 y GTA 6 pasaron diez años.", "Entre GTA 5 y GTA 6 pasaron 10 años", False,
  "Falso. Pasaron trece años y dos meses: de septiembre de dos mil trece a noviembre de dos mil veintiséis.", ["Fueron 13 años y 2 meses", "sept. 2013 → nov. 2026"]),
 ("Antes de salir, los videos de GTA 6 ya sumaban cuarenta mil millones de vistas en YouTube.", "Antes de salir, 40.000 millones de vistas en YouTube", True,
  "Real. Son unas cinco vistas por cada persona del planeta.", ["40.000 millones de vistas", "≈ 5 por persona en el planeta"]),
 ("La edición más completa de GTA 6 cuesta cincuenta dólares más que la estándar.", "La edición más completa cuesta US$ 50 más", False,
  "Falso. La diferencia es de veinte dólares.", ["La diferencia es de US$ 20"]),
 ("En Argentina, con impuestos, GTA 6 cuesta casi noventa y siete dólares.", "En Argentina cuesta casi US$ 97", True,
  "Real. Con impuestos, la edición estándar queda en noventa y seis con setenta y nueve dólares.", ["US$ 96,79 con impuestos", "de los más caros del mundo"]),
 ("En dos mil veintiséis, Sony subió el precio de la Pléistéishon cinco por la falta de chips de memoria.", "Sony subió la PS5 por la falta de chips de memoria", True,
  "Real. La falta de chips de memoria también encareció celulares y computadoras.", ["Faltan chips de memoria", "también suben celulares y PC"]),
 ("GTA 6 es el videojuego más caro de la historia.", "GTA 6 es el videojuego más caro de la historia", True,
  "Real, según las estimaciones. Su presupuesto se calcula en más de mil millones de dólares.", ["+US$ 1.000 millones", "presupuesto estimado"]),
]
sc = [
 S("Dieciséis datos de GTA 6. Algunos son reales y otros son mentira. Si acertás los dieciséis, sos un experto de verdad.",
   [T("16 DATOS DE GTA 6", 260, 130, "orange", 0.0), T("¿REAL O FALSO?", 430, 110, at=0.0), pop("¿ACERTÁS LOS 16?", 640, 4.5, 64)]),
 S("Las reglas son simples. Te digo el dato, tenés tres segundos para pensar, y después la respuesta. Anotá cuántas acertás.",
   [T("LAS REGLAS", 220, 90, "dim", 0.1), T("1 · escuchás el dato", 370, 70, at=2.5, font="bold"), T("2 · tres segundos para pensar", 470, 70, at=4.0, font="bold"),
    T("3 · anotá tus aciertos", 570, 70, "teal", 6.5, font="bold")]),
]
for i, (say, scr, real, rev, lines) in enumerate(D, 1):
    sc.append(S(f"Dato {i}. {say} ¿Real o falso?",
        [tag(f"DATO {i} DE 16")] + wide_lines(scr) + [pop("¿REAL O FALSO?", 580, 2.0, 64),
         ], 4.0) | {"cd": True})
    # cuenta regresiva: se agrega al final con tiempos relativos al fin del habla (aprox.)
    els = [tag(f"DATO {i} DE 16"),
           {"type": "pop", "t": "REAL" if real else "FALSO", "y": 260, "at": 0.2, "size": 120},
           T(lines[0], 470, 84, "teal" if real else "orange", 1.4)]
    if len(lines) > 1: els.append(T(lines[1], 590, 60, at=3.0, font="bold"))
    sc.append(S(rev, els, 5.5))
    if i == 5: sc[-1]["clip"] = open("/tmp/alt.txt").read().strip()
    if i == 8:
        sc.append(S("Vamos por la mitad. ¿Cuántas llevás? Acordate del número, que al final te digo qué nivel tenés.",
            [T("MITAD DEL CAMINO", 260, 110, "orange", 0.1), T("¿cuántas llevás?", 430, 80, at=2.0, font="bold")]))
sc += [
 S("Terminamos. Si acertaste menos de seis, todavía te falta jugar. De seis a once, sabés bastante. Y de doce a dieciséis, sos un experto en GTA 6.",
   [T("¿CUÁNTAS ACERTASTE?", 180, 90, at=0.1), T("0 a 5 · te falta jugar", 340, 70, "dim", 2.5, "bold"), T("6 a 11 · sabés bastante", 450, 70, "teal", 5.0, "bold"),
    T("12 a 16 · EXPERTO", 570, 90, "orange", 7.5)], 6.0),
 S("Dejá tu puntaje en los comentarios. Y si te gustó, suscribite a Pixel Curioso: todos los días hay datos nuevos de GTA 6.",
   [T("DEJÁ TU PUNTAJE", 260, 120, "teal", 0.1), pop("EN LOS COMENTARIOS", 450, 1.5, 64), T("PIXEL CURIOSO · suscribite", 640, 64, at=4.0, font="bold")], 6.0),
]
json.dump({"slug": "pixel_curioso_real_o_falso_16", "bg_tags": ["manejo", "ciudad", "atardecer", "agua"], "scenes": sc},
          open("specs/long2.json", "w"), ensure_ascii=False, indent=1)
print(len(sc), "escenas,", sum(len(s["say"].split()) for s in sc), "palabras")
