"""Short animado: Secreto #4, el perro que te rescata en moto de agua (GTA 6). Datos verificados 29/12 (Dot Esports 30/11, KeenGamer 21/11, The Loadout 26/11):
nadás solo lejos de la costa -> ladridos a lo lejos (Dot, KeenGamer) -> perro con anteojos de sol en moto de agua (Dot, KeenGamer) -> te lleva a una playa escondida
(Dot "secluded beach"; Loadout "somewhere special"). La billetera con plata y "grupo de perros" solo los dice Dot -> no se dicen ni se dibujan. Todo dibujo propio.
python3 perro.py still 0,1,2 hoja.jpg  |  python3 perro.py video mix.wav perro.mp4"""
import sys,os; AQ=os.path.dirname(os.path.abspath(__file__)); sys.path[:0]=[AQ,os.path.join(AQ,"..")]
from kit import *
_put=put
def put(c,s,size,col,x,y,k=1.,a=1.,rot=0):
    if k>.01 and a>.01: _put(c,s,size,col,x,y,k,a,rot)
D=json.load(open(os.path.join(AQ,"voz","words.json"))); VS=[]; t0=.1
for d in D["dur"]: VS.append(round(t0,2)); t0+=d+.25
TOTAL=round(t0+1.0,1)
def wt(i,j): return VS[i]+D["words"][i][j][1]
T_SOLO,T_LEJOS,T_COSTA=wt(1,2),wt(1,4),wt(1,7)
T_LADR=wt(2,6)
T_PERRO,T_ANT,T_MOTO=wt(3,3),wt(3,5),wt(3,10)
T_SUB,T_LLEVA,T_PLAYA=wt(4,1),wt(4,4),wt(4,7)
T_FIN=VS[5]
CAP=Captions(D,VS,{1:[3,2,3],2:[2,3,2],3:[4,4,2,3],4:[2,3,4],5:[3,3]},{"solo","lejos","ladridos","perro","anteojos","moto","agua","playa","escondida"})
BEACH=4200
# ---------- posicion de la moto de agua (x, y, escala, velocidad)
def ski(t):
    if t<VS[2]: return None
    if t<T_LADR-.3: return (980,-8,.3,1)
    if t<T_ANT-.05: k=eo(t,T_LADR-.3,T_ANT-.05); return (lerp(980,330,k),-8+8*k,lerp(.28,1,k**1.3),1-k*.9)
    if t<T_SUB+.45: return (330,0,1,0)
    if t<T_PLAYA+.35: k=ss(t,T_SUB+.45,T_PLAYA+.35); return (lerp(330,BEACH,k),lerp(0,-26,ss(t,T_PLAYA,T_PLAYA+.35)),1,1-ss(t,T_PLAYA,T_PLAYA+.35))
    return (BEACH,-26,1,0)
def camera(t):
    if t<VS[1]-.02: return camkeys([(0,-1150,-300,1500),(VS[1],-500,-300,1450)],t)
    if t<VS[2]-.02: return camkeys([(VS[1],0,-90,800),(T_LEJOS,0,-110,1000),(T_COSTA+.3,-800,-300,3400),(VS[2],-820,-300,3450)],t)
    if t<VS[3]: return camkeys([(VS[2],0,-80,850),(T_LADR-.2,0,-90,950),(T_LADR+.4,420,-150,1500),(VS[3],440,-150,1500)],t)
    if t<VS[4]: return camkeys([(VS[3],440,-150,1500),(T_ANT-.1,360,-240,820),(T_MOTO-.3,360,-240,800),(VS[4]-.1,220,-170,1300)],t)
    s=ski(t); x=s[0] if s else 330
    if t<T_FIN: return camkeys([(VS[4],220,-170,1300),(T_SUB+.5,260,-180,1200),(T_SUB+.9,x+120,-200,1450),(TOTAL,x+120,-200,1450)],t) if t<T_SUB+.9 else Cam(x+120-80*ss(t,T_PLAYA,T_FIN),-200-20*ss(t,T_PLAYA,T_FIN),lerp(1450,1250,ss(t,T_PLAYA,T_FIN)))
    return camkeys([(T_FIN,BEACH+40,-220,1250),(T_FIN+1.0,BEACH+60,-250,820),(TOTAL,BEACH+60,-250,800)],t)
# ---------- dibujo
def sky(c,t):
    c.set_source(lin(0,0,0,H,[(0,hx("2b7fe0")),(.45,hx("7fc4f0")),(.62,hx("ffd9a8")),(1,hx("ffb27a"))])); c.paint()
    glow(c,860,520,360,"fff0b0",.55); c.arc(860,520,80,0,7); fill(c,"fff6c8")
