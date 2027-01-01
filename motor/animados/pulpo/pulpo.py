"""Short animado: Secreto #5, el pulpo gigante de metal bajo el mar (GTA 6). Datos verificados 30/12 (NoobFeed 29/11, cut.pro 27/11, GamePro 12/12):
al sudeste de Gloriana Key, mar abierto -> lancha + equipo de buceo (NoobFeed "a boat and Scuba Gear"; GamePro "Boot und Taucherausrüstung")
-> en el fondo, sombra de tentaculos abrazando un barco hundido (NoobFeed "a faint shadow of tentacles wrapped around a wrecked ship")
-> de cerca es de metal, vigas y chapas, no un animal (NoobFeed "made of steel beams", cut.pro "a sculpture, not a monster", GamePro "keine echten Tentakel")
-> no se mueve ni ataca, sin premio, Rockstar no lo comento (cut.pro). El "toc toc" del final es un chiste dibujado, no se dice en la voz.
python3 pulpo.py still 0,1,2 hoja.jpg  |  python3 pulpo.py video mix.wav pulpo.mp4"""
import sys,os; AQ=os.path.dirname(os.path.abspath(__file__)); sys.path[:0]=[AQ,os.path.join(AQ,"..")]
from kit import *
_put=put
def put(c,s,size,col,x,y,k=1.,a=1.,rot=0):
    if k>.01 and a>.01: _put(c,s,size,col,x,y,k,a,rot)
D=json.load(open(os.path.join(AQ,"voz","words.json"))); VS=[]; t0=.1
for d in D["dur"]: VS.append(round(t0,2)); t0+=d+.25
TOTAL=round(t0+.9,1)
def wt(i,j): return VS[i]+D["words"][i][j][1]
T_LANCHA,T_ISLA,T_TIRAS,T_BUCEO=wt(1,2),wt(1,6),wt(1,9),wt(1,13)
T_FONDO,T_SOMBRA,T_TENT,T_BARCO=wt(2,4),wt(2,7),wt(2,8),wt(2,12)
T_ACER,T_ANIMAL,T_METAL=wt(3,3),wt(3,7),wt(3,10)
T_ROCK,T_AHI=wt(4,1),wt(4,6)
T_FIN,T_SI=VS[5],wt(5,5)
CAP=Captions(D,VS,{1:[3,4,4,3],2:[2,4,2,1,1,4],3:[4,4,3],4:[3,4],5:[5,3]},{"lancha","isla","buceo","sombra","tentáculos","barco","hundido","animal","metal","rockstar","bajar"})
FLOOR=2600; SHIP=(0,2440); HEAD=(-40,2080)
# ---------- tentaculos (mismos puntos para la sombra y para el metal)
TEN=[]
_r=random.Random(5)
for i,(a,L,wrap) in enumerate([(-2.6,900,1),(-2.1,820,-1),(-1.0,760,1),(-.4,880,-1),(.35,900,1),(.9,780,-1),(2.2,820,1),(2.7,860,-1)]):
    pts=[]; x,y=HEAD[0]+cos(a)*110,HEAD[1]+120+abs(sin(a))*30; ang=a*.55+pi/2
    for k in range(9):
        pts.append((x,y)); x+=cos(ang)*L/8; y+=sin(ang)*L/8; ang+=wrap*.32+_r.uniform(-.1,.1)
        if y>FLOOR-20: y=FLOOR-20; ang-=wrap*.6
    TEN.append(pts)
