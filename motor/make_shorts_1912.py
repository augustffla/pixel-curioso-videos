import json
def T(t, y, size=80, color="white", at=0.0, font="black"): return {"type": "text", "t": t, "y": y, "size": size, "color": color, "at": at, "font": font}
def P(t, y, at=0.1, size=100): return {"type": "pop", "t": t, "y": y, "at": at, "size": size}
def B(label, val, y, color="teal", at=0.2): return {"type": "bar", "label": label, "val": val, "max": 0.8, "y": y, "color": color, "at": at, "suffix": " g/l", "dec": 1, "dur": 1.0}

# 12:00 — países + manejar: límite de alcohol en sangre para conductores comunes.
# Florida 0,08 % = 0,8 g/l (Fla. Stat. 316.193/316.1934). Uruguay 0 (tolerancia cero desde fines de 2015: PAHO, El Observador).
# Argentina 0 en rutas nacionales (Ley 27.714, Ámbito 2023; en rutas provinciales depende de cada provincia → "rutas nacionales").
# Chile 0,3 g/l (PAHO, DiscoverCars, El Observador). España 0,5 g/l (DiscoverCars ene-2026, El Orden Mundial; reforma a 0,2 en pausa).
# México fuera: cambia por estado (no se encontró fuente leída de CDMX) → se lo invita en la pregunta.
s1 = {"slug": "pixel_curioso_alcohol_volante", "bg_tags": ["playa", "deportivo"], "scenes": [
 {"say": "La Florida de GTA 6 te deja manejar con algo de alcohol. Uruguay, no.", "noauto": True, "clip": "c227.mp4",
  "els": [T("FLORIDA: SÍ", 440, 140, "teal"), T("URUGUAY: CERO", 620, 130, "orange"), T("alcohol al volante", 790, 70, "white", 0.2, "bold")]},
 {"say": "En Florida, el límite es cero coma ocho gramos por litro de sangre. En Uruguay, cero.", "bg": "dark", "noauto": True,
  "els": [{"type": "versus", "title": "ALCOHOL AL VOLANTE", "a": {"label": "Florida", "val": "0,8", "sub": "gramos por litro"},
           "b": {"label": "Uruguay", "val": "0", "sub": "tolerancia cero"}, "at": 0.2}]},
 {"say": "En España, cero coma cinco. En Chile, cero coma tres. Y en Argentina, cero en las rutas nacionales.", "bg": "dark", "noauto": True,
  "els": [T("LÍMITE DE ALCOHOL", 380, 70, "white", 0.0, "bold"), B("Florida", 0.8, 500, "orange", 0.0), B("España", 0.5, 660, "teal", 0.2),
          B("Chile", 0.3, 820, "teal", 1.6), B("Argentina", 0.0, 980, "teal", 3.0), B("Uruguay", 0.0, 1140, "teal", 3.2)]},
 {"say": "Ojo: si tomás, no manejes. ¿Y en tu país, cuánto se permite? Decime de dónde sos.", "noauto": True, "clip": "c226.mp4",
  "els": [T("¿Y EN TU PAÍS?", 470, 130, "teal", 0.1), T("¿CUÁNTO?", 640, 140, "orange", 1.6), T("decime de dónde sos", 800, 66, "white", 2.0, "bold")]},
]}

