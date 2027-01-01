"""Short animado: Secreto #3 — el cangrejo gigante (GTA 6). Datos verificados 28/12 (VGC 04/12, KeenGamer, allthings.how 14/12, magicgameworld 22/12):
cabana/puesto de investigacion en una isla con cerca en el pantano de Pelican Valley (Gullet Marsh), se llega en lancha -> prendes la luz con la llave
de luz de afuera -> la clave de la computadora esta tallada en el piso del cuarto (CLEAVES) -> al salir de la computadora el cangrejo (Karkinos)
cae del techo y te tira al piso -> te lo sacas de encima (botones) y se escapa -> despues lo podes ir a buscar a una isla del pantano (VGC, MGW).
Todo dibujo propio (sin personajes oficiales).   python3 cangrejo.py still 0,1,2 hoja.jpg  |  python3 cangrejo.py video mix.wav cangrejo.mp4"""
import sys,os; AQ=os.path.dirname(os.path.abspath(__file__)); sys.path[:0]=[AQ,os.path.join(AQ,"..")]
from kit import *
_put=put
def put(c,s,size,col,x,y,k=1.,a=1.,rot=0):
    if k>.01 and a>.01: _put(c,s,size,col,x,y,k,a,rot)
D=json.load(open(os.path.join(AQ,"voz","words.json"))); VS=[]; t0=.1
for d in D["dur"]: VS.append(round(t0,2)); t0+=d+.25
TOTAL=round(t0+.6,1)
def wt(i,j): return VS[i]+D["words"][i][j][1]
T_CANG=wt(0,5)
T_CABANA,T_PANTANO,T_LANCHA=wt(1,3),wt(1,8),wt(1,12)
T_LUZ,T_PISO,T_CLAVE,T_COMPU=wt(2,2),wt(2,6),wt(2,11),wt(2,14)
T_LEV,T_CANG3,T_CAE,T_TECHO,T_TIRA=wt(3,2),wt(3,7),wt(3,8),wt(3,10),wt(3,13)
T_SACAS,T_ESCAPA,T_PANT4=wt(4,2),wt(4,7),wt(4,9)
T_BUSCAR,T_IRIAS,T_SI=wt(5,5),wt(5,7),wt(5,8)
END=VS[5]+D["dur"][5]
CAP=Captions(D,VS,{1:[3,4,2,4],2:[3,4,3,5],3:[3,3,3,3,4],4:[2,2,4],5:[3,3,2,3]},
             {"cangrejo","cabaña,","pantano,","lancha.","luz,","piso","clave","techo","piso.","pantano.","buscar.","irías?"})
INT0=T_PISO-.3          # corte al interior
INT1=T_ESCAPA+.05       # vuelta al exterior
TSP=max(T_PANT4,INT1+.9)  # splash del cangrejo
LAND=T_TIRA-.08         # el cangrejo aterriza
R2=random.Random(11)
CYP=[(R2.uniform(-3200,3600),R2.uniform(.7,1.5)) for _ in range(46)]
REEDS=[(R2.uniform(-2600,3000),R2.uniform(.6,1.3),R2.random()*6) for _ in range(90)]
FIRE=[(R2.uniform(-1500,2400),R2.uniform(-700,-80),R2.random()*6) for _ in range(26)]
# ---------------------------------------------------------------- personajes
def person(c,x,y,s,t,walk=0,arms=(.4,-.4),wow=0,flip=1,crouch=0,shirt="21b5a5",cap="e8453c"):
    c.save(); c.translate(x,y); c.scale(s*flip,s); c.set_line_cap(C.LINE_CAP_ROUND); c.set_line_join(C.LINE_JOIN_ROUND)
    b=sin(t*14)*walk; hip=-70+crouch*22-abs(b)*4
    for sg in (-1,1):
        k=sg*b*24; c.move_to(0,hip); c.line_to(k*.7+crouch*14,hip/2+crouch*6); c.line_to(k,0); stroke(c,"2b3f78",17)
        c.move_to(k-2,-2); c.line_to(k+14,-2); stroke(c,"222222",12)
    c.move_to(0,hip+4); c.line_to(0,hip-62); stroke(c,shirt,42)
    for sg,a in zip((-1,1),arms):
        ax,ay=sg*14,hip-52; ex,ey=ax+sg*30*sin(a)+sg*4,ay+30*cos(a); hx_,hy=ex+sg*28*sin(a),ey+28*cos(a)
        c.move_to(ax,ay); c.line_to(ex,ey); c.line_to(hx_,hy); stroke(c,"1a9488",13); c.arc(hx_,hy,8,0,7); fill(c,"e5a77c")
    hy0=hip-92; c.arc(0,hy0,24,0,7); fill(c,"e9b083")
    c.new_path(); c.arc(0,hy0-6,25,pi,0); c.close_path(); fill(c,cap); c.move_to(4,hy0-8); c.line_to(36,hy0-6); stroke(c,"c0302a",8)
    for ex in (2,14): c.save(); c.translate(ex,hy0+2); c.scale(1,1+wow*.6); c.arc(0,0,3.6+wow*1.4,0,7); c.restore(); fill(c,"1b1b2b")
    if wow>.3: c.save(); c.translate(9,hy0+14); c.scale(6,4+6*wow); c.arc(0,0,1,0,7); c.restore(); fill(c,"6b1f2a")
    else: c.arc(9,hy0+9,8,.3,pi-.3); stroke(c,"6b1f2a",3.5)
    c.restore()
