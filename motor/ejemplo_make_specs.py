import json

def rof(slug, hook_text, hook_sub, hook_say, items, false_idx, reveal_say, reveal_lines, extra_say, extra_lines):
    """items: list of (say, small, big). false_idx: 0-based."""
    sc = [{"say": hook_say, "els": [
        {"type": "text", "t": hook_text, "y": 470, "size": 110, "color": "orange", "at": 0.0},
        {"type": "text", "t": hook_sub, "y": 610, "size": 76, "at": 0.0},
        {"type": "pop", "t": "¿REAL O FALSO?", "y": 820, "size": 64, "at": 1.2}]}]
    for i, (say, small, big) in enumerate(items):
        sc.append({"say": say, "els": [
            {"type": "text", "t": str(i + 1), "y": 440, "size": 200, "color": "orange", "at": 0.1},
            {"type": "text", "t": small, "y": 640, "size": 64, "font": "bold", "at": 0.4},
            {"type": "text", "t": big, "y": 770, "size": 92, "color": "teal", "at": 0.9}]})
    sc.append({"say": "¿Cuál es el falso? Pausá y escribilo en los comentarios.", "min": 5.0, "els": [
        {"type": "text", "t": "¿CUÁL ES EL FALSO?", "y": 460, "size": 104, "at": 0.1},
        {"type": "icons", "n": 3, "labels": ["1", "2", "3"], "lit_idx": [], "y": 700, "at": 0.5},
        {"type": "text", "t": "Escribí 1, 2 o 3 en los comentarios", "y": 920, "size": 56, "font": "bold", "at": 1.6}]})
    els = [{"type": "text", "t": "EL FALSO ES EL", "y": 440, "size": 100, "at": 0.1},
           {"type": "icons", "n": 3, "labels": ["1", "2", "3"], "lit_idx": [false_idx], "y": 660, "at": 0.5}]
    for j, l in enumerate(reveal_lines):
        els.append({"type": "text", "t": l, "y": 880 + 80 * j, "size": 56 if j == 0 else 48, "font": "bold",
                    "color": "white" if j == 0 else "dim", "at": 1.8 + 1.2 * j})
    sc.append({"say": reveal_say, "els": els})
    els = [{"type": "text", "t": "¿ACERTASTE?", "y": 440, "size": 120, "color": "teal", "at": 0.1}]
    for j, (t, size, color) in enumerate(extra_lines):
        els.append({"type": "text", "t": t, "y": 620 + 110 * j, "size": size, "font": "bold" if size < 70 else "black",
                    "color": color, "at": 1.0 + 0.8 * j})
    sc.append({"say": extra_say, "els": els})
    return {"slug": slug, "scenes": sc}

specs = {}
specs["rof2"] = rof("pixel_curioso_rof2",
    "TE APUESTO", "a que no adivinás",
    "Te apuesto a que no adivinás cuál de estos tres datos de GTA 6 es mentira.",
    [("Uno: el primer tráiler tuvo más de noventa millones de vistas en sus primeras veinticuatro horas.", "El primer tráiler tuvo", "+90 MILLONES EN 24 H"),
     ("Dos: con eso le ganó el récord a Míster Bist.", "Con eso le ganó el récord", "A MRBEAST"),
     ("Tres: GTA 6 salió el mismo día en PC.", "GTA 6 salió el mismo día", "EN PC")],
    2,
    "El falso es el tres. GTA 6 salió solo en Pléistéishon cinco y Équis Box Series. La versión de PC llega más adelante.",
    ["Salió solo en PS5 y Xbox Series", "La versión de PC llega más adelante"],
    "¿Acertaste? Y otro dato: ese tráiler tiene el récord Guinness del videojuego más visto en un día.",
    [("Dato extra: el tráiler tiene", 52, "white"), ("RÉCORD GUINNESS", 96, "orange"), ("del videojuego más visto en 24 horas", 50, "white")])

