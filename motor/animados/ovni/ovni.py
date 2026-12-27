"""Short animado: Secreto #2 — el ovni que te secuestra (GTA 6). Datos verificados 27/12 (KeenGamer, Gfinity, allthings.how, xboxplay):
de noche (despues de las 2), en caminos de campo de Kelly County, auto abandonado con puertas abiertas y luces titilando -> en el bosque un ovni
levanta a una mujer con una luz azul -> la ayudas, volves al auto y el ovni te lleva a vos -> te despertas 3 dias despues -> al dormir sonas con
un codigo de 4 cifras (cambia en cada partida) -> abre un bunker al sur de Hamlet con un extraterrestre adentro -> salvarlo da mas vida/aguante/concentracion.
Todo dibujo propio (sin personajes oficiales).   python3 ovni.py still 0,1,2 hoja.jpg  |  python3 ovni.py video mix.wav ovni.mp4"""
import sys,os; AQ=os.path.dirname(os.path.abspath(__file__)); sys.path[:0]=[AQ,os.path.join(AQ,"..")]
from kit import *
_put=put
def put(c,s,size,col,x,y,k=1.,a=1.,rot=0):
    if k>.01 and a>.01: _put(c,s,size,col,x,y,k,a,rot)
D=json.load(open(os.path.join(AQ,"voz","words.json"))); VS=[]; t0=.1
for d in D["dur"]: VS.append(round(t0,2)); t0+=d+.25
TOTAL=round(t0+.6,1)
def wt(i,j): return VS[i]+D["words"][i][j][1]
T_AUTO,T_PUERTAS=wt(1,7),wt(1,11)
T_LUZ,T_LEVANTA,T_MUJER=wt(2,4),wt(2,6),wt(2,9)
T_AYUDAS,T_VOLVES,T_AHORA,T_OVNI3,T_LLEVA=wt(3,1),wt(3,2),wt(3,6),wt(3,8),wt(3,10)
T_DESP,T_TRES,T_SUENAS,T_COD=wt(4,1),wt(4,2),wt(4,6),wt(4,9)
T_ABRE,T_BUNKER,T_ET,T_SALV,T_SI=wt(5,2),wt(5,4),wt(5,7),wt(5,10),wt(5,11)
CAP=Captions(D,VS,{1:[2,3,4,4],2:[3,3,3,4],3:[2,3,4,4],4:[2,3,2,3],5:[3,2,4,2,3]},
             {"ovni","auto","abiertas.","luz","azul","mujer","vos.","tres","código.","código","búnker","extraterrestre","salvarías?"})
T_FLASH=VS[4]-.12    # destello blanco: corte al dia
INT=T_ET-.15         # corte al interior del bunker
CLEAR=1500           # claro del bosque
R2=random.Random(5)
PINES=[(R2.uniform(-2600,3600),R2.uniform(.7,1.4)) for _ in range(70)]
FORE=[(x,R2.uniform(1.2,1.9)) for x in (820,980,1130,1880,2050,2240,-900,-1200)]
CLOTHES=[(260,"e8453c"),(430,"2b3f78"),(600,"f2f2f2"),(780,"e8453c"),(950,"21b5a5"),(1120,"2b3f78")]
# ---------------------------------------------------------------- personajes
def person(c,x,y,s,t,walk=0,arms=(.4,-.4),wow=0,flip=1,crouch=0,cap="e8453c",shirt="21b5a5"):
    """x,y = pies. arms = angulo de cada brazo (0 abajo, pi arriba)"""
    c.save(); c.translate(x,y); c.scale(s*flip,s); c.set_line_cap(C.LINE_CAP_ROUND); c.set_line_join(C.LINE_JOIN_ROUND)
    b=sin(t*14)*walk; hip=-70+crouch*22-abs(b)*4
    for sg in (-1,1):
        k=sg*b*24; c.move_to(0,hip); c.line_to(k*.7,hip/2+crouch*6); c.line_to(k,0); stroke(c,"2b3f78",17)
        c.move_to(k-2,-2); c.line_to(k+14,-2); stroke(c,"222222",12)
    c.move_to(0,hip+4); c.line_to(0,hip-62); stroke(c,shirt,42)
    for sg,a in zip((-1,1),arms):
        ax,ay=sg*14,hip-52; ex,ey=ax+sg*30*sin(a)+sg*4,ay+30*cos(a); hx_,hy=ex+sg*28*sin(a),ey+28*cos(a)
        c.move_to(ax,ay); c.line_to(ex,ey); c.line_to(hx_,hy); stroke(c,"1a9488" if shirt=="21b5a5" else shirt,13); c.arc(hx_,hy,8,0,7); fill(c,"e5a77c")
    hy0=hip-92; c.arc(0,hy0,24,0,7); fill(c,"e9b083")
    c.new_path(); c.arc(0,hy0-6,25,pi,0); c.close_path(); fill(c,cap); c.move_to(4,hy0-8); c.line_to(36,hy0-6); stroke(c,"c0302a",8)
    for ex in (2,14): c.save(); c.translate(ex,hy0+2); c.scale(1,1+wow*.6); c.arc(0,0,3.6+wow*1.4,0,7); c.restore(); fill(c,"1b1b2b")
    if wow>.3: c.save(); c.translate(9,hy0+14); c.scale(6,4+6*wow); c.arc(0,0,1,0,7); c.restore(); fill(c,"6b1f2a")
    else: c.arc(9,hy0+9,8,.3,pi-.3); stroke(c,"6b1f2a",3.5)
    c.restore()
