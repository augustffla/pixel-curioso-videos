import json
def T(t, y, size=80, color="white", at=0.2, font="black"):
    return {"type": "text", "t": t, "y": y, "size": size, "color": color, "at": at, "font": font}
def tag(t): return {"type": "tag", "t": t, "at": 0.1}
def pop(t, y=700, at=1.0, size=60): return {"type": "pop", "t": t, "y": y, "at": at, "size": size}
def S(say, els, mn=5.0, **k): return {"say": say, "els": els, "min": mn, "noauto": True, **k}
def H(say, n, titulo, cap):  # cabecera de cada ronda
    return S(say, [T(f"RONDA {n}", 300, 150, "orange", 0.0), T(titulo, 520, 110, "white", 0.5)], 4.0, chapter=cap)
def Q(say, n, l1):  # pregunta con cuenta 3-2-1
    return S(say, [tag(f"RONDA {n}"), T(l1, 280, 104, "white", 0.1), T("¿MIAMI O MONTEVIDEO?", 450, 84, "teal", 0.9)], 4.0, cd=True)
def D(say, n, gana, a, b, p=None, a3=4.5):
    col = "orange" if gana == "MONTEVIDEO" else "pink"
    e = [tag(f"RONDA {n}"), T("MÁS CARO EN", 220, 64, "white", 0.0, "bold"), T(gana, 360, 160, col, 0.1),
         T(f"Miami {a}", 560, 84, "white", 1.6, "bold"), T(f"Montevideo {b}", 680, 84, "teal", 2.6, "bold")]
    if p: e.append(pop(p, 860, a3, 62))
    return S(say, e, 5.5)
def E(say, n, l1, l2=None, p=None, a2=1.5, a3=3.5):
    e = [tag(f"RONDA {n}"), T(l1, 320, 110, "orange", 0.1)]
    if l2: e.append(T(l2, 490, 76, "white", a2, "bold"))
    if p: e.append(pop(p, 680, a3, 62))
    return S(say, e, 5.0)