specs["rof3"] = rof("pixel_curioso_rof3",
    "SOLO UNO", "de estos datos es falso",
    "Solo uno de estos datos es falso. Y te va a costar encontrarlo.",
    [("Uno: GTA 5 vendió más de doscientos treinta millones de copias.", "GTA 5 vendió más de", "230 MILLONES DE COPIAS"),
     ("Dos: GTA 6 transcurre en Los Santos.", "GTA 6 transcurre en", "LOS SANTOS"),
     ("Tres: GTA 5 ganó más plata que cualquier película de la historia.", "GTA 5 ganó más plata que", "CUALQUIER PELÍCULA")],
    1,
    "El falso es el dos. GTA 6 transcurre en Váis Síti, en el estado ficticio de Leonida.",
    ["Transcurre en Vice City", "en el estado ficticio de Leonida"],
    "¿Acertaste? Y sí: el tres es real. Para dos mil dieciocho, GTA 5 ya había generado unos seis mil millones de dólares, más que cualquier película.",
    [("Para 2018, GTA 5 ya había generado", 52, "white"), ("US$ 6.000 M", 120, "orange"), ("más que cualquier película", 52, "white")])

specs["rof4"] = rof("pixel_curioso_rof4",
    "UNO ES MENTIRA", "¿lo detectás?",
    "Uno de estos datos de GTA 6 es mentira. ¿Lo detectás antes del final?",
    [("Uno: la edición estándar de GTA 6 sale cincuenta y nueve con noventa y nueve dólares.", "La edición estándar sale", "US$ 59,99"),
     ("Dos: la saga GTA ya vendió casi cuatrocientos setenta y cinco millones de juegos.", "La saga GTA ya vendió casi", "475 MILLONES"),
     ("Tres: Váis Síti está inspirada en Miami.", "Vice City está inspirada en", "MIAMI")],
    0,
    "El falso es el uno. La edición estándar sale setenta y nueve con noventa y nueve dólares, veinte más.",
    ["Sale US$ 79,99", "veinte dólares más"],
    "¿Acertaste? Con los casi cuatrocientos setenta y cinco millones de juegos vendidos, GTA es una de las sagas más vendidas de la historia.",
    [("La saga GTA ya vendió casi", 52, "white"), ("475 MILLONES", 120, "orange"), ("de juegos en todo el mundo", 52, "white")])

specs["salario"] = {"slug": "pixel_curioso_gta6_dias_de_trabajo", "scenes": [
    {"say": "En Argentina hay que trabajar ocho días para pagar GTA 6. En Uruguay, menos de tres.",
     "els": [{"type": "text", "t": "EN ARGENTINA:", "y": 440, "size": 96, "at": 0.0},
             {"type": "text", "t": "8 DÍAS DE TRABAJO", "y": 580, "size": 110, "color": "orange", "at": 0.0},
             {"type": "text", "t": "para pagar GTA 6", "y": 700, "size": 70, "font": "bold", "at": 0.0},
             {"type": "pop", "t": "EN URUGUAY, MENOS DE 3", "y": 900, "size": 58, "at": 3.2}]},
    {"say": "Hicimos la cuenta con el salario mínimo de cada país, en días hábiles de trabajo.",
     "els": [{"type": "text", "t": "La cuenta:", "y": 440, "size": 70, "font": "bold", "color": "dim", "at": 0.1},
             {"type": "text", "t": "SALARIO MÍNIMO", "y": 580, "size": 110, "color": "teal", "at": 0.4},
             {"type": "text", "t": "en días hábiles de trabajo", "y": 700, "size": 64, "font": "bold", "at": 1.0},
             {"type": "text", "t": "Precio oficial: US$ 79,99", "y": 840, "size": 54, "font": "bold", "color": "dim", "at": 1.8}]},
    {"say": "Uruguay, dos coma ocho días. Chile, casi tres. México, tres coma tres. Colombia, casi cuatro.",
     "els": [{"type": "text", "t": "DÍAS PARA PAGARLO", "y": 410, "size": 80, "at": 0.1},
             {"type": "bar", "label": "Uruguay", "val": 2.8, "max": 8.5, "dec": 1, "suffix": " días", "y": 500, "color": "teal", "at": 0.4},
             {"type": "bar", "label": "Chile", "val": 2.9, "max": 8.5, "dec": 1, "suffix": " días", "y": 680, "color": "teal", "at": 1.6},
             {"type": "bar", "label": "México", "val": 3.3, "max": 8.5, "dec": 1, "suffix": " días", "y": 860, "color": "orange", "at": 2.8},
             {"type": "bar", "label": "Colombia", "val": 3.8, "max": 8.5, "dec": 1, "suffix": " días", "y": 1040, "color": "orange", "at": 4.0}]},
    {"say": "Y Argentina: con los impuestos y el sueldo mínimo más bajo de la lista, ocho días y medio.",
     "els": [{"type": "text", "t": "¿Y ARGENTINA?", "y": 440, "size": 110, "at": 0.1},
             {"type": "count", "to": 8.5, "dec": 1, "suffix": " DÍAS", "y": 640, "size": 160, "color": "pink", "at": 0.8, "dur": 2.0},
             {"type": "text", "t": "con impuestos: US$ 96,79", "y": 790, "size": 54, "font": "bold", "color": "dim", "at": 2.4},
             {"type": "pop", "t": "CASI 3 VECES MÁS QUE URUGUAY", "y": 960, "size": 50, "at": 3.6}]},
    {"say": "¿Y en tu país cuántos días son? Dejalo en los comentarios.",
     "els": [{"type": "text", "t": "¿Y EN TU PAÍS?", "y": 500, "size": 120, "color": "teal", "at": 0.1},
             {"type": "text", "t": "Dejalo en los comentarios", "y": 680, "size": 60, "font": "bold", "at": 0.8}]}]}

