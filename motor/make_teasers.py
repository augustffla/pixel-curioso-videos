import json
def T(t, y, size=80, color="white", at=0.2, font="black"): return {"type": "text", "t": t, "y": y, "size": size, "color": color, "at": at, "font": font}
def pop(t, y, at, size=58): return {"type": "pop", "t": t, "y": y, "at": at, "size": size}
def lines2(t):
    w = t.split()
    if len(t) <= 26: return [T(t, 600, 86, at=0.3)]
    best = min(range(1, len(w)), key=lambda k: abs(len(" ".join(w[:k])) - len(" ".join(w[k:]))))
    return [T(" ".join(w[:best]), 540, 78, at=0.3), T(" ".join(w[best:]), 650, 78, at=0.3)]
def teaser(slug, hook_say, hook1, hook2, dato_say, dato_scr, real, rev_say, rev1, rev2, tags):
    return {"slug": slug, "bg_tags": tags, "scenes": [
      {"say": hook_say, "els": [T(hook1, 470, 100, "orange", 0.0), T(hook2, 600, 76, at=0.0), pop("¿REAL O FALSO?", 800, 2.2, 62)]},
      {"say": dato_say + " ¿Real o falso? Pensalo.", "min": 6.0, "els": lines2(dato_scr) + [pop("¿REAL O FALSO?", 840, 2.5, 62)]},
      {"say": rev_say, "els": [pop("REAL" if real else "FALSO", 450, 0.2, 110), T(rev1, 660, 84, "teal" if real else "orange", 1.4), T(rev2, 780, 58, at=3.0, font="bold")]},
      {"say": "Este es uno de los dieciséis datos del video completo en el canal. ¿Te animás con los otros quince?", "min": 5.0,
       "els": [T("1 DE 16 DATOS", 470, 110, "orange", 0.1), T("el video completo está en el canal", 620, 58, at=1.5, font="bold"), pop("¿TE ANIMÁS CON LOS OTROS 15?", 820, 4.0, 48)]}]}
specs = {
 "teaser1": teaser("pixel_curioso_teaser_anios", "Este dato de GTA 6 parece obvio. Pero ojo.", "PARECE OBVIO…", "pero ojo", "Entre GTA 5 y GTA 6 pasaron diez años.",
     "Entre GTA 5 y GTA 6 pasaron 10 años", False, "Falso. Pasaron trece años y dos meses.", "13 AÑOS Y 2 MESES", "sept. 2013 → nov. 2026", ["atardecer", "barrio"]),
 "teaser2": teaser("pixel_curioso_teaser_ps5", "¿Por qué la Pléistéishon cinco está más cara? Este dato tiene la respuesta.", "¿POR QUÉ LA PS5", "ESTÁ MÁS CARA?", "En dos mil veintiséis, Sony subió el precio de la Pléistéishon cinco por la falta de chips de memoria.",
     "Sony subió la PS5 por la falta de chips de memoria", True, "Real. Y la falta de chips también encareció celulares y computadoras.", "FALTAN CHIPS", "también suben celulares y PC", ["deportivo", "autopista"]),
 "teaser3": teaser("pixel_curioso_teaser_protagonista", "A ver si sabés esto de GTA 6.", "¿SABÉS ESTO", "DE GTA 6?", "GTA 6 tiene un solo protagonista.",
     "GTA 6 tiene un solo protagonista", False, "Falso. Tiene dos protagonistas: Yéison y Lucía.", "SON DOS", "Jason y Lucía", ["ciudad", "puente"]),
}
for k, v in specs.items(): json.dump(v, open(f"specs/{k}.json", "w"), ensure_ascii=False, indent=1)
print(list(specs))
