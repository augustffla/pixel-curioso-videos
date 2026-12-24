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

# Ranking "¿dónde está la clave?": 10 códigos de GTA 6 (el Short "anotá este número" es el que más retiene: 092319 ≈ 140 %).
# Sin los ya usados (092319, 4444, 010317, 955214, 0072/CLEAVES). Cada uno en 2+ fuentes (leídas el 24/12):
# 10 7777 Nova Auto Junkyard, Hamlet, garaje al lado de un ómnibus escolar amarillo; escrito en la pared frente a la caja (KeenGamer, SVG, FIFPlay, Alcast).
# 9 1982 Thirsty Wolf, guarida de motoqueros cerca de Ambrosia; el año está en la bandera/estandarte de la banda (KeenGamer "gang flag", SVG "year printed on banner").
# 8 Brooks Boatworks, Port Gellhorn: un mapa en la oficina de arriba da 6823 + Kingpin Bowling 0300 + motel La Cascara 6969 (KeenGamer, SVG, FIFPlay, Dexerto).
# 7 1819 Watson Bay: última línea de un mail en la compu de la cocina; caja debajo del microondas (KeenGamer, Dexerto, FIFPlay).
# 6 2727 Vamos '74 de Moses (trabajo opcional del cap. 2), Grayson: patente colgada en el tráiler de al lado, sobre un hombre que duerme en un sillón (KeenGamer; allthings: "licence-plate sign"). Venta ~4.100 (allthings 4.130, KeenGamer ~4.200) → "unos cuatro mil".
# 5 120113: galpón al norte de la cárcel estatal, túnel de escape, al final una pistola y una tarjeta de un taller con el código; garaje al oeste de Ambrosia; Classique Emancipator Stallion, muscle de los 60 (GTABoom, Gfinity). El "blindado" solo en GTABoom → no se dice. El cuerpo del preso no se dice.
# 4 360782 Red Apple Orchard, norte de Port Gellhorn: fecha de una revista en el altillo (Shacknews; Alcast: Issue 36, julio 1982). Applesauce Bobcat: registrarlo 14.750, venderlo 4.000 (los dos).
# 3 1010: cinco murales "1010", sacarles foto; la última foto es una pista a un garaje; clave 1010; Grotti Cheetah pintado (KeenGamer, PowerPyx, GamesRadar). Dónde está el garaje: no coinciden → no se dice.
# 2 7304 Evergreen Cabin, lago Tallaloko: 2 mails + 4 monumentos dan los números (VGC, Gfinity); cuchillo Tallaloko en un círculo de velas + joyas de unos 67.200 (Gfinity, Beebom; VGC 62–67 mil) → "más de sesenta mil dólares". Después del capítulo 2.
# 1 085355: la foto del búnker de Russo dice OBSESS atrás; dada vuelta en una calculadora: O=0 B=8 S=5 E=3 (allthings, GamesFuze); teclado en un pino al lado de una escotilla en un bosque (los 3); Hauners Ridgway, blindado de los años 40 con torreta (allthings; GamesFuze "tank") + rifle Cold War 556 (los 3). Dónde exactamente: no coinciden → "en un bosque de pinos".
sc = [
 S("Diez códigos secretos de GTA 6, y lo que abren. Anotalos, porque al final te pregunto uno. Y el número uno es una palabra en inglés que, en una calculadora, te da un tanque.",
   [T("10 CÓDIGOS", 250, 160, "white", 0.0), T("SECRETOS DE GTA 6", 420, 110, "orange", 0.0), T("anotalos", 580, 84, "teal", 0.8, "bold"),
    pop("la #1 te da un tanque", 790, 7.0, 60)], 6.0, chapter="Intro"),
 S("En cada puesto te cuento el lugar, y vos adivinás dónde está escondida la clave. Contá cuántas acertás.",
   [T("¿DÓNDE ESTÁ LA CLAVE?", 300, 110, "teal", 0.1), T("adiviná antes que yo", 470, 80, "white", 1.4, "bold"), pop("contá tus aciertos", 660, 4.0, 60)], 5.0),
 # 10
 H("Puesto diez. El depósito de chatarra.", 10, "LA CHATARRERÍA", "#10 La chatarrería"),
 Q("En Hamlet hay un depósito de autos viejos. En un garaje, al lado de un ómnibus escolar amarillo, hay una caja fuerte. ¿Dónde está la clave?", 10, "UNA CAJA ENTRE CHATARRA"),
 D("Escrita en la pared, justo enfrente de la caja. Siete, siete, siete, siete. Es la guarida de una banda, y nadie se molestó en esconderla.", 10, "7777", "escrita en la pared", "enfrente de la caja"),
 # 9
 H("Puesto nueve. La banda de motos.", 9, "LA BANDA DE MOTOS", "#9 La banda de motos"),
 Q("Cerca de Ambrosia hay un bar de una banda de motoqueros. En la oficina de atrás hay una caja fuerte. ¿Dónde está la clave?", 9, "EL BAR DE LOS MOTOQUEROS"),
 D("En la bandera de la banda, que está colgada ahí al lado. La clave es un año: mil novecientos ochenta y dos. Uno, nueve, ocho, dos.", 9, "1982", "un año en la bandera", "de la propia banda", "orange"),
 # 8
 H("Puesto ocho. El astillero.", 8, "EL ASTILLERO", "#8 El astillero"),
 Q("En Port Gellhorn hay un astillero de lanchas. Arriba, en la oficina, hay algo colgado en la pared que te da tres claves de golpe. ¿Qué es?", 8, "TRES CLAVES DE GOLPE", "¿QUÉ HAY EN LA PARED?"),
 D("Un mapa. Marca tres lugares de la misma banda, cada uno con su clave: el astillero, un boliche de bolos y un motel. Seis, ocho, dos, tres; cero, tres, cero, cero; y seis, nueve, seis, nueve.", 8, "UN MAPA", "6823 · 0300 · 6969", "3 cajas, 1 mapa"),
 # 7
 H("Puesto siete. La casa de Watson Bay.", 7, "LA CASA SEGURA", "#7 La casa segura"),
 Q("En Watson Bay hay una casa escondite. Subís a la cocina, y la caja fuerte está en un lugar rarísimo. ¿Dónde está la caja, y dónde la clave?", 7, "UNA CAJA EN LA COCINA", "¿DÓNDE ESTÁ LA CAJA?"),
 D("La caja está debajo del microondas. Y la clave está en la última línea de un mail, en la compu de la cocina. Uno, ocho, uno, nueve.", 7, "1819", "debajo del microondas", "la clave: en un mail", "orange"),
 # mitad
 S("Vamos por la mitad. ¿Cuántas llevás? Y los que vienen ya no abren cajas: abren garajes con autos adentro.",
   [T("MITAD DEL CAMINO", 300, 120, "orange", 0.1), T("¿cuántas llevás?", 470, 84, at=1.8, font="bold"), pop("ahora: garajes con autos", 660, 4.0, 60)], 4.5),
 # 6
 H("Puesto seis. El garaje de Grayson.", 6, "EL GARAJE DE GRAYSON", "#6 El garaje de Grayson"),
 Q("Un mecánico te pide que le robes un auto viejo, del setenta y cuatro, que está en un garaje en Grayson. Al lado hay un tráiler, y adentro, un hombre durmiendo en un sillón. ¿Dónde está la clave?", 6, "UN HOMBRE DURMIENDO"),
 D("En una patente colgada en la pared del tráiler, justo arriba del hombre que duerme. Dos, siete, dos, siete. Te llevás el auto sin despertarlo, y te pagan unos cuatro mil dólares.", 6, "2727", "una patente en la pared", "sin despertarlo"),
 # 5
 H("Puesto cinco. El túnel de la cárcel.", 5, "EL TÚNEL", "#5 El túnel de la cárcel"),
 Q("Al norte de la cárcel de Leonida hay un galpón. Rompés una puerta chiquita, y adentro hay un túnel que unos presos cavaron para escaparse. ¿Qué hay al final?", 5, "UN TÚNEL DE PRESOS", "¿QUÉ HAY AL FINAL?"),
 D("Una pistola, y una tarjeta de un taller mecánico. Atrás dice: código de garaje, uno, dos, cero, uno, uno, tres. El garaje está cerca de Ambrosia, y adentro hay un auto clásico de los años sesenta.", 5, "120113", "en una tarjeta", "un clásico de los 60", "orange"),
 # 4
 H("Puesto cuatro. La granja de manzanas.", 4, "LA GRANJA", "#4 La granja de manzanas"),
 Q("Al norte de Port Gellhorn hay una granja de manzanas con un garaje cerrado. Subís al altillo del granero. ¿Dónde está la clave?", 4, "UN ALTILLO EN UN GRANERO"),
 D("En la fecha de una revista vieja, tirada en el altillo. Tres, seis, cero, siete, ocho, dos. Adentro hay un auto clásico. Y lo gracioso: registrarlo cuesta casi quince mil dólares, y venderlo te da cuatro mil.", 4, "360782", "la fecha de una revista", "registrarlo: casi 15 mil"),
 S("Ojo, que los tres que siguen son los más difíciles de encontrar. Si conocías alguno, ya sabés más que la mayoría.",
   [T("LOS MÁS DIFÍCILES", 300, 120, "orange", 0.1), T("¿conocías alguno?", 470, 84, at=2.0, font="bold")], 4.5),
 # 3
 H("Puesto tres. Los cinco murales.", 3, "LOS 5 MURALES", "#3 Los cinco murales"),
 Q("En Váis Síti hay cinco murales pintados con el mismo número. Les sacás una foto a todos, y la última te da una pista hacia un garaje. ¿Cuál es la clave?", 3, "5 MURALES IGUALES", "¿CUÁL ES LA CLAVE?"),
 D("El mismo número de los murales: uno, cero, uno, cero. Y adentro te espera un Cheetah, un deportivo de Rockstar, con una pintura especial.", 3, "1010", "el número de los murales", "un deportivo pintado", "orange"),
 # 2
 H("Puesto dos. La cabaña del lago.", 2, "LA CABAÑA DEL LAGO", "#2 La cabaña del lago"),
 Q("En un lago del norte hay una cabaña con alarma. Para sacar la clave tenés que leer dos mails y visitar cuatro monumentos. ¿Qué te da cada monumento?", 2, "4 MONUMENTOS", "¿QUÉ TE DA CADA UNO?"),
 D("Un número cada uno: siete, tres, cero, cuatro. Arriba, en un círculo de velas, hay un cuchillo dorado. Y al lado, una caja con más de sesenta mil dólares en joyas.", 2, "7304", "un número por monumento", "+60 mil en joyas"),
 S("Antes del uno, un dato: casi todos estos códigos están en el mundo abierto. No hace falta avanzar mucho en la historia para buscarlos.",
   [T("SIN SPOILERS", 300, 120, "teal", 0.1), T("en el mundo abierto", 470, 84, "white", 2.0, "bold"), pop("buscalos cuando quieras", 660, 5.5, 60)], 5.0),
 # 1
 H("Y el puesto uno. La foto del búnker.", 1, "LA FOTO", "#1 La foto del búnker"),
 Q("En el búnker de un presidente inventado hay una foto vieja. Atrás dice una palabra en inglés: obsess. Con eso abrís otro búnker. ¿Cómo se convierte en número?", 1, "OBSESS", "¿CÓMO ES EL NÚMERO?"),
 D("Como en una calculadora dada vuelta: la O es cero, la B es ocho, la S es cinco, y la E es tres. Cero, ocho, cinco, tres, cinco, cinco.", 1, "085355", "O·B·S·E·S·S", "una calculadora al revés", "orange"),
 D("El teclado está en un pino, al lado de una escotilla en el bosque. Abajo hay un rifle, y un blindado de los años cuarenta con torreta. Sí: un tanque, gratis.", 1, "UN TANQUE", "en un pino del bosque", "blindado de los años 40"),
 # cierre
 S("Y ahora, la pregunta que te prometí. Sin mirar: ¿cuál era el código de la casa con la caja debajo del microondas? Si te acordás, sos un experto.",
   [T("SIN MIRAR", 180, 120, "orange", at=0.1), T("¿EL CÓDIGO DEL", 360, 96, "white", 2.5), T("MICROONDAS?", 500, 110, "teal", 4.0), pop("comentalo", 700, 6.5, 66)], 6.0, chapter="La pregunta final"),
 S("Dejalo en los comentarios, con cuántas acertaste. Suscribite a Píxel Curioso: todos los días hay datos nuevos de GTA.",
   [T("DEJÁ TU RESPUESTA", 260, 120, "teal", 0.1), pop("EN LOS COMENTARIOS", 460, 1.5, 70), T("PIXEL CURIOSO · suscribite", 650, 68, at=5.0, font="bold")], 6.0),
]
CLIPS = ["h463.mp4", "h742.mp4", "h806.mp4", "h275.mp4", "h521.mp4", "h502.mp4", "h555.mp4", "h175.mp4", "h396.mp4", "h237.mp4", "h146.mp4", "h378.mp4", "h791.mp4", "h174.mp4", "h273.mp4", "h751.mp4", "h206.mp4", "h837.mp4", "h118.mp4", "h229.mp4", "h851.mp4", "h283.mp4", "h483.mp4", "h663.mp4", "h661.mp4", "h701.mp4", "h474.mp4", "h519.mp4", "h278.mp4", "h341.mp4", "h233.mp4", "h388.mp4", "h484.mp4", "h214.mp4", "h513.mp4", "h096.mp4", "h090.mp4", "h172.mp4", "h607.mp4", "h043.mp4", "h093.mp4", "h173.mp4", "h610.mp4"]
CLIPS = CLIPS[20:] + CLIPS[:20]  # los 43 revisados el 9/12, en otro orden que el 18, 21 y 23/12
for i_, c_ in enumerate(sc): c_["clip"] = CLIPS[i_ % len(CLIPS)]
json.dump({"slug": "pixel_curioso_10_codigos_secretos", "bg_tags": ["ciudad", "noche", "industrial", "casas"], "scenes": sc},
          open("../specs/long16.json", "w"), ensure_ascii=False, indent=1)
json.dump({"bg_tags": ["noche", "ciudad", "atardecer"],
 "A": {"lines": [["CÓDIGOS SECRETOS", 150, "white"]], "pills": [["ANOTALOS", "pink"]], "bottom": ["10 en GTA 6", 110, "orange"]},
 "B": {"lines": [["085355", 240, "teal"], ["= UN TANQUE", 140, "white"]], "pills": [], "bottom": ["¿de dónde sale?", 100, "orange"]},
 "C": {"lines": [["¿DÓNDE ESTÁ", 190, "pink"], ["LA CLAVE?", 200, "white"]], "pills": [], "bottom": ["10 secretos de GTA 6", 100, "teal"]}},
 open("../specs/long16_mini.json", "w"), ensure_ascii=False, indent=1)
print(len(sc), "escenas,", sum(len(s["say"].split()) for s in sc), "palabras")
