"""Short animado: Secreto #6, el garaje que abre con 092319 (GTA 6). Datos verificados 19/12 (AltChar 04/12, GamesFuze 04/12, The Click 10/12;
GTA Scoop 30/12 lo vuelve a listar: "Party house garage, Dolphin Drive; code 092319; Spiderweb Coquette"):
casa de la fiesta en Dolphin Drive, Key Lento; la clave es una fecha (09/23/19) en un cuadro cerca de la cocina; adentro un deportivo rojo con
telaraña dorada. Mecanismo del mejor Short del canal ("Anotá este número", ~140 % de duración media) + loop final. Todo dibujo propio.
python3 garaje.py still 0,1,2 hoja.jpg  |  python3 garaje.py video mix.wav garaje.mp4"""
import sys,os; AQ=os.path.dirname(os.path.abspath(__file__)); sys.path[:0]=[AQ,os.path.join(AQ,"..")]
from kit import *
_put=put
def put(c,s,size,col,x,y,k=1.,a=1.,rot=0):
    if k>.01 and a>.01: _put(c,s,size,col,x,y,k,a,rot)
D=json.load(open(os.path.join(AQ,"voz","words.json"))); VS=[]; t0=.1
for d in D["dur"]: VS.append(round(t0,2)); t0+=d+.25
TOTAL=round(t0+1.0,1)
def wt(i,j): return VS[i]+D["words"][i][j][1]
DIG="092319"; TD=[wt(0,3),wt(0,3)+.32,wt(0,5),wt(0,6),wt(0,7),wt(0,8)]   # cuando se dice cada cifra
T_FIESTA,T_KEY=wt(1,10),wt(1,12)
T_CUADRO,T_COCINA,T_FECHA=wt(2,6),wt(2,10),wt(2,13)
T_NUM,T_PUERTA,T_SUBE=wt(3,2),wt(3,5),wt(3,8)
T_ROJO,T_TELA=wt(4,4),wt(4,7)
T_FIN,T_SIN=VS[5],wt(5,4)
CAP=Captions(D,VS,{1:[3,3,4,3],2:[4,3,4,3],3:[3,3,3],4:[3,2,4],5:[4,3]},{"garaje","fiesta","key","lento","cuadro","cocina","fecha","número","puerta","sube","rojo","telaraña","dorada"})
# ---------- piezas
def person(c,x,y,s,t,reach=0.,wow=0.,flip=1,jump=0.,wink=0.):
    """jugador de costado mirando a la derecha. origen = pies"""
    c.save(); c.translate(x,y-jump); c.scale(s*flip,s); c.set_line_cap(C.LINE_CAP_ROUND); c.set_line_join(C.LINE_JOIN_ROUND)
    for dx in (-12,12): c.move_to(dx,-110); c.line_to(dx+4,-6); stroke(c,"233059",26); c.move_to(dx-4,-4); c.line_to(dx+22,-4); stroke(c,"f2f2f2",14)
    c.move_to(-34,-120); c.curve_to(-36,-210,36,-210,34,-120); c.close_path(); fill(c,"2fb7a8")   # camisa
    poly(c,[(-10,-200),(10,-200),(0,-176)]); fill(c,"f4f0e0")
    # brazo de atras
    c.move_to(-20,-190); c.line_to(-36,-140); c.line_to(-30,-110); stroke(c,"239487",16)
    # brazo de adelante (estira el dedo al teclado)
    ax,ay=lerp(30,96,reach),lerp(-120,-196,reach); c.move_to(16,-190); c.line_to(lerp(32,64,reach),lerp(-150,-196,reach)); c.line_to(ax,ay); stroke(c,"2fb7a8",17)
    c.arc(ax,ay,10,0,7); fill(c,"e9b083")
    if reach>.6: c.move_to(ax,ay); c.line_to(ax+18,ay-4); stroke(c,"e9b083",7)
    # cabeza
    hy=-246; c.save(); c.translate(0,hy); c.scale(1,1)
    c.arc(0,0,40,0,7); fill(c,"e9b083")
    c.new_path(); c.arc(0,-8,42,pi,0); c.close_path(); fill(c,"e8453c")   # gorra
    c.move_to(10,-12); c.curve_to(40,-14,62,-8,70,-2); c.line_to(14,0); c.close_path(); fill(c,"b8322b")
    c.arc(-38,4,9,0,7); fill(c,"d89a70")   # oreja
    if wink>.5: c.move_to(12,2); c.curve_to(18,8,26,8,32,2); stroke(c,"1b1b2b",5)
    else: c.save(); c.translate(22,4); c.scale(1,1+wow*.6); c.arc(0,0,5.5+wow*1.5,0,7); c.restore(); fill(c,"1b1b2b")
    c.move_to(12,-10-wow*6); c.line_to(32,-12-wow*8); stroke(c,"4a2b1a",4)
    if wow>.3: c.save(); c.translate(26,24); c.scale(8,5+9*wow); c.arc(0,0,1,0,7); c.restore(); fill(c,"6b1f2a")
    else: c.arc(22,18,9,.2,pi-.4); stroke(c,"6b1f2a",4)
    c.restore(); c.restore()
