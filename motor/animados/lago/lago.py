"""Short animado: el lago que se vacia (represa de Mount Kalaga, GTA 6). Datos verificados 27/12 (gfinity, thetab, xboxplay, holdtoreset):
techo del edificio de control -> escotilla -> agua en LOW + palanca -> 5 a 7 dias del juego -> en el fondo: auto hundido (station wagon),
pistola unica (Patriarch DRX) y meteoritos rojos. Todo dibujo propio.
python3 lago.py still 0,1,2 hoja.jpg  |  python3 lago.py video mix.wav lago.mp4"""
import sys,os; AQ=os.path.dirname(os.path.abspath(__file__)); sys.path[:0]=[AQ,os.path.join(AQ,"..")]
from kit import *
_put=put
def put(c,s,size,col,x,y,k=1.,a=1.,rot=0):
    if k>.01 and a>.01: _put(c,s,size,col,x,y,k,a,rot)
D=json.load(open(os.path.join(AQ,"voz","words.json"))); VS=[]; t0=.1
for d in D["dur"]: VS.append(round(t0,2)); t0+=d+.25
TOTAL=round(t0+.55,1)
def wt(i,j): return VS[i]+D["words"][i][j][1]
T_TECHO,T_BAJAS,T_ESC=wt(1,2),wt(1,7),wt(1,10)
T_BAJO,T_TIRAS,T_PAL=wt(2,4),wt(2,6),wt(2,9)
T_DIAS,T_SECO=wt(3,1),wt(3,6)
T_FONDO,T_AUTO,T_PIST,T_METEO=wt(4,3),wt(4,6),wt(4,9),wt(4,13)
T_COM=wt(5,6)
CAP=Captions(D,VS,{1:[3,3,2,3],2:[4,3,3],3:[3,4],4:[4,3,3,3],5:[3,3,1]},{"techo","escotilla","bajo","palanca","seco","auto","pistola","meteorito","comentá"})
INT0,INT1=T_ESC+.75,VS[3]-.05   # interior (sala de control)
# ---------- agua y cielo
def WL(t): return lerp(70,560,ss(t,VS[3]+.15,T_SECO+.2)**.9)   # nivel del agua (y del mundo)
def dayp(t):   # fase del dia: 0 mediodia; en el secado pasan ~6 dias
    return 0 if t<VS[3] else min(6.,(t-VS[3])/(T_SECO-VS[3]+.1)*6)
def skycol(t):
    p=dayp(t)%1; n=(1-cos(p*2*pi))/2   # 0 dia, 1 noche
    if p==0 and t>VS[4]: n=0
    top=[lerp(a,b,n) for a,b in zip(hx("2f8fe0")[:3],hx("0b1236")[:3])]; bot=[lerp(a,b,n) for a,b in zip(hx("ffd9a0")[:3],hx("2a2f6a")[:3])]
    return top,bot,n
def basin(x): # fondo del lago
    if x<-1350: return 0
    if x>430: return 600
    k=(x+1350)/1780; return 40+520*sin(min(1,k*1.12)*pi/1.12*.98)**.8 if k<.89 else 560
PTS=[(x,basin(x)) for x in range(-1700,440,20)]
R2=random.Random(3)
TREES=[(R2.uniform(-2200,1700),R2.uniform(.8,1.5)) for _ in range(46)]
CRACKS=[(R2.uniform(-1100,350),R2.uniform(0,1)) for _ in range(40)]
def tree(c,x,y,s,col):
    c.save(); c.translate(x,y); c.scale(s,s)
    c.rectangle(-7,-30,14,32); fill(c,"4a2d1c")
    for i,(w,h) in enumerate([(70,-60),(56,-105),(40,-145)]): poly(c,[(-w,h+60-15*i),(w,h+60-15*i),(0,h-30)]); fill(c,col)
    c.restore()