def crab(c,x,y,s,t,claw=.3,walk=0,eyes=1.,flip=1,wink=0.,wave=0.,stalk=1.,angry=0.,glowe=0.):
    """x,y = donde apoya (centro de abajo del caparazon). Tamaño base: caparazon de 300 de ancho."""
    c.save(); c.translate(x,y); c.scale(s*flip,s); c.set_line_cap(C.LINE_CAP_ROUND); c.set_line_join(C.LINE_JOIN_ROUND)
    by=-120
    # patas (4 por lado)
    for sg in (-1,1):
        for i in range(4):
            ph=t*16*walk+i*1.6+(sg>0)*.8; up=max(0,sin(ph))*30*walk
            x0=sg*(70+i*22); y0=by+20+i*6; kx=sg*(170+i*34); ky=by-40+i*14-up; fx=sg*(205+i*30)+cos(ph)*20*walk; fy=0-up*.4
            c.move_to(x0,y0); c.line_to(kx,ky); c.line_to(fx,fy); stroke(c,"8a2412",22); c.move_to(x0,y0); c.line_to(kx,ky); c.line_to(fx,fy); stroke(c,"d9502a",14)
    # caparazon
    c.save(); c.translate(0,by); c.scale(160,92); c.arc(0,0,1,0,7); c.restore(); c.set_source(rad(-40,by-50,220,[(0,hx("ff9a5c")),(.6,hx("e2532a")),(1,hx("9a2a14"))])); c.fill()
    c.save(); c.translate(0,by+40); c.scale(130,40); c.arc(0,0,1,0,pi); c.restore(); fill(c,"f2c9a0",.9)
    for px,py,r in ((-70,-30,14),(-20,-55,10),(40,-40,16),(85,-12,9),(-100,5,8),(10,-10,7)): c.arc(px,by+py,r,0,7); fill(c,"b8381c",.8)
    # boca
    c.arc(0,by+28,16,.2,pi-.2); stroke(c,"5a1208",5)
    # ojos en palitos
    for sg in (-1,1):
        ex,ey=sg*48,by-90-60*stalk+6*sin(t*3+sg)
        c.move_to(sg*34,by-70); c.line_to(ex,ey+14); stroke(c,"9a2a14",16); c.move_to(sg*34,by-70); c.line_to(ex,ey+14); stroke(c,"e2532a",10)
        op=eyes*(1-wink*(sg>0))
        c.save(); c.translate(ex,ey); c.scale(26,max(3,26*op)); c.arc(0,0,1,0,7); c.restore(); fill(c,"ffffff")
        if op>.3: c.arc(ex+sg*4+6,ey+2,11,0,7); fill(c,"141414"); c.arc(ex+9,ey-4,4,0,7); fill(c,"ffffff")
        if glowe>0: glow(c,ex,ey,90,"ffe14d",.55*glowe)
        if angry>0: c.move_to(ex-sg*24,ey-30); c.line_to(ex+sg*16,ey-20-10*angry); stroke(c,"5a1208",7)
    # pinzas
    for sg in (-1,1):
        a=claw if sg>0 else claw*.8
        lift=wave*(sg>0)*(.6+.4*sin(t*9))
        sx,sy=sg*140,by-10; ex,ey=sg*230,by-110-lift*120; px,py=sg*260,by-210-lift*170
        c.move_to(sx,sy); c.line_to(ex,ey); c.line_to(px,py); stroke(c,"8a2412",30); c.move_to(sx,sy); c.line_to(ex,ey); c.line_to(px,py); stroke(c,"e2532a",20)
        c.save(); c.translate(px,py); c.rotate(-sg*.5)
        c.save(); c.scale(sg,1)
        smooth(c,[(-40,10),(-20,-45),(30,-70),(70,-40),(60,0),(20,30),(-30,35)],True); c.set_source(lin(0,-70,0,35,[(0,hx("ff8a50")),(1,hx("b8381c"))])); c.fill()
        c.save(); c.translate(40,-55); c.rotate(-.9*a-.1)          # dedo de arriba (se abre)
        smooth(c,[(0,0),(40,-30),(90,-30),(110,-10),(60,0),(20,12)],True); fill(c,"e2532a"); c.restore()
        c.save(); c.translate(55,-5); c.rotate(.15)
        smooth(c,[(0,0),(50,-10),(100,-30),(80,10),(30,18)],True); fill(c,"c4421f"); c.restore()
        c.restore(); c.restore()
    c.restore()
