"""Genera muestras de voces de Gemini TTS. Uso: python3 gemini_voces.py carpeta_salida
Requiere la variable GEMINI_API_KEY."""
import os, sys, json, base64, subprocess, urllib.request
KEY = os.environ["GEMINI_API_KEY"]; OUT = sys.argv[1]; os.makedirs(OUT, exist_ok=True)
MODEL = os.environ.get("GEMINI_TTS_MODEL", "gemini-2.5-flash-preview-tts")
TXT = ("Decilo en español latino, con energía y entusiasmo, como un narrador de videos de curiosidades en YouTube: "
       "Doce números de GTA 6. En cada uno te doy una pista, y vos decís si es más o menos. ¡El último casi nadie lo acierta!")
def tts(text, voice, out):
    body = {"contents": [{"parts": [{"text": text}]}],
            "generationConfig": {"responseModalities": ["AUDIO"],
                                 "speechConfig": {"voiceConfig": {"prebuiltVoiceConfig": {"voiceName": voice}}}}}
    req = urllib.request.Request(f"https://generativelanguage.googleapis.com/v1beta/models/{MODEL}:generateContent",
                                 data=json.dumps(body).encode(), headers={"Content-Type": "application/json", "x-goog-api-key": KEY})
    r = json.load(urllib.request.urlopen(req, timeout=120))
    pcm = base64.b64decode(r["candidates"][0]["content"]["parts"][0]["inlineData"]["data"])
    subprocess.run(["ffmpeg", "-v", "error", "-y", "-f", "s16le", "-ar", "24000", "-ac", "1", "-i", "-", "-b:a", "128k", out], input=pcm, check=True)
if __name__ == "__main__":
    for i, v in enumerate(["Puck", "Charon", "Fenrir", "Orus", "Kore", "Zephyr"], 1):
        try: tts(TXT, v, f"{OUT}/{i}_{v}.mp3"); print("ok", v)
        except Exception as e: print("ERROR", v, e)