def woman(c,x,y,s,t,arms=(2.6,2.6),wow=1,legs=0):
    c.save(); c.translate(x,y); c.scale(s,s); c.set_line_cap(C.LINE_CAP_ROUND); c.set_line_join(C.LINE_JOIN_ROUND)
    for sg in (-1,1): c.move_to(sg*10,-40); c.line_to(sg*(14+legs*14*sin(t*9+sg)),0); stroke(c,"e9b083",12)
    poly(c,[(-38,-36),(38,-36),(16,-120),(-16,-120)]); fill(c,"f2a93b")     # vestido
    for sg,a in zip((-1,1),arms):
        ax,ay=sg*14,-112; ex,ey=ax+sg*28*sin(a),ay+28*cos(a); hx_,hy=ex+sg*26*sin(a+.2*sin(t*8)),ey+26*cos(a)
        c.move_to(ax,ay); c.line_to(ex,ey); c.line_to(hx_,hy); stroke(c,"e9b083",11)
    c.new_path(); c.arc(0,-150,30,pi*.85,pi*2.15); c.line_to(30,-110); c.line_to(-30,-110); c.close_path(); fill(c,"4a2416")   # pelo
    c.arc(0,-146,22,0,7); fill(c,"e9b083")
    for ex in (-8,8): c.save(); c.translate(ex,-148); c.scale(1,1+wow*.5); c.arc(0,0,3.4+wow,0,7); c.restore(); fill(c,"1b1b2b")
    c.save(); c.translate(0,-135); c.scale(5,3+5*wow); c.arc(0,0,1,0,7); c.restore(); fill(c,"6b1f2a")
    c.restore()
def alien(c,x,y,s,t,eyes=1.,wave=0.,wink=0.):
    c.save(); c.translate(x,y); c.scale(s,s); c.set_line_cap(C.LINE_CAP_ROUND)
    c.move_to(0,-10); c.line_to(0,-120); stroke(c,"5fcf6a",44)
    for sg in (-1,1): c.move_to(sg*10,-20); c.line_to(sg*16,40); stroke(c,"4fb85a",14)
    c.move_to(-16,-100); c.line_to(-46,-40); stroke(c,"5fcf6a",12)
    a=lerp(.4,2.7,wave)+.35*sin(t*10)*wave; c.move_to(16,-100); c.line_to(16+34*sin(a),-100+34*cos(a)); stroke(c,"5fcf6a",12)
    c.save(); c.translate(0,-190); c.scale(1.0,1.25); c.arc(0,0,70,0,7); c.restore(); c.set_source(rad(-20,-215,120,[(0,hx("a6f58f")),(1,hx("49b552"))])); c.fill()
    for sg in (-1,1):
        op=eyes*(1-wink*(sg>0))
        c.save(); c.translate(sg*30,-195); c.rotate(sg*.45); c.scale(24,max(2,30*op)); c.arc(0,0,1,0,7); c.restore(); fill(c,"0d1220")
        if op>.4: c.arc(sg*30-6,-203,5,0,7); fill(c,"ffffff",.9)
    c.arc(0,-150,9,.2,pi-.2); stroke(c,"1f5a2a",4)
    c.restore()
