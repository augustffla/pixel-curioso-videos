"""Short animado: Secreto #7, el vecino que sabe que está en un videojuego (GTA 6). Datos re-verificados 1/1/2027 (PC Gamer 20/11,
KeenGamer 02/12, Power Up Gaming 06/12, Complex 22/11): casa amarilla de un piso en Belville (Leonard County), cerca blanca y dos palmeras;
puertas cerradas, se entra levantando la puerta del garaje (sin código); pared-tablero con hilos rojos, fotos y recortes; "IT'S A SIMULATION"
en letras rojas grandes; "140 identical people"; "Why can't I leave Leonida?"; "Who is L, who is J?". El vecino NO aparece en el juego
(por eso no se lo dibuja: solo su casa y su tablero). Sin premio. Todo dibujo propio (sin personajes ni logos oficiales).
python3 vecino.py still 0,1,2 hoja.jpg  |  python3 vecino.py video mix.wav vecino.mp4"""
import sys,os; AQ=os.path.dirname(os.path.abspath(__file__)); sys.path[:0]=[AQ,os.path.join(AQ,".."),os.path.join(AQ,"..","garaje")]
from kit import *
from garaje import person, palm, sparkle
_put=put
def put(c,s,size,col,x,y,k=1.,a=1.,rot=0):
    if k>.01 and a>.01: _put(c,s,size,col,x,y,k,a,rot)
D=json.load(open(os.path.join(AQ,"voz","words.json"))); VS=[]; t0=.1
for d in D["dur"]: VS.append(round(t0,2)); t0+=d+.25
TOTAL=round(t0+1.0,1)
def wf(i,pref,k=0):
    n=0
    for w,a,b in D["words"][i]:
        if w.lower().strip(".,¿?¡!").startswith(pref):
            if n==k: return VS[i]+a
            n+=1
    return VS[i]+.5
T_JUEGO=wf(0,"videojuego"); T_BEL=wf(1,"belville"); T_LEV=wf(1,"levantando"); T_GAR=wf(1,"garaje")
T_PARED=wf(2,"pared"); T_HILOS=wf(2,"hilos"); T_CARTEL=wf(2,"cartel"); T_SIM=wf(2,"simulación")
T_140=wf(3,"140"); T_IGU=wf(3,"iguales"); T_SALIR=wf(3,"salir"); T_LEO=wf(3,"leonida")
T_L=wf(4,"l",1) if wf(4,"l",1)>VS[4]+.6 else VS[4]+2.2; T_J=wf(4,"j"); T_FIN=VS[5]; T_RAZ=wf(5,"razón")
CAP=Captions(D,VS,{1:[4,3,3,3],2:[4,3,4,3],3:[4,3,4,3],4:[3,2,4,3],5:[3,3]},{"vecino","belville","garaje","amarilla","rojos","simulación","iguales","leonida","ele","jota","razón"})
GL=[(.12,.3),(T_JUEGO-.05,.5),(T_SIM,.35),(T_FIN+.2,.3),(T_RAZ+.2,.6)]   # ventanas de "glitch"
def glitch(t): return max([1-abs(t-a-d/2)/(d/2) for a,d in GL if a<=t<=a+d]+[0])
# ---------- piezas
def fence(c,x0,x1,y,wire=0):
    for px in range(int(x0),int(x1),60):
        poly(c,[(px,y),(px,y-120),(px+18,y-140),(px+36,y-120),(px+36,y)])
        if wire: stroke(c,"3dff9a",3)
        else: fill(c,"f6f6f0"); poly(c,[(px,y),(px,y-120),(px+18,y-140),(px+36,y-120),(px+36,y)]); stroke(c,"c8c8c0",3)
    c.rectangle(x0,y-95,x1-x0,14); (stroke(c,"3dff9a",3) if wire else fill(c,"e8e8e0"))
