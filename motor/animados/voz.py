"""Voz Orus + tiempos por palabra para un Short animado.
GEMINI_API_KEY=... python3 voz.py guion.json carpeta     guion.json = {"lines": [...], "tono": "historia de terror a un amigo de noche"}
Deja en la carpeta w_0.wav… (ya aceleradas x1.08 y sin silencio al principio) y words.json con la duracion de cada linea ("dur").
Gasta 1 pedido de Gemini (maximo 2). Si falla, usa Kokoro y lo dice en voz.txt."""
import sys,os,json,subprocess
sys.path.insert(0,os.path.join(os.path.dirname(os.path.abspath(__file__)),".."))
import numpy as np, soundfile as sf, gemini_tts
from engine_wide import norm
g=json.load(open(sys.argv[1])); L=g["lines"]; o=sys.argv[2]; os.makedirs(o,exist_ok=True); SP=1.08
gemini_tts.STYLE=("Leé este guion en español rioplatense suave, claro para toda Latinoamérica, como quien cuenta "+g.get("tono","algo increíble a un amigo")+": voz cercana, intrigante, con ritmo ágil. La primera frase con mucha fuerza. Pausa corta entre cada línea.\n\n")
if not gemini_tts.synth(L,o,norm):
    import engine; os.environ["PC_VOICE"]="kokoro"; engine.tts(L,o)
from faster_whisper import WhisperModel
M=WhisperModel("small",device="cpu",compute_type="int8"); W=[];D=[]
for i,l in enumerate(L):
    a,sr=sf.read(f"{o}/v_{i}.wav"); n=sr//50; e=np.array([np.abs(a[j:j+n]).max() for j in range(0,len(a)-n,n)]); on=e>.06
    st=next((j for j in range(len(on)-6) if on[j:j+6].sum()>=5),0); a=a[max(0,st*n-n*2):]   # saca silencio y ruiditos del arranque
    sf.write(f"{o}/_t.wav",a,sr); subprocess.run(["ffmpeg","-y","-v","error","-i",f"{o}/_t.wav","-af",f"atempo={SP}",f"{o}/w_{i}.wav"],check=True)
    a,sr=sf.read(f"{o}/w_{i}.wav"); b=np.interp(np.arange(0,len(a),sr/16000),np.arange(len(a)),a).astype(np.float32)
    ws=[(w.word.strip(),round(float(w.start),2),round(float(w.end),2)) for s in M.transcribe(b,language="es",word_timestamps=True,initial_prompt=l)[0] for w in s.words]
    W.append(ws); D.append(round(len(a)/sr,2)); print(i,D[-1],"s | dice:",l,"| oye:"," ".join(w[0] for w in ws))
json.dump({"lines":L,"words":W,"dur":D},open(f"{o}/words.json","w"),ensure_ascii=False); print(open(f"{o}/voz.txt").read() if os.path.exists(f"{o}/voz.txt") else "")