def ufo(c,x,y,s,t,beam=0.,bh=900,wob=1.):
    c.save(); c.translate(x,y+10*sin(t*2.2)*wob); c.rotate(.05*sin(t*1.7)*wob); c.scale(s,s)
    if beam>.01:
        c.save(); c.set_operator(C.OPERATOR_ADD); w=180+bh*.28
        poly(c,[(-70,20),(70,20),(w,bh),(-w,bh)]); c.set_source(lin(0,20,0,bh,[(0,hx("7fd6ff",.65*beam)),(1,hx("3fa8ff",.12*beam))])); c.fill()
        for i in range(6):
            k=(t*1.2+i/6)%1; yy=lerp(bh,30,k); ww=lerp(w,70,k); c.save(); c.translate(0,yy); c.scale(ww,14); c.arc(0,0,1,0,7); c.restore(); stroke(c,"bfefff",3/14*14,.35*beam*(1-k))
        c.restore(); glow(c,0,bh,420,"7fd6ff",.35*beam)
    glow(c,0,0,330,"7fd6ff",.35)
    c.save(); c.scale(1,.5); c.arc(0,-40,95,pi,0); c.restore(); c.set_source(lin(0,-90,0,0,[(0,hx("d8fbff",.9)),(1,hx("6fb6d8",.8))])); c.fill()
    c.save(); c.scale(1,.28); c.arc(0,0,230,0,7); c.restore(); c.set_source(lin(0,-60,0,60,[(0,hx("e6ebf2")),(.5,hx("8c97a8")),(1,hx("3d4656"))])); c.fill()
    c.save(); c.scale(1,.28); c.arc(0,30,150,0,pi); c.restore(); fill(c,"2c3442")
    for i in range(10):
        a=t*2.5+i*2*pi/10; lx=200*cos(a); ly=10+50*sin(a)*.28
        if sin(a)>-.2: c.arc(lx,ly,13,0,7); fill(c,["ffd23d","ff5ac8","5affd0"][i%3]); glow(c,lx,ly,40,"ffd23d",.5)
    c.restore()
def car(c,x,y,t,doors=1.,haz=1.):
    c.save(); c.translate(x,y)
    c.save(); c.scale(1,.18); c.arc(0,0,260,0,7); c.restore(); fill(c,"000000",.35)
    c.rectangle(-230,-110,460,80); fill(c,"3d5a8a"); poly(c,[(-150,-110),(-100,-180),(110,-180),(170,-110)]); fill(c,"35507c")
    for xx,w in ((-92,90),(14,86)): c.rectangle(xx,-170,w,52); fill(c,"9fc4dd",.55)
    for xx in (-140,140): c.arc(xx,-28,40,0,7); fill(c,"141414"); c.arc(xx,-28,17,0,7); fill(c,"8a8a8a")
    on=haz*(1 if (t*2.4)%1<.5 else 0)
    for xx in (-226,222): c.rectangle(xx-6,-96,14,22); fill(c,"ffae2b" if on else "7a4a10")
    if on: glow(c,-226,-86,120,"ffae2b",.8); glow(c,222,-86,120,"ffae2b",.8)
    glow(c,250,-70,260,"fff3c4",.25)   # faros prendidos
    for xx,sg in ((-20,-1),(80,1)):    # puertas abiertas (hacia la camara)
        a=doors
        c.save(); c.translate(xx,-110); c.scale(1-.55*a,1); poly(c,[(0,0),(sg*0+0,90),(sg*110*(1-.2*a),90),(sg*120,-60)]); fill(c,"4a6a9e"); c.restore()
    c.restore()
def pine(c,x,y,s,col):
    c.save(); c.translate(x,y); c.scale(s,s); c.rectangle(-9,-40,18,42); fill(c,"1c140f")
    for i,(w,h) in enumerate([(90,-70),(70,-130),(48,-185)]): poly(c,[(-w,h+70-18*i),(w,h+70-18*i),(0,h-40)]); fill(c,col)
    c.restore()