def boat(c,x,y,t,s=1.,driver=True,go=0):
    c.save(); c.translate(x,y+4*sin(t*3)); c.scale(s,s); c.rotate(.02*sin(t*2.4))
    if go>.05:
        for i in range(4): k=(t*2+i/4)%1; c.move_to(-200-k*260,6+i*3); c.line_to(-240-k*320,10+i*3); stroke(c,"cfe8ff",5,.6*(1-k)*go)
    if driver: person(c,-60,-40,1.1,t,0,(1.4,1.0),flip=1)
    poly(c,[(-220,-60),(190,-60),(240,-90),(180,10),(-200,10)]); c.set_source(lin(0,-90,0,10,[(0,hx("f2f2f2")),(1,hx("9fb3c8"))])); c.fill()
    c.rectangle(-220,-60,420,14); fill(c,"e8453c")
    c.rectangle(-250,-90,40,70); fill(c,"2a2f3a"); c.rectangle(-240,-20,16,50); fill(c,"2a2f3a")
    c.restore()
def cypress(c,x,y,s,col):
    c.save(); c.translate(x,y); c.scale(s,s)
    poly(c,[(-14,0),(-8,-160),(8,-160),(14,0)]); fill(c,col)
    for i,(w,h) in enumerate([(120,-150),(100,-230),(70,-300),(40,-350)]):
        smooth(c,[(-w,h+40),(-w*.6,h-10),(0,h-40),(w*.6,h-10),(w,h+40),(0,h+20)],True); fill(c,col)
    for i in range(3): c.move_to(-40+i*40,-150); c.line_to(-48+i*44,-60); stroke(c,"9db08a",3,.25)   # musgo colgando
    c.restore()
def reed(c,x,y,s,ph,t,col):
    c.save(); c.translate(x,y); c.scale(s,s); sw=6*sin(t*1.3+ph)
    for i,(dx,h) in enumerate([(-10,-120),(0,-160),(12,-110)]):
        c.move_to(dx,0); c.curve_to(dx,h*.5,dx+sw,h*.8,dx+sw*1.5,h); stroke(c,col,5)
    c.save(); c.translate(sw*1.5,-160); c.scale(7,22); c.arc(0,0,1,0,7); c.restore(); fill(c,"4a3020")
    c.restore()
