"""Plantilla minima de un Short animado. Copiar a animados/<slug>/<slug>.py y dibujar la historia propia.
1) python3 ../voz.py guion.json voz   2) poner VS segun "dur"   3) python3 X.py still 0,1,2,3 hoja.jpg (mirarla)   4) python3 X.py video mix.wav X.mp4"""
import sys,os; AQ=os.path.dirname(os.path.abspath(__file__)); sys.path[:0]=[AQ,os.path.join(AQ,"..")]
from kit import *
D=json.load(open(os.path.join(AQ,"voz","words.json"))); VS=[]; t0=.1
for d in D["dur"]: VS.append(round(t0,2)); t0+=d+.15
TOTAL=round(t0+.7,1)
CAP=Captions(D,VS,{1:[3,2,3]},{"fantasma","secreto"})
KEYS=[(0,0,-300,2300),(2.5,0,-350,1900),(VS[1]+1,0,-420,900),(TOTAL,0,-420,800)]
def draw(c,t):
    L=flash(t,[(-.03,1)]); c.set_source(lin(0,0,0,H,[(0,hx("070b22")),(.6,hx("1c3260")),(1,hx("3c6a86"))])); c.paint(); stars(c,t)
    if L>.05: c.set_source_rgba(.75,.85,1,.4*L); c.paint(); bolt(c,240,-40,900,3,L)
    c.save(); camkeys(KEYS,t).apply(c)
    c.rectangle(-3000,0,6000,3000); c.set_source(lin(0,0,0,900,[(0,hx("2b3a66")),(1,hx("0b1230"))])); c.fill()
    visitor(c,-260,0,1.1,t,run=t>VS[-1],flip=-1 if t>VS[-1] else 1)
    a=ss(t,VS[1],VS[1]+.4); ghost(c,60,lerp(-150,-430,back(t,VS[1],.6))+10*sin(t*2),1.1,t,1,alpha=a,mouth=.4+.4*abs(sin(t*8)),look=-.5,anger=1)
    c.restore(); rain(c,t,.5)
def over(c,t):
    if t<VS[1]-.05: k=1+.1*math.exp(-t*9); put(c,"GANCHO EN",150,"ffffff",W/2,230,k); put(c,"4 PALABRAS",150,"ffc23d",W/2,390,k)
    CAP.draw(c,t)
def sonido(out):
    from sonido import Mix
    s=Mix(TOTAL); s.viento(); s.trueno(0); s.whoosh(VS[1]-.2); s.golpe(VS[1]); s.fantasma(VS[1])
    for i,t in enumerate(VS): s.linea(os.path.join(AQ,"voz",f"w_{i}.wav"),t)
    s.guardar(out)
if __name__=="__main__":
    if sys.argv[1]=="video": sonido(sys.argv[2])
    run(TOTAL,draw,over)
