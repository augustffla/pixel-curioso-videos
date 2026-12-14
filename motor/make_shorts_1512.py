import json
def T(t, y, size=80, color="white", at=0.0, font="black"): return {"type": "text", "t": t, "y": y, "size": size, "color": color, "at": at, "font": font}
def P(t, y, at=0.1, size=100): return {"type": "pop", "t": t, "y": y, "at": at, "size": size}
def B(label, val, y, color="teal", at=0.2): return {"type": "bar", "label": label, "val": val, "max": 50, "y": y, "color": color, "at": at, "suffix": " M", "dec": 1, "dur": 1.0}

# 12:00 — países: Florida (23,46 M, Census jul-2025) es más chica que Uruguay (3,44 M, censo 2023) pero tiene ~6,8 veces más gente.
# Chile 18,5 M (censo 2024), Perú 34,2 M (censo 2025), Argentina 46,0 M (censo 2022), España 49,5 M (INE ene-2026)
s1 = {"slug": "pixel_curioso_florida_gente", "bg_tags": ["avion", "atardecer", "agua"], "scenes": [
 {"say": "Florida es más chica que Uruguay. Pero tiene casi siete veces más gente.", "noauto": True, "clip": "c341.mp4",
  "els": [T("FLORIDA", 420, 160, "teal"), T("CASI 7 VECES", 590, 130, "orange"), T("MÁS GENTE", 750, 120, "white"),
          {"type": "flag", "codes": ["uy"], "at": 1.2, "x": 540, "y": 1000, "w": 260}]},
 {"say": "Uruguay tiene casi tres millones y medio. Florida, el estado que inspira GTA 6, más de veintitrés.", "bg": "dark", "noauto": True,
  "els": [{"type": "versus", "title": "PERSONAS", "a": {"label": "Uruguay", "val": "3,4 M", "sub": "más grande"},
           "b": {"label": "Florida", "val": "23,5 M", "sub": "más chica"}, "at": 0.2}]},
 {"say": "Le gana a Chile. Pero Perú, Argentina y España tienen más gente.", "bg": "dark", "noauto": True,
  "els": [T("MILLONES DE PERSONAS", 380, 70, "white", 0.0, "bold"), B("Chile", 18.5, 470, "teal", 0.2), B("Florida", 23.5, 650, "orange", 0.5),
          B("Perú", 34.2, 830, "teal", 1.0), B("Argentina", 46.0, 1010, "teal", 1.5), B("España", 49.5, 1190, "teal", 2.0)]},
 {"say": "¿Y tu país tiene más gente que Florida? Decime de dónde sos.", "noauto": True, "clip": "c340.mp4",
  "els": [T("¿Y TU PAÍS?", 470, 140, "teal", 0.1), T("¿MÁS O MENOS?", 640, 110, "orange", 0.3), T("decime de dónde sos", 800, 66, "white", 0.8, "bold")]},
]}

# 17:00 — "vos" + giro: al terminar la historia, el juego te devuelve a justo antes de la última misión y conservás todo;
# no hay menú para repetir misiones (Dot Esports; GamesRadar vía IBTimes / Gamingroute)
s2 = {"slug": "pixel_curioso_final_volves_atras", "bg_tags": ["playa", "atardecer"], "scenes": [
 {"say": "Si terminás GTA 6, el juego te manda para atrás.", "noauto": True, "clip": "c224.mp4",
  "els": [T("TERMINÁS", 430, 150, "teal"), T("Y VOLVÉS", 600, 150, "orange"), T("ATRÁS", 770, 150, "white")]},
 {"say": "Volvés al momento justo antes de la última misión.", "bg": "dark", "noauto": True,
  "els": [{"type": "timeline", "items": [["1", "Empezás"], ["2", "Antes del final"], ["3", "Final"]], "at": 0.2},
          P("VOLVÉS AL 2", 1380, 1.6, 90)]},
 {"say": "Y te quedás con la plata, los autos y las armas. Pero ojo: no podés repetir las misiones.", "bg": "dark", "noauto": True,
  "els": [{"type": "versus", "title": "DESPUÉS DEL FINAL", "a": {"label": "Plata y autos", "val": "SÍ", "sub": "te los quedás"},
           "b": {"label": "Repetir misiones", "val": "NO", "sub": "no hay menú"}, "at": 0.2}]},
 {"say": "¿Ya lo terminaste, o lo estás estirando? Comentá.", "noauto": True, "clip": "c229.mp4",
  "els": [T("¿YA LO", 470, 140, "teal", 0.1), T("TERMINASTE?", 640, 130, "orange", 0.3), T("comentá", 800, 70, "white", 0.8, "bold")]},
]}

# 20:00 — real o falso de 1 dato: cangrejo gigante en una cabaña de un pantano (VGC 04/12, Player.One 01/12)
s3 = {"slug": "pixel_curioso_rof_cangrejo", "bg_tags": ["naturaleza", "agua", "nadar"], "scenes": [
 {"say": "¿Real o falso? En un pantano de GTA 6 vive un cangrejo gigante.", "noauto": True, "clip": "c455.mp4",
  "els": [T("¿REAL O FALSO?", 420, 100, "white"), T("UN CANGREJO", 590, 150, "orange"), T("GIGANTE", 770, 150, "teal")]},
 {"say": "Real. Hay una cabaña en medio del pantano. Adivinás la clave de una computadora, y cuando salís, se te tira encima.", "noauto": True, "clip": "c465.mp4",
  "els": [P("REAL", 400, 0.1, 150), T("UNA CABAÑA", 600, 110, "white", 1.0), T("UNA CLAVE", 760, 110, "teal", 3.0), T("¡TE ATACA!", 930, 130, "orange", 5.2)]},
 {"say": "Después se escapa. Y en la cabaña te deja plata escondida, y un arma que no está en ningún otro lado.", "bg": "dark", "noauto": True,
  "els": [{"type": "versus", "title": "EN LA CABAÑA", "a": {"label": "Escondida", "val": "PLATA", "sub": "en la cabaña"},
           "b": {"label": "Un arma", "val": "ÚNICA", "sub": "solo está ahí"}, "at": 0.2}]},
 {"say": "¿Vos entrarías a esa cabaña? Comentá.", "noauto": True, "clip": "c457.mp4",
  "els": [T("¿ENTRARÍAS?", 520, 140, "teal", 0.1), T("comentá", 700, 70, "white", 0.8, "bold")]},
]}

for s, f in ((s1, "specs/florida_gente.json"), (s2, "specs/final_volves_atras.json"), (s3, "specs/rof_cangrejo.json")):
    json.dump(s, open("../" + f, "w"), ensure_ascii=False, indent=1)
print("ok")