def cabin(c,t,lit=0.,door=0.,lever=0.):
    # pilotes
    for x in (-330,-150,40,230,360): c.rectangle(x-10,-140,20,170); fill(c,"3a2a1e")
    c.rectangle(-380,-150,780,20); fill(c,"5a4330")                         # piso del porche
    for x in range(-380,400,26): c.move_to(x,-150); c.line_to(x,-130); stroke(c,"3a2a1e",2)
    c.rectangle(-320,-470,620,320); c.set_source(lin(0,-470,0,-150,[(0,hx("6e5640")),(1,hx("4e3b2a"))])); c.fill()
    for y in range(-460,-150,30): c.move_to(-320,y); c.line_to(300,y); stroke(c,"3d2d20",3)
    poly(c,[(-370,-460),(0,-610),(350,-460)]); fill(c,"7a8490");
    for i in range(12): c.move_to(-370+i*60,-460); c.line_to(lerp(-370+i*60,0,.0)+(i-6)*8,-600+abs(i-6)*25); stroke(c,"5e6772",3)
    for wx in (-200,120):                                                   # ventanas
        c.rectangle(wx,-400,120,110); fill(c,"141a24")
        if lit>0: c.rectangle(wx,-400,120,110); fill(c,"ffd27a",lit); glow(c,wx+60,-345,260,"ffc46b",.6*lit)
        c.move_to(wx+60,-400); c.line_to(wx+60,-290); c.move_to(wx,-345); c.line_to(wx+120,-345); stroke(c,"3d2d20",8)
    c.rectangle(-40,-380,100,230); fill(c,"2a1d14")                           # puerta
    if door>0: c.rectangle(-40,-380,100,230); fill(c,"ffd27a",.8*lit); c.rectangle(-40,-380,100*(1-door),230); fill(c,"5a4330")
    else: c.rectangle(-40,-380,100,230); fill(c,"5a4330"); c.arc(40,-260,6,0,7); fill(c,"d8b04a")
    # llave de luz (caja gris) en la pared
    c.rectangle(-300,-330,56,76); fill(c,"8f99a6"); c.rectangle(-300,-330,56,76); stroke(c,"5a6270",3)
    c.save(); c.translate(-272,-292); c.rotate(lerp(-.6,.6,lever)); c.move_to(0,0); c.line_to(0,-40); stroke(c,"dd3333",8); c.restore()
    if lit>0: glow(c,-272,-292,60,"ffe14d",.5*lit*(1-ss(t,T_LUZ+.5,T_LUZ+1.2)))
def fence(c,x0,x1,y):
    for x in range(int(x0),int(x1),110): c.move_to(x,y); c.line_to(x,y-150); stroke(c,"9aa0a6",6)
    c.move_to(x0,y-150); c.line_to(x1,y-150); stroke(c,"9aa0a6",5)
    for x in range(int(x0),int(x1),30): c.move_to(x,y); c.line_to(x+30,y-150); c.move_to(x+30,y); c.line_to(x,y-150); stroke(c,"9aa0a6",1.6,.5)
def water(c,t,x0=-4000,x1=4600):
    c.rectangle(x0,0,x1-x0,3000); c.set_source(lin(0,0,0,900,[(0,hx("233a4a")),(1,hx("0a1820"))])); c.fill()
    for i in range(30):
        r=random.Random(i+70); yy=20+r.random()*700; xx=r.uniform(x0,x1)+sin(t*.8+i)*40; w=r.uniform(80,260)
        c.move_to(xx,yy); c.line_to(xx+w,yy); stroke(c,"7fa8c0",3,.18+.1*sin(t*2+i))
    c.save(); c.scale(1,.25); glow(c,900,-300*4+1500,500,"cfe0ff",.12); c.restore()
def splash(c,x,y,k,s=1.):
    if k<=0 or k>=1: return
    for i in range(12):
        a=-pi/2+(i-5.5)*.22; d=k*260*s; c.arc(x+cos(a)*d,y+sin(a)*d*1.3+k*k*400*s,(1-k)*22*s+4,0,7); fill(c,"cfe8ff",(1-k))
    c.save(); c.translate(x,y); c.scale(1,.3); c.arc(0,0,60+k*300*s,0,7); c.restore(); stroke(c,"cfe8ff",8,(1-k))