def clothes(c,x,y,col,i):
    c.save(); c.translate(x,y); c.rotate((i%3-1)*.4); c.scale(1.7,1.7)
    if i%3==0: poly(c,[(-30,-10),(30,-10),(36,8),(20,4),(20,20),(-20,20),(-20,4),(-36,8)]); fill(c,col)      # remera
    elif i%3==1: c.rectangle(-28,-8,56,14); fill(c,col); c.rectangle(-28,6,18,14); fill(c,col)               # pantalon
    else: c.save(); c.scale(22,10); c.arc(0,0,1,0,7); c.restore(); fill(c,col)                                 # zapatilla
    c.restore()
# ---------------------------------------------------------------- noche: camino, auto, bosque, ovni
def ufo_pos(t):
    if t<VS[1]: k=ss(t,0,VS[1]-.2); return lerp(-150,CLEAR,k),lerp(-900,-760,k)+80*sin(k*pi)*-1,0
    if t<T_VOLVES+.2: return CLEAR,-760,1
    k=ss(t,T_VOLVES+.2,T_OVNI3+.2); return lerp(CLEAR,160,k),lerp(-760,-800,k),2
def woman_y(t):
    up=ei(t,T_LEVANTA-.1,T_MUJER+.6); dn=ss(t,T_AYUDAS-.1,T_AYUDAS+.5); return -360*up*(1-dn)
def player(t):
    """x,y,walk,flip,lift"""
    if t<T_PUERTAS-.3: k=ss(t,VS[1]+.3,T_AUTO+.3); return lerp(-560,-260,k),0,1 if 0<k<1 else 0,1,0
    if t<VS[2]: k=ss(t,T_PUERTAS-.3,VS[2]+.1); return lerp(-260,1000,k),0,1 if 0<k<1 else 0,1,0
    if t<T_VOLVES: k=ss(t,VS[2]+.1,T_AYUDAS); return lerp(1000,1330,k),0,1 if k<1 else 0,1,0
    if t<T_LLEVA: k=ss(t,T_VOLVES,T_AHORA+.1); return lerp(1330,170,k),0,1 if k<1 else 0,-1,0
    k=ei(t,T_LLEVA-.05,T_FLASH); return 170,-640*k,0,1,k
def cam_night(t):
    if t<VS[1]: return camkeys([(0,300,-650,2200),(VS[1],100,-500,2100)],t)
    if t<VS[2]: return camkeys([(VS[1],-60,-120,1250),(T_PUERTAS,0,-110,1100),(VS[2],700,-160,1300)],t)
    if t<T_VOLVES: return camkeys([(VS[2],CLEAR-80,-300,1900),(T_MUJER+.3,CLEAR-80,-340,1750),(T_VOLVES,CLEAR-120,-280,1600)],t)
    return camkeys([(T_VOLVES,CLEAR-120,-280,1600),(T_AHORA,220,-300,1650),(T_LLEVA,170,-360,1700),(T_FLASH,170,-820,1500)],t)