def tent(c,pts,t,metal,shade=1.,seed=0):
    n=len(pts)
    if metal<.99:   # sombra / forma organica
        c.push_group()
        for j in range(n-1):
            (x0,y0),(x1,y1)=pts[j],pts[j+1]
            for q in range(8):
                k=q/8; w=lerp(70,16,(j+k)/(n-1)); wb=5*sin(t*1.6+j*.9+seed)
                c.arc(lerp(x0,x1,k)+wb,lerp(y0,y1,k),w,0,7); fill(c,"0a1a2c")
        c.pop_group_to_source(); c.paint_with_alpha((1-metal)*.92*shade)
    if metal>.01:   # vigas de acero en segmentos rectos
        c.push_group(); c.set_line_join(C.LINE_JOIN_MITER)
        for j in range(n-1):
            (x0,y0),(x1,y1)=pts[j],pts[j+1]; w0=lerp(66,16,j/(n-1)); w1=lerp(66,16,(j+1)/(n-1))
            dx,dy=x1-x0,y1-y0; l=math.hypot(dx,dy)+1e-6; nx,ny=-dy/l,dx/l
            q=[(x0+nx*w0,y0+ny*w0),(x1+nx*w1,y1+ny*w1),(x1-nx*w1,y1-ny*w1),(x0-nx*w0,y0-ny*w0)]
            poly(c,q); c.set_source(lin(x0+nx*w0,y0+ny*w0,x0-nx*w0,y0-ny*w0,[(0,hx("b9c6cf")),(.45,hx("7d8c99")),(1,hx("3d4a58"))])); c.fill_preserve(); stroke(c,"1c2530",5)
            c.move_to((x0+x1)/2+nx*w0*.6,(y0+y1)/2+ny*w0*.6); c.line_to((x0+x1)/2-nx*w0*.6,(y0+y1)/2-ny*w0*.6); stroke(c,"2a3542",3)
            for s_ in (.25,.75):   # remaches
                rx,ry=lerp(x0,x1,s_),lerp(y0,y1,s_)
                for o in (-.55,.55): c.arc(rx+nx*w0*o,ry+ny*w0*o,4.5,0,7); fill(c,"dfe8ee")
            c.move_to(x0+nx*w0*.8,y0+ny*w0*.8); c.line_to(x1+nx*w1*.8,y1+ny*w1*.8); stroke(c,"c47a3a",4,.55)   # oxido
        for j in range(1,n-1):   # articulaciones
            x,y=pts[j]; c.arc(x,y,lerp(30,10,j/(n-1)),0,7); fill(c,"55626f"); c.arc(x,y,lerp(30,10,j/(n-1))*.4,0,7); fill(c,"222b35")
        c.pop_group_to_source(); c.paint_with_alpha(metal*shade)
def head(c,t,metal,shade=1.,eyehole=0.):
    x,y=HEAD
    if metal<.6: glow(c,x,y-60,520,"3fd0e0",.22*(1-metal)*shade)
    if metal<.99:
        c.save(); c.translate(x,y+6*sin(t*1.3)); c.scale(1+.02*sin(t*1.6),1)
        c.move_to(-150,120); c.curve_to(-210,-60,-120,-260,0,-270); c.curve_to(120,-260,210,-60,150,120); c.close_path(); fill(c,"0a1a2c",(1-metal)*.95*shade); c.restore()
    if metal>.01:
        c.push_group(); c.translate(x,y)
        P=[(-150,120),(-196,10),(-170,-140),(-90,-250),(0,-272),(90,-250),(170,-140),(196,10),(150,120)]
        poly(c,P); c.set_source(lin(-200,-270,200,120,[(0,hx("c3ced6")),(.5,hx("7a8996")),(1,hx("35414e"))])); c.fill_preserve(); stroke(c,"1c2530",7)
        for (a,b) in [((-170,-140),(170,-140)),((-196,10),(196,10)),((-90,-250),(-150,120)),((90,-250),(150,120)),((0,-272),(0,120))]: c.move_to(*a); c.line_to(*b); stroke(c,"2a3542",4)
        for px,py in [(-170,-140),(170,-140),(-196,10),(196,10),(0,-272),(-90,-250),(90,-250)]: c.arc(px,py,6,0,7); fill(c,"e6eef3")
        for sx in (-1,1):   # cuencas de los ojos (agujeros)
            c.save(); c.translate(sx*78,40); c.scale(44,34); c.arc(0,0,1,0,7); c.restore(); fill(c,"0b1320")
            c.save(); c.translate(sx*78,40); c.scale(44,34); c.arc(0,0,1,0,7); c.restore(); stroke(c,"9fb0bd",5)
        c.move_to(-60,-200); c.line_to(-20,-120); c.line_to(-40,-60); stroke(c,"c47a3a",6,.6)
        c.pop_group_to_source(); c.paint_with_alpha(metal*shade)