def person(c,x,y,s,t,walk=0,arms=(.4,-.4),wow=0,flip=1,crouch=0):
    """x,y = pies. arms = angulo de cada brazo (0 abajo, pi arriba)"""
    c.save(); c.translate(x,y); c.scale(s*flip,s); c.set_line_cap(C.LINE_CAP_ROUND); c.set_line_join(C.LINE_JOIN_ROUND)
    b=sin(t*14)*walk; hip=-70+crouch*22-abs(b)*4
    for sg in (-1,1):
        k=sg*b*24; c.move_to(0,hip); c.line_to(k*.7,hip/2+crouch*6); c.line_to(k,0); stroke(c,"2b3f78",17)
        c.move_to(k-2,-2); c.line_to(k+14,-2); stroke(c,"222222",12)
    c.move_to(0,hip+4); c.line_to(0,hip-62); stroke(c,"21b5a5",42)   # remera
    for sg,a in zip((-1,1),arms):
        ax,ay=sg*14,hip-52; ex,ey=ax+sg*30*sin(a)+sg*4,ay+30*cos(a); hx_,hy=ex+sg*28*sin(a+.3*sg*0),ey+28*cos(a)
        c.move_to(ax,ay); c.line_to(ex,ey); c.line_to(hx_,hy); stroke(c,"1a9488",13); c.arc(hx_,hy,8,0,7); fill(c,"e5a77c")
    hy0=hip-92; c.arc(0,hy0,24,0,7); fill(c,"e9b083")
    c.new_path(); c.arc(0,hy0-6,25,pi,0); c.close_path(); fill(c,"e8453c"); c.move_to(4,hy0-8); c.line_to(36,hy0-6); stroke(c,"c0302a",8)
    for ex in (2,14): c.save(); c.translate(ex,hy0+2); c.scale(1,1+wow*.6); c.arc(0,0,3.6+wow*1.4,0,7); c.restore(); fill(c,"1b1b2b")
    if wow>.3: c.save(); c.translate(9,hy0+14); c.scale(6,4+6*wow); c.arc(0,0,1,0,7); c.restore(); fill(c,"6b1f2a")
    else: c.arc(9,hy0+9,8,.3,pi-.3); stroke(c,"6b1f2a",3.5)
    c.restore()
def pos_person(t):
    """camino del personaje afuera: llega al generador, salta al techo, va a la escotilla, cae"""
    if t<VS[1]: return 980,-30,0,1,0
    a=VS[1]
    if t<a+.35: k=t-a; return lerp(980,900,k/.35),-30,1,-1,0
    if t<a+.7: k=ss(t,a+.35,a+.7); return lerp(900,830,k),-30-80*k-60*sin(k*pi),0,-1,0      # salto al generador
    if t<T_TECHO+.1: k=ss(t,a+.7,T_TECHO+.1); return lerp(830,770,k),-110-120*k-70*sin(k*pi),0,-1,0   # salto al techo
    if t<T_BAJAS-.1: k=ss(t,T_TECHO+.1,T_BAJAS-.1); return lerp(770,660,k),-230,1,-1,0
    if t<T_ESC: return 660,-230,0,-1,1      # abre la escotilla
    k=ei(t,T_ESC,T_ESC+.6); return 630,-230+400*k,0,-1,2   # cae por la escotilla
KEYS_IN=[(0,-250,150,2900),(VS[1]-.3,-200,140,2700)]
def camera(t):
    if t<VS[1]-.05: return camkeys([(0,-380,160,2500),(VS[1],-300,150,2250)],t)
    if t<INT0:
        px,py,*_=pos_person(t); k=ss(t,VS[1]-.05,VS[1]+.5)
        return camkeys([(VS[1],820,-160,1150),(T_BAJAS,690,-230,900),(T_ESC,640,-210,760),(INT0,630,-40,620)],t)
    if t<VS[4]-.1: return camkeys([(VS[3],-380,230,2600),(T_SECO+.3,-360,260,2450)],t)
    return camkeys([(VS[4]-.1,-360,260,2450),(T_FONDO+.2,-380,470,1500),(T_AUTO+.25,-470,500,860),(T_PIST-.15,-470,500,860),(T_PIST+.25,-330,520,700),
                    (T_METEO-.25,-330,520,700),(T_METEO+.2,-160,500,760),(VS[5]+.2,-180,480,900),(VS[5]+.9,-280,450,1350),(TOTAL,-280,440,1400)],t)