def bubbles(c,x,y,t,n=5,a=1.):
    for i in range(n):
        k=(t*1.4+i/n)%1; c.arc(x+sin(t*3+i)*20+(i-n/2)*18,y-k*60,6+i%3*3,0,7); stroke(c,"cfe8ff",3,a*(1-k))
# ---------------------------------------------------------------- exterior
def boat_x(t):
    k=ss(t,VS[1]-.1,T_LANCHA+.3); return lerp(-1250,-560,k),k
def cam_out(t):
    if t<VS[1]: return camkeys([(0,1180,-260,1150),(VS[1]-.1,1120,-300,1250)],t)
    if t<VS[2]: return camkeys([(VS[1]-.1,1120,-300,1250),(T_CABANA+.2,200,-420,2500),(T_PANTANO+.3,-200,-420,2600),(T_LANCHA+.3,-420,-330,1900)],t)
    if t<INT0: return camkeys([(VS[2],-420,-330,1900),(T_LUZ-.2,-300,-330,1050),(INT0,-120,-380,1400)],t)
    return camkeys([(INT1,-300,-300,1900),(TSP+.3,-700,-260,1800),(T_BUSCAR,-860,-150,1250),(TOTAL,-860,-170,1150)],t)
def exterior(c,t):
    c.set_source(lin(0,0,0,H,[(0,hx("050a1e")),(.5,hx("17264a")),(1,hx("2c4a5c"))])); c.paint(); stars(c,t)
    glow(c,870,280,280,"cfe0ff",.35); c.arc(870,280,64,0,7); fill(c,"eef3ff"); c.arc(895,262,64,0,7); fill(c,"17264a",.0)
    cam=cam_out(t); c.save(); cam.apply(c)
    for x,s in CYP: cypress(c,x,-10,s*1.1,"0e1a22")
    c.rectangle(-4000,-60,8600,60); fill(c,"0f1d18")
    water(c,t)
    for x,y,p in FIRE: glow(c,x+20*sin(t+p),y+14*sin(t*1.3+p),40,"e8ff7a",.35*(.5+.5*sin(t*3+p)))
    # isla con la cabaña
    c.save(); c.scale(1,.22); c.arc(0,-20/.22+40,640,pi,2*pi); c.restore(); fill(c,"233824")
    c.move_to(-640,0); c.curve_to(-400,-110,400,-110,640,0); fill(c,"233824")
    out_on=t>INT0
    lit=1. if out_on else ss(t,T_LUZ-.05,T_LUZ+.15)
    dr=1. if out_on and t<TSP+.6 else 0.
    cabin(c,t,lit,dr,1 if out_on else ss(t,T_LUZ-.15,T_LUZ+.05))
    fence(c,-620,-90,-5); fence(c,240,640,-5)
    # muelle
    c.rectangle(-760,-40,380,18); fill(c,"5a4330")
    for x in (-740,-620,-500,-400): c.rectangle(x-6,-40,12,80); fill(c,"3a2a1e")
    # lancha + jugador
    bx,k=boat_x(t)
    if t<INT0:
        if VS[1]-.2<t: boat(c,bx,-6,t,1.,driver=t<T_LANCHA+.5,go=1-k)
        if t>T_LANCHA+.5:
            w=ss(t,T_LANCHA+.5,VS[2]+.4); px=lerp(-560,-300,w)
            person(c,px,-150 if w>.55 else lerp(-40,-150,w/.55),1.15,t,1 if 0<w<1 else 0,(2.6,-.4) if t>T_LUZ-.4 else (.4,-.4),flip=1,wow=ss(t,T_LUZ,T_LUZ+.2))
    else:
        boat(c,-560,-6,t,1.,driver=False)
    # cangrejo: gancho (asoma del agua) y escape
    if t<VS[1]+.4:
        up=lerp(.55,1,ss(t,0,.3))*(1-ss(t,VS[1]-.15,VS[1]+.35)); snap=back(t,T_CANG-.15,.3)
        c.save(); c.rectangle(-4000,-3000,8600,3000); c.clip()
        crab(c,1180,lerp(240,60,up)-40*snap,1.25,t,claw=.25+.75*abs(sin(t*7)),stalk=1,glowe=1,wave=snap*.6)
        c.restore(); bubbles(c,1120,0,t,6); bubbles(c,1290,0,t+.4,4)
        splash(c,1300,0,(t-T_CANG+.05)/.7)
    if out_on:
        # sale por la puerta, corre por el porche y se tira al agua
        k1=ss(t,INT1-.1,TSP-.15)
        if t<TSP+.05:
            cx=lerp(0,-820,k1); cy=-150 if cx>-380 else lerp(-150,40,ss(cx,-380,-820)**.7)-sin(ss(cx,-380,-820)*pi)*220
            crab(c,cx,cy,.75,t,claw=.6,walk=1,flip=-1,eyes=1,angry=1)
        splash(c,-830,0,(t-TSP+.05)/.8,1.3)
        if t>TSP+.5:
            up=ss(t,T_BUSCAR-.3,T_BUSCAR+.1); wink=ss(t,END-.35,END-.15)*(1-ss(t,END+.25,END+.45))
            c.save(); c.rectangle(-4000,-3000,8600,3000); c.clip()
            crab(c,-880,lerp(330,90,up),1.0,t,claw=.3+.3*abs(sin(t*4)),wave=ss(t,T_IRIAS-.1,T_IRIAS+.2),wink=wink,glowe=up)
            c.restore(); bubbles(c,-880,0,t,5,1-up*.5)
    for x,s,p in REEDS:
        if (x<-650 or x>650): reed(c,x,40+abs(int(x))%60,s*1.3,p,t,"0c1810")
    c.restore()
    if INT0-.15<t<INT0: c.set_source_rgba(0,0,0,ss(t,INT0-.15,INT0)); c.paint()
    if INT1<t<INT1+.2: c.set_source_rgba(0,0,0,1-ss(t,INT1,INT1+.2)); c.paint()
