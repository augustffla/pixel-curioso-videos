import json
def T(t, y, size=80, color="white", at=0.2, font="black"):
    return {"type": "text", "t": t, "y": y, "size": size, "color": color, "at": at, "font": font}
def tag(t): return {"type": "tag", "t": t, "at": 0.1}
def pop(t, y=700, at=1.0, size=60): return {"type": "pop", "t": t, "y": y, "at": at, "size": size}
def S(say, els, mn=5.0, **k): return {"say": say, "els": els, "min": mn, **k}
OP = "¿DÓNDE ESTÁ LA CLAVE?"
def Q(say, n, l1, op=OP):  # pregunta con cuenta 3-2-1
    return S(say, [tag(f"PUESTO {n}"), T(l1, 300, 92, "orange", 0.1), T(op, 460, 74, "white", 1.0, "bold")], 4.0, cd=True)
def D(say, n, big, small=None, p=None, col="teal", a2=1.4, a3=3.5):
    e = [tag(f"PUESTO {n}"), T(big, 280, 120, col, 0.1)]
    if small: e.append(T(small, 450, 70, "white", a2, "bold"))
    if p: e.append(pop(p, 640, a3, 62))
    return S(say, e, 5.0)
def H(say, n, titulo, cap):
    return S(say, [T(f"#{n}", 300, 260, "orange", 0.0), T(titulo, 560, 92, "white", 0.6)], 4.5, chapter=cap)
def Q3(say, n, l1, opts):  # pregunta de opción múltiple con cuenta 3-2-1
    return S(say, [tag(f"PUESTO {n}"), T(l1, 280, 90, "orange", 0.1)] + [T(o, 420 + 110 * i, 70, "white", 1.0 + .5 * i, "bold") for i, o in enumerate(opts)], 4.0, cd=True, cd_y=820)