def night(c,t):
    c.set_source(lin(0,0,0,H,[(0,hx("060a26")),(.55,hx("1b2458")),(1,hx("3a3f7a"))])); c.paint(); stars(c,t)
    glow(c,860,300,260,"cfe0ff",.35); c.arc(860,300,62,0,7); fill(c,"eef3ff")
    cam=cam_night(t); c.save(); cam.apply(c)
    for i,(y0,col,amp) in enumerate([(-500,"1d2650",300),(-260,"141b3c",180)]):
        c.move_to(-4000,y0); [c.line_to(x,y0-amp*(.5+.5*sin(x*.0019+i*2.3))) for x in range(-4000,4600,80)]
        c.line_to(4600,3000); c.line_to(-4000,3000); c.close_path(); fill(c,col)
    for x,s in PINES: pine(c,x,-120,s,"0f1a2e")
    c.rectangle(-4000,-130,8600,3000); c.set_source(lin(0,-130,0,500,[(0,hx("1f3a2c")),(1,hx("0c1a12"))])); c.fill()
    c.rectangle(-4000,-40,4900,90); fill(c,"4a3c2c"); c.move_to(-4000,5); c.line_to(900,5); stroke(c,"3a2e22",4)
    for i,(x,col) in enumerate(CLOTHES): clothes(c,x,-10,col,i)
    ux,uy,_=ufo_pos(t)
    beam=0
    if T_LUZ-.1<t<T_AYUDAS+.35: beam=ss(t,T_LUZ-.1,T_LUZ+.1)*(1-ss(t,T_AYUDAS+.1,T_AYUDAS+.35))
    if t>T_OVNI3-.1: beam=ss(t,T_OVNI3-.1,T_OVNI3+.15)
    if t<VS[1]: beam=.5+.3*sin(t*5)
    car(c,40,40,t,ss(t,T_PUERTAS-.15,T_PUERTAS+.3) if t<VS[2] else 1,1)
    if VS[1]<=t: woman(c,CLEAR,woman_y(t)-10*sin(t*3)*(woman_y(t)<-20),1.25,t,(2.7,2.7) if woman_y(t)<-30 else (lerp(2.7,.6,ss(t,T_AYUDAS+.3,T_AYUDAS+.8)),-.4),1 if t<T_AYUDAS+.6 else .2,1 if woman_y(t)<-30 else 0)
    px,py,wk,fl,lift=player(t)
    if VS[1]+.3<t and player(t)[0]>-540: person(c,px,py+(sin(t*6)*10 if lift>0 else 0),1.3,t,wk,(2.5,2.5) if lift>0 else ((1.6,-.3) if T_AYUDAS-.2<t<T_VOLVES else (.4,-.4)),wow=lift>0 or (T_LEVANTA<t<T_AYUDAS),flip=fl)
    ufo(c,ux,uy,1.4 if t<VS[1] else 1.1,t,beam,bh=(760 if t<T_AHORA else 800) if t>=VS[1] else 1100)
    for x,s in FORE: pine(c,x,140,s,"070d18")
    c.restore()
    if t>T_FLASH-.35: c.set_source_rgba(1,1,1,ss(t,T_FLASH-.35,T_FLASH)); c.paint()
# ---------------------------------------------------------------- dia: te despertas; sueño con el codigo
def day(c,t):
    c.set_source(lin(0,0,0,H,[(0,hx("5fb4f0")),(1,hx("ffe2b0"))])); c.paint()
    glow(c,840,330,380,"ffe08a",.6); c.arc(840,330,90,0,7); fill(c,"fff2b0")
    for i,(y0,col) in enumerate([(980,"7fae6a"),(1100,"5f9a4a")]):
        c.move_to(0,y0); [c.line_to(x,y0-40*sin(x*.006+i)) for x in range(0,W+60,60)]; c.line_to(W,H); c.line_to(0,H); c.close_path(); fill(c,col)
    c.rectangle(0,1160,W,800); fill(c,"4f8a3a")
    R3=random.Random(2)
    for _ in range(60): x=R3.uniform(0,W); y=R3.uniform(1170,1900); c.move_to(x,y); c.line_to(x+R3.uniform(-8,8),y-26); stroke(c,"3c7a2c",4)
    up=ss(t,T_DESP,T_DESP+.6)
    c.save(); c.translate(420,1240); c.rotate(-pi/2*(1-up)); person(c,0,0,1.9,t,0,(.5,-.5) if up<1 else (2.3,-.4),wow=ss(t,T_DESP+.4,T_DESP+.7)); c.restore()
    if t>T_DESP+.3:
        for i in range(3): a=t*4+i*2.1; hx0,hy0=430+80*cos(a),900+22*sin(a); poly(c,[(hx0,hy0-14),(hx0+5,hy0-4),(hx0+15,hy0),(hx0+5,hy0+4),(hx0,hy0+14),(hx0-5,hy0+4),(hx0-15,hy0),(hx0-5,hy0-4)]); fill(c,"ffd23d")
    if t>T_SUENAS-.1:   # globo de sueño con un teclado
        k=back(t,T_SUENAS-.1,.4)
        for i,(bx,by,r) in enumerate([(520,860,16),(570,800,24),(630,730,34)]): c.arc(bx,by,r*k,0,7); fill(c,"ffffff",.95)
        c.save(); c.translate(720,520); c.scale(k,k)
        c.save(); c.scale(1.35,1); c.arc(0,0,230,0,7); c.restore(); fill(c,"ffffff",.96)
        c.rectangle(-230,-120,460,240); fill(c,"1e2738")
        for i in range(4):
            x=-165+i*110; on=t>T_COD-.1+i*.12
            c.rectangle(x-42,-70,84,140); fill(c,"0d1422"); ch="?" if not on else "?"
            put(c,ch,110,"5affd0" if on else "3a5a5a",x,0,1+.15*(on and (t-(T_COD-.1+i*.12))<.2))
            if on: glow(c,x,0,90,"5affd0",.4)
        c.restore()
    if t>T_TRES-.05:
        a=1-ss(t,T_SUENAS-.3,T_SUENAS)
        put(c,"3 DÍAS",170,"ffc23d",W/2,250,back(t,T_TRES-.05,.3),a); put(c,"DESPUÉS",120,"ffffff",W/2,410,back(t,T_TRES+.15,.3),a)
    if t<T_FLASH+.5: c.set_source_rgba(1,1,1,1-ss(t,T_FLASH,T_FLASH+.5)); c.paint()