def house(c,t,door=0.,night=0.,wire=0.):
    W_=wire>.5
    def F(col,a=1.):
        if W_: stroke(c,"3dff9a",4,.9)
        else: fill(c,col,a)
    # pasto
    c.rectangle(-3000,0,6000,3000)
    if W_:
        fill(c,"04140c")
        for gx in range(-3000,3000,160): c.move_to(gx,0); c.line_to(gx*1.8,1400); stroke(c,"3dff9a",2,.5)
        for k in range(8): yy=k*k*22; c.move_to(-3000,yy); c.line_to(3000,yy); stroke(c,"3dff9a",2,.5)
    else: c.set_source(lin(0,0,0,900,[(0,hx("5fae4a" if not night else "1f3a2a")),(1,hx("2f6a30" if not night else "0c1a14"))])); c.fill()
    # casa (un piso, amarilla) + garaje ancho a la izquierda
    c.rectangle(-700,-420,1300,420); F("f6d66a" if not night else "8a7a3a")
    poly(c,[(-760,-420),(-50,-640),(660,-420)]); F("b05a3a" if not night else "5a2e24")
    c.rectangle(-640,-330,520,330); F("3a2f2a")   # hueco del garaje
    if door>0 and not W_:
        glow(c,-380,-160,lerp(0,420,door),"ff3b3b",.35*door)
        for k in range(5): a=k*1.3; c.move_to(-600+k*90,-300); c.line_to(-560+k*100,-60); stroke(c,"ff3b3b",4,.8*door)
    dh=330*(1-door); c.rectangle(-640,-330,520,dh); F("e8e6de" if not night else "7a786e")
    if not W_:
        for k in range(1,6):
            yy=-330+k*55
            if yy<-330+dh: c.move_to(-640,yy); c.line_to(-120,yy); stroke(c,"b8b6aa",5)
    c.rectangle(80,-300,130,300); F("6a4a2e")   # puerta (cerrada)
    for wx in (330,480):
        c.rectangle(wx-55,-300,110,110); F("ffe9a0" if night else "9ad8f0")
        if night and not W_: glow(c,wx,-245,170,"ffe27a",.5+.15*sin(t*3))
    # cartel de venta
    c.rectangle(700,-160,12,160); F("6a4a2e"); c.rectangle(640,-260,140,100); F("ffffff")
    if not W_: put(c,"SE VENDE",26,"d8192a",710,-210)
    fence(c,-1500,-700,0,W_); fence(c,620,1500,0,W_)
    for i,(px,s_) in enumerate([(-1000,1.5),(1150,1.35)]):
        if W_: c.move_to(px,0); c.line_to(px+30,-450); stroke(c,"3dff9a",4)
        else: palm(c,px,0,s_,t,i)
def sky(c,t,night=0.):
    if night: c.set_source(lin(0,0,0,H,[(0,hx("0a0a26")),(.6,hx("1c1a4a")),(1,hx("3a2a5a"))])); c.paint(); stars(c,t); return
    c.set_source(lin(0,0,0,H,[(0,hx("5fb6ff")),(.55,hx("a8dcff")),(1,hx("ffd6b0"))])); c.paint()
    for i,(cx,cy) in enumerate([(200,300),(760,220),(980,420)]):
        x=(cx+t*12)%1300-100
        for dx,dy,r in ((0,0,60),(55,10,48),(-50,12,44)): c.arc(x+dx,cy+dy,r,0,7); fill(c,"ffffff",.9)
def photo(c,x,y,s,kind,rot=0):
    c.save(); c.translate(x,y); c.rotate(rot); c.scale(s,s)
    c.rectangle(-70,-90,140,180); fill(c,"f4f0e6"); c.rectangle(-58,-78,116,120); fill(c,"6a8aa8")
    if kind==0: c.arc(0,-30,26,0,7); fill(c,"e9b083"); c.rectangle(-30,-2,60,44); fill(c,"3a5a7a")      # persona
    elif kind==1: poly(c,[(-40,30),(-40,-10),(0,-40),(40,-10),(40,30)]); fill(c,"f6d66a")            # casa
    elif kind==2: c.rectangle(-46,0,92,24); fill(c,"d8192a"); c.arc(-26,26,10,0,7); c.arc(26,26,10,0,7); fill(c,"111111")   # auto
    else: c.arc(0,-20,30,0,7); fill(c,"ffffff"); c.arc(0,-20,10,0,7); fill(c,"2a2a2a")                # ojo
    c.arc(0,-84,8,0,7); fill(c,"d8192a")
    c.restore()
PINS=[(-700,-900,0,-.08),(-330,-1050,1,.06),(80,-880,2,-.05),(460,-1060,3,.07),(760,-860,0,-.04),(-560,-520,2,.05),(620,-520,1,-.06),(-180,-420,3,.04),(300,-380,0,-.07)]
LINKS=[(0,1),(1,2),(2,3),(3,4),(0,5),(5,7),(7,8),(8,6),(6,4),(1,7),(2,8),(3,6),(5,2)]
def board(c,t,strings=0.,sim=0.,lj=0.):
    c.rectangle(-2000,-2000,4000,2600); c.set_source(lin(0,-1500,0,600,[(0,hx("4a4f5e")),(1,hx("2a2d38"))])); c.fill()
    c.rectangle(-980,-1240,1960,1000); fill(c,"b98a58"); c.rectangle(-980,-1240,1960,1000); stroke(c,"6a4a2e",16)
    for i in range(40): r=random.Random(i); c.arc(r.uniform(-960,960),r.uniform(-1220,-260),r.uniform(3,7),0,7); fill(c,"8a6238",.6)
    for j,(a,b) in enumerate(LINKS):
        k=cl(strings*len(LINKS)*.6-j*.6)
        if k<=0: continue
        (x0,y0,_,_),(x1,y1,_,_)=PINS[a],PINS[b]; c.move_to(x0,y0-84); c.line_to(lerp(x0,x1,k),lerp(y0-84,y1-84,k)); stroke(c,"e0202a",6)
    for x,y,kd,r in PINS: photo(c,x,y,1.0,kd,r)
    if lj>0:
        for i,(lx,lt) in enumerate(((-360,"L ?"),(360,"J ?"))):
            k=back(t,T_L if i==0 else T_J,.35) if t>(T_L if i==0 else T_J)-.02 else 0
            if k<=0: continue
            c.save(); c.translate(lx*1.15,-720); c.rotate(-.05 if i==0 else .05); c.scale(1.45*k,1.45*k)
            c.rectangle(-190,-150,380,300); fill(c,"fff6a0"); c.rectangle(-190,-150,380,300); stroke(c,"c8b850",6)
            put(c,lt,170,"d8192a",0,10); c.arc(0,-140,14,0,7); fill(c,"d8192a"); c.restore()
        if t>T_J+.3: c.move_to(-360,-860); c.curve_to(-120,-960,120,-960,360,-860); stroke(c,"e0202a",7)