# Ranking "8 secretos de GTA 6 que casi nadie encontró" (sin los ya usados: grep en specs/ y make_long*.py el 27/12).
# 8 Gunther Griffin Paper Company: Vice City, al sur de Crosstown antes del puente; el nombre y la letra imitan a Dunder Mifflin (The Office);
#   no se puede entrar; arriba, en el techo, una cabina de teléfono amarilla con plata (~160 en el cap. 1) (CriticalHits 23/12, GamingDeputy 23/12) → "un poco de plata".
# 7 Seis mensajes en botellas en islitas al oeste de Key Lento (Shoeless Keys); los escribió un hombre atrapado en un barco entre Vice City y Cuba;
#   sin premio, y nadie encontró el barco (itemlevel, theclick 08/12; gameshorizon: 6 botellas, sin premio).
# 6 Albany Hermes '50 con llamas (homenaje al Cuban Hermes de Vice City) en un contenedor amarillo con candado, puerto de Draper Island, Port Gellhorn;
#   hace falta la herramienta para cortar candados de "Meet the Heders" (cap. 3 según KeenGamer e Insider Gaming; Gfinity dice cap. 2 → "más adelante en la historia"); hay uno solo (Gfinity).
# 5 Tritón: influencer con cola de sirena filmándose en una islita al oeste de Key Lento; te pide que le mojes la cola con un rociador → +3 % de concentración
#   permanente para ese personaje (Gfinity, NoobFeed, TheClick "reported"). Desde el cap. 1.
# 4 Domestobot: robot en un depósito escondido (Salton según GTA BOOM y xboxplay; Balsero según MagicGameWorld → no se dice el barrio); dispararle no sirve, hablarle tampoco;
#   el gesto grosero con la mano abre su pecho: reloj de lujo Crowex Submerge + otras cosas (~3.000 en total con drogas, GTA BOOM/xboxplay → solo "un reloj de lujo y plata").
# 3 Scarlet Sun: vidente en un estacionamiento de Grayson; lectura de aura gratis; días después te escribe; volvés solo; mira a la cámara, te grita a VOS y se escapa
#   en su camioneta (NoobFeed, Dexerto; PowerPyx solo dice que se va) → "según los que lo hicieron". Sin premio (los dos).
# 2 Carta "Leon Correo": gold card del Vice City Club de Fútbol, guiño a Messi (camiseta celeste estilo Inter Miami); casa del sureste de Capri, arriba, en el cuarto,
#   cerca de la tele (Gamer Guides, Récord; Derecha Diario dice otro edificio) → "en una casa de Capri". Rockstar no lo confirmó: "los jugadores dicen que es Messi".
# 1 Tenebrae Lux: juego entero en la consola de la casa de Jason (misión temprana con Cal); isla con un faro en blanco y negro, puzzles;
#   un búnker con un teléfono donde la respuesta cambia en cada partida; páginas que parecen llevar a un final secreto (no confirmado) (Aftermath, SpazioGames, Games Horizon).
sc = [
 S("Ocho secretos de GTA 6 que casi nadie encontró. En el número dos aparece Messi. Y el número uno es un videojuego entero, escondido adentro de GTA 6.",
   [T("8 SECRETOS", 250, 170, "white", 0.0), T("que casi nadie vio", 420, 96, "orange", 0.0), pop("el #2: Messi", 610, 3.4, 64), pop("el #1: un juego entero", 760, 5.6, 60)], 6.0, chapter="Intro"),
 S("Contá cuántos conocías. Si sabés más de cuatro, sos de los que exploran todo el mapa.",
   [T("¿CUÁNTOS CONOCÉS?", 300, 110, "teal", 0.1), T("contalos", 470, 84, "white", 1.4, "bold"), pop("más de 4 = explorador", 660, 3.5, 60)], 5.0),
 # 8
 H("Puesto ocho. La oficina más famosa de la tele.", 8, "LA OFICINA", "#8 La oficina"),
 S("En Váis Síti, al sur de Crosstown, justo antes del puente, hay una empresa de papel. Fijate el cartel: el nombre y la letra son iguales a los de una serie muy famosa.",
   [tag("PUESTO 8"), T("UNA EMPRESA DE PAPEL", 280, 100, "orange", 0.1), T("¿de qué serie es?", 450, 76, "white", 3.0, "bold")], 5.0, cd=True),
 D("The Office. Se llama Gunther Griffin, y copia el cartel de Dunder Mifflin. No se puede entrar, pero arriba, en el techo, hay una cabina de teléfono amarilla con un poco de plata. Muchos pasan por al lado todos los días y nunca miran para arriba.", 8, "THE OFFICE", "Gunther Griffin = Dunder Mifflin", "plata en el techo"),
 # 7
 H("Puesto siete. Las botellas.", 7, "LAS BOTELLAS", "#7 Las botellas"),
 D("En unas islitas al oeste de Key Lento hay seis botellas tiradas en la arena. Cada una tiene un mensaje.", 7, "6 BOTELLAS", "en islitas de Key Lento", "con mensajes adentro", "teal"),
 Q3("Las seis botellas son del mismo autor. ¿Quién las tiró al mar?", 7, "¿QUIÉN LAS TIRÓ?", ["A · un pirata", "B · un hombre atrapado", "C · Jason"]),
 D("Las tiró un hombre que quedó atrapado en un barco, en algún lugar entre Váis Síti y Cuba. No dan premio, y el barco nadie lo encontró todavía. Es un misterio abierto.", 7, "UN HOMBRE ATRAPADO", "entre Vice City y Cuba", "nadie encontró el barco", "orange"),
 # 6
 H("Puesto seis. El contenedor amarillo.", 6, "EL CONTENEDOR", "#6 El contenedor"),
 Q3("En el puerto de Port Gellhorn hay un contenedor amarillo cerrado con candado. ¿Qué hay adentro?", 6, "UN CONTENEDOR CON CANDADO",
    ["A · una lancha", "B · un auto de 1950", "C · plata"]),
 D("Un auto de mil novecientos cincuenta, con llamas pintadas: un homenaje al Cuban Hermes de Váis Síti, el de dos mil dos. Para cortar el candado necesitás una herramienta que te dan más adelante en la historia. Y hay uno solo en todo el mapa: si lo vendés, no vuelve nunca más.", 6, "UN AUTO DE 1950", "homenaje a Vice City (2002)", "hay uno solo", "orange"),
 # 5
 H("Puesto cinco. El tritón.", 5, "EL TRITÓN", "#5 El tritón"),
 D("En una islita al oeste de Key Lento hay un hombre con cola de sirena. Es un influencer, y está filmando un video para sus seguidores.", 5, "UN HOMBRE SIRENA", "filmando para sus seguidores", None, "teal"),
 Q3("Si le hablás, te pide un favor. ¿Cuál?", 5, "TE PIDE UN FAVOR", ["A · que lo filmes", "B · que le mojes la cola", "C · que lo lleves en lancha"]),
 D("Que le mojes la cola con un rociador, para que no se le seque. Si lo hacés, tu personaje gana un poco de concentración para siempre. Ojo: no le pases por delante de la cámara, porque se enoja.", 5, "MOJALE LA COLA", "+ concentración para siempre", "no le tapes la cámara"),
 S("Vamos por la mitad. ¿Cuántos llevás? Si ya conocías los cuatro, felicitaciones. Pero ojo, que los que vienen son más raros todavía.",
   [T("MITAD DEL CAMINO", 300, 120, "orange", 0.1), T("¿cuántos llevás?", 470, 84, at=1.8, font="bold"), pop("ahora, los más raros", 660, 3.4, 60)], 4.5),
 # 4
 H("Puesto cuatro. El robot.", 4, "EL ROBOT", "#4 El robot"),
 D("En un depósito escondido, detrás de un taller, hay un robot doméstico. Si le hablás, te lee el manual de instrucciones. Si le disparás, no le pasa nada.", 4, "UN ROBOT", "no le hace nada un tiro", None, "teal"),
 Q3("Hay una sola forma de que te dé lo que tiene guardado. ¿Cuál?", 4, "¿CÓMO SE ABRE?", ["A · un código", "B · un gesto grosero", "C · un abrazo"]),
 D("Un gesto grosero con la mano. Le mostrás el dedo del medio, y se le abre el pecho. Adentro hay un reloj de lujo y plata. Rockstar escondió el premio detrás de la cosa más maleducada que podés hacer.", 4, "UN GESTO GROSERO", "y se le abre el pecho", "un reloj de lujo", "orange"),
 # 3
 H("Puesto tres. La vidente.", 3, "LA VIDENTE", "#3 La vidente"),
 D("En un estacionamiento de Grayson hay una vidente con una camioneta de colores. Te lee el aura gratis, y no pasa nada raro. Pero unos días después, te manda un mensaje: que vuelvas, y que vengas solo.", 3, "UNA VIDENTE", "te lee el aura gratis", "días después: «volvé solo»", "teal"),
 Q3("Cuando volvés y te sentás, pasa algo que casi ningún personaje de GTA hizo nunca. ¿Qué pasa?", 3, "¿QUÉ PASA?", ["A · te dice el futuro", "B · te mira a vos", "C · desaparece"]),
 D("Volvés, te sentás, y según los que lo hicieron, en vez de mirar a tu personaje, mira a la cámara. O sea, a vos. Grita, se sube a la camioneta y se escapa. No da premio: solo el susto.", 3, "TE MIRA A VOS", "a la cámara, no al personaje", "grita y se escapa", "orange"),
 S("Antes del podio, un dato: casi todos estos están en el mundo abierto. No hace falta avanzar mucho en la historia para buscarlos.",
   [T("SIN SPOILERS", 300, 120, "teal", 0.1), T("en el mundo abierto", 470, 84, "white", 2.0, "bold"), pop("buscalos cuando quieras", 660, 5.0, 60)], 5.0),
 # 2
 H("Puesto dos. La carta del diez.", 2, "LA CARTA", "#2 La carta"),
 D("En una casa de Capri, arriba, en un cuarto, al lado de la tele, hay una carta dorada de un jugador de fútbol. Es de un club de Váis Síti, con la camiseta celeste.", 2, "UNA CARTA DORADA", "Vice City Club de Fútbol", "camiseta celeste", "teal"),
 Q3("El jugador se llama León Correo. ¿A quién te hace acordar?", 2, "LEÓN CORREO", ["A · Messi", "B · Cristiano", "C · Neymar"]),
 D("Los jugadores dicen que es Messi. León, por Leo, con el pelo largo y la vincha de cuando era chico. Rockstar no lo confirmó, pero es una de las cartas más buscadas.", 2, "¿MESSI?", "León = Leo", "Rockstar no lo confirmó", "orange"),
 # 1
 H("Y el puesto uno. El juego adentro del juego.", 1, "UN JUEGO ENTERO", "#1 El juego escondido"),
 D("En la casa de Jason hay una consola. Al principio de la historia jugás un rato con un amigo. Pero después podés volver solo, y jugar un juego completo que se llama Tenebrae Lux.", 1, "TENEBRAE LUX", "un juego completo", "en la consola de Jason"),
 D("Es una isla con un faro, en blanco y negro, llena de acertijos. Hay un búnker con un teléfono, y el número que tenés que marcar cambia en cada partida: no lo podés copiar de internet.", 1, "UNA ISLA Y UN FARO", "en blanco y negro", "la clave cambia en cada partida", "orange"),
 Q3("¿Y qué esconde esa isla, además de los acertijos?", 1, "¿QUÉ MÁS ESCONDE?", ["A · un arma", "B · plata", "C · páginas secretas"]),
 D("Por la isla hay páginas escondidas que parecen llevar a un final secreto. Nadie confirmó todavía qué pasa si las encontrás todas. O sea: GTA 6 tiene un secreto adentro de otro juego, que todavía nadie resolvió.", 1, "¿UN FINAL SECRETO?", "páginas escondidas", "nadie lo resolvió", "teal"),
 # cierre
 S("Y ahora, decime la verdad: ¿cuántos de los ocho conocías? Y si encontraste las páginas de ese juego, contame qué pasa.",
   [T("¿CUÁNTOS CONOCÍAS?", 220, 110, "orange", at=0.1), T("de 0 a 8", 380, 96, "white", 2.0), pop("comentalo", 600, 4.5, 66)], 6.0, chapter="La pregunta final"),
 S("Dejalo en los comentarios. Suscribite a Píxel Curioso: todos los días hay secretos nuevos de GTA.",
   [T("DEJÁ TU RESPUESTA", 260, 120, "teal", 0.1), pop("EN LOS COMENTARIOS", 460, 1.5, 70), T("PIXEL CURIOSO · suscribite", 650, 68, at=4.0, font="bold")], 6.0),
]
CLIPS = ["h463.mp4", "h742.mp4", "h806.mp4", "h275.mp4", "h521.mp4", "h502.mp4", "h555.mp4", "h175.mp4", "h396.mp4", "h237.mp4", "h146.mp4", "h378.mp4", "h791.mp4", "h174.mp4", "h273.mp4", "h751.mp4", "h206.mp4", "h837.mp4", "h118.mp4", "h229.mp4", "h851.mp4", "h283.mp4", "h483.mp4", "h663.mp4", "h661.mp4", "h701.mp4", "h474.mp4", "h519.mp4", "h278.mp4", "h341.mp4", "h233.mp4", "h388.mp4", "h484.mp4", "h214.mp4", "h513.mp4", "h096.mp4", "h090.mp4", "h172.mp4", "h607.mp4", "h043.mp4", "h093.mp4", "h173.mp4", "h610.mp4"]
CLIPS = CLIPS[31:] + CLIPS[:31]  # los 43 revisados el 9/12, en otro orden que el 25/12
for i_, c_ in enumerate(sc): c_["clip"] = CLIPS[i_ % len(CLIPS)]
json.dump({"slug": "pixel_curioso_8_secretos_messi", "bg_tags": ["ciudad", "noche", "playa", "casas"], "scenes": sc},
          open("../specs/long17.json", "w"), ensure_ascii=False, indent=1)
json.dump({"bg_tags": ["noche", "playa", "atardecer"],
 "A": {"lines": [["UN JUEGO", 200, "white"], ["ADENTRO DEL JUEGO", 130, "orange"]], "pills": [], "bottom": ["el secreto #1", 100, "teal"]},
 "B": {"lines": [["¿MESSI?", 260, "teal"], ["escondido en GTA 6", 110, "white"]], "pills": [], "bottom": ["mirá dónde", 100, "orange"]},
 "C": {"lines": [["NADIE", 230, "pink"], ["LOS ENCONTRÓ", 160, "white"]], "pills": [["8", "orange"]], "bottom": ["¿cuántos conocés?", 100, "teal"]}},
 open("../specs/long17_mini.json", "w"), ensure_ascii=False, indent=1)
print(len(sc), "escenas,", sum(len(s["say"].split()) for s in sc), "palabras")