def clouds(c,t,camx):
    for i,(x,y,s) in enumerate([(100,260,1.2),(620,180,.9),(980,330,1.1),(1400,220,1.0),(1900,300,.8)]):
        xx=(x-camx*.08+3000)%2200-300
        c.save(); c.translate(xx,y); c.scale(s,s)
        for dx,dy,r in [(-60,10,45),(-10,-15,60),(50,5,50),(95,15,35)]: c.arc(dx,dy,r,0,7); fill(c,"ffffff",.85)
        c.restore()
def gull(c,x,y,t,s=1.):
    w=sin(t*9)*22; c.save(); c.translate(x,y); c.scale(s,s); c.move_to(-40,w); c.curve_to(-20,-12,-6,-6,0,4); c.curve_to(6,-6,20,-12,40,w); stroke(c,"ffffff",7); c.restore()
def island(c,x,y,s):
    c.save(); c.translate(x,y); c.scale(s,s); c.move_to(-220,0); c.curve_to(-120,-70,100,-70,220,0); c.close_path(); fill(c,"3f8a5a")
    c.move_to(-10,-50); c.curve_to(-6,-110,8,-150,20,-170); stroke(c,"6b4a2e",8)
    for a in (-2.4,-1.6,-.9,-.3): c.move_to(20,-170); c.line_to(20+70*cos(a),-170+50*sin(a)); stroke(c,"2f7a3a",10)
    c.restore()
def beach(c,t):
    x0=BEACH-420
    for rx,rh,rw in [(x0-150,420,260),(BEACH+760,520,300)]:   # rocas que esconden la playa
        poly(c,[(rx-rw,40),(rx-rw*.7,-rh*.7),(rx-rw*.2,-rh),(rx+rw*.4,-rh*.85),(rx+rw,40)]); c.set_source(lin(0,-rh,0,40,[(0,hx("8a8f99")),(1,hx("4f5560"))])); c.fill()
        c.move_to(rx-rw*.5,-rh*.5); c.line_to(rx-rw*.1,-rh*.3); stroke(c,"3d424c",6)
    c.move_to(x0,10); c.curve_to(x0+200,-30,x0+500,-40,BEACH+900,-50); c.line_to(BEACH+900,400); c.line_to(x0,400); c.close_path()
    c.set_source(lin(0,-50,0,200,[(0,hx("ffe6a6")),(1,hx("e8c27a"))])); c.fill()
    for i,(px,s) in enumerate([(BEACH-120,1.25),(BEACH+260,1.5),(BEACH+560,1.1)]): palm(c,px,-40,s,t,i)
    for sx in (BEACH+100,BEACH+420): c.arc(sx,-24,9,pi,0); fill(c,"ff9aa8")   # caracoles
def palm(c,x,y,s,t,i):
    c.save(); c.translate(x,y); c.scale(s,s); b=6*sin(t*1.5+i)
    c.move_to(0,0); c.curve_to(-20,-120,10,-220,30+b,-300); stroke(c,"7a5230",22)
    for a in (-2.8,-2.2,-1.6,-1.0,-.4,.2):
        c.move_to(30+b,-300); c.curve_to(30+b+70*cos(a),-300+40*sin(a)-30,30+b+140*cos(a),-300+90*sin(a)+20,30+b+160*cos(a),-300+110*sin(a)+60); stroke(c,"2f9a4a",16)
    c.arc(26+b,-292,12,0,7); fill(c,"6b3a1a"); c.restore()