def sky(c,t):
    top,bot,n=skycol(t); g=C.LinearGradient(0,0,0,H); g.add_color_stop_rgb(0,*top); g.add_color_stop_rgb(1,*bot); c.set_source(g); c.paint()
    if n>.3:
        for x,y,r,p in STARS: c.arc(x,y,r,0,7); c.set_source_rgba(.9,.95,1,(n-.3)*(.5+.4*sin(t*3+p))); c.fill()
    p=dayp(t); a=(p%1)*2*pi   # sol y luna dan vueltas
    sx,sy=W/2+620*sin(a),560-430*cos(a)
    if sy<1300: glow(c,sx,sy,330,"ffe08a",.55*(1-n)); c.arc(sx,sy,78,0,7); fill(c,"fff2b0",1-n*.8)
    mx,my=W/2-620*sin(a),560+430*cos(a)
    if my<1300: glow(c,mx,my,240,"aac8ff",.4*n); c.arc(mx,my,52,0,7); fill(c,"eef3ff",n)
    return n
def world(c,t,n):
    dark=lambda col,k=.55: tuple(lerp(v,v*.3+(.1 if i==2 else .03),n*k) for i,v in enumerate(hx(col)[:3]))+(1,)
    # montanas
    for i,(y0,col,amp) in enumerate([(-420,"6b8fb8",380),(-200,"4f7f6a",260)]):
        c.move_to(-3500,y0+300); [c.line_to(x,y0-amp*(.5+.5*sin(x*.0021+i*2)*cos(x*.0013+i))) for x in range(-3500,3500,60)]
        c.line_to(3500,2400); c.line_to(-3500,2400); c.close_path(); c.set_source_rgba(*dark(col))
        c.fill()
        if i==1:
            for x in range(-3400,3400,95):
                yy=y0-amp*(.5+.5*sin(x*.0021+i*2)*cos(x*.0013+i)); tree(c,x+30*sin(x),yy+70+40*sin(x*.37),1.1+.4*sin(x*1.3),"3f7a52" if n<.5 else "1a3a28")
    for x,s in TREES:
        if x<-1300 or x>1000: tree(c,x,10,s,"2f6b43" if n<.5 else "163824")
    # cuenca
    c.move_to(-3000,0); c.line_to(-1700,0); [c.line_to(*p) for p in PTS]; c.line_to(440,620); c.line_to(3000,620); c.line_to(3000,2400); c.line_to(-3000,2400); c.close_path()
    c.set_source(lin(0,0,0,700,[(0,dark("8a6a45")),(1,dark("4f3a26"))])); c.fill()
    c.rectangle(-3000,-8,1300,16); fill(c,"5f8f3a"); c.rectangle(440,600,3000,30); fill(c,"5f8f3a")
    wl=WL(t); dry=ss(t,VS[3]+.5,T_SECO)
    if dry>.05:   # barro con grietas
        for x,r in CRACKS:
            y=basin(x)-4
            if y>wl: c.move_to(x,y); c.line_to(x+10+r*20,y-6); c.line_to(x+24,y-2); stroke(c,"3a2a1a",3,dry)
    objects(c,t,wl)
    # agua
    if wl<555:
        xs=[x for x,y in PTS if y>wl]; x0,x1=(xs[0],xs[-1]) if xs else (-260,-240)
        c.move_to(x0,wl); [c.line_to(x,wl+5*sin(x*.02+t*3)) for x in range(int(x0),int(x1)+1,20)]
        [c.line_to(x,y) for x,y in PTS[::-1] if y>wl]; c.close_path()
        c.set_source(lin(0,wl,0,600,[(0,(*dark("2fb8d6")[:3],.92)),(1,(*dark("0d4f7a")[:3],.97))])); c.fill()
        for i in range(8):
            gx=lerp(x0,x1,(i*.13+t*.05)%1); c.move_to(gx,wl+12); c.line_to(gx+40,wl+12); stroke(c,"e9fbff",4,.6*(1-n))
    else:   # charquito final
        c.save(); c.translate(-250,575); c.scale(120,14); c.arc(0,0,1,0,7); c.restore(); fill(c,"2d8fb0",.9)
    dam(c,t,n)
