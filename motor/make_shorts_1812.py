import json
def T(t, y, size=80, color="white", at=0.0, font="black"): return {"type": "text", "t": t, "y": y, "size": size, "color": color, "at": at, "font": font}
def P(t, y, at=0.1, size=100): return {"type": "pop", "t": t, "y": y, "at": at, "size": size}
def B(label, val, y, color="teal", at=0.2): return {"type": "bar", "label": label, "val": val, "max": 7000, "y": y, "color": color, "at": at, "suffix": " m", "dec": 0, "dur": 1.0}

# 12:00 — países: el punto más alto. Florida: Britton Hill 105 m (345 ft), el punto más alto de estado más bajo de EE. UU.
# (Wikipedia, VisitFlorida 345 ft). Uruguay: Cerro Catedral 513,66 m (Wikipedia; CIA/IndexMundi 514).
# Chile: Ojos del Salado 6.891 m (Marca Chile; 6.893 andes.org.uk); Argentina: Aconcagua 6.959 m (Marca Chile, andes.org.uk; en la voz "casi siete mil").
# México se dejó afuera: la altura del Pico de Orizaba cambia según la fuente (5.610 / 5.636 / 5.747).
s1 = {"slug": "pixel_curioso_florida_plana", "bg_tags": ["playa", "avion"], "scenes": [
 {"say": "La Florida de GTA 6 es más plana que Uruguay.", "noauto": True, "clip": "c345.mp4",
  "els": [T("FLORIDA ES", 430, 130, "white"), T("MÁS PLANA", 620, 170, "teal"), T("QUE URUGUAY", 800, 130, "orange")]},
 {"say": "Su punto más alto mide ciento cinco metros. El de Uruguay, el cerro Catedral, más de quinientos.", "bg": "dark", "noauto": True,
  "els": [{"type": "versus", "title": "EL PUNTO MÁS ALTO", "a": {"label": "Florida", "val": "105", "sub": "metros"},
           "b": {"label": "Uruguay", "val": "514", "sub": "metros"}, "at": 0.2}]},
 {"say": "Y en Chile y Argentina hay montañas de casi siete mil.", "bg": "dark", "noauto": True,
  "els": [T("EL PUNTO MÁS ALTO", 380, 70, "white", 0.0, "bold"), B("Florida", 105, 500, "orange", 0.0), B("Uruguay", 514, 700, "teal", 0.2),
          B("Chile", 6891, 900, "teal", 1.2), B("Argentina", 6959, 1100, "teal", 1.6)]},
 {"say": "¿Y en tu país, cuánto mide el cerro más alto? Decime de dónde sos.", "noauto": True, "clip": "c226.mp4",
  "els": [T("¿Y EN TU PAÍS?", 470, 130, "teal", 0.1), T("¿CUÁNTO MIDE?", 640, 120, "orange", 0.3), T("decime de dónde sos", 800, 66, "white", 0.8, "bold")]},
]}

# 20:00 — frase sin terminar / secreto (mecanismo de "nieve"): la pistola que Lucía tira en el prólogo (Low Point Nipper .38) queda en una
# ventilación redonda del techo de un local de Little Cuba, Vice City; se recupera más adelante y es permanente (GTA BOOM 25/11, GamesFuze 04/12,
# VidaExtra 28/11, PowerPyx 15/12). PowerPyx: hay que jugar con Lucía. Capítulo exacto: las fuentes no coinciden → "más adelante".
s2 = {"slug": "pixel_curioso_pistola_lucia", "bg_tags": ["ciudad", "techo"], "scenes": [
 {"say": "Lucía tira un arma al principio de GTA 6. Y sigue ahí.", "noauto": True, "clip": "c354.mp4",
  "els": [T("LUCÍA TIRÓ", 440, 130, "white"), T("UN ARMA", 630, 180, "teal"), T("Y SIGUE AHÍ...", 810, 120, "orange")]},
 {"say": "Es la pistola del robo del principio. Cae arriba de un techo del barrio cubano, adentro de una ventilación redonda.", "noauto": True, "clip": "c510.mp4",
  "els": [T("EN UN TECHO", 450, 120, "white", 0.1), T("BARRIO CUBANO", 620, 120, "teal", 2.0), T("VICE CITY", 790, 120, "orange", 2.4)]},
 {"say": "Más adelante, jugando con Lucía, subís al techo y la recuperás. Y te la quedás para siempre.", "bg": "dark", "noauto": True,
  "els": [{"type": "versus", "title": "LA PISTOLA", "a": {"label": "Al principio", "val": "La tira", "sub": "en el robo"},
           "b": {"label": "Más adelante", "val": "Es tuya", "sub": "para siempre"}, "at": 0.2}]},
 {"say": "¿Vos la encontraste? Comentá sí o no.", "noauto": True, "clip": "c348.mp4",
  "els": [T("¿LA", 470, 140, "teal", 0.1), T("ENCONTRASTE?", 640, 130, "orange", 0.3), T("sí o no", 800, 70, "white", 0.8, "bold")]},
]}

for s, f in ((s1, "specs/florida_plana.json"), (s2, "specs/pistola_lucia.json")):
    json.dump(s, open("../" + f, "w"), ensure_ascii=False, indent=1)
print("ok")