def ship(c,t):
    x,y=SHIP; c.save(); c.translate(x,y); c.rotate(-.08)
    P=[(-520,-90),(470,-120),(560,-200),(520,40),(-480,60)]
    poly(c,P); c.set_source(lin(0,-200,0,60,[(0,hx("8a5a3a")),(1,hx("3a2418"))])); c.fill_preserve(); stroke(c,"1e120c",6)
    c.rectangle(-500,-130,960,40); fill(c,"6b4630")
    for i in range(7): c.arc(-380+i*120,-40,20,0,7); fill(c,"1a2230"); c.arc(-380+i*120,-40,20,0,7); stroke(c,"c9a26a",5)
    for i in range(9): c.move_to(-460+i*110,-90); c.line_to(-470+i*110+20*sin(i),30); stroke(c,"b8632a",5,.45)   # oxido
    poly(c,[(-160,-130),(-150,-300),(60,-300),(90,-130)]); fill(c,"5a3a28"); c.rectangle(-120,-270,50,40); fill(c,"1a2230"); c.rectangle(-20,-270,50,40); fill(c,"1a2230")
    c.move_to(260,-130); c.line_to(360,-560); stroke(c,"4a3022",18); c.move_to(310,-340); c.line_to(420,-300); stroke(c,"4a3022",10)   # mastil roto
    c.move_to(360,-560); c.curve_to(380,-600,350,-640,370,-680); stroke(c,"3f8a5a",8,.8)
    c.restore()
def seabed(c,t,x0,x1):
    c.move_to(x0,FLOOR); [c.line_to(x,FLOOR+18*sin(x*.006)+10*sin(x*.017)) for x in range(int(x0),int(x1)+60,60)]; c.line_to(x1,FLOOR+900); c.line_to(x0,FLOOR+900); c.close_path()
    c.set_source(lin(0,FLOOR-20,0,FLOOR+400,[(0,hx("c9b27a")),(1,hx("6b5a3a"))])); c.fill()
    for i,(rx,rs) in enumerate([(-900,1.2),(-620,.8),(640,1.0),(980,1.4),(1400,.9),(-1400,1.1)]):
        c.save(); c.translate(rx,FLOOR+10); c.scale(rs,rs); poly(c,[(-90,10),(-60,-60),(10,-90),(80,-50),(100,10)]); fill(c,"4a5560"); c.restore()
    for i,sx in enumerate((-760,-560,520,820,1180,-1180)):   # algas
        sw=18*sin(t*1.4+i)
        for q in (-14,0,14): c.move_to(sx+q,FLOOR+8); c.curve_to(sx+q+sw,FLOOR-100,sx+q-sw,FLOOR-180,sx+q+sw*1.4,FLOOR-260-i*12); stroke(c,"2f8a5a",10,.9)
def fish(c,x,y,s,t,col="ffb23d",flip=1):
    c.save(); c.translate(x,y); c.scale(s*flip,s); w=sin(t*12)*6
    c.move_to(-40,0); c.curve_to(-20,-22,26,-22,40,0); c.curve_to(26,22,-20,22,-40,0); fill(c,col)
    c.move_to(-36,0); c.line_to(-62,-18+w); c.line_to(-62,18+w); c.close_path(); fill(c,col)
    c.arc(24,-4,4.5,0,7); fill(c,"10141c"); c.move_to(-6,-14); c.line_to(-2,14); stroke(c,"ffffff",3,.6); c.restore()