def objects(c,t,wl):
    # auto hundido (rural viejo, con musgo), inclinado
    c.save(); c.translate(-470,520); c.rotate(-.12)
    c.rectangle(-110,-50,220,48); fill(c,"7a4a2a"); poly(c,[(-90,-50),(-60,-92),(70,-92),(96,-50)]); fill(c,"5b3a22")
    for xx in (-70,10): c.rectangle(xx,-86,58,32); fill(c,"1d3b47",.85)
    c.rectangle(-110,-30,220,10); fill(c,"c2a070");
    for xx in (-70,70): c.arc(xx,0,24,0,7); fill(c,"1a1a1a"); c.arc(xx,0,10,0,7); fill(c,"777777")
    for i in range(6): c.arc(-100+i*40,-50,10,pi,0); fill(c,"4f7d2c",.9)
    c.restore()
    # pistola unica dorada
    c.save(); c.translate(-330,548); c.rotate(.1); c.rectangle(-30,-12,58,14); fill(c,"d9a62e"); poly(c,[(-28,0),(-12,0),(-18,26),(-34,26)]); fill(c,"8a5a1a"); c.restore()
    if t>T_PIST-.1: k=t-T_PIST; glow(c,-330,540,60+20*sin(t*9),"ffe27a",.9*cl(k*3)); brill(c,-320,530,t,T_PIST)
    # meteorito rojo
    c.save(); c.translate(-140,545)
    poly(c,[(-46,10),(-38,-24),(-8,-44),(30,-30),(48,4),(20,16)]); c.set_source(lin(0,-44,0,16,[(0,hx("ff6a5a")),(1,hx("7a1020"))])); c.fill()
    for a,b in [((-20,-20),(0,-34)),((4,-14),(26,-22))]: c.move_to(*a); c.line_to(*b); stroke(c,"ffd0c0",4,.8)
    c.restore(); glow(c,-140,530,110+15*sin(t*4),"ff3b3b",.55 if t>T_METEO-.1 else .25)
def brill(c,x,y,t,a):
    k=t-a
    if 0<k<1.2:
        s=40*sin(k/1.2*pi); c.save(); c.translate(x,y); c.rotate(k*2)
        for r in (0,pi/2): c.save(); c.rotate(r); poly(c,[(-s,0),(0,-s*.18),(s,0),(0,s*.18)]); fill(c,"ffffff",.95); c.restore()
        c.restore()
def dam(c,t,n):
    k=1-n*.55
    poly(c,[(430,-40),(520,-40),(560,620),(400,620)]); c.set_source(lin(400,0,560,0,[(0,(.75*k,.74*k,.7*k,1)),(1,(.55*k,.54*k,.52*k,1))])); c.fill()
    for y in range(0,600,80): c.move_to(440,y); c.line_to(530,y); stroke(c,"7c7a75",3)
    if VS[3]<t<T_SECO+.6:   # chorro de la compuerta
        q=ss(t,VS[3],VS[3]+.4)*(1-ss(t,T_SECO,T_SECO+.6))
        for i in range(5): c.move_to(540,560+i*6); c.curve_to(620,560,700,600,780+i*30+20*sin(t*8+i),640); stroke(c,"bfefff",18-i*2,.8*q)
    # edificio de control + generador amarillo
    c.rectangle(540,-230,230,190); fill(c,"d2b48a" if n<.5 else "7a6a55"); c.rectangle(530,-240,250,16); fill(c,"8a7a62")
    c.rectangle(600,-150,40,110); fill(c,"6b4a2e"); c.rectangle(690,-170,50,40); fill(c,"9fd2e6",.9)
    c.rectangle(780,-110,90,80); fill(c,"f2c02e"); c.rectangle(790,-100,30,20); fill(c,"3a3a3a")
    c.arc(890,-60,30,0,7); fill(c,"f0f0f0")   # tanque de gas blanco
    op=ss(t,T_BAJAS-.1,T_BAJAS+.25) if t<INT0+1 else 1
    c.save(); c.translate(610,-240); c.rotate(-1.6*op); c.rectangle(0,-6,44,8); fill(c,"5a5a5a"); c.restore()
    if op>.3: c.rectangle(612,-242,42,6); fill(c,"111111")
    for x in range(880,1300,26): c.move_to(x,-30); c.line_to(x,-120); stroke(c,"9aa0a6",3)   # alambrado
    c.move_to(870,-110); c.line_to(1300,-110); stroke(c,"9aa0a6",4); c.rectangle(-3000,-30,0,0)
    c.rectangle(520,-32,900,6); fill(c,"6f6a60")
