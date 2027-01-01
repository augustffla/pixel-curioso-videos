"""KIT de sonido para Shorts animados: musica de suspenso + efectos sintetizados + voz con ducking. Ver plantilla.py (sonido())."""
import numpy as np, soundfile as sf, subprocess
from scipy.signal import butter,sosfiltfilt,fftconvolve
S=44100; X=lambda d:np.arange(int(d*S))/S; m=lambda n:440*2**((n-69)/12)
def f(x,lo=None,hi=None): return sosfiltfilt(butter(2,([lo,hi] if lo and hi else (lo or hi)),'band' if lo and hi else ('high' if lo else 'low'),fs=S,output='sos'),x)
env=lambda x,a,r:np.minimum(x/a,1)*np.exp(-x/r)
class Mix:
    def __init__(s,total,bpm=112,prog=None,mood="suspenso"):
        s.T=total; s.N=int(S*total); s.tt=np.arange(s.N)/S; s.mus=np.zeros((s.N,2)); s.fx=np.zeros((s.N,2)); s.voz=np.zeros(s.N); s.rg=np.random.default_rng(2)
        prog=prog or ([(33,57,60,64),(33,57,60,64),(29,53,57,60),(32,56,59,64)] if mood=="suspenso" else [(36,60,64,67),(33,57,60,64),(29,53,57,60),(31,55,59,62)])
        beat=60/bpm; b=0
        while b*beat<total:
            t=b*beat; ch=prog[(b//4)%4]; x=X(beat*.55)
            for h in (0,.5): s.add(s.mus,f(2*((x*m(ch[0]))%1)-1,hi=420)*np.exp(-x*7),t+h*beat,.34)
            k=X(.4); s.add(s.mus,np.sin(2*np.pi*(46*k+5*(1-np.exp(-k*28))))*np.exp(-k*8),t,.62 if b%2==0 else .3)
            if b%2: n=X(.18); s.add(s.mus,f(s.rg.standard_normal(len(n)),lo=1500)*np.exp(-n*26),t,.10)
            for q in range(4): x=X(.3); s.add(s.mus,np.sin(2*np.pi*m(ch[1+(q*2)%3]+12)*x+1.2*np.sin(2*np.pi*m(ch[1])*x*2))*np.exp(-x*13),t+q*beat/4,.055,.6*(-1)**q)
            if b%4==0:
                L=beat*4.6; x=X(L); s.add(s.mus,sum(np.sin(2*np.pi*m(n)*d*x) for n in ch[1:] for d in (1,1.004,.5))*np.minimum(x/.5,1)*np.minimum((L-x)/.5,1),t,.032)
            b+=1
    def add(s,b,x,t,g=1,pan=0):
        i=int(t*S); x=x[:max(0,s.N-i)]; b[i:i+len(x),0]+=x*g*(1-max(0,pan)); b[i:i+len(x),1]+=x*g*(1+min(0,pan))
    def noise(s,x): return s.rg.standard_normal(len(x))
    def silencio(s,a,b):  # corta la musica justo antes de un golpe
        s.mus*=(1-.85*np.clip((s.tt-a)/.1,0,1)*np.clip((b-s.tt)/.04,0,1))[:,None]
    def bajo_agua(s,a,b):
        w=(np.clip((s.tt-a)/.12,0,1)*np.clip((b-s.tt)/.15,0,1))[:,None]; s.mus=s.mus*(1-w)+np.stack([f(s.mus[:,i],hi=480) for i in (0,1)],1)*w*1.5
    def viento(s,g=.2): s.fx+=(f(s.rg.standard_normal(s.N),300,900)*(.6+.4*np.sin(s.tt*.9)+.25*np.sin(s.tt*2.3))*g)[:,None]
    def mar(s,g=.16): s.fx+=(f(s.rg.standard_normal(s.N),hi=700)*(.55+.45*np.sin(s.tt*1.35))*g)[:,None]
    def lluvia(s,g=.022): s.fx+=(f(s.rg.standard_normal(s.N),lo=3500)*g)[:,None]
    def trueno(s,t,g=.8): x=X(3); n=s.noise(x); s.add(s.fx,f(n,hi=190)*env(x,.01,.8)*(1+.5*np.sin(x*17))*2.6+f(n,lo=900)*np.exp(-x*16)*.5,t,g)
    def whoosh(s,t,d=.35,g=.5,a=300,b=3000): x=X(d); n=s.noise(x); k=x/d; s.add(s.fx,(f(n,a,a*2.2)*(1-k)+f(n,b*.5,b)*k)*np.sin(np.pi*k)**1.6,t,g)
    def golpe(s,t,g=.5): x=X(.7); s.add(s.fx,np.sin(2*np.pi*(38*x+7*(1-np.exp(-x*22))))*np.exp(-x*6)+f(s.noise(x),200,2500)*np.exp(-x*30)*.5,t,g)
    def fantasma(s,t,d=1.6,f0=300,f1=520,g=.14,pan=0):
        x=X(d); k=x/d; ph=2*np.pi*np.cumsum(f0+(f1-f0)*np.sin(np.pi*k*.9)+9*np.sin(2*np.pi*5.5*x))/S; y=(np.sin(ph)+.35*np.sin(2*ph)+.12*np.sin(3*ph))*np.sin(np.pi*k)**1.2
        r=fftconvolve(y,s.rg.standard_normal(int(S*1.4))*np.exp(-X(1.4)*3.4))/60; s.add(s.fx,np.concatenate([y,np.zeros(len(r)-len(y))])*.5+r,t,g,pan)
    def caida(s,t,d=1.7,g=.1): x=X(d); s.add(s.fx,np.sin(2*np.pi*np.cumsum(1150*np.exp(-x*1.45/d)+70)/S)*np.minimum(x/.1,1)*np.minimum((d-x)/.1,1),t,g)
    def splash(s,t,g=.75): x=X(1.3); n=s.noise(x); s.add(s.fx,f(n,250,5000)*env(x,.008,.28)+f(n,hi=160)*env(x,.01,.3)*2.5,t,g)
    def brillo(s,t,g=.07): x=X(1.8); s.add(s.fx,sum(np.sin(2*np.pi*q*x+i)*np.exp(-x*(2+i)) for i,q in enumerate((1870,2790,3910,5230,6110)))*np.minimum(x/.02,1),t,g)
    def campana(s,t,g=.12): x=X(3); s.add(s.fx,sum(a*np.sin(2*np.pi*q*x)*np.exp(-x*r) for q,a,r in ((311,1,1.1),(622,.6,1.8),(745,.5,2.2),(933,.35,3),(1290,.25,4))),t,g)
    def subida(s,t,d=1.,g=.22): x=X(d); s.add(s.fx,(s.noise(x)*.3+np.sin(2*np.pi*(120*x+220*x**2/d)))*(x/d)**2.5,t,g)
    def clic(s,t,g=.6): x=X(.05); s.add(s.fx,f(s.noise(x),1500,6000)*np.exp(-x*90),t,g)
    def linea(s,wav,t):
        """pone una linea de voz (ya acelerada por voz.py)"""
        a,sr=sf.read(wav); a=np.interp(np.arange(0,len(a),sr/S),np.arange(len(a)),a); a=f(a,lo=75); a=np.tanh(a/np.abs(a).max()*1.6); a=a/np.sqrt(np.mean(a[np.abs(a)>.08]**2))*.17; j=int(t*S); a=a[:s.N-j]; s.voz[j:j+len(a)]+=a
    def guardar(s,out):
        k=np.ones(4410)/4410; e=np.sqrt(np.convolve(s.voz**2,k,'same')); d=np.convolve(1-.55*np.clip(e/.09,0,1),k,'same')[:,None]; s.mus/=np.abs(s.mus).max()
        y=s.mus*.36*d+np.tanh(s.fx*.9)*.42*(.35+.65*d)+s.voz[:,None]; sf.write(out,np.tanh(y*1.15)*.93*np.clip((s.T-s.tt)/.25,0,1)[:,None],S)