def keypad(c,x,y,s,t,shown,press=-1,ok=0.,q=0.):
    """teclado de la puerta. shown = cuantas cifras se ven; press = tecla apretada; ok = luz verde; q = signos de pregunta"""
    c.save(); c.translate(x,y); c.scale(s,s)
    c.rectangle(-190,-300,380,600); c.set_source(lin(0,-300,0,300,[(0,hx("3a4256")),(1,hx("1e2433"))])); c.fill()
    c.rectangle(-190,-300,380,600); stroke(c,"8a93a8",8)
    c.rectangle(-160,-270,320,110); fill(c,"0d1a14")
    glow(c,0,-215,260,"3dff9a",.18+.1*ok)
    for i in range(6):
        cx=-125+i*50
        if q>0: put(c,"?",64,"ffc23d",cx,-215,1,q*(.6+.4*sin(t*8+i)))
        elif i<shown: put(c,DIG[i],70,"7dffb8",cx,-215,1.0+.25*math.exp(-(t-TD[i])*10) if t>=TD[i] else 1)
        else: c.rectangle(cx-16,-190,32,6); fill(c,"3dff9a",.5+.4*sin(t*6))
    keys="123456789*0#"
    for i,kc in enumerate(keys):
        kx=-110+(i%3)*110; ky=-90+(i//3)*95; on=(kc==press)
        c.rectangle(kx-44,ky-36,88,72); fill(c,"7fffb0" if on else "5a6378"); c.rectangle(kx-44,ky-36,88,72); stroke(c,"2a3040",4)
        put(c,kc,46,"0d1a14" if on else "eef2ff",kx,ky,1)
    c.arc(130,265,14,0,7); fill(c,"3dff7a" if ok>.5 else "ff4d4d"); glow(c,130,265,60,"3dff7a" if ok>.5 else "ff4d4d",.5)
    c.restore()
def car(c,x,y,s,t,web=0.,lights=0.,shine=-1):
    """deportivo rojo de costado mirando a la derecha. origen = piso, centro"""
    c.save(); c.translate(x,y); c.scale(s,s); c.set_line_join(C.LINE_JOIN_ROUND)
    c.save(); c.scale(1,.12); c.arc(0,0,430,0,7); c.restore(); fill(c,"000000",.35)   # sombra
    c.move_to(-400,-70); c.curve_to(-410,-130,-360,-150,-260,-160); c.curve_to(-140,-250,40,-260,120,-190); c.curve_to(250,-170,380,-150,410,-110)
    c.curve_to(420,-80,410,-60,390,-50); c.line_to(-390,-50); c.close_path()
    c.set_source(lin(0,-260,0,-50,[(0,hx("ff5a4d")),(.5,hx("d8192a")),(1,hx("8a0d1a"))])); c.fill()
    c.move_to(-200,-165); c.curve_to(-110,-230,20,-236,90,-188); c.line_to(-200,-165); c.close_path(); fill(c,"1c2236")   # ventana
    c.move_to(-120,-210); c.line_to(-150,-168); stroke(c,"d8192a",10)
    c.move_to(-380,-110); c.curve_to(-100,-125,200,-130,400,-110); stroke(c,"ff8f7a",4,.7)   # brillo
    for wx in (-250,250):
        c.arc(wx,-50,62,0,7); fill(c,"14141c"); c.arc(wx,-50,36,0,7); fill(c,"b8bcc8")
        for k in range(5): a=k*1.256+t*0; c.move_to(wx,-50); c.line_to(wx+32*cos(a),-50+32*sin(a)); stroke(c,"6b7080",6)
    c.rectangle(380,-118,30,16); fill(c,"fff6c8"); glow(c,410,-110,90+60*lights,"fff6c8",.3+.6*lights)
    c.rectangle(-402,-112,18,14); fill(c,"ff2a3a")
    if web>0:   # telarana dorada pintada en la puerta
        cx,cy=-20,-110; R_=[30,60,90]; n=10
        c.save(); c.set_line_cap(C.LINE_CAP_ROUND)
        for k in range(n):
            a=k/n*2*pi; kk=cl(web*1.6-k*.05)
            if kk>0: c.move_to(cx,cy); c.line_to(cx+cos(a)*110*kk,cy+sin(a)*60*kk); stroke(c,"ffd23d",4)
        for j,r in enumerate(R_):
            kk=cl(web*2-.5-j*.25)
            if kk<=0: continue
            pts=[(cx+cos(k/n*2*pi)*r*1.22,cy+sin(k/n*2*pi)*r*.66) for k in range(int(n*kk)+1)]
            poly(c,pts,False); stroke(c,"ffd23d",3.5)
        c.restore(); glow(c,cx,cy,170,"ffd23d",.25*web)
    if shine>=0 and 0<t-shine<1.0:
        k=t-shine; gx=lerp(-380,400,k); c.save(); c.set_operator(C.OPERATOR_ADD); poly(c,[(gx-30,-240),(gx+20,-240),(gx-20,-50),(gx-70,-50)]); c.set_source_rgba(1,1,1,.25*sin(k*pi)); c.fill(); c.restore()
    c.restore()
def sparkle(c,x,y,t,a,size=46):
    k=t-a
    if 0<k<1.0:
        s=size*sin(k*pi); c.save(); c.translate(x,y); c.rotate(k*2)
        for r in (0,pi/2): c.save(); c.rotate(r); poly(c,[(-s,0),(0,-s*.18),(s,0),(0,s*.18)]); fill(c,"ffffff",.95); c.restore()
        c.restore()
BULB=["ff4fa3","ffd23d","3de0ff","9d6bff","4dff9a"]
def palm(c,x,y,s,t,i):
    c.save(); c.translate(x,y); c.scale(s,s); b=6*sin(t*1.5+i)
    c.move_to(0,0); c.curve_to(-20,-120,10,-220,30+b,-300); stroke(c,"3a2440",22)
    for a in (-2.8,-2.2,-1.6,-1.0,-.4,.2):
        c.move_to(30+b,-300); c.curve_to(30+b+70*cos(a),-300+40*sin(a)-30,30+b+140*cos(a),-300+90*sin(a)+20,30+b+160*cos(a),-300+110*sin(a)+60); stroke(c,"1f4a3a",16)
    c.restore()
def house(c,t,door=0.,beat=1.):
    # muelle y agua
    c.rectangle(-3000,0,6000,3000); c.set_source(lin(0,0,0,900,[(0,hx("3a2f7a")),(1,hx("120f33"))])); c.fill()
    for row in range(4):
        for xw in range(-2600,2600,180):
            xx=xw+((row*53)%180)+12*sin(t*2+xw*.01); c.move_to(xx,30+row*60); c.line_to(xx+90,30+row*60); stroke(c,"ff8fd0",4,.35-row*.06)
    c.rectangle(-1300,-30,2600,40); fill(c,"6b4a3a")   # deck
    for px in range(-1250,1300,170): c.rectangle(px,-10,22,160); fill(c,"4a3226")
    # garaje (anexo izquierdo)
    c.rectangle(-900,-430,520,400); fill(c,"e9dcc8"); poly(c,[(-930,-430),(-640,-560),(-350,-430)]); fill(c,"b8463a")
    c.rectangle(-840,-330,400,300); fill(c,"fff2c8" if door>0 else "c9ccd6")
    glow(c,-640,-180,lerp(0,460,door),"fff2c8",.7*door)
    if door>0: car(c,-640,-40,.42,t)
    dh=300*(1-door)
    c.rectangle(-840,-330,400,dh); fill(c,"d6d9e2")
    for k in range(1,5):
        yy=-330+k*60
        if yy<-330+dh: c.move_to(-840,yy); c.line_to(-440,yy); stroke(c,"9aa0b0",5)
    c.rectangle(-840,-330,400,300); stroke(c,"7a8090",6)
    c.rectangle(-410,-250,34,52); fill(c,"2a3040"); c.rectangle(-404,-244,22,14); fill(c,"3dff9a",.8)   # teclado chico
    # casa
    c.rectangle(-380,-760,1180,730); fill(c,"f4c9d6"); poly(c,[(-420,-760),(210,-1000),(840,-760)]); fill(c,"6a3a8a")
    for i,(wx,wy) in enumerate([(-260,-620),(20,-620),(300,-620),(560,-620),(-260,-330),(300,-330),(560,-330)]):
        col=BULB[int(t*beat*4+i)%5]
        c.rectangle(wx-90,wy-80,180,160); fill(c,"2a1840"); c.rectangle(wx-82,wy-72,164,144); fill(c,col,.55+.35*sin(t*9+i))
        glow(c,wx,wy,180,col,.35)
    c.rectangle(-30,-230,140,200); fill(c,"7a4a2a")   # puerta
    # bola de boliche en la ventana
    bx,by=20,-650; c.arc(bx,by,36,0,7); fill(c,"d8dde8")
    for k in range(6): c.move_to(bx-36,by-30+k*12); c.line_to(bx+36,by-30+k*12); stroke(c,"8a90a0",2)
    for k in range(5): a=t*2+k*1.25; c.move_to(bx,by); c.line_to(bx+500*cos(a),by+300*sin(a)); stroke(c,BULB[k],6,.25)
    # guirnalda de luces
    for seg in range(-1,3):
        x0=-900+seg*620; x1=x0+620
        pts=[(lerp(x0,x1,k/12),-770+60*sin(k/12*pi)) for k in range(13)]; poly(c,pts,False); stroke(c,"2a2030",3)
        for k,(px,py) in enumerate(pts[1:-1]):
            col=BULB[(k+seg)%5]; on=.6+.4*sin(t*7+k+seg); c.arc(px,py+8,10,0,7); fill(c,col,on); glow(c,px,py+8,40,col,.4*on)
    for i,(px,s_) in enumerate([(-1120,1.3),(980,1.5),(1250,1.1)]): palm(c,px,-20,s_,t,i)
    # globos
    for i,(gx,gy) in enumerate([(-150,-860),(420,-900),(700,-840)]):
        yy=gy-20*sin(t*1.6+i); c.move_to(gx,yy+50); c.curve_to(gx+10,yy+120,gx-10,yy+170,gx,yy+230); stroke(c,"ffffff",2,.7)
        c.save(); c.translate(gx,yy); c.scale(42,52); c.arc(0,0,1,0,7); c.restore(); fill(c,BULB[i])
def notes(c,t,x,y):
    for k in range(3):
        p=(t*.6+k/3)%1; nx=x+80*sin(p*6+k); ny=y-p*380; a=sin(p*pi)
        c.arc(nx,ny,14,0,7); fill(c,"ffffff",a); c.move_to(nx+12,ny); c.line_to(nx+12,ny-50); stroke(c,"ffffff",5,a)
def sky(c,t):
    c.set_source(lin(0,0,0,H,[(0,hx("1d1450")),(.45,hx("5a2a8a")),(.7,hx("ff6fa8")),(1,hx("ffb27a"))])); c.paint(); stars(c,t)
    glow(c,840,980,300,"ffb27a",.5)
def interior(c,t,date=0.):
    c.rectangle(-2000,-2000,4000,3000); c.set_source(lin(0,-1400,0,0,[(0,hx("ffe3c8")),(1,hx("f0c6a8"))])); c.fill()
    c.rectangle(-2000,0,4000,1000); fill(c,"8a5a3a")
    for xw in range(-2000,2000,160): c.move_to(xw,0); c.line_to(xw-60,400); stroke(c,"6b4228",3)
    # cuadro (palmera al atardecer)
    c.rectangle(-300,-760,600,420); fill(c,"5a3a20"); c.rectangle(-270,-730,540,360); c.set_source(lin(0,-730,0,-370,[(0,hx("ff6fa8")),(1,hx("ffd27a"))])); c.fill()
    c.arc(80,-520,70,0,7); fill(c,"fff0b0"); c.rectangle(-270,-450,540,80); fill(c,"3fa8c8")
    c.save(); c.translate(-120,-370); c.scale(.6,.6); palm(c,0,0,1,t,0); c.restore()
    if date>0:
        glow(c,150,-405,180,"fff6a0",.6*date); put(c,"09/23/19",44,"ffffff",150,-405,.8+.2*back(t,T_FECHA-.05,.3),date)
    # cocina a la derecha
    c.rectangle(600,-260,900,260); fill(c,"e8e8ee"); c.rectangle(600,-280,900,30); fill(c,"6b7a8a")
    for k in range(3): c.rectangle(640+k*290,-220,250,190); stroke(c,"b0b4c0",5); c.arc(870+k*290-110,-130,8,0,7); fill(c,"8a90a0")
    c.rectangle(1520,-820,300,820); fill(c,"d0d8e4"); c.rectangle(1520,-820,300,820); stroke(c,"9aa4b8",6); c.move_to(1540,-480); c.line_to(1800,-480); stroke(c,"9aa4b8",5)
    c.rectangle(1560,-700,16,120); fill(c,"6b7a8a"); c.rectangle(1560,-440,16,120); fill(c,"6b7a8a")
    c.rectangle(820,-560,320,180); fill(c,"8acbe8"); c.rectangle(820,-560,320,180); stroke(c,"ffffff",10)   # ventana
    for k,(px,col) in enumerate([(700,"ffd23d"),(760,"ff4fa3"),(1300,"3de0ff")]): c.rectangle(px,-360,40,80); fill(c,col)   # vasos de la fiesta
def garage_in(c,t):
    c.rectangle(-2000,-2000,4000,2000); c.set_source(lin(0,-1000,0,0,[(0,hx("2a2f40")),(1,hx("4a5068"))])); c.fill()
    c.rectangle(-2000,0,4000,1000); fill(c,"3a3f4f")
    for k in range(-3,4): c.save(); c.set_operator(C.OPERATOR_ADD); poly(c,[(k*320-40,-900),(k*320+40,-900),(k*320+160,0),(k*320-160,0)]); c.set_source_rgba(1,.95,.8,.05); c.fill(); c.restore()
    for k in range(-3,4): c.rectangle(k*320-60,-905,120,14); fill(c,"fff6d8")
    c.rectangle(-900,-500,260,300); fill(c,"5a6378"); [ (c.rectangle(-880+i*60,-470,40,90), fill(c,"8a93a8")) for i in range(4)]
CAMS=[(0,0,0,1920)]
def camera(t):
    if t<VS[1]-.02: return Cam(0,40*noise(t*.5),1920-120*ss(t,0,VS[1]))
    if t<VS[2]-.02: return camkeys([(VS[1],-60,-430,3100),(T_FIESTA,-80,-460,2900),(VS[2],-120,-470,2800)],t)
    if t<VS[3]-.02: return camkeys([(VS[2],0,-560,900),(T_COCINA-.3,0,-560,950),(T_COCINA+.3,700,-470,2300),(T_FECHA-.35,500,-470,2300),(T_FECHA+.1,150,-405,520),(VS[3],150,-405,500)],t)
    if t<VS[4]-.02: return camkeys([(VS[3],-470,-300,1300),(T_PUERTA,-520,-300,1350),(T_SUBE,-600,-320,1500),(VS[4],-640,-250,1000)],t)
    if t<VS[5]-.02: return camkeys([(VS[4],0,-180,1700),(T_ROJO+.2,0,-170,1500),(T_TELA-.2,-20,-120,700),(VS[5],-20,-115,620)],t)
    return Cam(0,30*noise(t*.5),1920)
def draw(c,t):
    cam=camera(t)
    if t<VS[1]-.02 or t>=VS[5]-.02:   # primer plano del teclado
        c.set_source(lin(0,0,0,H,[(0,hx("2a1a4a")),(1,hx("120a24"))])); c.paint()
        for k in range(8):
            col=BULB[k%5]; glow(c,(k*170+t*60)%1300-100,1700+60*sin(t+k),220,col,.25+.15*sin(t*5+k))
        c.save(); cam.apply(c)
        if t<VS[1]:
            shown=sum(1 for d in TD if t>=d-.05); press=DIG[shown-1] if shown and t-TD[shown-1]<.25 else -1
            keypad(c,0,200,1.3,t,shown,press)
            px=lerp(700,420,ss(t,0,TD[0]-.1)); person(c,px,820,1.5,t,reach=ss(t,TD[0]-.3,TD[0])*(1-ss(t,TD[-1]+.2,TD[-1]+.5)),flip=-1,wow=ss(t,TD[-1]+.2,TD[-1]+.5))
        else:
            keypad(c,0,200,1.3,t,0,q=ss(t,T_FIN,T_FIN+.3))
            pk=ss(t,T_SIN,T_SIN+.4); person(c,lerp(800,420,pk),820,1.5,t,wink=1 if t>T_SIN+.7 else 0,flip=-1)
        c.restore(); return
    if t<VS[2]-.02 or VS[3]-.02<=t<VS[4]-.02:
        sky(c,t); c.save(); cam.apply(c)
        door=ss(t,T_PUERTA-.2,T_SUBE+.1) if t>=VS[3]-.02 else 0
        house(c,t,door)
        if t<VS[2]: notes(c,t,300,-800)
        if t>=VS[3]-.02:
            r=ss(t,VS[3],T_NUM)*(1-ss(t,T_NUM+.5,T_NUM+.8)); person(c,-250,0,1.0,t,reach=r,wow=ss(t,T_PUERTA+.2,T_SUBE),flip=-1)
            if T_NUM<t<T_NUM+1.0: glow(c,-393,-224,80,"3dff9a",.9*(1-(t-T_NUM)))
        c.restore(); return
    if t<VS[3]-.02:
        c.save(); cam.apply(c); interior(c,t,ss(t,T_FECHA-.1,T_FECHA+.2)); c.restore(); return
    c.save(); cam.apply(c); garage_in(c,t)
    car(c,0,0,1.0,t,web=ss(t,T_TELA-.05,T_TELA+.6),lights=1 if (T_ROJO<t<T_ROJO+.15 or T_ROJO+.3<t<T_ROJO+.45) else 0,shine=T_ROJO-.2)
    sparkle(c,-20,-110,t,T_TELA+.5,60); sparkle(c,60,-150,t,T_TELA+.7,40)
    c.restore()
def over(c,t):
    if t<VS[1]-.05:
        k=1+.1*math.exp(-t*9); a=1-ss(t,VS[1]-.25,VS[1]-.05)
        put(c,"SECRETO #6",110,"ffffff",W/2,210,k,a); put(c,"ANOTÁ",190,"ffc23d",W/2,390,k,a); put(c,"ESTE NÚMERO",120,"ffc23d",W/2,560,k,a)
        if t>TD[-1]+.1: put(c,"0 9 2 3 1 9",110,"7dffb8",W/2,1660,back(t,TD[-1]+.1,.3),a)
    if T_KEY-.1<t<VS[2]-.05: put(c,"KEY LENTO",110,"ffffff",W/2,300,back(t,T_KEY-.1,.3))
    if T_FECHA<t<VS[3]-.05: put(c,"UNA FECHA",110,"ffc23d",W/2,300,back(t,T_FECHA,.3))
    if T_TELA<t<VS[5]-.05: put(c,"TELARAÑA DORADA",88,"ffd23d",W/2,300,back(t,T_TELA,.3))
    if t>T_FIN+.05: put(c,"¿TE ACORDÁS?",130,"ffc23d",W/2,230,back(t,T_FIN+.1,.3)); put(c,"COMENTALO SIN MIRAR",76,"ffffff",W/2,1640,back(t,T_SIN,.3))
    if not (t<VS[1]-.05 or t>T_FIN): CAP.draw(c,t)
def sonido(out):
    from sonido import Mix,X,f,env,S
    import numpy as np
    s=Mix(TOTAL,bpm=120,mood="alegre")
    for d in TD: s.clic(d,.7)
    s.campana(TD[-1]+.15,.1); s.whoosh(VS[1]-.25,.4,.5); s.whoosh(VS[2]-.25,.4,.4); s.whoosh(VS[3]-.25,.4,.4); s.whoosh(VS[4]-.25,.4,.4)
    s.clic(T_NUM,.7); s.brillo(T_NUM+.1,.08); s.subida(T_PUERTA-.1,T_SUBE-T_PUERTA+.4,.2); s.golpe(T_SUBE+.3,.3)
    s.brillo(T_TELA+.3,.1); s.whoosh(T_FIN-.25,.4,.4)
    for k in range(2):   # bocinazo del auto (bip bip)
        x=X(.12); s.add(s.fx,f(np.sign(np.sin(2*np.pi*420*x))*.5+np.sin(2*np.pi*530*x)*.5,300,3000)*env(x,.005,.03),T_ROJO+k*.3,.18)
    for i,t in enumerate(VS): s.linea(os.path.join(AQ,"voz",f"w_{i}.wav"),t)
    s.guardar(out)
if __name__=="__main__":
    if sys.argv[1]=="video": sonido(sys.argv[2])
    run(TOTAL,draw,over)