# ---------------------------------------------------------------- bunker
def bunker_out(c,t):
    c.set_source(lin(0,0,0,H,[(0,hx("0a0f2c")),(1,hx("2b2f5c"))])); c.paint(); stars(c,t)
    k=ss(t,T_BUNKER-.2,INT); c.save(); c.translate(W/2,1000); c.scale(1+1.3*k,1+1.3*k); c.translate(-W/2,-1000+60*k)
    # torre de radio
    for sg in (-1,1): c.move_to(820+sg*70,1150); c.line_to(820+sg*8,200); stroke(c,"8a93a6",8)
    for y in range(260,1150,90): w=8+62*(y-200)/950; c.move_to(820-w,y); c.line_to(820+w,y+90); c.move_to(820+w,y); c.line_to(820-w,y+90); stroke(c,"8a93a6",4)
    if (t*1.5)%1<.5: glow(c,820,195,90,"ff3b3b",.9); c.arc(820,195,12,0,7); fill(c,"ff5a5a")
    c.rectangle(0,1150,W,800); fill(c,"1d2a22")
    c.move_to(80,1150); c.curve_to(200,880,700,880,820,1150); fill(c,"3a4a3a")        # loma del bunker
    op=ss(t,T_ABRE,T_ABRE+.6)
    c.rectangle(360,960,240,190); fill(c,"15191f")
    glow(c,480,1060,260*op+1,"9dffd6",.7*op); c.rectangle(370,970,220,180*op); fill(c,"bfffe6",.85*op)
    c.rectangle(360,960-170*op,240,190); fill(c,"6f7884"); c.rectangle(360,1040-170*op,240,14); fill(c,"f2c02e"); c.rectangle(360,1080-170*op,240,14); fill(c,"f2c02e")
    c.rectangle(630,1010,60,90); fill(c,"222a33")
    for i in range(9): c.rectangle(640+(i%3)*16,1022+(i//3)*22,12,16); fill(c,"5affd0" if t>T_ABRE-.3 else "3a5a5a")
    for x in range(-20,W+40,40): c.move_to(x,1150); c.line_to(x,1330); stroke(c,"9aa0a6",3)   # alambrado
    for y in (1170,1250,1330): c.move_to(0,y); c.line_to(W,y); stroke(c,"9aa0a6",3)
    for x in range(-20,W+40,40): c.move_to(x,1150); c.line_to(x+40,1330); c.move_to(x+40,1150); c.line_to(x,1330); stroke(c,"9aa0a6",1.5,.6)
    c.restore()
    if t>T_ABRE: put(c,"¡BIP!",90,"5affd0",660,880,back(t,T_ABRE,.25),1-ss(t,T_ABRE+.6,T_ABRE+.8),-.1)
def bunker_in(c,t):
    c.set_source(lin(0,0,0,H,[(0,hx("16202c")),(1,hx("0a0f16"))])); c.paint()
    for x in range(0,W,120): c.rectangle(x,0,6,1300); fill(c,"1f2b38")
    c.rectangle(0,1300,W,700); fill(c,"222b36")
    for i in range(3):
        if (t*3+i)%2<1: glow(c,150+i*390,120,140,"ff3b3b",.35)
    zoom=1+.08*ss(t,INT,TOTAL)
    c.save(); c.translate(W/2,900); c.scale(zoom,zoom); c.translate(-W/2,-900)
    c.rectangle(300,1180,480,120); fill(c,"4a5562"); c.rectangle(300,300,480,60); fill(c,"4a5562")   # tubo
    c.rectangle(320,360,440,820); c.set_source(lin(320,0,760,0,[(0,hx("2fbf6a",.55)),(.5,hx("6fffa8",.35)),(1,hx("2fbf6a",.55))])); c.fill()
    for i in range(14):
        r=random.Random(i); bx=r.uniform(340,740); by=1170-((t*r.uniform(120,260)+r.uniform(0,800))%800); c.arc(bx,by,r.uniform(5,13),0,7); stroke(c,"d8ffe8",3,.7)
    ey=ss(t,T_SALV-.2,T_SALV+.15); wv=ss(t,T_SI-.1,T_SI+.3); wk=ss(t,VS[5]+D["dur"][5]-.35,VS[5]+D["dur"][5]-.15)*(1-ss(t,VS[5]+D["dur"][5]+.25,VS[5]+D["dur"][5]+.45))
    alien(c,540,1060+12*sin(t*1.6),2.0,t,eyes=lerp(.08,1,ey),wave=wv,wink=wk)
    glow(c,540,700,420,"6fffa8",.25)
    c.move_to(330,380); c.line_to(370,1150); stroke(c,"ffffff",10,.18)      # reflejo del vidrio
    c.restore()
def draw(c,t):
    if t<T_FLASH: night(c,t)
    elif t<VS[5]: day(c,t)
    elif t<INT: bunker_out(c,t)
    else: bunker_in(c,t)
def over(c,t):
    if t<VS[1]-.05:
        k=1+.1*math.exp(-t*9); a=1-ss(t,VS[1]-.25,VS[1]-.05)
        put(c,"SECRETO #2",130,"ffffff",W/2,220,k,a); put(c,"TE SECUESTRA",122,"ffc23d",W/2,385,k,a); put(c,"UN OVNI",190,"5affd0",W/2,570,k,a)
        if t>wt(0,1): put(c,"en GTA 6",96,"ffffff",W/2,1640,back(t,wt(0,1),.25),a)
    if T_SALV-.05<t: put(c,"¿LO SALVARÍAS?",104,"ffffff",W/2,240,back(t,T_SALV-.05,.3))
    if T_SI-.05<t: put(c,"SÍ o NO",120,"ffc23d",W/2,390,back(t,T_SI-.05,.3))
    CAP.draw(c,t)
def sonido(out):
    from sonido import Mix
    s=Mix(TOTAL,bpm=104,mood="suspenso"); s.viento(.12)
    s.subida(0,.6,.18); s.fantasma(.2,2.2,180,420,.1)
    s.clic(T_AUTO); s.clic(T_AUTO+.42); s.golpe(T_PUERTAS,.35)
    s.subida(T_LUZ-.5,.6,.25); s.fantasma(T_LEVANTA,1.8,240,560,.12); s.golpe(T_AYUDAS+.3,.3)
    s.whoosh(T_VOLVES,.7,.4); s.subida(T_OVNI3-.4,1.2,.3); s.fantasma(T_LLEVA,1.5,300,900,.14); s.silencio(T_FLASH-.1,T_FLASH+.05); s.golpe(T_FLASH,.6)
    s.brillo(T_DESP+.3,.08); s.campana(T_TRES,.1); s.brillo(T_SUENAS,.1)
    for i in range(4): s.clic(T_COD-.1+i*.12,.5)
    s.clic(T_ABRE,.7); s.whoosh(T_ABRE+.1,.6,.4,200,900); s.golpe(INT,.45); s.brillo(T_SALV,.08); s.whoosh(T_SI,.3,.25)
    for i,t in enumerate(VS): s.linea(os.path.join(AQ,"voz",f"w_{i}.wav"),t)
    s.guardar(out)
if __name__=="__main__":
    if sys.argv[1]=="video": sonido(sys.argv[2])
    run(TOTAL,draw,over)
