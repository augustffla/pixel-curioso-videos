import json
def T(t, y, size=80, color="white", at=0.0, font="black"): return {"type": "text", "t": t, "y": y, "size": size, "color": color, "at": at, "font": font}
def P(t, y, at=0.1, size=100): return {"type": "pop", "t": t, "y": y, "at": at, "size": size}
def C(to, y, at=0.6, suffix="", prefix="", size=130, color="orange", dur=1.4): return {"type": "count", "to": to, "y": y, "at": at, "suffix": suffix, "prefix": prefix, "size": size, "color": color, "dur": dur}
s1 = {"slug": "pixel_curioso_brian_15mil_frases", "bg_tags": ["casas", "barrio", "muelle", "atardecer"], "scenes": [
 {"say": "Si escucharas una frase por minuto de un solo personaje de GTA 6, sin dormir, tardarías más de diez días.",
  "els": [T("1 FRASE POR MINUTO", 440, 92, "white"), T("SIN DORMIR", 590, 80, "teal"), T("+10 DÍAS", 740, 150, "orange")]},
 {"say": "Porque el actor que le pone la voz a Brian dice que grabó unas quince mil frases.",
  "els": [T("LA VOZ DE BRIAN GRABÓ", 440, 80, "teal", 0.1), C(15000, 630, 0.8, " FRASES", "≈", 130)]},
 {"say": "Y Brian ni siquiera es protagonista. Es el casero de Yéison, el que le da trabajo al principio de la historia.",
  "els": [P("NO ES PROTAGONISTA", 450, 0.3, 80), T("es el casero de Jason", 620, 70, "white", 2.6, "bold"), T("y su primer jefe", 720, 70, "orange", 4.0, "bold")]},
 {"say": "Lo que dice cambia según lo que hagas vos. Por eso hacen falta tantas frases.",
  "els": [T("LO QUE DICE CAMBIA", 450, 96, "white", 0.1), T("según lo que hagas vos", 600, 72, "teal", 1.4, "bold")]},
 {"say": "Si escucharas una cada diez segundos, igual tardarías más de cuarenta horas.",
  "els": [T("1 FRASE CADA 10 SEGUNDOS", 450, 80, "white", 0.1), T("+40 HORAS", 640, 140, "orange", 2.0)]},
 {"say": "¿Qué personaje de GTA 6 te gustaría escuchar más? Comentá.",
  "els": [T("¿Y VOS?", 450, 130, "teal", 0.1), T("¿qué personaje", 610, 70, "white", 0.5, "bold"), T("querés escuchar más?", 700, 70, "white", 0.5, "bold"), T("comentá", 810, 62, "dim", 1.0, "bold")]},
]}
s2 = {"slug": "pixel_curioso_rof_tenis", "bg_tags": ["deportivo", "ciudad", "skyline", "techo"], "scenes": [
 {"say": "¿Real o falso? En GTA 6 podés jugar al tenis.", "cd": True,
  "els": [T("¿REAL O FALSO?", 440, 116, "orange"), T("En GTA 6 podés jugar al", 600, 72, "white", 0, "bold"), T("TENIS", 730, 140, "teal", 0)]},
 {"say": "Falso. Rockstar lo planeó, pero lo sacó porque no estaba a la altura de lo que querían.",
  "els": [P("FALSO", 440, 0.1, 110), T("lo planearon", 610, 72, "white", 0.9, "bold"), T("Y LO SACARON", 730, 96, "orange", 2.2)]},
 {"say": "Y no fue lo único. También sacaron ir al cine y al teatro, decorar tu casa, fabricar objetos, y arrastrarte por el piso.",
  "els": [T("TAMBIÉN SE CORTÓ:", 430, 84, "teal", 0.1), T("CINE Y TEATRO", 560, 80, "orange", 1.8), T("DECORAR TU CASA", 660, 80, "orange", 3.4), T("FABRICAR OBJETOS", 760, 80, "orange", 4.6), T("ARRASTRARTE", 860, 80, "orange", 5.8)]},
 {"say": "Lo que sí quedó en el juego es el minigolf.",
  "els": [T("LO QUE SÍ QUEDÓ", 450, 100, "teal", 0.1), P("MINIGOLF", 630, 1.2, 110)]},
 {"say": "¿Cuál te hubiera gustado que dejaran? Comentá.",
  "els": [T("¿CUÁL QUERÍAS?", 470, 110, "teal", 0.1), T("comentá", 630, 66, "white", 0.6, "bold")]},
]}
for k, c in enumerate(["c195.mp4", "c007.mp4", "c821.mp4", "c710.mp4", "c360.mp4", "c630.mp4"]): s1["scenes"][k]["clip"] = c  # c027 (mapa) y c167 (wasted) descartados
for k, c in enumerate(["c742.mp4", "c680.mp4", "c732.mp4", "c169.mp4", "c133.mp4"]): s2["scenes"][k]["clip"] = c
for s, f in ((s1, "specs/brian15mil.json"), (s2, "specs/rof_tenis.json")): json.dump(s, open(f, "w"), ensure_ascii=False, indent=1)
print("ok")
