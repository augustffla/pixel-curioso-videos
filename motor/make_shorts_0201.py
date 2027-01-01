import json
def T(t, y, size=80, color="white", at=0.0, font="black"): return {"type": "text", "t": t, "y": y, "size": size, "color": color, "at": at, "font": font}

# 12:00 (2/1) — países: qué hora es en tu país cuando en la Florida de GTA 6 son las 10 (enero).
# Base de husos horarios IANA (zoneinfo, 02/01/2027 15:00 UTC): America/New_York 10:00 (-05), Bogota 10:00 (-05), Lima 10:00 (-05),
#   Montevideo 12:00 (-03), Buenos_Aires 12:00 (-03), Santiago 12:00 (-03, horario de verano), Mexico_City 09:00 (-06), Madrid 16:00 (+01).
# Chile: pauta.cl 12/12/2026: el verano (UTC-3) termina el sábado 3/4/2027 y vuelve a UTC-4 → "en verano".
# México: Expansión 27/10/2025 + time.is 28/10/2022: sin horario de verano desde 2022 (salvo frontera).
s1 = {"slug": "pixel_curioso_hora_paises", "bg_tags": ["avion", "ciudad"], "scenes": [
 {"say": "Colombia y Perú tienen la misma hora que la Florida de GTA 6.", "noauto": True, "one_clip": True, "clip": "c345.mp4",
  "els": [T("MISMA HORA", 430, 150, "white"), T("QUE GTA 6", 610, 150, "orange", 0.15),
          {"type": "flag", "codes": ["co", "pe"], "at": 0.6, "x": 540, "y": 860, "w": 200}]},
 {"say": "Cuando en Miami son las diez de la mañana, en Bogotá y en Lima también.", "bg": "dark", "noauto": True,
  "els": [T("10:00", 470, 200, "teal", 0.0), T("Florida · Colombia · Perú", 680, 64, "white", 0.8, "bold")]},
 {"say": "Pero en Uruguay, Argentina y Chile ya son las doce: dos horas más.", "bg": "dark", "noauto": True,
  "els": [{"type": "flag", "codes": ["uy", "ar"], "at": 0.2, "x": 540, "y": 420, "w": 200}, T("12:00", 650, 200, "orange", 0.9),
          T("+2 horas", 840, 90, "white", 2.2), T("(Chile, en verano)", 960, 52, "white", 2.6, "bold")]},
 {"say": "México va para atrás: allá todavía son las nueve.", "bg": "dark", "noauto": True,
  "els": [{"type": "flag", "codes": ["mx"], "at": 0.2, "x": 540, "y": 430, "w": 240}, T("09:00", 660, 200, "teal", 0.7), T("-1 hora", 850, 90, "white", 1.5)]},
 {"say": "Y en España ya son las cuatro de la tarde.", "bg": "dark", "noauto": True,
  "els": [{"type": "flag", "codes": ["es"], "at": 0.2, "x": 540, "y": 430, "w": 240}, T("16:00", 660, 200, "orange", 0.6), T("+6 horas", 850, 90, "white", 1.4)]},
 {"say": "¿Cuántas horas le llevás a GTA 6 en tu país? Decime de dónde sos.", "noauto": True, "one_clip": True, "clip": "c354.mp4",
  "els": [T("¿Y EN TU PAÍS?", 470, 130, "teal", 0.1), T("¿QUÉ HORA ES?", 640, 130, "orange", 0.6), T("decime de dónde sos", 800, 66, "white", 1.4, "bold")]},
]}

# 17:00 (2/1) — frase sin terminar + secreto: el teclado que toca la música de Vice City.
# tposegaming 22/12 + gamingdeputy 22/12: estudio de grabación en el garaje de una casa con cancha de básquet en Vespucci Island (Vice City);
#   teclado TAKIO + batería; "Demo": cada vez que interactuás suena la siguiente: Soviet Connection (GTA IV), la musiquita del camión de
#   helados Mr. Whoopee (GTA III y Vice City), el tema de inicio de GTA Vice City (2002). También en Simply Sound y una casa de Capri.
#   Lucía también lo puede tocar. Sin premio.
s2 = {"slug": "pixel_curioso_teclado_vice_city", "bg_tags": ["ciudad", "noche"], "scenes": [
 {"say": "En GTA 6 hay un teclado. Y toca la música del Vice City viejo.", "noauto": True, "one_clip": True, "clip": "c354.mp4",
  "els": [T("UN TECLADO", 430, 150, "white"), T("QUE TOCA...", 610, 140, "orange", 0.15), T("la música del Vice City viejo", 780, 60, "white", 0.5, "bold")]},
 {"say": "Está en un estudio, en el garaje de una casa con cancha de básquet.", "noauto": True, "one_clip": True, "clip": "c010.mp4",
  "els": [T("UN GARAJE", 440, 130, "teal", 0.2), T("con cancha de básquet", 600, 66, "white", 1.4, "bold")]},
 {"say": "Tocás la demo, y cada vez suena otra: la del camión de los helados de GTA 3, un tema de GTA 4…", "bg": "dark", "noauto": True,
  "els": [T("DEMO 1", 420, 110, "white", 0.3), T("camión de helados", 540, 64, "teal", 1.6, "bold"), T("DEMO 2", 700, 110, "white", 3.4), T("un tema de GTA 4", 820, 64, "teal", 4.0, "bold")]},
 {"say": "y la música de Vice City, la de dos mil dos.", "bg": "dark", "noauto": True,
  "els": [T("DEMO 3", 440, 120, "white", 0.1), T("VICE CITY", 620, 150, "orange", 0.8), T("2002", 800, 120, "white", 1.8)]},
 {"say": "¿Te acordás cómo era? Tarareala en los comentarios.", "noauto": True, "one_clip": True, "clip": "c351.mp4",
  "els": [T("¿TE ACORDÁS?", 470, 140, "teal", 0.1), T("tarareala en los comentarios", 650, 62, "white", 0.9, "bold")]},
]}
for s in (s1, s2):
    json.dump(s, open(f"../specs/{s['slug'].replace('pixel_curioso_', '')}.json", "w"), ensure_ascii=False, indent=1)
print("ok")
