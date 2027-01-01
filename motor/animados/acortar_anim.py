"""Acorta los silencios internos (>0,22 s) de las lineas de un animado y vuelve a sacar los tiempos por palabra con Whisper medium SIN prompt
(sirve tambien de control de voz independiente). Sin pedir audio nuevo. Uso: python3 acortar_anim.py <carpeta>/voz  (despues de voz.py)"""
import sys,json,numpy as np,soundfile as sf
from faster_whisper import WhisperModel
d=sys.argv[1]; J=json.load(open(f"{d}/words.json")); M=WhisperModel("medium",device="cpu",compute_type="int8")
for i,l in enumerate(J["lines"]):
    a,sr=sf.read(f"{d}/w_{i}.wav"); n=sr//100; e=np.array([np.abs(a[j:j+n]).max() for j in range(0,len(a),n)]); q=e>.02
    keep=[];run=0
    for j,v in enumerate(q):
        run=0 if v else run+1
        keep.append(v or run<=22)
    out=np.concatenate([a[j*n:(j+1)*n] for j,k in enumerate(keep) if k]); sf.write(f"{d}/w_{i}.wav",out,sr)
    b=np.interp(np.arange(0,len(out),sr/16000),np.arange(len(out)),out).astype(np.float32)
    ws=[(w.word.strip(),round(float(w.start),2),round(float(w.end),2)) for s in M.transcribe(b,language="es",word_timestamps=True)[0] for w in s.words]
    J["words"][i]=ws; old=J["dur"][i]; J["dur"][i]=round(len(out)/sr,2); print(i,old,"->",J["dur"][i],"| oye:"," ".join(w[0] for w in ws))
json.dump(J,open(f"{d}/words.json","w"),ensure_ascii=False)
