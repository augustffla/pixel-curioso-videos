import json
def T(t, y, size=80, color="white", at=0.0, font="black"): return {"type": "text", "t": t, "y": y, "size": size, "color": color, "at": at, "font": font}
def P(t, y, at=0.1, size=100): return {"type": "pop", "t": t, "y": y, "at": at, "size": size}
s1 = {"slug": "pixel_curioso_una_hora_por_dia", "bg_tags": ["techo", "interior", "noche"], "scenes": [
 {"say": "Si jugás GTA 6 una hora por día, ¿cuándo terminás la historia?",
  "els": [T("1 HORA POR DÍA", 450, 112, "orange"), T("¿cuándo terminás", 600, 74, "white", 0, "bold"), T("la historia de GTA 6?", 690, 74, "white", 0, "bold")]},
 {"say": "La historia principal dura unas sesenta horas, según las reseñas.",
  "els": [T("HISTORIA PRINCIPAL", 440, 80, "teal", 0.1), {"type": "count", "to": 60, "suffix": " HORAS", "y": 620, "size": 130, "color": "orange", "at": 0.6, "dur": 1.4},
          T("aprox. · según reseñas", 770, 54, "dim", 1.4, "bold")]},
 {"say": "O sea, unos dos meses. Si empezaste el día que salió, terminás a mediados de enero.",
  "els": [T("≈ 2 MESES", 460, 130, "orange", 0.1), T("empezaste el 19/11", 640, 66, "white", 1.4, "bold"), P("TERMINÁS EN ENERO", 800, 2.8, 70)]},
 {"say": "¿Y al cien por ciento? Más de ciento cincuenta horas. Unos cinco meses.",
  "els": [T("¿AL 100 %?", 440, 120, "teal", 0.1), T("+150 HORAS", 620, 120, "orange", 1.2), T("≈ 5 meses, a 1 hora por día", 770, 56, "white", 2.4, "bold")]},
 {"say": "¿Cuántas horas por día le das vos? Comentá.",
  "els": [T("¿Y VOS?", 460, 130, "teal", 0.1), T("¿cuántas horas por día?", 630, 70, "white", 0.6, "bold"), T("comentá 👇".replace(" 👇", ""), 740, 64, "dim", 1.0, "bold")]},
]}
s2 = {"slug": "pixel_curioso_rof_caja_sin_disco", "bg_tags": ["calle", "barrio", "deportivo"], "scenes": [
 {"say": "¿Real o falso? La caja de GTA 6 no trae disco.", "cd": True,
  "els": [T("¿REAL O FALSO?", 440, 116, "orange"), T("la caja de GTA 6", 600, 76, "white", 0, "bold"), T("NO TRAE DISCO", 720, 100, "teal", 0)]},
 {"say": "Real. Adentro viene un código para descargarlo. Lo confirmó Rockstar.",
  "els": [P("REAL", 440, 0.1, 110), T("solo un código", 620, 90, "orange", 1.0), T("para descargarlo", 730, 66, "white", 1.6, "bold")]},
 {"say": "Y la descarga pide más de doscientos gigas. Con caja o sin caja, toca esperar.",
  "els": [T("DESCARGA", 450, 80, "teal", 0.1), T("+200 GB", 620, 150, "orange", 0.8), T("con caja o sin caja", 790, 62, "white", 2.6, "bold")]},
 {"say": "¿Lo comprarías en caja igual? Comentá sí o no.",
  "els": [T("¿LA COMPRARÍAS?", 470, 104, "teal", 0.1), T("comentá sí o no", 630, 66, "white", 0.8, "bold")]},
]}
for s, f in ((s1, "specs/una_hora.json"), (s2, "specs/rof_caja.json")): json.dump(s, open(f, "w"), ensure_ascii=False, indent=1)
print("ok")