# ---------------------------------------------------------------- interior
def crab_in(t):
    """x,y,flip,walk,upside"""
    if t<T_CAE-.05: return 280,-985,1,0
    if t<LAND: k=ei(t,T_CAE-.05,LAND); return 280,lerp(-985,-150,k),1,0
    if t<T_SACAS+.05: return 300,-150+6*sin(t*20),1,0
    if t<T_SACAS+.45: k=eo(t,T_SACAS+.05,T_SACAS+.45); return lerp(300,20,k),lerp(-150,0,k)-sin(k*pi)*160,1,0
    k=ss(t,T_SACAS+.45,INT1); return lerp(20,-640,k),0,-1,1
def cam_in(t):
    return camkeys([(INT0,-300,90,1150),(T_CLAVE+.35,-280,110,1080),(T_COMPU-.15,250,-260,1550),(T_LEV+.15,260,-300,1500),
                    (T_CANG3+.1,280,-900,1350),(T_CAE,280,-880,1350),(LAND,260,-330,1550),(T_SACAS+.4,60,-320,1750),(INT1,-300,-300,1850)],t)
def interior(c,t):
    c.set_source_rgb(.05,.04,.04); c.paint()
    cam=cam_in(t); sh=8*math.exp(-max(0,t-LAND)*8)*(t>LAND)*sin(t*90)
    c.save(); c.translate(sh,sh*.6); cam.apply(c)
    c.rectangle(-700,-1150,1400,1150); c.set_source(lin(0,-1150,0,0,[(0,hx("3a2b1f")),(1,hx("6e5640"))])); c.fill()
    for x in range(-700,700,70): c.move_to(x,-1150); c.line_to(x,0); stroke(c,"3d2d20",4)
    for y in (-1000,-1080): c.rectangle(-700,y-26,1400,52); fill(c,"2a1d14")        # vigas del techo
    for x in (-500,-100,300): c.rectangle(x-24,-1150,48,180); fill(c,"2a1d14")
    glow(c,0,-760,520,"ffc46b",.45); c.move_to(0,-1150); c.line_to(0,-820); stroke(c,"222222",4); c.arc(0,-805,20,0,7); fill(c,"fff0b8"); glow(c,0,-805,120,"ffe9a0",.8)
    c.rectangle(-560,-560,190,150); fill(c,"141a24")                                    # ventana
    for i in range(6): c.move_to(-560,-560+i*30); c.line_to(-370,-560+i*30); stroke(c,"0c1016",2)
    dr=ss(t,T_ESCAPA-.2,T_ESCAPA+.1)
    c.rectangle(-690,-400,130,400); fill(c,"0a1018"); c.rectangle(-690,-400,130*(1-dr),400); fill(c,"5a4330")   # puerta
    # piso en perspectiva + clave tallada
    poly(c,[(-700,0),(700,0),(900,600),(-900,600)]); fill(c,"5e4630")
    for i in range(-9,10): c.move_to(i*78,0); c.line_to(i*100,600); stroke(c,"3d2d20",3)
    rv=ss(t,T_CLAVE-.15,T_CLAVE+.2); fd=1-.75*ss(t,T_COMPU,T_COMPU+.5)
    for j,w in enumerate(("TRENZA","BARRO","MARISMA")):
        put(c,w,46,"c9a37a",-250,70+j*52,1,.55*fd); c.move_to(-250-txt(w,46,"c9a37a")[3]/2-10,70+j*52); c.line_to(-250+txt(w,46,"c9a37a")[3]/2+10,70+j*52); stroke(c,"2a1d14",6,.9*fd)
    glow(c,-250,255,180,"ffe14d",.5*rv); put(c,"CLEAVES",64,"fff3c4" if rv>.5 else "c9a37a",-250,240,1+.12*back(t,T_CLAVE-.15,.3)*(1-ss(t,T_CLAVE+.4,T_CLAVE+.8)),(.6+.4*rv)*fd)
    # cama
    c.rectangle(-660,-150,300,90); fill(c,"7a3f2c"); c.rectangle(-660,-190,90,60); fill(c,"e8e2d0"); c.rectangle(-640,-60,20,60); fill(c,"2a1d14"); c.rectangle(-400,-60,20,60); fill(c,"2a1d14")
    # escritorio + computadora
    c.rectangle(250,-230,380,24); fill(c,"4a3426"); c.rectangle(270,-206,22,206); fill(c,"3a2a1e"); c.rectangle(590,-206,22,206); fill(c,"3a2a1e")
    c.rectangle(380,-420,210,150); fill(c,"20252e"); c.rectangle(395,-405,180,120); fill(c,"0a2a22")
    c.rectangle(470,-270,20,40); fill(c,"20252e"); c.rectangle(370,-246,150,14); fill(c,"8a93a6")
    typing=T_COMPU-.25<t<T_LEV
    if t>T_COMPU-.25:
        n=min(7,int((t-(T_COMPU-.25))*9)); s_="*"*n if t<T_LEV-.2 else "OK"
        put(c,s_ if s_ else "_",40,"5affd0",485,-345,1); glow(c,485,-345,140,"5affd0",.35)
    c.rectangle(300,-120,110,14); fill(c,"3a2a1e"); c.rectangle(300,-120,14,120); fill(c,"3a2a1e")   # silla
    # jugador
    if t<T_COMPU-.2: person(c,-470,0,1.3,t,0,(.9,-.9),flip=1,crouch=.6,wow=ss(t,T_CLAVE-.1,T_CLAVE+.2))
    elif t<LAND:
        st=ss(t,T_LEV-.1,T_LEV+.3); look=ss(t,T_CANG3-.2,T_CANG3+.1)
        person(c,lerp(350,260,st),-110*(1-st),1.5,t,0,(1.5,1.3) if st<.5 else ((2.8,-2.8) if look>.5 else (.4,-.4)),crouch=1-st,wow=look)
    else:
        c.save(); c.translate(250,-20); c.rotate(-pi/2*ss(t,LAND,LAND+.12)*(1-.0)); person(c,0,0,1.5,t,0,(2.6,-2.6) if t<T_SACAS else (2.0,-2.0),wow=1); c.restore()
    cx,cy,fl,wk=crab_in(t)
    hide=1-ss(t,T_CANG3-.2,T_CANG3+.1)
    crab(c,cx,cy,.9,t,claw=.2+.6*ss(t,T_CANG3,T_CAE)+.2*abs(sin(t*8))*(t>LAND),walk=wk,flip=fl,eyes=lerp(.15,1,1-hide),glowe=1 if t<T_CAE+.2 else 0,angry=1 if t>T_CANG3 else 0)
    if T_CAE-.05<t<LAND:   # lineas de velocidad
        for i in range(5): c.move_to(160+i*60,cy-480); c.line_to(160+i*60,cy-300); stroke(c,"ffffff",5,.35)
    c.restore()
    if INT0<t<INT0+.2: c.set_source_rgba(0,0,0,1-ss(t,INT0,INT0+.2)); c.paint()
    if INT1-.15<t<INT1: c.set_source_rgba(0,0,0,ss(t,INT1-.15,INT1)); c.paint()
