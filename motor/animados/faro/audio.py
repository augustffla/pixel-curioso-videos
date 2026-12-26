import numpy as np, soundfile as sf, subprocess, glob
from scipy.signal import butter,sosfilt,fftconvolve,sosfiltfilt
S=44100; T=27.0; N=int(S*T); rg=np.random.default_rng(2); tt=np.arange(N)/S
VS=[.10,4.2,9.65,15.0,19.2,23.9]
f=lambda x,lo=None,hi=None:sosfiltfilt(butter(2,([lo,hi] if lo and hi else (lo or hi)),'band' if lo and hi else ('high' if lo else 'low'),fs=S,output='sos'),x)
mus=np.zeros((N,2)); fx=np.zeros((N,2)); voz=np.zeros(N)
def add(b,s,t,g=1,pan=0):
    i=int(t*S); s=s[:max(0,N-i)]; b[i:i+len(s),0]+=s*g*(1-max(0,pan)); b[i:i+len(s),1]+=s*g*(1+min(0,pan))
X=lambda d:np.arange(int(d*S))/S
env=lambda x,a,r:np.minimum(x/a,1)*np.exp(-x/r)
m=lambda n:440*2**((n-69)/12)
beat=60/112
# base: bajo en corcheas, acordes menores, latido
prog=[(33,57,60,64),(33,57,60,64),(29,53,57,60),(32,56,59,64)]
b=0
while b*beat<T:
    t=b*beat; ch=prog[int(b//4)%4]; x=X(beat*.55)
    for h in (0,.5):
        saw=2*((x*m(ch[0]))%1)-1; add(mus,f(saw,hi=420)*np.exp(-x*7),t+h*beat,.34)
    k=X(.4); add(mus,np.sin(2*np.pi*(46*k+5*(1-np.exp(-k*28))))*np.exp(-k*8),t,.62 if b%2==0 else .3)
    if b%2: n=X(.18); add(mus,f(rg.standard_normal(len(n)),lo=1500)*np.exp(-n*26),t,.10)
    for q in range(4): x=X(.3); add(mus,np.sin(2*np.pi*m(ch[1+(q*2)%3]+12)*x+1.2*np.sin(2*np.pi*m(ch[1])*x*2))*np.exp(-x*13),t+q*beat/4,.055,.6*(-1)**q)
    if b%4==0:
        L=beat*4.6; x=X(L); p=sum(np.sin(2*np.pi*m(n)*d*x) for n in ch[1:] for d in (1,1.004,.5)); add(mus,p*np.minimum(x/.5,1)*np.minimum((L-x)/.5,1),t,.032)
    b+=1
# bajo el agua: música filtrada
w=np.clip((tt-14.15)/.12,0,1)*np.clip((19.1-tt)/.15,0,1); w=w[:,None]
mus=mus*(1-w)+np.stack([f(mus[:,i],hi=480) for i in (0,1)],1)*w*1.5
# silencio dramático antes del empujón y antes del barco
duck=1-.85*(np.clip((tt-12.05)/.1,0,1)*np.clip((12.42-tt)/.04,0,1))-.75*(np.clip((tt-21.6)/.2,0,1)*np.clip((22.4-tt)/.05,0,1)); mus*=duck[:,None]
# ambiente
wn=rg.standard_normal(N); wind=f(wn,300,900)*(.6+.4*np.sin(tt*.9)+.25*np.sin(tt*2.3)); rain=f(rg.standard_normal(N),lo=3500)
sea=f(rg.standard_normal(N),hi=700)*(.55+.45*np.sin(tt*1.35)); above=1-w[:,0]
for s,g in ((wind,.20),(rain,.022),(sea,.16)): fx+=((s*above*g)[:,None])
fx+=(f(rg.standard_normal(N),hi=220)*w[:,0]*.5)[:,None]
def thunder(t,g):
    x=X(3); n=rg.standard_normal(len(x)); add(fx,f(n,hi=190)*env(x,.01,.8)*(1+.5*np.sin(x*17))*2.6+f(n,lo=900)*np.exp(-x*16)*.5,t,g)
for t,g in ((0,.8),(3.32,.7),(12.4,.8),(22.42,.7),(24.9,.4)): thunder(t,g)
def whoosh(t,d,g,a=300,b=3000):
    x=X(d); n=rg.standard_normal(len(x)); k=x/d; s=(f(n,a,a*2.2)*(1-k)+f(n,b*.5,b)*k)*np.sin(np.pi*k)**1.6; add(fx,s,t,g)
def wail(t,d,f0,f1,g,pan):
    x=X(d); k=x/d; fr=f0+(f1-f0)*np.sin(np.pi*k*.9)+9*np.sin(2*np.pi*5.5*x); ph=2*np.pi*np.cumsum(fr)/S; s=(np.sin(ph)+.35*np.sin(2*ph)+.12*np.sin(3*ph))*np.sin(np.pi*k)**1.2
    ir=rg.standard_normal(int(S*1.4))*np.exp(-X(1.4)*3.4); s2=fftconvolve(s,ir)/60; add(fx,np.concatenate([s,np.zeros(len(s2)-len(s))])*.5+s2,t,g,pan)
wail(5.3,1.7,330,560,.16,-.5); wail(5.75,1.6,247,410,.17,.5); wail(3.3,.9,420,620,.12,0); wail(24.0,1.8,300,520,.10,0)
def imp(t,g): x=X(.7); add(fx,np.sin(2*np.pi*(38*x+7*(1-np.exp(-x*22))))*np.exp(-x*6)+f(rg.standard_normal(len(x)),200,2500)*np.exp(-x*30)*.5,t,g)
for t in (2.06,3.06,9.62,10.28): whoosh(t-.18,.3,.5)
for t,g in ((3.08,.6),(5.35,.4),(9.65,.45),(10.28,.45),(10.95,.35),(11.3,.35),(11.65,.35),(12.0,.3),(12.42,1.0),(22.42,.9),(24.0,.5)): imp(t,g)
# caída: silbido que baja + viento
x=X(1.7); fr=1150*np.exp(-x*.85)+70; add(fx,np.sin(2*np.pi*np.cumsum(fr)/S)*np.minimum(x/.1,1)*np.minimum((1.7-x)/.1,1),12.45,.10); whoosh(12.5,1.75,.9,250,2600)
x=X(1.3); n=rg.standard_normal(len(x)); add(fx,f(n,250,5000)*env(x,.008,.28)+f(n,hi=160)*env(x,.01,.3)*2.5,14.15,.75)
for i in range(46):
    t=14.3+rg.random()**1.5*4.5; d=.05+rg.random()*.07; x=X(d); fr=300+rg.random()*600; add(fx,np.sin(2*np.pi*(fr*x+fr*3*x*x))*np.sin(np.pi*x/d),t,.10,rg.random()*1.4-.7)
# cuchillo: brillo metálico y pulso maldito
x=X(1.8); add(fx,sum(np.sin(2*np.pi*q*x+i)*np.exp(-x*(2+i)) for i,q in enumerate((1870,2790,3910,5230,6110)))*np.minimum(x/.02,1),16.65,.07)
for t in (17.0,17.5,18.0,18.45,18.8): imp(t,.4)
x=X(1.2); add(fx,(rg.standard_normal(len(x))*.3+np.sin(2*np.pi*(180*x+260*x**2)))*(x/1.2)**2.5,17.9,.22)
# binoculares: clic; campana del barco
for t in (19.12,19.24): x=X(.05); add(fx,f(rg.standard_normal(len(x)),1500,6000)*np.exp(-x*90),t,.7)
x=X(1.0); add(fx,np.sin(2*np.pi*(90*x+170*x**2))*(x)**2,21.4,.22)
for t in (22.42,23.05): x=X(3); add(fx,sum(a*np.sin(2*np.pi*q*x)*np.exp(-x*r) for q,a,r in ((311,1,1.1),(622,.6,1.8),(745,.5,2.2),(933,.35,3),(1290,.25,4))),t,.12)
x=X(1.2); add(fx,f(2*((x*(71+5*np.sin(x*9)))%1)-1,200,1100)*np.sin(np.pi*x/1.2)*(np.sin(2*np.pi*13*x)>0),22.7,.10)
# voz
for i,s in enumerate(VS):
    subprocess.run(['ffmpeg','-y','-v','error','-i',f'w_{i}.wav','-af','atempo=1.08,highpass=f=75,acompressor=threshold=-20dB:ratio=3:attack=5:release=120:makeup=2','-ar',str(S),'-ac','1',f'z_{i}.wav'],check=True)
    a,_=sf.read(f'z_{i}.wav'); a=a/np.sqrt(np.mean(a[np.abs(a)>.02]**2))*.17; j=int(s*S); a=a[:N-j]; voz[j:j+len(a)]+=a; print(i,s,round(s+len(a)/S,2))
e=np.sqrt(np.convolve(voz**2,np.ones(4410)/4410,'same')); d=1-.55*np.clip(e/.09,0,1); d=np.convolve(d,np.ones(4410)/4410,'same')[:,None]
mus/=np.abs(mus).max(); mix=mus*.36*d+np.tanh(fx*.9)*.42*(.35+.65*d)+voz[:,None]
fo=np.clip((T-tt)/.25,0,1)[:,None]; mix=np.tanh(mix*1.15)*.93*fo; sf.write('mix.wav',mix,S)