def faces(c,t):
    c.set_source(lin(0,0,0,H,[(0,hx("1a1f3a")),(1,hx("0a0d1e"))])); c.paint()
    n=int(cl((t-T_140+.3)/1.4)*140)
    for i in range(n):
        r_,k=divmod(i,10); x=108+k*96; y=400+r_*62; p=.8+.1*sin(t*6+i*.37)
        c.arc(x,y,26*p,0,7); fill(c,"e9b083"); c.arc(x-9,y-4,4,0,7); c.arc(x+9,y-4,4,0,7); fill(c,"1b1b2b"); c.arc(x,y+8,9,.2,pi-.2); stroke(c,"6b1f2a",3)
        c.new_path(); c.arc(x,y-8,27*p,pi,0); fill(c,"3a2a1a")
def mapa(c,t):
    c.set_source(lin(0,0,0,H,[(0,hx("0f3a5a")),(1,hx("062034"))])); c.paint()
    for k in range(14): yy=(k*150+t*40)%H; c.move_to(0,yy); c.curve_to(300,yy-20,700,yy+20,W,yy); stroke(c,"3aa0d0",3,.25)
    pts=[(360,520),(560,480),(700,600),(690,820),(760,1000),(720,1200),(600,1330),(520,1280),(470,1100),(420,900),(330,760)]
    smooth(c,pts,True); fill(c,"4fa85a"); smooth(c,pts,True); stroke(c,"e8e0b0",8)
    c.save(); c.set_dash([24,18]); c.rectangle(250,400,620,1020); stroke(c,"ff4d4d",8,.9); c.restore()
    # un barquito que intenta salir y rebota en el borde
    k=(t-T_SALIR+.2)%1.6/1.6; bx=lerp(720,880,math.sin(k*pi)); by=1060
    c.save(); c.translate(bx,by); poly(c,[(-40,0),(40,0),(28,22),(-28,22)]); fill(c,"ffffff"); c.move_to(0,0); c.line_to(0,-60); stroke(c,"6a4a2e",5)
    poly(c,[(2,-58),(2,-8),(36,-14)]); fill(c,"ffc23d"); c.restore()
    if k>.42 and k<.6: glow(c,870,1060,90,"ff4d4d",.8)
def camera(t):
    if t<VS[1]-.02: return Cam(0,-330+20*noise(t*.5),lerp(1700,1350,ss(t,0,VS[1])))
    if t<VS[2]-.02: return camkeys([(VS[1],150,-420,2800),(T_BEL+.4,60,-400,2600),(T_LEV,-260,-260,1700),(VS[2],-380,-200,1100)],t)
    if t<VS[3]-.02: return camkeys([(VS[2],0,-760,1500),(T_HILOS,-200,-760,1700),(T_CARTEL,200,-760,1700),(T_SIM-.2,0,-760,2100),(VS[3],0,-740,2000)],t)
    if t<VS[4]-.02: return Cam(0,0,1920)
    if t<VS[5]-.02: return camkeys([(VS[4],0,-760,2300),(T_L-.2,0,-740,2000),(VS[5],0,-720,1950)],t)
    return camkeys([(VS[5],0,-360,1500),(TOTAL,0,-360,2300)],t)