specs["vistas"] = {"slug": "pixel_curioso_gta6_40mil_millones", "scenes": [
    {"say": "Antes de salir, cada persona del planeta ya había visto GTA 6 cinco veces. En promedio.",
     "els": [{"type": "text", "t": "CADA PERSONA", "y": 440, "size": 110, "at": 0.0},
             {"type": "text", "t": "DEL PLANETA", "y": 570, "size": 110, "at": 0.0},
             {"type": "text", "t": "LO VIO 5 VECES", "y": 720, "size": 120, "color": "orange", "at": 0.0},
             {"type": "pop", "t": "ANTES DE QUE SALIERA", "y": 920, "size": 58, "at": 3.0}]},
    {"say": "Una semana antes del lanzamiento, YouTube contó cuarenta mil millones de vistas en videos de GTA 6.",
     "els": [{"type": "text", "t": "Vistas en YouTube antes de salir", "y": 440, "size": 58, "font": "bold", "color": "dim", "at": 0.1},
             {"type": "count", "to": 40000, "suffix": " M", "y": 620, "size": 160, "color": "orange", "at": 0.6, "dur": 2.4},
             {"type": "text", "t": "(40 mil millones)", "y": 770, "size": 60, "font": "bold", "at": 3.0}]},
    {"say": "En la Tierra somos unos ocho mil doscientos millones. Hacé la cuenta: casi cinco vistas por persona.",
     "els": [{"type": "text", "t": "40.000 M de vistas", "y": 460, "size": 84, "color": "orange", "at": 0.1},
             {"type": "text", "t": "entre 8.200 M de personas", "y": 590, "size": 84, "color": "teal", "at": 1.6},
             {"type": "text", "t": "≈ 5 VISTAS", "y": 760, "size": 140, "at": 3.6},
             {"type": "text", "t": "por cada habitante del planeta", "y": 890, "size": 52, "font": "bold", "at": 4.2}]},
    {"say": "Y solo el primer tráiler sumó más de noventa millones de vistas en su primer día. Récord Guinness.",
     "els": [{"type": "text", "t": "SOLO EL PRIMER TRÁILER", "y": 440, "size": 84, "at": 0.1},
             {"type": "count", "to": 90, "prefix": "+", "suffix": " MILLONES", "y": 620, "size": 120, "color": "orange", "at": 0.6, "dur": 1.8},
             {"type": "text", "t": "en 24 horas", "y": 760, "size": 64, "font": "bold", "at": 1.8},
             {"type": "pop", "t": "RÉCORD GUINNESS", "y": 940, "size": 64, "at": 3.4}]},
    {"say": "¿Cuántas de esas vistas son tuyas? Confesá en los comentarios.",
     "els": [{"type": "text", "t": "¿CUÁNTAS", "y": 480, "size": 120, "at": 0.1},
             {"type": "text", "t": "SON TUYAS?", "y": 610, "size": 120, "color": "teal", "at": 0.35},
             {"type": "text", "t": "Confesá en los comentarios", "y": 770, "size": 60, "font": "bold", "at": 1.0}]}]}