def bubbles(c,t,x,y,n=6,seed=0,a=1.):
    r=random.Random(seed)
    for i in range(n):
        k=(t*.9+i/n+r.random())%1; bx=x+12*sin(t*3+i*2)+r.uniform(-14,14); by=y-k*420
        c.arc(bx,by,5+9*r.random()*(1-k*.5),0,7); stroke(c,"e9fbff",3,.7*(1-k)*a)
def diver(c,x,y,s,t,rot=0,light=0,kick=1,flip=1,scare=0):
    """buzo, mirando a la derecha (flip=-1 izquierda), origen = cintura"""
    c.save(); c.translate(x,y); c.rotate(rot); c.scale(s*flip,s); c.set_line_cap(C.LINE_CAP_ROUND); c.set_line_join(C.LINE_JOIN_ROUND)
    if light>0:
        c.save(); c.set_operator(C.OPERATOR_ADD); poly(c,[(150,-30),(780,-230),(780,180),(150,-16)]); c.set_source(lin(150,0,780,0,[(0,hx("fff3c4",.55*light)),(1,hx("fff3c4",0))])); c.fill(); c.restore()
    kk=sin(t*7)*kick
    for sg in (-1,1):   # piernas + patas de rana
        c.move_to(-20,0); c.line_to(-110,10+sg*18+kk*20*sg); stroke(c,"1d2f5a",30)
        c.save(); c.translate(-110,10+sg*18+kk*20*sg); c.rotate(.15*sg+kk*.3*sg); poly(c,[(0,-14),(-90,-34),(-96,30),(0,14)]); fill(c,"ffd23d"); c.restore()
    c.save(); c.translate(-10,-44); c.rectangle(-70,-20,120,40); fill(c,"ffb21a"); c.rectangle(-70,-20,120,40); stroke(c,"8a5a10",4); c.restore()   # tanque
    c.move_to(-30,0); c.line_to(90,-10); stroke(c,"233a6b",50)   # cuerpo
    c.move_to(-10,-4); c.line_to(80,-8); stroke(c,"35e0c8",8)
    ay=-10-30*scare
    c.move_to(70,-10); c.line_to(150,ay-14); stroke(c,"233a6b",18); c.arc(152,ay-14,10,0,7); fill(c,"e5a77c")
    c.save(); c.translate(152,ay-14); c.rotate(-.3); c.rectangle(-4,-10,34,20); fill(c,"2a2f3a"); c.restore()   # linterna
    c.arc(122,-24,30,0,7); fill(c,"1d2f5a")   # cabeza (capucha)
    c.save(); c.translate(134,-26); c.rectangle(-6,-16,28,26); fill(c,"9fe8ff"); c.rectangle(-6,-16,28,26); stroke(c,"141428",5)
    ey=3*scare; c.arc(10,-4-ey,4.5+2*scare,0,7); fill(c,"141428"); c.restore()
    c.move_to(100,-48); c.curve_to(80,-70,60,-60,40,-56); stroke(c,"2a2f3a",6)   # manguera
    bubbles(c,t,150,-50,5,int(x)%7,.9)
    c.restore()
def boat(c,x,y,t,v=0):
    c.save(); c.translate(x,y+5*sin(t*3)); c.rotate(.02*sin(t*2.4))
    if v>.05:
        for i in range(5):
            k=(t*3+i/5)%1; c.arc(-260-k*240,-6-30*sin(k*pi)*v,16*(1-k)+5,0,7); fill(c,"ffffff",.8*(1-k))
    poly(c,[(-250,-10),(230,-10),(300,-80),(-230,-80)]); c.set_source(lin(0,-80,0,-10,[(0,hx("ffffff")),(1,hx("d6dde6"))])); c.fill()
    poly(c,[(-240,-40),(270,-40),(258,-28),(-244,-28)]); fill(c,"2f7fd0")
    poly(c,[(-60,-80),(-30,-150),(90,-150),(110,-80)]); fill(c,"e8eef5"); c.rectangle(-20,-140,90,40); fill(c,"7fd0f0")
    c.move_to(-200,-80); c.line_to(-200,-120); stroke(c,"9aa3ad",6); c.restore()