def interior(c,t):
    c.set_source(lin(0,0,0,H,[(0,hx("2a3340")),(1,hx("151b24"))])); c.paint()
    c.rectangle(0,1250,W,700); fill(c,"3a4250")
    glow(c,540,300,520,"ffe6a8",.35); c.rectangle(420,140,240,30); fill(c,"fff3c4")   # lampara
    # consola
    c.rectangle(120,560,840,420); fill(c,"6f7d8a"); c.rectangle(140,580,800,90); fill(c,"222a33")
    put(c,"CONTROL DE AGUA",52,"9df7c9",540,625)
    lit=t>T_BAJO-.05
    for i,(lab,col) in enumerate([("ALTO","e84a4a"),("BAJO","32d17a")]):
        x=330+i*200; p=1 if (i==1 and lit) else 0; d=6*ss(t,T_BAJO-.1,T_BAJO)*(1-ss(t,T_BAJO+.15,T_BAJO+.3)) if i==1 else 0
        c.arc(x,760+d,62,0,7); fill(c,"1b1f24"); c.arc(x,755+d,52,0,7); fill(c,col,.45+.55*p)
        if p: glow(c,x,755,150,col,.6)
        put(c,lab,54,"ffffff",x,865)
    # palanca
    a=-.55+1.1*ss(t,T_TIRAS,T_PAL+.1)
    c.save(); c.translate(800,840); c.rotate(a); c.rectangle(-12,-220,24,220); fill(c,"b0b6bb"); c.arc(0,-225,38,0,7); fill(c,"e8453c"); c.restore()
    c.rectangle(740,820,120,50); fill(c,"3b444d")
    # personaje (de espaldas, grande)
    land=eo(t,INT0,INT0+.3); px=lerp(600,520,ss(t,T_BAJO+.2,T_TIRAS)); px=lerp(px,690,ss(t,T_TIRAS-.2,T_TIRAS+.1))
    arm=(lerp(.3,2.0,ss(t,T_BAJO-.35,T_BAJO-.1)) if t<T_TIRAS-.2 else lerp(2.3,1.2,ss(t,T_TIRAS,T_PAL)),.3+.3*sin(t*3))
    person(c,px,lerp(900,1330,land),2.5,t,0,arm,wow=ss(t,T_PAL,T_PAL+.3),flip=-1 if px>650 else 1,crouch=1-ss(t,INT0+.2,INT0+.5))
    if t>T_PAL: put(c,"¡CLONC!",90,"ffc23d",820,440,back(t,T_PAL,.25),1-ss(t,T_PAL+.7,T_PAL+.9),-.12)
def draw(c,t):
    if INT0<=t<INT1: interior(c,t); return
    n=sky(c,t); cam=camera(t); c.save(); cam.apply(c); world(c,t,n)
    # personaje afuera
    if t<INT0:
        x,y,w,f,mode=pos_person(t)
        if mode<2 or y<-180: person(c,x,y,1.5,t,w,(.3,-.3) if mode==0 else (2.2,1.8),wow=0,flip=f)
    elif t>VS[4]-.1:   # en el fondo del lago, con la boca abierta
        wow=ss(t,T_AUTO,T_AUTO+.3); arms=(2.6,2.6) if t>VS[5] else (.6+1.4*wow,-.4)
        person(c,-260,560,1.35,t,0,arms,wow=wow,flip=1 if t<T_METEO else -1)
        fish(c,t)
    if t<VS[1]: kx=-700+40*t; ky=WL(t)-6+5*sin(t*3); c.save(); c.translate(kx,ky); c.rotate(.04*sin(t*2)); c.move_to(-90,0); c.curve_to(-40,22,40,22,90,0); c.close_path(); fill(c,'ff5a3c'); person(c,0,0,.8,t,0,(1.6+.5*sin(t*4),1.6-.5*sin(t*4))); c.move_to(-60,-70+40*sin(t*4)); c.line_to(60,-70-40*sin(t*4)); stroke(c,'333333',6); c.restore()
    # pez que salta al principio
    if .3<t<1.6: k=(t-.3)/1.3; fx,fy=lerp(-500,-300,k),110-260*sin(k*pi); fish_at(c,fx,fy,-.8+1.6*k,1.6)
    if 1.45<t<2.1: splash(c,-300,105,t-1.45)
    c.restore()
