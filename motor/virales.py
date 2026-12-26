"""Busca los Shorts virales de GTA 6 de los últimos días y le pide a Gemini que los mire y describa su fórmula.
Uso: python3 motor/virales.py [dias=7] [n=8]
Necesita YOUTUBE_API_KEY (YouTube Data API v3) y GEMINI_API_KEY. Red: www.googleapis.com y generativelanguage.googleapis.com.
Salida: virales/AAAA-MM-DD.md (fórmula de cada viral + patrones comunes). Se toma el MECANISMO, nunca el guion ni las imágenes.
Cuota: 2 búsquedas (200 unidades de 10.000/día) + 1 consulta de estadísticas + n pedidos a Gemini (gemini-2.5-flash)."""
import os, sys, json, datetime, urllib.request, urllib.parse, time
YT = os.environ["YOUTUBE_API_KEY"]; GK = os.environ["GEMINI_API_KEY"]
DIAS = int(sys.argv[1]) if len(sys.argv) > 1 else 7; N = int(sys.argv[2]) if len(sys.argv) > 2 else 8
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))

def get(url):
    return json.load(urllib.request.urlopen(url, timeout=60))

def buscar():
    desde = (datetime.datetime.utcnow() - datetime.timedelta(days=DIAS)).strftime("%Y-%m-%dT%H:%M:%SZ")
    ids = []
    for q, lang in (("GTA 6", "es"), ("GTA 6", "en")):
        p = {"part": "id", "q": q, "type": "video", "videoDuration": "short", "order": "viewCount",
             "publishedAfter": desde, "relevanceLanguage": lang, "maxResults": 25, "key": YT}
        ids += [i["id"]["videoId"] for i in get("https://www.googleapis.com/youtube/v3/search?" + urllib.parse.urlencode(p)).get("items", [])]
    ids = list(dict.fromkeys(ids))
    v = get("https://www.googleapis.com/youtube/v3/videos?" + urllib.parse.urlencode(
        {"part": "snippet,statistics,contentDetails", "id": ",".join(ids[:50]), "key": YT}))["items"]
    v = [x for x in v if int(x["statistics"].get("viewCount", 0)) > 0]
    v.sort(key=lambda x: -int(x["statistics"]["viewCount"]))
    return v

PROMPT = """Mirá este YouTube Short sobre GTA 6. Necesito su FÓRMULA para inspirarme (no voy a copiar el guion ni las imágenes).
Respondé en español, conciso, con estas secciones:
1. Gancho: qué se dice y qué se ve en el segundo 0 a 2 (textual si hay texto en pantalla).
2. Por qué engancha: el mecanismo psicológico (curiosidad, identificación, polémica, logro, número sorprendente, etc.).
3. Estructura segundo a segundo, en 4 a 8 pasos.
4. Ritmo de edición: cada cuántos segundos cambia la imagen, si hay textos, zooms, sonidos, música.
5. Final: cómo termina y si hace loop o pide comentarios.
6. Duración total.
7. Cómo lo adaptaría un canal sin cara, con gameplay de fondo, voz en off y animaciones de datos (1 idea concreta y distinta, no una copia)."""

def analizar(vid):
    body = {"contents": [{"parts": [{"file_data": {"file_uri": f"https://www.youtube.com/watch?v={vid}"}}, {"text": PROMPT}]}]}
    req = urllib.request.Request("https://generativelanguage.googleapis.com/v1beta/models/gemini-3.5-flash-lite:generateContent",
                                 data=json.dumps(body).encode(), headers={"Content-Type": "application/json", "x-goog-api-key": GK})
    r = json.load(urllib.request.urlopen(req, timeout=300))
    return r["candidates"][0]["content"]["parts"][0]["text"]

def patrones(textos):
    body = {"contents": [{"parts": [{"text": "Estos son análisis de los Shorts de GTA 6 más vistos de la semana. Resumí en español, en 6 a 10 viñetas, los PATRONES que se repiten (ganchos, estructura, ritmo, duración, temas) y 5 ideas de Shorts para un canal de curiosidades de GTA 6 en español rioplatense que apliquen esos patrones sin copiar a nadie.\n\n" + "\n\n---\n\n".join(textos)}]}]}
    req = urllib.request.Request("https://generativelanguage.googleapis.com/v1beta/models/gemini-3.5-flash-lite:generateContent",
                                 data=json.dumps(body).encode(), headers={"Content-Type": "application/json", "x-goog-api-key": GK})
    return json.load(urllib.request.urlopen(req, timeout=300))["candidates"][0]["content"]["parts"][0]["text"]

if __name__ == "__main__":
    vids = buscar()[:N]; hoy = datetime.date.today().isoformat(); out = [f"# Virales de GTA 6 — semana al {hoy}\n"]; textos = []
    for v in vids:
        s = v["snippet"]; st = v["statistics"]; vid = v["id"]
        cab = f"## {s['title']}\n- {int(st['viewCount']):,} vistas · canal {s['channelTitle']} · publicado {s['publishedAt'][:10]} · https://youtube.com/shorts/{vid}\n"
        try: a = analizar(vid); textos.append(cab + a)
        except Exception as e: a = f"(Gemini no pudo analizarlo: {e})"
        out.append(cab + "\n" + a + "\n"); time.sleep(4)
    if textos:
        try: out.insert(1, "## Patrones de la semana\n" + patrones(textos) + "\n")
        except Exception as e: out.insert(1, f"(sin resumen de patrones: {e})\n")
    open(f"{ROOT}/virales/{hoy}.md", "w").write("\n".join(out)); print(f"virales/{hoy}.md", len(vids), "videos")
