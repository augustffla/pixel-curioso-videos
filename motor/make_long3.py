import json
def T(t, y, size=80, color="white", at=0.2, font="black", x=None):
    e = {"type": "text", "t": t, "y": y, "size": size, "color": color, "at": at, "font": font}
    if x is not None: e["x"] = x
    return e
def tag(t): return {"type": "tag", "t": t, "at": 0.1}
def pop(t, y=700, at=1.0, size=60): return {"type": "pop", "t": t, "y": y, "at": at, "size": size}
def bar(label, val, mx, y, color, at, pre="", suf="", dec=0):
    return {"type": "bar", "label": label, "val": val, "max": mx, "y": y, "color": color, "at": at, "prefix": pre, "suffix": suf, "dec": dec, "dur": 1.4}
def S(say, els, mn=5.0, **k): return {"say": say, "els": els, "min": mn, **k}

# (pregunta voz, contexto pantalla, referencia pantalla, respuesta, revelación voz, etiqueta ref, val ref, etiqueta real, val real, prefijo, sufijo, dec, línea final)
R = [
 ("Entre GTA 5 y GTA 6, ¿pasaron más o menos de diez años?", "Espera entre GTA 5 y GTA 6", "10 AÑOS", "MÁS",
  "Más. Pasaron trece años y dos meses. De septiembre de dos mil trece a noviembre de dos mil veintiséis.", "Referencia", 10, "La espera", 13.2, "", " años", 1, "sept. 2013 → nov. 2026"),
 ("El primer tráiler de GTA 6, en sus primeras veinticuatro horas, ¿tuvo más o menos de cincuenta millones de vistas?", "Vistas del 1.er tráiler en 24 horas", "50 MILLONES", "MÁS",
  "Más. Superó los noventa millones en un día, y se llevó el récord Guinness.", "Referencia", 50, "El tráiler", 90, "+", " M", 0, "Récord Guinness"),
 ("¿GTA 6 tiene más o menos de cien especies de animales?", "Especies de animales en GTA 6", "100 ESPECIES", "MÁS",
  "Más. Tiene más de ciento setenta especies. Caimanes incluidos.", "Referencia", 100, "GTA 6", 170, "+", "", 0, "caimanes incluidos"),
 ("En Argentina, con impuestos, ¿la edición estándar de GTA 6 cuesta más o menos de cien dólares?", "GTA 6 en Argentina, con impuestos", "US$ 100", "MENOS",
  "Menos. Pero por muy poco: noventa y seis con setenta y nueve dólares. Uno de los precios más caros del mundo.", "Referencia", 100, "Argentina", 96.79, "US$ ", "", 2, "de los más caros del mundo"),
 ("Antes de salir, ¿GTA 6 ya había vendido más o menos de diez millones de copias?", "Copias vendidas ANTES de salir", "10 MILLONES", "MÁS",
  "Más. Treinta y dos millones y medio de copias, antes del lanzamiento. Un récord.", "Referencia", 10, "Preventa", 32.5, "", " M", 1, "récord de preventa"),
 ("Y GTA 5, en su primer día, en dos mil trece, ¿vendió más o menos de mil millones de dólares?", "GTA 5 en su primer día (2013)", "US$ 1.000 MILLONES", "MENOS",
  "Menos. Vendió un poco más de ochocientos millones. Para su época, una locura.", "Referencia", 1000, "GTA 5", 800, "US$ ", " M", 0, "un poco más de 800 millones"),
 ("El estreno de Avengers Endgame recaudó unos mil doscientos millones de dólares en su primer fin de semana en todo el mundo. GTA 6, en su primer día, ¿vendió más o menos que eso?", "Avengers: Endgame en su estreno", "US$ 1.200 MILLONES", "MÁS",
  "Más. Tres mil setecientos noventa millones de dólares en un solo día. Más del triple.", "Endgame", 1200, "GTA 6", 3790, "US$ ", " M", 0, "más del triple, en UN día"),
 ("Si repartís esas ventas en veinticuatro horas, ¿da más o menos de cien mil dólares por segundo?", "Ventas del 1.er día, por segundo", "US$ 100.000 / seg", "MENOS",
  "Menos. Da unos cuarenta y cuatro mil dólares por segundo. En promedio. Igual, nada mal.", "Referencia", 100, "GTA 6", 44, "US$ ", " mil", 0, "≈ US$ 44.000 por segundo"),
 ("Argentina tiene unos cuarenta y seis millones de habitantes. En su primera semana, ¿GTA 6 vendió más o menos copias que eso?", "Habitantes de Argentina", "46 MILLONES", "MÁS",
  "Más. Según estimaciones del mercado, unos cincuenta y tres millones de copias en siete días.", "Argentina", 46, "GTA 6 (est.)", 53, "", " M", 0, "estimación del mercado"),
 ("Sumando todos los juegos de la saga, ¿GTA vendió más o menos de quinientos millones de copias?", "Toda la saga GTA", "500 MILLONES", "MENOS",
  "Menos. Casi cuatrocientos setenta y cinco millones. Igual, es una de las sagas más vendidas de la historia.", "Referencia", 500, "Saga GTA", 475, "", " M", 0, "de las sagas más vendidas"),
 ("GTA 5 costó unos doscientos sesenta y cinco millones de dólares. Por tres, da casi ochocientos millones. ¿GTA 6 costó más o menos que eso?", "Lo que costó hacer GTA 5 × 3", "US$ 795 MILLONES", "MÁS",
  "Más, según los analistas: entre mil y mil quinientos millones de dólares. Rockstar nunca confirmó la cifra.", "GTA 5 × 3", 795, "GTA 6 (est.)", 1000, "US$ ", "+ M", 0, "estimación: 1.000 a 1.500 millones"),
 ("Última, y es la más difícil. Brasil tiene unos doscientos trece millones de habitantes. ¿GTA 5 vendió más o menos copias que habitantes tiene Brasil?", "Habitantes de Brasil", "213 MILLONES", "MÁS",
  "Más. Más de doscientos treinta millones de copias. Una para cada brasileño, y todavía sobran.", "Brasil", 213, "GTA 5", 230, "", "+ M", 0, "una por brasileño, y sobran"),
]
NIV = {1: "Nivel fácil", 5: "Nivel medio", 9: "Nivel experto"}
sc = [
 S("Doce números de GTA 6. En cada uno te doy una pista, y vos decís si es más o menos. El último casi nadie lo acierta.",
   [T("¿MÁS O MENOS?", 250, 150, "orange", 0.0), T("12 números de GTA 6", 420, 90, at=0.0),
    pop("EL ÚLTIMO CASI NADIE LO ACIERTA", 640, 4.3, 60)], 5.0),
 S("Tenés tres segundos para cada una. Anotá tus aciertos, que al final te digo qué nivel tenés.",
   [T("3 SEGUNDOS POR RONDA", 300, 100, at=0.1), T("anotá tus aciertos", 460, 80, "teal", 2.0, "bold")], 4.0),
]
for i, r in enumerate(R, 1):
    q, ctx, ref, ans, rev, l1, v1, l2, v2, pre, suf, dec, fin = r
    lvl = [k for k in NIV if k <= i][-1]
    t = f"RONDA {i} DE 12 · {NIV[lvl].upper()}"
    if i in NIV:
        sc.append(S(f"{NIV[i]}.", [T(NIV[i].upper(), 360, 160, "orange", 0.0)], 2.2, chapter=NIV[i]))
    sc.append(S(q, [tag(t), T(ctx, 230, 76, "dim", 0.2, "bold"), T(ref, 400, 140, at=0.4), pop("¿MÁS O MENOS?", 620, 1.5, 70)], 4.0, cd=True))
    mx = max(v1, v2) * 1.08; good = "teal" if ans == "MÁS" else "orange"
    sc.append(S(rev, [tag(t), pop(ans, 190, 0.1, 130), bar(l1, v1, mx, 430, "dim", 0.9, pre, suf, dec),
                      bar(l2, v2, mx, 560, good, 1.6, pre, suf, dec), T(fin, 760, 66, at=3.2, font="bold")], 6.0))
    if i == 6:
        sc.append(S("Vamos por la mitad. ¿Cuántas llevás? Lo que viene es más difícil.",
                    [T("MITAD DEL CAMINO", 300, 120, "orange", 0.1), T("¿cuántas llevás?", 470, 84, at=1.8, font="bold")], 3.5))