def fish_at(c,x,y,rot,s=1.):
    c.save(); c.translate(x,y); c.rotate(rot); c.scale(s,s); c.save(); c.scale(34,16); c.arc(0,0,1,0,7); c.restore(); fill(c,"ff9a3c")
    poly(c,[(-30,0),(-54,-16),(-54,16)]); fill(c,"ff7a1c"); c.arc(18,-4,4,0,7); fill(c,"1b1b2b"); c.restore()
def fish(c,t):  # el pez del charquito salta en el remate
    a=VS[5]+.3; k=(t-a)%1.1/1.1 if t>a else 0
    fish_at(c,-250+30*sin(t),572-120*sin(k*pi) if t>a else 572,(k-.5)*2 if t>a else .1+.1*sin(t*9),.9)
def splash(c,x,y,d):
    for i in range(9):
        a=-pi/2+(i-4)*.32; r=120*d*3; c.arc(x+cos(a)*r,y+sin(a)*r+300*(d*3)**2*.4,9*(1-d*1.4),0,7); fill(c,"dff8ff",.9)
def over(c,t):
    if t<VS[1]-.05:
        k=1+.1*math.exp(-t*9); a=1-ss(t,VS[1]-.25,VS[1]-.05)
        put(c,"SECRETO #1",130,"ffffff",W/2,210,k,a); put(c,"VACIÁ",190,"ffc23d",W/2,380,k,a); put(c,"EL LAGO",190,"ffc23d",W/2,560,k,a)
        if t>wt(0,1): put(c,"en GTA 6",96,"ffffff",W/2,1600,back(t,wt(0,1),.25),a)
    if VS[3]<t<VS[4]-.1:
        d=int(dayp(t))+1; put(c,f"DÍA {min(d,6)}" if d<6 else "DÍAS DESPUÉS",92,"ffffff",W/2,260,1,1)
    if t>VS[5]+.05: put(c,"¿QUÉ BUSCARÍAS?",100,"ffffff",W/2,250,back(t,VS[5]+.1,.3))
    CAP.draw(c,t)
def sonido(out):
    from sonido import Mix
    s=Mix(TOTAL,bpm=118,mood="alegre"); s.viento(.08); s.splash(1.45,.5); s.whoosh(VS[1]-.2); s.golpe(VS[1]+.7,.3); s.golpe(T_TECHO+.1,.3)
    s.clic(T_BAJAS); s.whoosh(T_ESC,.6,.5,800,200); s.golpe(INT0+.05,.5); s.clic(T_BAJO-.05,.8); s.golpe(T_PAL,.6); s.subida(VS[3]-.9,.8)
    s.mar(.0); s.whoosh(VS[3]+.2,1.8,.35); s.whoosh(VS[4]-.1,.8,.5,2500,300)
    s.golpe(T_AUTO,.4); s.brillo(T_PIST,.12); s.golpe(T_METEO,.5); s.brillo(T_METEO,.1)
    for i in range(3): s.splash(VS[5]+.3+i*1.1+.5,.18)
    for i,t in enumerate(VS): s.linea(os.path.join(AQ,"voz",f"w_{i}.wav"),t)
    s.guardar(out)
if __name__=="__main__":
    if sys.argv[1]=="video": sonido(sys.argv[2])
    run(TOTAL,draw,over)
