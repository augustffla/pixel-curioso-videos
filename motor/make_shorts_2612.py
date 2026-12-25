import json
def T(t, y, size=80, color="white", at=0.0, font="black"): return {"type": "text", "t": t, "y": y, "size": size, "color": color, "at": at, "font": font}

# 12:00 — países + manejar (8ª vez, lo que más rinde en TikTok): luces de día.
# Florida: Fla. Stat. 316.217(1) (flsenate.gov 2025): luces prendidas (a) de la puesta a la salida del sol, incluido el crepúsculo,
# y (b) con lluvia, humo o niebla; nada de día con buen tiempo. Uruguay: Ley 18.191 art. 30 (texto Ley 19.824 art. 43, impo.com.uy):
# luces bajas "encendidas en forma permanente" (o DRL de fábrica) en todas las vías (art. 4: urbanas, suburbanas y rurales).
# Argentina: Ley 24.449 art. 47 a) según Ley 27.425 (B.O. 22/12/2017, Microjuris; Cronista 23/12/2026): en rutas nacionales, luces
# bajas o diurnas "tanto de día como de noche". España/Chile/México: no verificados → afuera.
s1 = {"slug": "pixel_curioso_luces_de_dia", "bg_tags": ["manejo", "playa"], "scenes": [
 {"say": "En la Florida de GTA 6, de día, podés manejar con las luces apagadas.", "noauto": True, "clip": "c230.mp4",
  "els": [T("LUCES", 440, 200, "orange"), T("APAGADAS", 630, 160, "white", 0.2), T("de día, en la Florida de GTA 6", 790, 62, "white", 0.4, "bold")]},
 {"say": "Solo las tenés que prender de noche, o si llueve o hay niebla.", "bg": "dark", "noauto": True,
  "els": [{"type": "timeline", "items": [["1", "Noche"], ["2", "Lluvia"], ["3", "Niebla"]], "at": 0.2}]},
 {"say": "En Uruguay, no: las luces bajas van prendidas siempre, de día y de noche. Y en Argentina, en las rutas nacionales.", "noauto": True, "clip": "c861.mp4",
  "els": [{"type": "flag", "codes": ["uy", "ar"], "at": 0.3, "x": 540, "y": 430, "w": 220}, T("SIEMPRE", 680, 150, "teal", 0.6), T("PRENDIDAS", 850, 120, "orange", 2.4)]},
 {"say": "¿Y en tu país, van prendidas de día? Decime de dónde sos.", "noauto": True, "clip": "c293.mp4",
  "els": [T("¿Y EN TU PAÍS?", 470, 130, "teal", 0.1), T("¿DE DÍA?", 640, 140, "orange", 1.2), T("decime de dónde sos", 800, 66, "white", 1.8, "bold")]},
]}

# 17:00 — frase sin terminar + secreto visual (como nieve): los carteles de neón que dicen CONSUME.
# Cerca de Panos Plaza, Vice City: 7 carteles de neón, a cada uno le parpadea una letra; juntas dicen "CONSUME"; se ve de noche
# (GameRant 23/12, Critical Hits 23/12, VGTimes 23/12). Posible guiño a They Live (1988): no confirmado → no se dice.
# Rockstar no dijo nada (los 3). Nombres de los carteles: uno tiene una grosería en inglés → no se muestran.
s2 = {"slug": "pixel_curioso_carteles_consume", "bg_tags": ["noche", "ciudad"], "scenes": [
 {"say": "Los carteles de Vice City esconden una palabra. Y es una orden.", "noauto": True, "clip": "c354.mp4",
  "els": [T("UNA PALABRA", 440, 150, "white"), T("ESCONDIDA", 620, 170, "orange", 0.2), T("en los carteles de Vice City", 800, 62, "white", 2.2, "bold")]},
 {"say": "Son siete carteles de neón, cerca de una plaza. De noche, a cada uno le parpadea una sola letra.", "noauto": True, "clip": "c401.mp4",
  "els": [T("7 CARTELES", 450, 160, "teal", 0.1), T("DE NEÓN", 630, 130, "white", 0.8), T("una letra parpadea", 800, 70, "white", 3.4, "bold")]},
 {"say": "Si leés las siete letras seguidas, dicen: consumí.", "bg": "dark", "noauto": True,
  "els": [T("C·O·N·S·U·M·E", 520, 120, "orange", 0.3), T("= CONSUMÍ", 720, 140, "teal", 1.6)]},
 {"say": "Rockstar no dijo nada. ¿La habías visto? Sí o no.", "noauto": True, "clip": "c350.mp4",
  "els": [T("¿LA HABÍAS", 470, 130, "teal", 0.1), T("VISTO?", 640, 150, "orange", 1.0), T("sí o no", 800, 70, "white", 1.8, "bold")]},
]}

# 20:00 — "Anotá este número" (4ª vez; el 092319 es el que más retiene en las dos redes) con un código NO usado en el largo del 25/12.
# 23554: casa abandonada de Emerald Springs, se entra por el agujero del techo (KeenGamer, NeonLights, Gamingdeputy 26/11);
# el número está pintado en el techo del baño de afuera / letrina (NeonLights, Gamingdeputy). Contenido (carta de 8.500 y plata):
# solo Gamingdeputy → no se dice.
s3 = {"slug": "pixel_curioso_caja_23554", "bg_tags": ["casas", "barrio"], "scenes": [
 {"say": "Anotá este número: dos, tres, cinco, cinco, cuatro. Abre una caja fuerte en GTA 6.", "noauto": True, "clip": "c345.mp4",
  "els": [T("ANOTÁ ESTO", 440, 120, "white"), T("23554", 640, 210, "teal"), T("ABRE UNA CAJA", 820, 110, "orange", 3.0)]},
 {"say": "Está en una casa abandonada. Para entrar, subís al techo y te tirás por un agujero.", "noauto": True, "clip": "c510.mp4",
  "els": [T("CASA", 450, 160, "white", 0.1), T("ABANDONADA", 620, 130, "teal", 0.6), T("se entra por el techo", 800, 70, "white", 2.6, "bold")]},
 {"say": "Y la clave está pintada arriba del baño de afuera, el que está al lado de la casa.", "noauto": True, "clip": "c010.mp4",
  "els": [T("PINTADA", 450, 150, "orange", 0.1), T("EN EL TECHO", 620, 120, "white", 0.8), T("del baño de afuera", 800, 70, "white", 2.4, "bold")]},
 {"say": "¿Te acordás del número? Comentalo sin mirar.", "noauto": True, "clip": "c226.mp4",
  "els": [T("¿TE ACORDÁS", 470, 120, "teal", 0.1), T("DEL NÚMERO?", 640, 120, "orange", 1.0), T("comentalo sin mirar", 800, 68, "white", 1.8, "bold")]},
]}
for s in (s1, s2, s3):
    json.dump(s, open(f"../specs/{s['slug'].replace('pixel_curioso_', '')}.json", "w"), ensure_ascii=False, indent=1)
print("ok")