sc += [
 S("Terminamos. Si acertaste menos de cinco, te falta jugar. De cinco a nueve, sabés bastante. Y de diez a doce, sos un experto en GTA 6.",
   [T("¿CUÁNTAS ACERTASTE?", 180, 100, at=0.1), T("0 a 4 · te falta jugar", 360, 74, "dim", 2.5, "bold"),
    T("5 a 9 · sabés bastante", 480, 74, "teal", 4.8, "bold"), T("10 a 12 · EXPERTO", 610, 100, "orange", 7.0)], 6.0, chapter="Resultado"),
 S("Dejá tu puntaje en los comentarios. Y suscribite a Pixel Curioso: todos los días hay datos nuevos de GTA 6.",
   [T("DEJÁ TU PUNTAJE", 260, 130, "teal", 0.1), pop("EN LOS COMENTARIOS", 460, 1.5, 70), T("PIXEL CURIOSO · suscribite", 650, 68, at=4.0, font="bold")], 6.0),
]
sc[0]["chapter"] = "Intro"
json.dump({"slug": "pixel_curioso_mas_o_menos_12", "bg_tags": ["manejo", "playa", "skyline", "atardecer", "autopista", "deportivo", "agua", "ciudad"], "scenes": sc},
          open("specs/long3.json", "w"), ensure_ascii=False, indent=1)
print(len(sc), "escenas,", sum(len(s["say"].split()) for s in sc), "palabras")