def island(c,x,y,s):
    c.save(); c.translate(x,y); c.scale(s,s); c.move_to(-260,0); c.curve_to(-140,-90,120,-90,260,0); c.close_path(); fill(c,"3f8a5a")
    c.move_to(-10,-60); c.curve_to(-6,-120,8,-160,24,-190); stroke(c,"6b4a2e",9)
    for a in (-2.5,-1.7,-1.0,-.35): c.move_to(24,-190); c.line_to(24+80*cos(a),-190+55*sin(a)); stroke(c,"2f7a3a",11)
    c.restore()
# ---------- tiempos de la historia
JUMP0,JUMP1=T_TIRAS-.1,T_TIRAS+.45
def dpos(t):   # buzo: (x,y,rot,escala,flip)
    if t<JUMP0: return (60,-200,-pi/2,1,1)
    if t<JUMP1: k=ss(t,JUMP0,JUMP1); return (lerp(60,180,k),lerp(-200,40,k)-160*sin(k*pi),lerp(-pi/2,pi/2,k),1,1)
    if t<VS[3]: k=ss(t,JUMP1,T_BARCO+.3); return (lerp(180,420,k),lerp(40,1880,k),lerp(pi/2,.4,ss(t,T_SOMBRA,T_BARCO)),1,1)
    if t<VS[4]: k=ss(t,VS[3],T_ANIMAL); return (lerp(420,330,k),lerp(1880,1980,k),lerp(.9,0,ss(t,VS[3],VS[3]+.6)),1,1)
    if t<T_FIN: return (330,1980,0,1,1)
    k=ss(t,T_FIN,T_FIN+.5); return (lerp(330,340,k),lerp(1980,2000,k),0,1,-1 if k>.5 else 1)
def metal(t): return ss(t,T_METAL-.35,T_METAL+.15)
def camera(t):
    if t<VS[1]-.02: return camkeys([(0,-40,2200,2300),(VS[1],-40,2180,2000)],t)
    if t<JUMP1: return camkeys([(VS[1],-200,-300,1400),(T_ISLA,-260,-320,1500),(JUMP0,120,-180,1050),(JUMP1,180,0,1100)],t)
    if t<VS[3]:
        d=dpos(t); y=d[1]+60
        if t<T_SOMBRA: return Cam(lerp(180,d[0],ss(t,JUMP1,JUMP1+.5)),y,lerp(1100,1300,ss(t,JUMP1,T_SOMBRA)))
        k=ss(t,T_SOMBRA,T_TENT+.4); return Cam(lerp(d[0],60,k),lerp(y,2150,k),lerp(1300,2200,k))
    if t<VS[4]: return camkeys([(VS[3],60,2150,2200),(T_ACER+.2,420,2010,820),(T_METAL-.4,430,2020,760),(VS[4]-.05,430,2020,700)],t)
    if t<T_FIN: return camkeys([(VS[4],430,2020,700),(VS[4]+.7,40,2200,2100),(T_FIN,40,2200,2150)],t)
    return camkeys([(T_FIN,40,2200,2150),(T_FIN+.5,100,2080,1550),(TOTAL,100,2070,1500)],t)
# ---------- dibujo
def water_bg(c,cy):
    k=cl(cy/2300); top=[lerp(a,b,k) for a,b in zip(hx("2bb7d6")[:3],hx("0a3a66")[:3])]; bot=[lerp(a,b,k) for a,b in zip(hx("0f6aa0")[:3],hx("041a33")[:3])]
    c.set_source(lin(0,0,0,H,[(0,(*top,1)),(1,(*bot,1))])); c.paint()
def rays(c,t,a):
    if a<.02: return
    c.save(); c.set_operator(C.OPERATOR_ADD)
    for i in range(6):
        x=120+i*190+40*sin(t*.5+i); w=60+30*sin(t*.8+i*2)
        poly(c,[(x-w,-50),(x+w,-50),(x+w*3+260,H),(x-w+260,H)]); c.set_source(lin(0,0,0,H,[(0,hx("bff6ff",.16*a)),(1,hx("bff6ff",0))])); c.fill()
    c.restore()