specs["13anios"] = {"slug": "pixel_curioso_13_anios_espera", "scenes": [
    {"say": "Si naciste el día que salió GTA 5, hoy ya tenés trece años.",
     "els": [{"type": "text", "t": "SI NACISTE", "y": 430, "size": 110, "at": 0.0},
             {"type": "text", "t": "CUANDO SALIÓ GTA 5", "y": 560, "size": 96, "color": "teal", "at": 0.0},
             {"type": "text", "t": "hoy ya tenés", "y": 700, "size": 70, "font": "bold", "at": 1.6},
             {"type": "count", "to": 13, "suffix": " AÑOS", "y": 860, "size": 150, "color": "orange", "at": 2.2, "dur": 1.2}]},
    {"say": "GTA 5 salió en septiembre de dos mil trece. GTA 6, en noviembre de dos mil veintiséis. Trece años y dos meses de espera.",
     "els": [{"type": "text", "t": "GTA 5", "y": 430, "size": 90, "color": "teal", "at": 0.1},
             {"type": "text", "t": "septiembre 2013", "y": 530, "size": 64, "font": "bold", "at": 0.5},
             {"type": "text", "t": "GTA 6", "y": 680, "size": 90, "color": "orange", "at": 2.6},
             {"type": "text", "t": "noviembre 2026", "y": 780, "size": 64, "font": "bold", "at": 3.0},
             {"type": "pop", "t": "13 AÑOS Y 2 MESES", "y": 960, "size": 62, "at": 5.0}]},
    {"say": "En ese tiempo, GTA 5 vendió más de doscientos treinta millones de copias. Una cada treinta y cinco habitantes del planeta.",
     "els": [{"type": "text", "t": "MIENTRAS TANTO, GTA 5 VENDIÓ", "y": 430, "size": 64, "at": 0.1},
             {"type": "count", "to": 230, "prefix": "+", "suffix": " M", "y": 600, "size": 160, "color": "orange", "at": 0.6, "dur": 2.0},
             {"type": "text", "t": "de copias", "y": 740, "size": 64, "font": "bold", "at": 1.6},
             {"type": "pop", "t": "1 CADA 35 PERSONAS", "y": 920, "size": 60, "at": 4.2}]},
    {"say": "Salió en tres generaciones de consolas, y para dos mil dieciocho ya había generado más plata que cualquier película.",
     "els": [{"type": "text", "t": "3 GENERACIONES", "y": 440, "size": 104, "color": "teal", "at": 0.1},
             {"type": "text", "t": "de consolas", "y": 560, "size": 64, "font": "bold", "at": 0.5},
             {"type": "text", "t": "y más plata que", "y": 720, "size": 64, "font": "bold", "at": 2.6},
             {"type": "text", "t": "CUALQUIER PELÍCULA", "y": 840, "size": 96, "color": "orange", "at": 3.2}]},
    {"say": "¿Cuántos años tenías vos cuando salió GTA 5? Contame en los comentarios.",
     "els": [{"type": "text", "t": "¿CUÁNTOS AÑOS", "y": 480, "size": 110, "at": 0.1},
             {"type": "text", "t": "TENÍAS VOS?", "y": 610, "size": 120, "color": "teal", "at": 0.35},
             {"type": "text", "t": "Contame en los comentarios", "y": 770, "size": 60, "font": "bold", "at": 1.0}]}]}

for k, v in specs.items():
    json.dump(v, open(f"specs/{k}.json", "w"), ensure_ascii=False, indent=1)
print(list(specs))