def draw(c,t):
    if INT0<=t<INT1: interior(c,t)
    else: exterior(c,t)
def over(c,t):
    if t<VS[1]-.05:
        k=1+.1*math.exp(-t*9); a=1-ss(t,VS[1]-.25,VS[1]-.05)
        put(c,"SECRETO #3",130,"ffffff",W/2,220,k,a); put(c,"UN CANGREJO",130,"ffc23d",W/2,385,k,a); put(c,"GIGANTE",190,"ff6a3d",W/2,570,k,a)
        if t>wt(0,1): put(c,"en GTA 6",96,"ffffff",W/2,1640,back(t,wt(0,1),.25),a)
    if LAND<t<LAND+.7: put(c,"¡PUM!",150,"ffc23d",W/2,330,back(t,LAND,.25),1-ss(t,LAND+.5,LAND+.7),-.12)
    if T_CLAVE-.1<t<T_COMPU-.2: put(c,"LA CLAVE",110,"ffc23d",W/2,250,back(t,T_CLAVE-.1,.3),1-ss(t,T_COMPU-.4,T_COMPU-.2))
    if T_IRIAS-.05<t: put(c,"¿IRÍAS?",130,"ffffff",W/2,240,back(t,T_IRIAS-.05,.3))
    if T_SI-.05<t: put(c,"SÍ o NO",120,"ffc23d",W/2,400,back(t,T_SI-.05,.3))
    CAP.draw(c,t)