def sea(c,t,x0,x1):
    c.rectangle(x0,0,x1-x0,3000); c.set_source(lin(0,0,0,1200,[(0,hx("2fc4d8")),(.4,hx("1690b8")),(1,hx("0b4a7a"))])); c.fill()
    for row in range(5):
        y=18+row*70; sp=60+row*25
        for x in range(int(x0)//sp*sp,int(x1),sp*3):
            xx=x+((row*37)%sp)+14*sin(t*2+x*.01); c.move_to(xx,y); c.line_to(xx+sp*.8,y); stroke(c,"e9fbff",5-row*.6,.55-row*.08)
    c.move_to(x0,0); [c.line_to(x,7*sin(x*.015+t*3)) for x in range(int(x0),int(x1)+40,40)]; stroke(c,"dff8ff",6,.8)
def swimmer(c,x,y,s,t,wave=0,look=0,wow=0):
    c.save(); c.translate(x,y+6*sin(t*2.6)); c.scale(s,s); c.set_line_cap(C.LINE_CAP_ROUND)
    c.move_to(-30,30); c.line_to(-30,-20); c.curve_to(-30,-45,30,-45,30,-20); c.line_to(30,30); c.close_path(); fill(c,"21b5a5")   # hombros
    a=1.2+.6*sin(t*9) if wave else .3
    c.move_to(24,-20); c.line_to(24+40*sin(a),-20-40*cos(a)*1.2); stroke(c,"1a9488",14); c.arc(24+40*sin(a),-20-48*cos(a),9,0,7); fill(c,"e5a77c")
    hy=-62; c.arc(0,hy,26,0,7); fill(c,"e9b083"); c.new_path(); c.arc(0,hy-6,27,pi,0); c.close_path(); fill(c,"e8453c")
    lx=6*look
    for ex in (-8,8): c.save(); c.translate(ex+lx,hy+2); c.scale(1,1+wow*.5); c.arc(0,0,4+wow*1.5,0,7); c.restore(); fill(c,"1b1b2b")
    if wow>.3: c.save(); c.translate(lx,hy+15); c.scale(6,4+6*wow); c.arc(0,0,1,0,7); c.restore(); fill(c,"6b1f2a")
    else: c.arc(lx,hy+10,8,.3,pi-.3); stroke(c,"6b1f2a",3.5)
    c.restore()
def rider(c,x,y,t,wow=0):   # el nadador sentado atras del perro
    c.save(); c.translate(x,y); c.set_line_cap(C.LINE_CAP_ROUND)
    c.move_to(0,-58); c.line_to(0,-120); stroke(c,"21b5a5",40)
    c.move_to(-4,-110); c.line_to(50,-90); c.line_to(80,-96); stroke(c,"1a9488",13); c.arc(82,-96,8,0,7); fill(c,"e5a77c")
    c.move_to(-4,-112); c.line_to(-40,-150-10*sin(t*8)); stroke(c,"1a9488",13); c.arc(-42,-154-10*sin(t*8),8,0,7); fill(c,"e5a77c")   # brazo arriba (¡yuju!)
    hy=-152; c.arc(0,hy,24,0,7); fill(c,"e9b083"); c.new_path(); c.arc(0,hy-6,25,pi,0); c.close_path(); fill(c,"e8453c")
    for ex in (2,14): c.arc(ex,hy+2,4,0,7); fill(c,"1b1b2b")
    c.arc(9,hy+9,9,.2,pi-.2); stroke(c,"6b1f2a",4); c.restore()
def dog(c,t,glasses=1.,wink=0.,tongue=1.,ears=0.):
    """perro dorado sentado en la moto, mirando a la derecha. origen = asiento"""
    c.save(); c.set_line_cap(C.LINE_CAP_ROUND); c.set_line_join(C.LINE_JOIN_ROUND)
    w=sin(t*12)*.5
    c.save(); c.translate(-48,-70); c.rotate(-.9+w); c.move_to(0,0); c.curve_to(-30,-10,-50,-40,-58,-70); stroke(c,"d99a3a",20); c.restore()   # cola
    c.save(); c.translate(0,-72); c.scale(58,50); c.arc(0,0,1,0,7); c.restore(); c.set_source(rad(-10,-90,90,[(0,hx("f5c46a")),(1,hx("d9952e"))])); c.fill()
    c.rectangle(-30,-96,62,26); fill(c,"e8453c")   # chaleco salvavidas
    c.rectangle(-4,-96,8,26); fill(c,"ffd23d")
    for dx in (34,52): c.move_to(dx,-60); c.line_to(84,-92); stroke(c,"e0a23e",17); c.arc(86,-93,10,0,7); fill(c,"f5d08a")   # patas al manubrio
    c.save(); c.translate(56,-150)
    c.save(); c.scale(46,42); c.arc(0,0,1,0,7); c.restore(); c.set_source(rad(-10,-12,60,[(0,hx("f8cc74")),(1,hx("dc9a34"))])); c.fill()
    c.save(); c.translate(40,14); c.scale(32,21); c.arc(0,0,1,0,7); c.restore(); fill(c,"f7dca0")   # hocico
    c.save(); c.translate(68,6); c.scale(11,9); c.arc(0,0,1,0,7); c.restore(); fill(c,"1b1414")
    if tongue>.05:
        c.save(); c.translate(42,32); c.scale(10,14*tongue); c.arc(0,.6,1,0,pi); c.restore(); fill(c,"ff6b8a")
    c.move_to(26,28); c.curve_to(36,36,50,34,58,26); stroke(c,"6b3a1a",4)
    c.save(); c.translate(-26,-8); c.rotate(.35+.25*sin(t*6)+ears); c.scale(18,36); c.arc(0,.8,1,0,7); c.restore(); fill(c,"b8741e")   # oreja
    # ojos (se ven si se saca los anteojos)
    for i,ex in enumerate((6,34)):
        if i==1 and wink>.5: c.move_to(ex-9,-8); c.curve_to(ex-4,-2,ex+4,-2,ex+9,-8); stroke(c,"1b1414",5)
        else: c.arc(ex,-8,7,0,7); fill(c,"1b1414"); c.arc(ex+2,-11,2.4,0,7); fill(c,"ffffff")
    if glasses>.02:   # anteojos de sol (bajan / suben)
        gy=-10-60*(1-glasses)
        c.save(); c.translate(0,gy)
        for ex in (6,36): c.save(); c.translate(ex,0); c.scale(17,13); c.arc(0,0,1,0,7); c.restore(); fill(c,"141428")
        c.move_to(20,-2); c.line_to(22,-2); stroke(c,"141428",5); c.move_to(-12,-4); c.line_to(-30,-10); stroke(c,"141428",5)
        for ex in (6,36): c.move_to(ex-8,-6); c.line_to(ex+2,4); stroke(c,"9fe8ff",3,.8)
        c.restore()
    c.restore(); c.restore()
def jetski(c,x,y,s,t,v,riders=0,glasses=1.,wink=0.,wow=0.):
    c.save(); c.translate(x,y+4*sin(t*5)*(1-v*.5)); c.scale(s,s); c.rotate(-.04*v+.02*sin(t*4))
    if v>.05:   # estela
        for i in range(6):
            k=(t*3+i/6)%1; c.arc(-150-k*260,-10-40*sin(k*pi)*v,18*(1-k)+6,0,7); fill(c,"ffffff",.8*(1-k))
        c.move_to(-140,-4); c.curve_to(-300,-60*v,-420,-20,-520,0); stroke(c,"ffffff",10,.6*v)
    if riders: rider(c,-70,-40,t,wow)
    poly(c,[(-140,-6),(150,-6),(196,-34),(160,-58),(-120,-58),(-146,-34)]); c.set_source(lin(0,-58,0,-6,[(0,hx("ffd84a")),(1,hx("e6a21a"))])); c.fill()
    poly(c,[(-130,-30),(170,-30),(160,-20),(-136,-20)]); fill(c,"e8453c")
    c.rectangle(-90,-74,120,18); fill(c,"2a2f3a")
    c.move_to(84,-58); c.line_to(92,-100); stroke(c,"2a2f3a",10); c.move_to(76,-100); c.line_to(110,-96); stroke(c,"2a2f3a",9)
    c.save(); c.translate(-20,-58); dog(c,t,glasses,wink); c.restore()
    c.move_to(-150,-4); [c.line_to(xx,-4+5*sin(xx*.05+t*6)) for xx in range(-150,210,15)]; stroke(c,"e9fbff",7,.9)   # agua sobre el casco
    c.restore()
def guau(c,t,a):   # globo de ladridos (en pantalla)
    for i,(x,y,r) in enumerate([(700,700,.0),(780,560,.25),(660,420,.5)]):
        k=back(t,a+r,.25)*(1-ss(t,a+1.8,a+2.1))
        put(c,"¡GUAU!",88 if i!=1 else 104,"ffffff",x,y,k,1,-.12+.1*i)
def draw(c,t):
    sky(c,t); cam=camera(t); clouds(c,t,cam.x)
    c.save(); cam.apply(c)
    x0=cam.x-cam.vh*.6-200; x1=cam.x+cam.vh*.6+200
    island(c,-1450,0,.7); island(c,BEACH-1500,0,.4)
    if VS[1]-.02<=t<VS[4]: gull(c,-200+90*(t-VS[1]),-420+20*sin(t),t,1.2)
    sw=ski(t)
    # nadador (antes de subirse)
    if VS[1]-.02<=t<T_SUB-.05:
        wave=T_SOLO<t<T_LEJOS+.6 or T_MOTO-.4<t<T_SUB
        look=1 if t>T_LADR-.25 else 0; wow=ss(t,T_PERRO-.1,T_PERRO+.25)
        swimmer(c,0,0,1.3,t,wave,look,wow)
    sea(c,t,x0,x1)
    if t>VS[4]-.3: beach(c,t)
    # moto de agua del gancho (adelanto: salta una ola)
    if t<VS[1]-.02:
        k=cl((t-.05)/3.6); x=lerp(-1400,-380,k); jy=-260*max(0,sin(cl((k-.38)/.34)*pi))
        jetski(c,x,jy,1.05,t,1,0,1,0)
        if .66<k<.8: splash_at(c,x-80,0,(k-.66)*6)
    elif sw:
        x,y,s,v=sw
        on=t>T_SUB+.15
        gl=1-ss(t,T_FIN+.2,T_FIN+.6)*1.0
        jetski(c,x,y,s,t,v,on,glasses=max(gl,0),wink=1 if t>T_FIN+.7 else 0)
        if T_SUB-.05<t<T_SUB+.2:   # salto del nadador a la moto
            k=ss(t,T_SUB-.05,T_SUB+.2); rx,ry=lerp(0,x-70,k),lerp(-20,-60,k)-90*sin(k*pi)
            swimmer(c,rx,ry,1.15,t,1,1,0)
        if T_SUB<t<T_SUB+.8: splash_at(c,40,0,(t-T_SUB)*1.4)
        if T_ANT-.05<t<T_ANT+1.0: brill(c,x+60,y-58-160,t,T_ANT); brill(c,x+90,y-58-162,t,T_ANT+.15)
    c.restore()
def splash_at(c,x,y,d):
    for i in range(9):
        a=-pi/2+(i-4)*.32; r=150*d*2; c.arc(x+cos(a)*r,y+sin(a)*r+300*(d*2)**2*.4,12*(1-d*.9),0,7); fill(c,"dff8ff",.9*(1-d*.6))
def brill(c,x,y,t,a):
    k=t-a
    if 0<k<1.0:
        s=46*sin(k/1.0*pi); c.save(); c.translate(x,y); c.rotate(k*2)
        for r in (0,pi/2): c.save(); c.rotate(r); poly(c,[(-s,0),(0,-s*.18),(s,0),(0,s*.18)]); fill(c,"ffffff",.95); c.restore()
        c.restore()
def over(c,t):
    if t<VS[1]-.05:
        k=1+.1*math.exp(-t*9); a=1-ss(t,VS[1]-.25,VS[1]-.05)
        put(c,"SECRETO #4",120,"ffffff",W/2,230,k,a); put(c,"UN PERRO",180,"ffc23d",W/2,400,k,a); put(c,"TE RESCATA",140,"ffc23d",W/2,570,k,a)
        if t>wt(0,1): put(c,"en GTA 6",96,"ffffff",W/2,1640,back(t,wt(0,1),.25),a)
    if VS[2]<t<VS[3]+.3 and t>T_LADR-.05: guau(c,t,T_LADR-.05)
    if T_PLAYA-.1<t<T_FIN+.2: put(c,"PLAYA ESCONDIDA",92,"ffffff",W/2,300,back(t,T_PLAYA-.1,.3),1-ss(t,T_FIN,T_FIN+.2))
    if t>T_FIN+.05: put(c,"¿TE SUBÍS?",130,"ffc23d",W/2,280,back(t,T_FIN+.1,.3)); put(c,"SÍ o NO",96,"ffffff",W/2,430,back(t,T_FIN+.5,.3))
    CAP.draw(c,t)
def sonido(out):
    from sonido import Mix,X,f,env,S
    import numpy as np
    s=Mix(TOTAL,bpm=120,mood="alegre"); s.mar(.18); s.splash(T_SUB,.6); s.whoosh(VS[1]-.25,.4,.5)
    def motor(a,b,g):   # motor de la moto de agua
        x=X(b-a); fr=95+25*np.sin(x*3); saw=2*((np.cumsum(fr)/S)%1)-1; n=s.noise(x)
        s.add(s.fx,(f(saw,hi=900)*.7+f(n,300,1800)*.3)*np.minimum(x/.3,1)*np.minimum((b-a-x)/.4,1),a,g)
    motor(.05,VS[1]-.05,.35); motor(T_LADR-.3,T_ANT,.22); motor(T_SUB+.4,T_PLAYA+.4,.3)
    def ladrido(t,g=.5):
        x=X(.22); fr=520*np.exp(-x*5)+260; y=np.sin(2*np.pi*np.cumsum(fr)/S)+.6*np.sign(np.sin(2*np.pi*np.cumsum(fr*.5)/S)); s.add(s.fx,f(y*env(x,.008,.07),300,2500),t,g)
    for i in range(3): ladrido(T_LADR+.05+i*.28,.35)
    ladrido(T_FIN+.75,.45); s.brillo(T_ANT,.1); s.splash(.05+3.6*.66,.4)
    for i,t in enumerate(VS): s.linea(os.path.join(AQ,"voz",f"w_{i}.wav"),t)
    s.guardar(out)
if __name__=="__main__":
    if sys.argv[1]=="video": sonido(sys.argv[2])
    run(TOTAL,draw,over)