# Datos (verificados el 20/12/2026; todo aproximado, en dólares):
# Big Mac: índice de The Economist, julio 2026 (La Nación 04/08 y 06/08, Bloomberg Línea 10/08): EE.UU. 6,22; Uruguay 8,94; México 6,27; Argentina 5,91.
# Nafta: Florida 3,31 US$/galón el 13/12 (AAA vía mysuncoast 14/12) = 0,87 US$/l; Uruguay súper 95 a $87,01 desde el 1/12 (datosuruguay) = ~2,09 US$/l
#        (cambio 41,57); citycost dic-2026 Montevideo 2,12; livingcost Miami 0,90 / Montevideo 1,95.
# Resto: livingcost.org Miami vs Montevideo (jun-2026) + citycost.org Montevideo (dic-2026) + wise.com Miami (2026):
#   alquiler 1 dorm. centro Miami 2.394 (wise 2.920) / Mvd 674 (citycost 736); cerveza bar Miami 8,04 (wise 8) / Mvd 4,73 (citycost 3,70);
#   jeans Miami 52,6 / Mvd 90,1 (citycost 92,4); cine Miami 17,7 / Mvd 11,7 (citycost 11,84); Coca 2 l Miami 3,21 / Mvd 4,10;
#   gimnasio Miami 83,6 / Mvd 48,7 (citycost 47,9); combo comida rápida Miami 13,9 / Mvd 14,4 (citycost 15,1);
#   zapatillas Miami 106 / Mvd 134 (citycost 127); sueldo neto Miami 4.242 (wise 4.222) / Mvd 1.302 (citycost 1.119).
sc = [
 S("Váis Síti está inspirada en Miami. Y yo, que soy uruguayo, quise saber: ¿dónde es más caro vivir, en Miami o en Montevideo? Y el último resultado, te aviso, duele.",
   [T("MIAMI", 230, 170, "pink", 0.0), T("vs MONTEVIDEO", 420, 140, "teal", 0.0), T("¿dónde es más caro vivir?", 590, 80, "white", 0.8, "bold"),
    pop("el último resultado duele", 790, 7.0, 60)], 6.0, chapter="Intro"),
 S("Son diez rondas. En cada una te digo algo que comprás todos los días, y vos adivinás dónde sale más caro: en la Váis Síti real, o en Uruguay. Anotá cuántas acertás.",
   [T("10 RONDAS", 280, 150, "orange", 0.1), T("¿MIAMI O MONTEVIDEO?", 460, 90, "white", 1.4), pop("anotá tu puntaje", 660, 6.0, 60)], 5.0),
 S("Ojo: son precios aproximados, en dólares, de este año. Pueden cambiar un poco según dónde compres.",
   [T("PRECIOS APROXIMADOS", 320, 120, "teal", 0.1), T("en dólares · 2026", 490, 80, "white", 1.4, "bold")], 4.5),
 # 1 Big Mac
 H("Ronda uno. La hamburguesa.", 1, "LA HAMBURGUESA", "Ronda 1: La hamburguesa"),
 S("Una Big Mac, la hamburguesa de McDonald's. ¿Dónde sale más cara: en Estados Unidos, o en Uruguay?",
   [tag("RONDA 1"), T("UNA BIG MAC", 280, 120, "white", 0.1), T("¿EE. UU. O URUGUAY?", 450, 84, "teal", 0.9)], 4.0, cd=True),
 S("En Uruguay. Según el índice Big Mac de este año, en Uruguay sale unos ocho dólares con noventa. En Estados Unidos, unos seis con veinte.",
   [tag("RONDA 1"), T("MÁS CARO EN", 220, 64, "white", 0.0, "bold"), T("URUGUAY", 360, 160, "orange", 0.1),
    T("EE. UU. ≈ US$ 6,20", 560, 84, "white", 2.0, "bold"), T("Uruguay ≈ US$ 8,90", 680, 84, "teal", 3.0, "bold")], 5.5),
 E("Y no es por poco: es una de las más caras del mundo. En México sale casi lo mismo que en Estados Unidos, y en Argentina, un poco menos: unos cinco con noventa.",
   1, "DE LAS MÁS CARAS", "México ≈ US$ 6,30 · Argentina ≈ US$ 5,90", "del mundo", 3.0, 1.6),
 # 2 alquiler
 H("Ronda dos. El alquiler.", 2, "EL ALQUILER", "Ronda 2: El alquiler"),
 Q("Alquilar un departamento de un dormitorio, en el centro de la ciudad. ¿Dónde pagás más?", 2, "UN DEPARTAMENTO"),
 D("En Miami, y por goleada. En el centro de Miami pagás unos dos mil cuatrocientos dólares por mes, o más. En Montevideo, unos setecientos.",
   2, "MIAMI", "≈ US$ 2.400", "≈ US$ 700", "por mes"),
 E("O sea: con lo que pagás un mes en Miami, en Montevideo pagás más de tres meses de alquiler.", 2, "1 MES EN MIAMI", "= más de 3 meses en Montevideo"),
 # 3 nafta
 H("Ronda tres. La nafta.", 3, "LA NAFTA", "Ronda 3: La nafta"),
 Q("Un litro de nafta para el auto. ¿Dónde sale más caro llenar el tanque?", 3, "UN LITRO DE NAFTA"),
 D("En Uruguay, y por mucho. En Florida, el litro sale menos de un dólar. En Uruguay, el litro de súper anda en ochenta y siete pesos: unos dos dólares.",
   3, "URUGUAY", "≈ US$ 0,90", "≈ US$ 2,10", "el litro"),
 E("Más del doble. Llenar un tanque de cincuenta litros en Uruguay te sale más de cien dólares. En Florida, menos de cincuenta.",
   3, "MÁS DEL DOBLE", "tanque de 50 litros", "Uruguay +US$ 100 · Florida -US$ 50", 1.4, 3.6),
 # 4 cerveza
 H("Ronda cuatro. La cerveza.", 4, "LA CERVEZA", "Ronda 4: La cerveza"),
 Q("Una cerveza de medio litro, en un bar. ¿Miami o Montevideo?", 4, "UNA CERVEZA EN UN BAR"),
 D("En Miami. Allá te cobran unos ocho dólares. En Montevideo, menos de cinco.", 4, "MIAMI", "≈ US$ 8", "menos de US$ 5"),
 # 5 jeans
 H("Ronda cinco. Los jeans.", 5, "LOS JEANS", "Ronda 5: Los jeans"),
 Q("Unos jeans de marca. ¿Dónde los pagás más caros?", 5, "UNOS JEANS DE MARCA"),
 D("En Montevideo. Unos jeans de marca salen unos noventa dólares en Uruguay. En Miami, unos cincuenta.", 5, "MONTEVIDEO", "≈ US$ 50", "≈ US$ 90"),
 E("Casi el doble. Ahora entendés por qué la valija siempre vuelve de Miami más llena de lo que fue.", 5, "CASI EL DOBLE", "por eso la valija vuelve llena"),
 # mitad
 S("Vamos por la mitad. ¿Cuántas llevás? Por ahora, en lo caro, Uruguay le gana a Miami tres a dos. Y lo que viene es más parejo.",
   [T("MITAD DEL CAMINO", 260, 120, "orange", 0.1), T("¿cuántas llevás?", 420, 84, at=1.5, font="bold"),
    T("URUGUAY 3 · MIAMI 2", 600, 100, "teal", 4.0)], 5.0),
 # 6 cine
 H("Ronda seis. El cine.", 6, "EL CINE", "Ronda 6: El cine"),
 Q("Una entrada de cine, para una persona. ¿Dónde sale más?", 6, "UNA ENTRADA DE CINE"),
 D("En Miami: unos dieciocho dólares. En Montevideo, unos doce.", 6, "MIAMI", "≈ US$ 18", "≈ US$ 12"),
 # 7 coca
 H("Ronda siete. El refresco.", 7, "EL REFRESCO", "Ronda 7: El refresco"),
 Q("Una Coca-Cola de dos litros, en el supermercado. ¿Miami o Montevideo?", 7, "UNA COCA DE 2 LITROS"),
 D("En Montevideo: unos cuatro dólares. En Miami, unos tres con veinte. Sí: el refresco sale más caro en Uruguay.", 7, "MONTEVIDEO", "≈ US$ 3,20", "≈ US$ 4,10"),
 # 8 gimnasio
 H("Ronda ocho. El gimnasio.", 8, "EL GIMNASIO", "Ronda 8: El gimnasio"),
 Q("Un mes de gimnasio. ¿Dónde pagás más?", 8, "UN MES DE GIMNASIO"),
 D("En Miami: unos ochenta dólares por mes. En Montevideo, menos de cincuenta.", 8, "MIAMI", "≈ US$ 80", "menos de US$ 50"),
 S("Ojo, que las dos últimas son las más difíciles. Y después viene el resultado que te prometí, el que duele.",
   [T("LAS MÁS DIFÍCILES", 300, 120, "orange", 0.1), T("y después, el que duele", 470, 84, at=2.5, font="bold")], 4.5),
 # 9 combo
 H("Ronda nueve. El combo.", 9, "EL COMBO", "Ronda 9: El combo"),
 Q("Un combo de comida rápida, con hamburguesa, papas y refresco. ¿Dónde sale más caro?", 9, "UN COMBO DE COMIDA RÁPIDA"),
 D("Casi empate. Pero gana Montevideo, por poquito: unos catorce dólares y medio, contra casi catorce en Miami.", 9, "MONTEVIDEO", "≈ US$ 14", "≈ US$ 14,50", "por poquito"),
 E("Sí: comer rápido sale más caro en Uruguay.", 9, "MÁS CARO EN URUGUAY", "que en Miami, la Vice City real"),
 # 10 zapatillas
 H("Ronda diez. Las zapatillas.", 10, "LAS ZAPATILLAS", "Ronda 10: Las zapatillas"),
 Q("Y la última: unas zapatillas deportivas de marca. ¿Miami o Montevideo?", 10, "ZAPATILLAS DE MARCA"),
 D("En Montevideo: unos ciento treinta dólares. En Miami, unos ciento cinco.", 10, "MONTEVIDEO", "≈ US$ 105", "≈ US$ 130"),
 S("Resultado final: de diez cosas, seis salen más caras en Uruguay. Miami gana solo en el alquiler, la cerveza, el cine y el gimnasio.",
   [T("RESULTADO FINAL", 220, 110, "white", 0.1), T("URUGUAY 6", 400, 150, "orange", 1.6), T("MIAMI 4", 570, 130, "pink", 2.4),
    T("alquiler · cerveza · cine · gimnasio", 730, 64, "white", 4.5, "bold")], 6.0, chapter="Resultado"),
 S("Y ahora, lo que duele: el sueldo. En Miami, el sueldo promedio, ya sin impuestos, ronda los cuatro mil doscientos dólares por mes. En Montevideo, entre mil cien y mil trescientos.",
   [T("LO QUE DUELE", 220, 110, "pink", 0.1), T("EL SUELDO", 380, 150, "orange", 1.4),
    T("Miami ≈ US$ 4.200", 560, 84, "white", 5.0, "bold"), T("Montevideo ≈ US$ 1.100 a 1.300", 680, 84, "teal", 8.0, "bold")], 6.0),
 S("Entonces, esas zapatillas en Miami son menos del tres por ciento del sueldo. En Montevideo, el diez por ciento o más. Unas cuatro veces más de tu sueldo, por las mismas zapatillas.",
   [T("LAS MISMAS ZAPATILLAS", 220, 100, "white", 0.1), T("Miami: menos del 3 %", 400, 96, "pink", 2.0), T("Montevideo: 10 % o más", 560, 96, "orange", 4.5),
    pop("4 veces más de tu sueldo", 760, 8.0, 64)], 6.0),
 S("¿Cuántas acertaste? De cero a tres, nunca fuiste a Miami. De cuatro a siete, vas bien. Y de ocho a diez, sos un experto en precios.",
   [T("¿CUÁNTAS ACERTASTE?", 180, 100, at=0.1), T("0 a 3 · nunca fuiste a Miami", 360, 74, "dim", 2.5, "bold"),
    T("4 a 7 · vas bien", 480, 74, "teal", 4.5, "bold"), T("8 a 10 · EXPERTO EN PRECIOS", 610, 96, "orange", 6.0)], 6.0, chapter="Tu puntaje"),
 S("Dejá tu puntaje en los comentarios, y contame: ¿en tu país qué sale más caro que en Miami? Decime de dónde sos. Suscribite a Píxel Curioso: todos los días hay datos nuevos de GTA.",
   [T("¿Y EN TU PAÍS?", 260, 130, "teal", 0.1), pop("DECIME DE DÓNDE SOS", 460, 2.5, 70), T("PIXEL CURIOSO · suscribite", 650, 68, at=7.0, font="bold")], 6.0),
]
CLIPS = ["h463.mp4", "h742.mp4", "h806.mp4", "h275.mp4", "h521.mp4", "h502.mp4", "h555.mp4", "h175.mp4", "h396.mp4", "h237.mp4", "h146.mp4", "h378.mp4", "h791.mp4", "h174.mp4", "h273.mp4", "h751.mp4", "h206.mp4", "h837.mp4", "h118.mp4", "h229.mp4", "h851.mp4", "h283.mp4", "h483.mp4", "h663.mp4", "h661.mp4", "h701.mp4", "h474.mp4", "h519.mp4", "h278.mp4", "h341.mp4", "h233.mp4", "h388.mp4", "h484.mp4", "h214.mp4", "h513.mp4", "h096.mp4", "h090.mp4", "h172.mp4", "h607.mp4", "h043.mp4", "h093.mp4", "h173.mp4", "h610.mp4"]
CLIPS = CLIPS[14:] + CLIPS[:14]  # los 43 revisados el 9/12, en otro orden que el 18/12
for i_, c_ in enumerate(sc): c_["clip"] = CLIPS[i_ % len(CLIPS)]
json.dump({"slug": "pixel_curioso_miami_vs_montevideo", "bg_tags": ["ciudad", "playa", "noche", "skyline"], "scenes": sc},
          open("../specs/long14.json", "w"), ensure_ascii=False, indent=1)
json.dump({"bg_tags": ["skyline", "playa", "noche"],
 "A": {"lines": [["MIAMI vs URUGUAY", 160, "white"]], "pills": [["10 PRECIOS", "pink"]], "bottom": ["¿adivinás quién gana?", 100, "orange"]},
 "B": {"lines": [["US$ 8,90", 300, "orange"], ["UNA BIG MAC", 150, "white"]], "pills": [], "bottom": ["en Uruguay", 110, "teal"]},
 "C": {"lines": [["ADIVINÁ", 230, "pink"], ["EL PRECIO", 170, "white"]], "pills": [], "bottom": ["Miami o Montevideo", 100, "teal"]}},
 open("../specs/long14_mini.json", "w"), ensure_ascii=False, indent=1)
print(len(sc), "escenas,", sum(len(s["say"].split()) for s in sc), "palabras")