def sonido(out):
    from sonido import Mix
    s=Mix(TOTAL,bpm=108,mood="suspenso"); s.viento(.08); s.mar(.08)
    s.splash(.05,.35); s.subida(T_CANG-.5,.5,.2); s.splash(T_CANG,.5); s.golpe(T_CANG,.3)
    s.whoosh(VS[1],1.6,.25,150,600); s.golpe(T_LANCHA+.3,.25)
    s.clic(T_LUZ,.8); s.golpe(T_LUZ+.02,.2); s.whoosh(INT0,.4,.3)
    s.brillo(T_CLAVE,.1)
    for i in range(7): s.clic(T_COMPU-.25+i*.11,.4)
    s.campana(T_LEV-.1,.06); s.subida(T_CANG3-.3,.8,.25); s.silencio(T_CAE-.15,T_CAE); s.whoosh(T_CAE,LAND-T_CAE,.5); s.golpe(LAND,.8); s.trueno(LAND,.25)
    s.golpe(T_SACAS+.1,.4); s.whoosh(T_SACAS+.1,.4,.4)
    for i in range(10): s.clic(T_SACAS+.5+i*.12,.25)
    s.whoosh(INT1,.4,.3); s.splash(TSP,.8); s.splash(T_BUSCAR-.2,.25); s.brillo(T_IRIAS,.08); s.whoosh(T_SI,.3,.25)
    for i,t in enumerate(VS): s.linea(os.path.join(AQ,"voz",f"w_{i}.wav"),t)
    s.guardar(out)
if __name__=="__main__":
    if sys.argv[1]=="video": sonido(sys.argv[2])
    run(TOTAL,draw,over)
