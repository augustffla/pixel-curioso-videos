import json
def T(t, y, size=80, color="white", at=0.0, font="black"): return {"type": "text", "t": t, "y": y, "size": size, "color": color, "at": at, "font": font}
def P(t, y, at=0.1, size=100): return {"type": "pop", "t": t, "y": y, "at": at, "size": size}
def C(to, y, at=0.6, suffix="", prefix="", size=130, color="orange", dur=1.4): return {"type": "count", "to": to, "y": y, "at": at, "suffix": suffix, "prefix": prefix, "size": size, "color": color, "dur": dur}
s1 = {"slug": "pixel_curioso_pc_574_dias", "bg_tags": ["avion", "deportivo", "moto"], "scenes": [
 {"say": "Si jugás en PC, GTA cinco te hizo esperar quinientos setenta y cuatro días.",
  "els": [T("SI JUGÁS EN PC", 440, 100, "white"), T("574 DÍAS", 620, 170, "orange")]},
 {"say": "Pero esta semana, la empresa dueña de Rockstar borró más de siete mil versiones piratas para PC, y escribió que salían antes de su lanzamiento comercial.",
  "els": [C(7000, 450, 0.3, "", "+", 140), T("VERSIONES PIRATAS", 610, 84, "white", 0.3), T("\"antes de su", 760, 70, "teal", 4.5, "bold"), T("lanzamiento comercial\"", 850, 70, "teal", 4.5, "bold")]},
 {"say": "Si tarda lo mismo que GTA cinco, llegaría a mitad de dos mil veintiocho. Es una estimación.",
  "els": [T("¿MITAD DE 2028?", 460, 110, "orange", 0.3), T("estimación", 620, 66, "dim", 2.5, "bold")]},
 {"say": "¿Vos lo esperás en PC, o ya lo jugás en consola? Comentá.",
  "els": [T("¿PC O CONSOLA?", 470, 112, "teal", 0.1), T("comentá", 630, 66, "white", 0.6, "bold")]},
]}
s2 = {"slug": "pixel_curioso_tga_hora_pais", "bg_tags": ["noche", "avion", "atardecer"], "scenes": [
 {"say": "La música de GTA 6 va a sonar en vivo este jueves.",
  "els": [T("GTA 6 EN VIVO", 440, 130, "orange"), T("ESTE JUEVES", 620, 110, "white")]},
 {"say": "Los premios arrancan a las nueve y media de la noche en Uruguay, Argentina y Chile.",
  "els": [T("URUGUAY · ARGENTINA", 440, 72, "white", 0.1), T("· CHILE ·", 530, 72, "white", 0.1), T("21:30", 690, 170, "orange", 0.8), T("The Game Awards", 860, 66, "dim", 0.1, "bold")]},
 {"say": "En Perú y Colombia, a las siete y media. Y en México, a las seis y media.",
  "els": [T("PERÚ · COLOMBIA", 440, 80, "white", 0.1), T("19:30", 580, 130, "teal", 0.1), T("MÉXICO", 760, 80, "white", 2.6), T("18:30", 900, 130, "teal", 2.6)]},
 {"say": "Y en España... a la una y media de la madrugada del viernes.",
  "els": [T("ESPAÑA", 450, 110, "white", 0.1), T("01:30", 640, 170, "orange", 1.2), T("de la madrugada", 800, 70, "dim", 1.6, "bold")]},
 {"say": "¿A qué hora lo mirás vos? Decime de dónde sos.",
  "els": [T("¿Y EN TU PAÍS?", 470, 112, "teal", 0.1), T("decime de dónde sos", 630, 66, "white", 0.6, "bold")]},
]}
s3 = {"slug": "pixel_curioso_rof_mapa", "bg_tags": ["avion", "playa", "deportivo"], "scenes": [
 {"say": "¿Real o falso? El mapa de papel de GTA 6 se vende aparte.", "cd": True,
  "els": [T("¿REAL O FALSO?", 440, 116, "orange"), T("EL MAPA DE GTA 6", 600, 96, "white"), T("SE PAGA APARTE", 740, 96, "teal")]},
 {"say": "Real. GTA cinco lo traía en la caja. GTA 6, no.",
  "els": [P("REAL", 440, 0.1, 120), T("GTA 5: en la caja", 620, 76, "white", 1.0, "bold"), T("GTA 6: NO", 740, 110, "orange", 2.4)]},
 {"say": "Rockstar lo vende a noventa y nueve centavos de dólar.",
  "els": [T("LO VENDEN A", 450, 90, "white", 0.1), T("US$ 0,99", 630, 160, "orange", 0.8)]},
 {"say": "Pero en el Reino Unido, el envío sale unas siete veces más que el mapa.",
  "els": [T("EL ENVÍO", 450, 110, "white", 0.1), T("×7", 640, 200, "orange", 1.6), T("en el Reino Unido", 800, 66, "dim", 0.6, "bold")]},
 {"say": "¿Vos lo pagarías? Comentá.",
  "els": [T("¿LO PAGARÍAS?", 470, 112, "teal", 0.1), T("comentá", 630, 66, "white", 0.6, "bold")]},
]}
for k, c in enumerate(["c336.mp4", "c706.mp4", "c612.mp4", "c858.mp4"]): s1["scenes"][k]["clip"] = c
for k, c in enumerate(["c345.mp4", "c297.mp4", "c342.mp4", "c303.mp4", "c861.mp4"]): s2["scenes"][k]["clip"] = c
for k, c in enumerate(["c225.mp4", "c721.mp4", "c855.mp4", "c724.mp4", "c615.mp4"]): s3["scenes"][k]["clip"] = c
for s, f in ((s1, "specs/pc574.json"), (s2, "specs/tga_hora.json"), (s3, "specs/rof_mapa.json")): json.dump(s, open(f, "w"), ensure_ascii=False, indent=1)
print("ok")