def draw(c,t):
    cam=camera(t); g=glitch(t)
    if t<VS[1]-.02:
        sky(c,t,1); c.save(); cam.apply(c); house(c,t,night=1,wire=1 if g>.35 else 0); c.restore(); return
    if t<VS[2]-.02:
        sky(c,t); c.save(); cam.apply(c)
        door=ss(t,T_LEV-.1,T_GAR+.3); house(c,t,door)
        walk=ss(t,VS[1],T_LEV-.2); person(c,lerp(900,-250,walk),0,1.0,t,reach=ss(t,T_LEV-.3,T_LEV),wow=ss(t,T_GAR,T_GAR+.3),flip=-1)
        c.restore(); return
    if t<VS[3]-.02 or VS[4]-.02<=t<VS[5]-.02:
        c.save(); cam.apply(c)
        board(c,t,strings=ss(t,T_PARED,T_HILOS+1.2) if t<VS[3] else 1,lj=1 if t>=VS[4]-.02 else 0)
        c.restore(); return
    if t<VS[4]-.02:
        if t<T_SALIR-.35: faces(c,t)
        else: mapa(c,t)
        return
    sky(c,t,1); c.save(); cam.apply(c); house(c,t,door=1,night=1,wire=1 if g>.35 else 0)
    person(c,-120,0,1.2,t,flip=1,wink=1 if t>T_RAZ+.6 else 0,wow=.0)
    c.restore()
def post(im,t):
    g=glitch(t)
    if g<.05: return im
    r=random.Random(int(t*FPS)); out=im.copy(); sh=int(18*g)
    out[...,2]=np.roll(im[...,2],sh,1); out[...,0]=np.roll(im[...,0],-sh,1)
    for _ in range(int(10*g)):
        y=r.randrange(0,H-60); h=r.randrange(10,60); out[y:y+h]=np.roll(out[y:y+h],r.randrange(-80,80),1)
    return out
def over(c,t):
    if t<VS[1]-.05:
        k=1+.1*math.exp(-t*9); a=1-ss(t,VS[1]-.25,VS[1]-.05)
        put(c,"SECRETO #7",110,"ffffff",W/2,210,k,a); put(c,"UN VECINO",160,"ffc23d",W/2,380,k,a); put(c,"LO SABE",160,"ffc23d",W/2,550,k,a)
        if t>T_JUEGO: put(c,"ESTÁ EN UN JUEGO",80,"7dffb8",W/2,1650,back(t,T_JUEGO,.3),a)
    if T_BEL-.1<t<VS[2]-.05: put(c,"BELVILLE",110,"ffffff",W/2,300,back(t,T_BEL-.1,.3))
    if T_SIM-.05<t<VS[3]-.05:
        k=back(t,T_SIM-.05,.3); dx=10*sin(t*60)*math.exp(-(t-T_SIM)*5)
        put(c,"ES UNA",120,"ff3b3b",W/2+dx,300,k); put(c,"SIMULACIÓN",120,"ff3b3b",W/2+dx,440,k)
    if VS[3]-.02<t<T_SALIR-.35:
        put(c,str(int(cl((t-T_140+.3)/1.4)*140)),190,"ffc23d",W/2,240); put(c,"PERSONAS IGUALES",70,"ffffff",W/2,1300,back(t,T_IGU,.3) if t>T_IGU else 0)
    if T_SALIR-.35<t<VS[4]-.05: put(c,"¿POR QUÉ NO",96,"ffffff",W/2,240,back(t,T_SALIR-.35,.3)); put(c,"PUEDO SALIR?",96,"ffc23d",W/2,360,back(t,T_SALIR-.2,.3))
    if t>T_FIN+.05: put(c,"¿Y SI TIENE",120,"ffffff",W/2,230,back(t,T_FIN+.1,.3)); put(c,"RAZÓN?",160,"ffc23d",W/2,390,back(t,T_FIN+.25,.3))
    if VS[1]-.05<t<T_FIN: CAP.draw(c,t)
def sonido(out):
    from sonido import Mix
    s=Mix(TOTAL,bpm=104,mood="suspenso")
    for a,d in GL: s.whoosh(a,.3,.5,2000,6000); s.clic(a+.05,.8); s.clic(a+.15,.6)
    s.whoosh(VS[1]-.25,.4,.4); s.subida(T_LEV-.1,T_GAR-T_LEV+.4,.2); s.golpe(T_GAR+.35,.35)
    s.whoosh(VS[2]-.25,.4,.4); s.golpe(T_SIM,.5); s.whoosh(VS[3]-.25,.4,.4)
    for k in range(8): s.clic(T_140-.2+k*.18,.35)
    s.whoosh(T_SALIR-.4,.3,.4); s.whoosh(VS[4]-.25,.4,.4); s.golpe(T_L,.3); s.golpe(T_J,.3); s.whoosh(VS[5]-.25,.4,.4); s.brillo(T_RAZ+.6,.1)
    for i,t in enumerate(VS): s.linea(os.path.join(AQ,"voz",f"w_{i}.wav"),t)
    s.guardar(out)
if __name__=="__main__":
    if sys.argv[1]=="video": sonido(sys.argv[2])
    run(TOTAL,draw,over,post)