def motes(c,t,cam):
    for i in range(60):
        r=random.Random(i+40); x=(r.random()*W+t*12*r.uniform(-1,1))%W; y=(r.random()*H-t*20*r.random())%H
        c.arc(x,y,1.5+2*r.random(),0,7); c.set_source_rgba(.8,.95,1,.25+.2*sin(t*2+i)); c.fill()
def draw(c,t):
    cam=camera(t); under=cam.y+cam.vh/2>0
    if cam.y-cam.vh/2<0:   # hay cielo en cuadro
        c.set_source(lin(0,0,0,H,[(0,hx("3a8fe8")),(.55,hx("9fd4f5")),(1,hx("ffd6a0"))])); c.paint()
        glow(c,820,420,330,"fff0b0",.5); c.arc(820,420,70,0,7); fill(c,"fff6c8")
    else: water_bg(c,cam.y)
    c.save(); cam.apply(c)
    x0=cam.x-cam.vh*.6-300; x1=cam.x+cam.vh*.6+300
    if cam.y-cam.vh/2<0:
        island(c,-480,0,.6)
        for i,(x,y) in enumerate([(-600,-520),(300,-640),(900,-480)]):
            c.save(); c.translate(x+(t*8)%40,y)
            for dx,dy,r in [(-60,10,45),(-10,-15,60),(50,5,50)]: c.arc(dx,dy,r,0,7); fill(c,"ffffff",.85)
            c.restore()
        # mar (agua de arriba hacia abajo)
        k=cl(cam.y/1400)
        c.rectangle(x0,0,x1-x0,4000); c.set_source(lin(0,0,0,2400,[(0,hx("2fc4d8")),(.5,hx("1680b0")),(1,hx("0a3a66"))])); c.fill()
    # fondo y barco
    if cam.y+cam.vh/2>1500:
        seabed(c,t,x0,x1); ship(c,t)
        mt=metal(t); sh=lerp(.25,1,ss(t,T_SOMBRA-.4,T_SOMBRA+.3)) if t>VS[1] else .85
        if t<VS[1]: sh=.9
        for i,p in enumerate(TEN): tent(c,p,t,mt,sh,i)
        head(c,t,mt,sh)
        if mt<.5 and t>VS[2]: glow(c,HEAD[0],HEAD[1],600,"041a33",.0)
        for i in range(4): fish(c,lerp(-900,900,((t*.06+i*.27)%1)),1700+i*90+20*sin(t+i),.9,t,["ffb23d","ff7a9a","7fe0ff","ffe066"][i],1)
    # pez que sale del ojo en el remate
    if t>T_SI+.15:
        k=eo(t,T_SI+.15,T_SI+1.0); fish(c,lerp(HEAD[0]+78,HEAD[0]+380,k),lerp(HEAD[1]+40,HEAD[1]-40,k),1.1,t,"ffb23d",1)
    # lancha y buzo
    if t>=VS[1]-.02 and t<VS[2]+.6:
        bx=lerp(-1100,0,eo(t,VS[1],T_ISLA)) if t<T_ISLA+.3 else 0; boat(c,bx,0,t,1-ss(t,T_ISLA-.4,T_ISLA+.2))
    if VS[1]-.02<=t:
        d=dpos(t); scare=ss(t,T_SI+.1,T_SI+.35)*(1-ss(t,TOTAL-.6,TOTAL))
        if t<JUMP0: diver(c,lerp(-1100,0,eo(t,VS[1],T_ISLA))+60 if t<T_ISLA+.3 else 60,-200,.8,t,-pi/2,0,0,1)
        else:
            lt=ss(t,T_ACER-.3,T_ACER+.2) if t>VS[3] else (ss(t,T_FONDO,T_SOMBRA) if t>VS[2] else 0)
            diver(c,d[0],d[1],d[3]*(.8 if t<VS[3] else .85),t,d[2],lt,1,d[4],scare)
        if JUMP1-.15<t<JUMP1+1.2:
            k=(t-JUMP1+.15)/1.35
            for i in range(10): a=-pi/2+(i-4.5)*.3; r=200*k; c.arc(180+cos(a)*r,-sin(-a)*r*0+(-abs(sin(a))*r)+260*k*k,12*(1-k),0,7); fill(c,"dff8ff",.9*(1-k))
    # superficie con ondas
    if cam.y-cam.vh/2<200:
        c.move_to(x0,0); [c.line_to(x,8*sin(x*.015+t*3)) for x in range(int(x0),int(x1)+40,40)]; stroke(c,"dff8ff",7,.85)
    c.restore()
    if cam.y-cam.vh/2>-100: rays(c,t,cl(1-(cam.y-600)/1800)); motes(c,t,cam)
    # flash de metal
    fl=math.exp(-max(0,t-T_METAL)*7)*(t>T_METAL)
    if fl>.02: c.set_source_rgba(1,1,1,.35*fl); c.paint()
