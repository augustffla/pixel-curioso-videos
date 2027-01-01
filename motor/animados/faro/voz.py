import sys, json; sys.path.insert(0, "/home/claude/pixel-curioso-videos/motor")
import gemini_tts, soundfile as sf
from engine_wide import norm
gemini_tts.STYLE = ("Leé este guion en español rioplatense suave, claro para toda Latinoamérica, como quien cuenta una historia de terror "
  "a un amigo de noche: voz grave, cercana, intrigante, con ritmo ágil y tensión. La primera frase con mucha fuerza. "
  "Pausa corta entre cada línea.\n\n")
L = ["No subas a este faro de GTA 6 de noche.",
     "Arriba te esperan dos fantasmas. Son los dos guardianes del faro.",
     "Discuten. Se pelean. Y uno tira al otro por el balcón.",
     "Después, buscás un cuchillo maldito en el fondo del mar.",
     "Y si mirás con binoculares desde el faro, ves un barco fantasma.",
     "¿Vos subirías? Comentá."]
ok = gemini_tts.synth(L, "/tmp/faro", norm); print("gemini", ok, open("/tmp/faro/voz.txt").read())
if not ok:
    import os; os.environ["PC_VOICE"]="kokoro"; import engine; engine.tts(L, "/tmp/faro")
from faster_whisper import WhisperModel
import numpy as np
m = WhisperModel("small", device="cpu", compute_type="int8"); W=[]
for i,l in enumerate(L):
    a,sr = sf.read(f"/tmp/faro/v_{i}.wav"); b=np.interp(np.arange(0,len(a),sr/16000),np.arange(len(a)),a).astype(np.float32)
    ws=[(w.word.strip(),round(w.start,2),round(w.end,2)) for s in m.transcribe(b,language="es",word_timestamps=True,initial_prompt=l)[0] for w in s.words]
    W.append(ws); print(i, round(len(a)/sr,2), ws)
json.dump({"lines":L,"words":W}, open("/tmp/faro/words.json","w"), ensure_ascii=False)