# 17:00 — frase sin terminar / secreto (mecanismo de "nieve"): la misión secreta del ovni.
# Auto abandonado de noche con puertas abiertas y luces → rastro de ropa → ovni te abduce; "pasaron tres días" (VGC, KeenGamer, PC Gamer).
# Dormís y soñás un código → búnker al sur de Hamlet (pantano) → extraterrestre inconsciente; si lo salvás, mejora permanente de vida,
# aguante y concentración (VGC, KeenGamer, PC Gamer, PS LifeStyle). Desde el capítulo 2 (VGC, KeenGamer). "Si le disparás": 1 sola fuente → no.
s2 = {"slug": "pixel_curioso_ovni_secuestro", "bg_tags": ["noche", "naturaleza"], "scenes": [
 {"say": "GTA 6 tiene un ovni. Pero primero te tiene que secuestrar.", "noauto": True, "clip": "c351.mp4",
  "els": [T("GTA 6 TIENE", 440, 120, "white"), T("UN OVNI", 630, 190, "teal"), T("PERO...", 810, 130, "orange")]},
 {"say": "De noche, en el campo, aparece un auto abandonado con las puertas abiertas. Seguís un rastro de ropa, y el ovni te lleva.", "noauto": True, "clip": "c398.mp4",
  "els": [T("DE NOCHE", 450, 120, "white", 0.1), T("AUTO ABANDONADO", 620, 100, "teal", 1.2), T("Y TE LLEVA", 790, 130, "orange", 4.2)]},
 {"say": "Te despertás tres días después. Soñás con un código, y ese código abre un búnker escondido en el pantano.", "bg": "dark", "noauto": True,
  "els": [{"type": "timeline", "items": [["1", "Ovni"], ["2", "Sueño"], ["3", "Búnker"]], "at": 0.2}]},
 {"say": "Adentro hay un extraterrestre. Si lo salvás, te deja más vida y más aguante, para siempre.", "noauto": True, "clip": "c473.mp4",
  "els": [T("UN EXTRATERRESTRE", 450, 100, "white", 0.1), T("SI LO SALVÁS", 620, 120, "teal", 1.4), T("+VIDA", 790, 150, "orange", 2.6)]},
 {"say": "¿Vos lo salvarías, o lo dejarías ahí? Comentá.", "noauto": True, "clip": "c349.mp4",
  "els": [T("¿LO", 470, 140, "teal", 0.1), T("SALVARÍAS?", 640, 140, "orange", 0.3), T("comentá", 800, 70, "white", 0.8, "bold")]},
]}

# 20:00 — vos / código: la casa de la fiesta en Key Lento (Dolphin Drive). Garaje con código 092319 (fecha 09/23/19 en un cuadro del auto
# cerca de la cocina) → Invetero Spiderweb Coquette rojo con telaraña dorada (AltChar 04/12, GamesFuze 04/12, The Click 10/12).
# Quedártelo: sacarle el rastreador en Pay 'n' Spray y registrarlo (AltChar, The Click; The Click: desde capítulo 3, 8.750 US$ → no se dijo).
s3 = {"slug": "pixel_curioso_codigo_garaje", "bg_tags": ["casas", "agua"], "scenes": [
 {"say": "Anotá este número: cero nueve, dos tres, uno nueve. Abre un garaje en GTA 6.", "noauto": True, "clip": "c224.mp4",
  "els": [T("ANOTÁ ESTO", 440, 120, "white"), T("092319", 630, 190, "teal"), T("ABRE UN GARAJE", 810, 110, "orange", 2.6)]},
 {"say": "Es en la casa de la fiesta, en Key Lento. La clave es una fecha, escrita en un cuadro cerca de la cocina.", "noauto": True, "clip": "c710.mp4",
  "els": [T("KEY LENTO", 450, 130, "white", 0.1), T("UNA FECHA", 620, 130, "teal", 2.4), T("EN UN CUADRO", 790, 120, "orange", 3.6)]},
 {"say": "Adentro hay un deportivo rojo, con una telaraña dorada pintada.", "noauto": True, "clip": "c733.mp4",
  "els": [T("DEPORTIVO ROJO", 450, 110, "white", 0.1), T("TELARAÑA", 630, 150, "teal", 1.6), T("DORADA", 800, 140, "orange", 2.0)]},
 {"say": "Le sacás el rastreador en el taller de pintura, y es tuyo.", "bg": "dark", "noauto": True,
  "els": [{"type": "timeline", "items": [["1", "Código"], ["2", "Taller"], ["3", "Tuyo"]], "at": 0.2}]},
 {"say": "¿Te acordás del número? Comentalo sin mirar.", "noauto": True, "clip": "c348.mp4",
  "els": [T("¿TE ACORDÁS", 470, 120, "teal", 0.1), T("DEL NÚMERO?", 640, 120, "orange", 0.3), T("comentalo sin mirar", 800, 66, "white", 0.8, "bold")]},
]}

for s, f in ((s1, "specs/alcohol_volante.json"), (s2, "specs/ovni_secuestro.json"), (s3, "specs/codigo_garaje.json")):
    json.dump(s, open("../" + f, "w"), ensure_ascii=False, indent=1)
print("ok")