def over(c,t):
    if t<VS[1]-.05:
        k=1+.1*math.exp(-t*9); a=1-ss(t,VS[1]-.25,VS[1]-.05)
        put(c,"SECRETO #5",120,"ffffff",W/2,230,k,a); put(c,"UN PULPO",180,"ffc23d",W/2,400,k,a); put(c,"GIGANTE",160,"ffc23d",W/2,570,k,a)
        if t>wt(0,1): put(c,"en GTA 6",96,"ffffff",W/2,1640,back(t,wt(0,1),.25),a)
    if T_BARCO-.1<t<VS[3]+.1: put(c,"BARCO HUNDIDO",96,"ffffff",W/2,290,back(t,T_BARCO-.1,.3),1-ss(t,VS[3]-.1,VS[3]+.1))
    if T_METAL-.05<t<VS[4]+.4: put(c,"¡ES DE METAL!",124,"ffc23d",W/2,300,back(t,T_METAL-.05,.3),1-ss(t,VS[4]+.2,VS[4]+.4))
    if T_AHI-.1<t<T_FIN+.1: put(c,"¿QUÉ HACE AHÍ?",112,"ffffff",W/2,300,back(t,T_AHI-.1,.3),1-ss(t,T_FIN-.1,T_FIN+.1))
    if t>T_FIN+.05: put(c,"¿TE ANIMÁS?",130,"ffc23d",W/2,280,back(t,T_FIN+.1,.3)); put(c,"SÍ o NO",96,"ffffff",W/2,430,back(t,T_SI-.1,.3))
    if T_SI-.25<t<T_SI+.6: put(c,"TOC TOC",92,"ffffff",540,820,back(t,T_SI-.25,.2),1-ss(t,T_SI+.4,T_SI+.6),-.15)
    CAP.draw(c,t)
def sonido(out):
    from sonido import Mix
    s=Mix(TOTAL,bpm=104,mood="suspenso"); s.mar(.1)
    s.bajo_agua(0,VS[1]-.05); s.whoosh(VS[1]-.25,.4,.4)
    s.splash(JUMP1-.05,.75); s.bajo_agua(JUMP1+.05,TOTAL)
    s.subida(T_SOMBRA-.6,.7,.18); s.golpe(T_TENT,.35)
    s.silencio(T_METAL-.18,T_METAL); s.golpe(T_METAL,.6); s.campana(T_METAL,.14); s.brillo(T_METAL+.05,.08)
    s.campana(T_SI-.2,.1); s.campana(T_SI+.05,.1); s.whoosh(T_SI+.2,.4,.3)
    for i,t in enumerate(VS): s.linea(os.path.join(AQ,"voz",f"w_{i}.wav"),t)
    s.guardar(out)
if __name__=="__main__":
    if sys.argv[1]=="video": sonido(sys.argv[2])
    run(TOTAL,draw,over)
