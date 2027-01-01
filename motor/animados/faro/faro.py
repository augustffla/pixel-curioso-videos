import cairocffi as C, numpy as np, cv2, math, random, json, sys, subprocess, os
from PIL import Image, ImageDraw, ImageFont
W,H,FPS=1080,1920,30; TOTAL=27.0; SP=1.08
FD="/home/claude/pixel-curioso-videos/motor/fonts/"
sin,cos,pi=math.sin,math.cos,math.pi
cl=lambda x,a=0.,b=1.:max(a,min(b,x))
def ss(t,a,b): x=cl((t-a)/(b-a)); return x*x*(3-2*x)
def eo(t,a,b): return 1-(1-cl((t-a)/(b-a)))**3
def ei(t,a,b): return cl((t-a)/(b-a))**2.2
def back(t,a,d=.35):
    x=cl((t-a)/d); return 0 if x<=0 else 1+2.2*(x-1)**3+1.2*(x-1)**2
def lerp(a,b,k): return a+(b-a)*k
def hx(s,a=1.): return (int(s[0:2],16)/255,int(s[2:4],16)/255,int(s[4:6],16)/255,a)
def noise(t,s=0): return .5*sin(t*1.7+s)+.3*sin(t*3.1+s*2.3)+.2*sin(t*5.3+s*.7)
AMB="ffc46b"; CY="a9f5ec"
# ---------- tiempos de voz
VS=[.10,4.2,9.65,15.0,19.2,23.9]
# ---------- helpers cairo
def lin(x0,y0,x1,y1,st):
    g=C.LinearGradient(x0,y0,x1,y1)
    for o,c in st: g.add_color_stop_rgba(o,*c)
    return g
def rad(x,y,r,st,r0=0):
    g=C.RadialGradient(x,y,r0,x,y,r)
    for o,c in st: g.add_color_stop_rgba(o,*c)
    return g
def glow(c,x,y,r,col,a):
    if a<=0.003: return
    c.save(); c.set_operator(C.OPERATOR_ADD)
    c.set_source(rad(x,y,r,[(0,hx(col,a)),(.25,hx(col,a*.45)),(.6,hx(col,a*.1)),(1,hx(col,0))])); c.arc(x,y,r,0,7); c.fill(); c.restore()
def poly(c,p,close=True):
    c.move_to(*p[0]); [c.line_to(*q) for q in p[1:]]
    if close: c.close_path()
def smooth(c,p,close=False):
    n=len(p); g=(lambda i:p[i%n]) if close else (lambda i:p[max(0,min(n-1,i))])
    c.move_to(*p[0])
    for i in range(n if close else n-1):
        a,b,d,e=g(i-1),g(i),g(i+1),g(i+2)
        c.curve_to(b[0]+(d[0]-a[0])/6,b[1]+(d[1]-a[1])/6,d[0]-(e[0]-b[0])/6,d[1]-(e[1]-b[1])/6,*d)
def fill(c,col,a=1.): c.set_source_rgba(*hx(col,a)); c.fill()
def stroke(c,col,w,a=1.): c.set_source_rgba(*hx(col,a)); c.set_line_width(w); c.stroke()
R=random.Random(7)
STARS=[(R.random()*W,R.random()*1300,R.choice([1.3,1.7,2.4]),R.random()*6) for _ in range(150)]
# ---------- camara
class Cam:
    def __init__(s,x,y,vh,rot=0): s.x,s.y,s.vh,s.rot=x,y,vh,rot; s.z=H/vh
    def apply(s,c,p=1.):
        c.translate(W/2,H/2); c.rotate(s.rot); c.scale(s.z,s.z); c.translate(-s.x*p,-s.y)
KEYS=[(0,60,-800,2450),(3.75,10,-800,2230),(5.3,0,-1190,1050),(9.5,10,-1185,900)]
FALLT0,SPL=12.42,14.15
def ghost2pos(t):
    k=cl((t-FALLT0)/(SPL-FALLT0)); kk=k*.35+.65*k**2.4
    if t<SPL: return lerp(150,640,k), -1120-190*sin(min(1,k*2.2)*pi)*(1-k)+1120*kk+30*k
    d=t-SPL; return 640+20*sin(d*2), 30+520*(1-math.exp(-d*1.3))
def camera(t):
    if t<9.6:
        for (a,*A),(b,*B) in zip(KEYS,KEYS[1:]):
            if t<=b: k=ss(t,a,b); return Cam(*[lerp(p,q,k) for p,q in zip(A,B)],rot=.006*noise(t*.7))
        return Cam(*KEYS[-1][1:])
    if t<10.28: return Cam(-120,-1205+6*noise(t*9),470-30*(t-9.6),-.05)
    if t<10.85: return Cam(130,-1205+6*noise(t*9,2),470-30*(t-10.28),.05)
    if t<FALLT0:
        s=10*(1 if t>10.9 else 0); return Cam(5+s*noise(t*14),-1180+s*noise(t*15,4),820-40*(t-10.85),.02*noise(t*8))
    if t<19.1:
        gx,gy=ghost2pos(t); k=ss(t,FALLT0,FALLT0+.42)
        fx,fy,fv=lerp(5,gx-40,k),lerp(-1180,gy+60,k),lerp(757,1150,k)
        rot=-.16*sin(cl((t-FALLT0)/(SPL-FALLT0))*pi)
        k2=ss(t,SPL+.35,15.9); x,y,v=lerp(fx,560,k2),lerp(fy,1190,k2),lerp(fv,1500,k2)
        k3=ss(t,16.3,18.5); x,y,v=lerp(x,652,k3),lerp(y,1395,k3),lerp(v,640,k3)
        sh=14*math.exp(-(t-SPL)*5) if t>SPL else 0
        return Cam(x+sh*noise(t*30),y+sh*noise(t*33,3),v,rot+.012*noise(t))
    k=ss(t,23.6,27.6); return Cam(lerp(0,60,k),lerp(-900,-800,k),lerp(1900,2450,k),.004*noise(t))
def light(t):   # relampagos
    v=0
    for a,s in [(-.03,1.),(3.32,1.),(12.40,.6),(24.9,.8)]:
        d=t-a
        if 0<=d<.6: v=max(v,s*(math.exp(-d*9)+.6*math.exp(-abs(d-.17)*22)))
    return cl(v)
def beamang(t): return 1.45+t*1.62 if t<20 else 1.45+(t-TOTAL)*1.62
# ---------- cielo
def sky(c,cam,t,L):
    c.set_source(lin(0,0,0,H,[(0,hx("070b22")),(.45,hx("14214a")),(.8,hx("2b4a73")),(1,hx("3c6a86"))])); c.paint()
    for x,y,r,p in STARS:
        a=.35+.35*sin(t*2+p); c.arc(x-cam.x*.03,y-(cam.y+700)*.08,r,0,7); c.set_source_rgba(.85,.93,1,a); c.fill()
    mx,my=835-cam.x*.06,560-(cam.y+700)*.12
    glow(c,mx,my,560,"9fc6ff",.5); c.arc(mx,my,96,0,7); c.set_source(rad(mx-25,my-25,130,[(0,hx("fffbe8")),(1,hx("cfe0f2"))])); c.fill()
    for dx,dy,r in [(-30,20,20),(28,-26,14),(20,36,11),(-8,-42,9)]: c.arc(mx+dx,my+dy,r,0,7); fill(c,"b4c9e2",.55)
    for i,(y,s,col,a,sp) in enumerate([(420,1.0,"1b2b58",.85,9),(700,1.35,"223a68",.75,15),(1010,1.7,"2e5078",.55,24)]):
        yy=y-(cam.y+700)*(.14+.05*i); off=(t*sp+i*400-cam.x*.1)%1500
        for q in (-1,0,1):
            c.save(); c.translate(q*1500+off-200,yy); c.scale(s,s)
            pts=[(0,60),(90,10),(190,28),(280,-46),(410,-60),(500,-6),(610,-22),(720,40),(800,60)]
            smooth(c,pts); c.curve_to(600,92,200,92,0,60); c.close_path()
            c.set_source(lin(0,-60,0,80,[(0,hx("6d8fc0" if L<.1 else "dfeaff",a*(.55+.45*L))),(.5,hx(col,a)),(1,hx(col,0))])); c.fill(); c.restore()
    if L>.02:
        c.set_source_rgba(.75,.85,1,.42*L); c.paint()
def bolt(c,x,y,h,seed,a):
    if a<.05: return
    r=random.Random(seed); p=[(x,y)]
    while p[-1][1]<y+h: p.append((p[-1][0]+r.uniform(-55,55),p[-1][1]+r.uniform(30,80)))
    c.save(); c.set_operator(C.OPERATOR_ADD); c.set_line_join(C.LINE_JOIN_ROUND)
    for w,al in [(26,.12),(12,.3),(5,1)]:
        poly(c,p,False); stroke(c,"dcebff",w,al*a)
        q=p[len(p)//3]; c.move_to(*q); c.line_to(q[0]+90,q[1]+110); c.line_to(q[0]+120,q[1]+220); stroke(c,"dcebff",w*.6,al*a)
    c.restore()
# ---------- mar
def wave(x,t,i): return 13*sin(x*.011+t*(1.1+.2*i)+i*2)+7*sin(x*.027-t*1.7+i)+4*sin(x*.05+t*2.3)
def sea_back(c,cam,t,L):
    x0,x1=cam.x-cam.vh*.5,cam.x+cam.vh*.5
    c.rectangle(x0-200,-150,x1-x0+400,400); c.set_source(lin(0,-150,0,60,[(0,hx("4f86a0")),(.15,hx("2c5876")),(1,hx("12304e"))])); c.fill()
    r=random.Random(3)
    for k in range(60):
        yy=-140+k*2.6; w=20+k*1.2; xx=300+r.uniform(-1,1)*(30+k*1.6)+10*sin(t*2+k)
        c.rectangle(xx-w/2,yy,w,1.6+k*.02); c.set_source_rgba(1,.97,.85,.5*(.5+.5*sin(t*3+k*1.9))); c.fill()
def sea_front(c,cam,t):
    x0,x1=cam.x-cam.vh*.6,cam.x+cam.vh*.6; st=18
    for i,(dy,a0,col,crest) in enumerate([(-34,1,"1b4666","7fc3cf"),(-6,1,"12344f","62a9bd"),(26,1,None,"4d90a8")]):
        xs=np.arange(x0,x1+st,st); p=[(x,dy+wave(x,t,i)) for x in xs]
        poly(c,p,False); c.line_to(x1,2600); c.line_to(x0,2600); c.close_path()
        if col: fill(c,col)
        else: c.set_source(lin(0,20,0,1650,[(0,hx("0f3d57")),(.12,hx("0c4a63")),(.45,hx("083350")),(1,hx("061a36"))])); c.fill()
        poly(c,p,False); stroke(c,crest,4,.75)
        for k in range(-20,20):   # espuma
            x=k*170+60*i; 
            if x0<x<x1: c.move_to(x,dy+34+wave(x,t,i)*.6); c.rel_curve_to(20,-9,50,-9,74+20*sin(t+k),0); stroke(c,"bfeaf0",3,.35)
# ---------- isla y faro
ROCK=[(-560,40),(-500,-60),(-400,-92),(-330,-160),(-215,-178),(-150,-206),(150,-206),(230,-186),(300,-128),(390,-96),(440,-20),(480,60)]
def island(c,t,L):
    poly(c,ROCK+[(620,900),(-760,900)]); c.set_source(lin(0,-210,0,200,[(0,hx("3a4668")),(.5,hx("212b4a")),(1,hx("121a33"))])); c.fill()
    for p,col,a in [([(-330,-160),(-215,-178),(-240,-70),(-350,-40)],"536088",.8),([(-150,-206),(20,-206),(-30,-110),(-130,-90)],"4c5a80",.7),
                    ([(150,-206),(230,-186),(300,-128),(210,-80),(120,-120)],"66779f",.8),([(300,-128),(390,-96),(440,-20),(330,-10)],"51618c",.7),
                    ([(-500,-60),(-400,-92),(-380,-10),(-510,20)],"465379",.7),([(20,-206),(150,-206),(120,-120),(40,-90)],"2c3759",.8)]:
        poly(c,p); fill(c,col,a)
    poly(c,ROCK[5:],False); stroke(c,"a9c8ea",4,.55+.45*L)
    for i in range(7):  # escalones
        x=-330+i*28; y=-150-i*8; c.rectangle(x,y,40,9); fill(c,"8794b6",.9)
    # casita del guardian
    c.rectangle(-300,-268,130,96); c.set_source(lin(-300,0,-170,0,[(0,hx("47527a")),(1,hx("76849f"))])); c.fill()
    poly(c,[(-318,-264),(-235,-326),(-152,-264)]); fill(c,"4a2436"); c.rectangle(-200,-318,18,44); fill(c,"2d1c30")
    f=.8+.2*noise(t*4); c.rectangle(-278,-240,34,36); fill(c,AMB,f); c.rectangle(-262,-240,3,36); fill(c,"3a2a35"); c.rectangle(-225,-236,34,64); fill(c,"2b1b2c"); glow(c,-261,-222,110,AMB,.35*f)
def tw(y): return lerp(118,76,(-196-y)/904)     # medio ancho del faro
def tower(c,t,L,lit=1.):
    yb,yt=-196,-1100
    poly(c,[(-tw(yb),yb),(-tw(yt),yt),(tw(yt),yt),(tw(yb),yb)]); g=lin(-118,0,118,0,[(0,hx("56648c")),(.35,hx("a9b7cf")),(.72,hx("eef3f4")),(1,hx("93a5c4"))]); c.set_source(g); c.fill()
    for i in range(3):
        a=yb-130-i*290; b=a-145
        poly(c,[(-tw(a),a),(-tw(b),b),(tw(b),b),(tw(a),a)]); c.set_source(lin(-118,0,118,0,[(0,hx("4a1a33")),(.4,hx("a5303f")),(.75,hx("e05548")),(1,hx("8e2d42"))])); c.fill()
    for k in range(30):  # ladrillo gastado
        r=random.Random(k); y=r.uniform(yt+30,yb-20); x=r.uniform(-.8,.7)*tw(y); c.rectangle(x,y,r.uniform(14,34),5); fill(c,"1b2344",.16)
    for i,y in enumerate((-330,-560,-790,-985)):
        f=(.75+.25*noise(t*5+i*3,i)); c.new_path(); c.arc(0,y,19,pi,0); c.line_to(19,y+38); c.line_to(-19,y+38); c.close_path()
        c.set_source_rgba(*hx(AMB,f)); c.fill_preserve(); stroke(c,"2a1d38",6); c.rectangle(-2,y-18,4,56); fill(c,"2a1d38"); glow(c,0,y+8,100,AMB,.3*f)
    c.new_path(); c.arc(0,-262,34,pi,0); c.line_to(34,-196); c.line_to(-34,-196); c.close_path(); fill(c,"2a1626"); c.arc(20,-226,4,0,7); fill(c,AMB)
    if L>.02: poly(c,[(tw(yb)-20,yb),(tw(yt)-16,yt),(tw(yt),yt),(tw(yb),yb)]); fill(c,"ffffff",.7*L)
GAL=-1100
def lantern(c,t,lit):
    poly(c,[(-76,GAL+40),(76,GAL+40),(120,GAL),(-120,GAL)]); c.set_source(lin(-120,0,120,0,[(0,hx("232b4e")),(.7,hx("5c6b92")),(1,hx("37446c"))])); c.fill()
    c.rectangle(-58,GAL-170,116,170); c.set_source(lin(0,GAL-170,0,GAL,[(0,hx("ffe9a8",.95)),(1,hx("f39a4a",.95))])); c.fill()
    glow(c,0,GAL-90,330,AMB,.75*CLOSE(t)); c.arc(0,GAL-90,30,0,7); fill(c,"fffdf0")
    for x in (-58,-20,20,58): c.rectangle(x-3.5,GAL-170,7,170); fill(c,"25203c")
    c.rectangle(-60,GAL-56,120,6); fill(c,"25203c"); c.rectangle(-74,GAL-184,148,18); fill(c,"33294a")
    c.move_to(-78,GAL-182); c.curve_to(-70,GAL-250,-24,GAL-268,0,GAL-276); c.curve_to(24,GAL-268,70,GAL-250,78,GAL-182); c.close_path(); c.set_source(lin(-78,0,78,0,[(0,hx("4a1a33")),(.65,hx("c24248")),(1,hx("742a40"))])); c.fill()
    c.arc(0,GAL-282,12,0,7); fill(c,"e8b55c"); c.rectangle(-2.5,GAL-350,5,64); fill(c,"9fb0cc")
def balcony_floor(c):
    c.rectangle(-190,GAL-6,380,20); c.set_source(lin(-190,0,190,0,[(0,hx("2b3459")),(.7,hx("8092b8")),(1,hx("46557f"))])); c.fill()
    poly(c,[(-150,GAL+14),(-70,GAL+70),(-70,GAL+14)]); poly(c,[(150,GAL+14),(70,GAL+70),(70,GAL+14)]); fill(c,"232b4e")
def railing(c,brk=0):
    for i in range(-6,7):
        x=i*30
        if brk and i>=3: continue
        c.rectangle(x-2.5,GAL-74,5,70); fill(c,"1f2747")
    c.set_line_cap(C.LINE_CAP_ROUND)
    for y,w in ((-76,9),(-42,5)):
        c.move_to(-184,GAL+y); c.line_to(184 if not brk else 72,GAL+y); stroke(c,"6f82ab",w)
    if brk:
        k=brk; c.move_to(72,GAL-76); c.curve_to(100,GAL-76,120+30*k,GAL-60,140+40*k,GAL-76+90*k); stroke(c,"6f82ab",8)
CLOSE=lambda t:1-.78*ss(t,4.4,5.4)*(1-ss(t,19,20))
def beam(c,t,front):
    th=beamang(t); lx,ly=0,GAL-90
    for o in (0,pi):
        a=th+o; cx,sz=cos(a),sin(a)
        if (sz>0)!=front: continue
        L=1500*cx; hw=70+430*max(0,sz)*abs(cx)**.5+90
        if abs(cx)<.08: continue
        al=(.62 if front else .34)*min(1,abs(cx)*2.2)*CLOSE(t)
        c.save(); c.set_operator(C.OPERATOR_ADD)
        for q,m in ((1,.55),(.55,.6)):
            poly(c,[(lx,ly-14),(lx+L,ly-hw*q),(lx+L,ly+hw*q),(lx,ly+14)])
            c.set_source(lin(lx,ly,lx+L,ly,[(0,hx("ffdf9a",al*m)),(.4,hx("ffd38a",al*m*.45)),(1,hx("ffd38a",0))])); c.fill()
        c.restore()
        if front and sz>.75: glow(c,lx,ly,900,"ffe2a0",.9*((sz-.75)/.25)**2*CLOSE(t)**2)
# ---------- fantasmas
def ghost(c,x,y,s,t,kind,rot=0,alpha=1.,arms=None,mouth=.2,anger=0.,look=0.,stretch=1.):
    """x,y = centro del pecho"""
    if alpha<=.01: return
    glow(c,x,y-20*s,250*s,"6ff0e0",.42*alpha)
    c.save(); c.translate(x,y); c.rotate(rot); c.scale(s,s*stretch)
    c.push_group(); c.set_line_cap(C.LINE_CAP_ROUND); c.set_line_join(C.LINE_JOIN_ROUND)
    bw=58 if kind==1 else 82; hh=-118 if kind==1 else -92; ph=kind*2
    body=lambda q=0:[(0,-70+q)]
    # cuerpo con cola ondulante
    N=7; L=[];Rr=[]
    for i in range(N+1):
        k=i/N; yy=-64+k*250; w=bw*(1.0+.12*sin(k*pi))*(1-k**2.6*.72); o=sin(t*5-k*4+ph)*26*k**1.5
        L.append((-w+o,yy)); Rr.append((w+o,yy))
    tip=(sin(t*5-4.4+ph)*40,214)
    smooth(c,[(-20,-78)]+L+[tip]+Rr[::-1]+[(20,-78)]); c.close_path()
    c.set_source(lin(0,-90,0,214,[(0,hx("b5efe8",.97)),(.35,hx("7fd9d6",.92)),(.72,hx("4fb9c4",.62)),(1,hx("2f8fb0",0))])); c.fill()
    # saco cruzado
    c.move_to(0,-62); c.line_to(-26,-70); c.line_to(-10,-6); c.close_path(); fill(c,"2f7f92",.75)
    c.move_to(0,-62); c.line_to(26,-70); c.line_to(10,-6); c.close_path(); fill(c,"25697f",.75)
    c.move_to(0,-8); c.line_to(2+sin(t*5-1)*4,92); stroke(c,"2f7f92",4,.6)
    for i in range(3):
        for sx in (-16,18): c.arc(sx+sin(t*5-i*.5)*1.5*i,8+i*28,5.2,0,7); fill(c,"f6d98a",.95)
    # cabeza
    c.save(); c.translate(look*6,hh+4*sin(t*4+ph)); rx,ry=(43,52) if kind==1 else (54,50)
    c.save(); c.scale(rx,ry); c.arc(0,0,1,0,7); c.restore(); c.set_source(rad(-12,-14,75,[(0,hx("e2fbf5",.98)),(1,hx("86d8d2",.97))])); c.fill()
    # barba / bigote
    m=mouth
    if kind==1:
        smooth(c,[(-42,2),(-40,34),(-24,70),(-6+sin(t*5)*6,104),(14,72),(36,36),(42,2),(22,16),(0,12),(-22,16)],True); c.set_source(lin(0,0,0,104,[(0,hx("ffffff")),(1,hx("d5f6f4",.9))])); c.fill()
        for i in (-16,2,18): c.move_to(i,46); c.line_to(i*.6,78); stroke(c,"6fb9c4",3.5,.8)
    lx=look*9
    for sx in (-1,1):   # ojos huecos
        c.save(); c.translate(sx*18+lx,-8); c.scale(12,14+2*anger); c.arc(0,0,1,0,7); c.restore(); fill(c,"0c2b44")
        c.arc(sx*18+lx+look*5,-7,5,0,7); fill(c,"ff7a4d" if anger>.5 else "f8ffd9")
        c.move_to(sx*32+lx,-27-6*anger); c.line_to(sx*7+lx,-27+11*anger); stroke(c,"e8fffb" if kind==1 else "4f9fae",8)
    my=22 if kind==1 else 26
    c.save(); c.translate(lx,my); c.scale(8+9*m,3+15*m); c.arc(0,0,1,0,7); c.restore(); fill(c,"0c2b44")
    if kind==2:
        c.move_to(lx,10); c.curve_to(lx-14,2,lx-34,10,lx-46,24); c.curve_to(lx-30,22,lx-10,26,lx,17); c.curve_to(lx+10,26,lx+30,22,lx+46,24); c.curve_to(lx+34,10,lx+14,2,lx,10); fill(c,"3f8c9e")
    # gorra
    c.save(); c.translate(lx*.5,-34 if kind==1 else -30); q=1 if kind==1 else 1.2; c.scale(q,1)
    c.move_to(-46,2); c.curve_to(-62,-34,-30,-46,0,-46); c.curve_to(30,-46,62,-34,46,2); c.close_path(); c.set_source(lin(0,-46,0,2,[(0,hx("356f92")),(1,hx("1c4468"))])); c.fill()
    c.move_to(-46,3); c.curve_to(-20,-6,20,-6,46,3); stroke(c,"f6d98a",7)
    c.move_to(-34,8); c.curve_to(-10,0,28,0,52+look*6,14); c.curve_to(20,16,-10,14,-34,8); fill(c,"122f4c")
    c.arc(0,-18,8,0,7); fill(c,"f6d98a"); c.restore(); c.restore()
    # brazos
    A=arms or [(-bw-46,30+8*sin(t*3+ph)),(bw+46,30+8*sin(t*3+1+ph))]
    for sx,(hxx,hy) in zip((-1,1),A):
        x0,y0=sx*(bw-14),-36; mx,my2=(x0+hxx)/2+sx*14,(y0+hy)/2+26
        c.move_to(x0,y0); c.curve_to(mx,my2,mx,my2,hxx,hy); stroke(c,"8fe3dc",30,1)
        c.move_to(x0,y0); c.curve_to(mx,my2,mx,my2,hxx,hy); stroke(c,"b9f6ef",18,1)
        c.arc(hxx,hy,19,0,7); fill(c,"ecfffb"); c.arc(lerp(hxx,x0,.12),lerp(hy,y0,.12),17,0,7); fill(c,"356f92",.9); c.arc(hxx,hy,16,0,7); fill(c,"ecfffb")
    c.pop_group_to_source(); c.paint_with_alpha(alpha*.93); c.restore()
# ---------- visitante
def visitor(c,x,y,s,t,run=0,up=1,flip=1):
    c.save(); c.translate(x,y); c.scale(s*flip,s); c.set_line_cap(C.LINE_CAP_ROUND)
    b=sin(t*17) if run else 0; bob=-abs(b)*7
    if run: c.rotate(.2)
    for sg in (-1,1):
        k=sg*b*26 if run else sg*8; c.move_to(0,-52+bob); c.line_to(k*.6+6*run,-26+bob); c.line_to(k-8*run*(sg*b<0),0); stroke(c,"17203f",13)
    c.move_to(0,-54+bob); c.line_to(2,-100+bob); stroke(c,"d9843b",31)
    c.move_to(-14,-98+bob); c.line_to(-15,-64+bob); stroke(c,"37508a",17)
    hx_,hy=(34,-86+bob) if not run else (30,-98+bob+b*8)
    c.move_to(6,-96+bob); c.line_to(hx_,hy); stroke(c,"b96a2c",11)
    c.arc(4,-128+bob,17,0,7); fill(c,"e8b48c"); c.new_path(); c.arc(3,-133+bob,18,pi,0); c.close_path(); fill(c,"2b3b70"); c.arc(3,-152+bob,5,0,7); fill(c,"e8ecf5")
    c.save(); c.translate(hx_,hy); c.rotate(-1.05*up if not run else .15+b*.15); c.rectangle(0,-5,20,10); fill(c,"10162e")
    c.set_operator(C.OPERATOR_ADD); poly(c,[(20,-6),(330,-74),(330,74),(20,6)]); c.set_source(lin(20,0,330,0,[(0,hx("fff3c4",.7)),(1,hx("fff3c4",0))])); c.fill(); c.restore(); c.restore()
# ---------- fondo del mar
KX,KY=660,1450
def ground(x): return 1470+26*sin(x*.006+1)+12*sin(x*.017)
def underwater(c,cam,t):
    x0,x1=cam.x-cam.vh*.5,cam.x+cam.vh*.5
    c.save(); c.set_operator(C.OPERATOR_ADD)
    for i in range(6):   # rayos de luna
        x=120+i*210+40*sin(t*.5+i); w=50+25*sin(t*.8+i*2); 
        for q in (1,.8,.6,.4,.2):
            m,mb=x+w/2,x+w*.75-260; poly(c,[(m-w*q/2,20),(m+w*q/2,20),(mb+w*2.1*q,1350),(mb-w*2.1*q,1350)])
            c.set_source(lin(0,20,0,1300,[(0,hx("7fd8e6",.035)),(1,hx("7fd8e6",0))])); c.fill()
    c.restore()
    for (b,col,p) in ((1330,"0b3a56",.5),(1400,"093049",.75)):  # lomas lejanas
        xs=np.arange(x0-50,x1+80,40); poly(c,[(x,b+50*sin(x*.004*(1+p)+p*9)+20*sin(x*.013)) for x in xs],False); c.line_to(x1+80,2600); c.line_to(x0-50,2600); c.close_path(); fill(c,col)
    for k in range(9):   # peces
        r=random.Random(k+40); sp=40+r.random()*50; x=((r.random()*1900+t*sp)%1900)-350; y=620+r.random()*560; s=.6+r.random()*.7
        c.save(); c.translate(x,y+8*sin(t*2+k)); c.scale(s,s); c.move_to(34,0); c.curve_to(12,-18,-14,-14,-28,0); c.line_to(-48,-13+4*sin(t*12+k)); c.line_to(-46,13+4*sin(t*12+k)); c.line_to(-28,0); c.curve_to(-14,14,12,18,34,0); fill(c,"3f94a6",.75); c.arc(20,-3,2.6,0,7); fill(c,"06223a"); c.restore()
    for k in range(26):   # algas
        r=random.Random(k); x=-150+k*62+r.uniform(-20,20)
        if abs(x-KX)<120: continue
        h=90+r.random()*190; y=ground(x)+14; p=[(x+sin(t*1.5+k+j*.55)*j*6,y-h*j/6) for j in range(7)]; c.set_line_cap(C.LINE_CAP_ROUND); smooth(c,p); stroke(c,["0e5a5c","137066","0b4852"][k%3],15-6*r.random())
    xs=np.arange(x0-40,x1+60,20); poly(c,[(x,ground(x)) for x in xs],False); c.line_to(x1+60,2600); c.line_to(x0-40,2600); c.close_path()
    c.set_source(lin(0,1440,0,1850,[(0,hx("2c7385")),(.12,hx("1d5369")),(1,hx("08213c"))])); c.fill()
    for k in range(16):
        r=random.Random(k+9); x=-120+k*100+r.uniform(-30,30); 
        if abs(x-KX)<95: continue
        w=26+r.random()*60; y=ground(x)+12; c.new_path(); c.save(); c.translate(x,y); c.scale(w,w*.62); c.arc(0,0,1,pi,0); c.restore(); c.close_path(); fill(c,["123f58","18506a","0f3650"][k%3]); 
    for k in range(40):  # burbujas y particulas
        r=random.Random(k+70); x=x0+r.random()*(x1-x0); y=1450-((r.random()*1300+t*(60+r.random()*70))%1300); rr=2+r.random()*6
        c.arc(x+8*sin(t*3+k),y,rr,0,7); stroke(c,"b8f3f5",1.8,.5)
def knife(c,t,p):
    """cuchillo clavado en la arena; p = intensidad de la maldicion"""
    pu=.7+.3*sin(t*9); glow(c,KX,KY-70,430,"ff2d55",.65*p*pu); glow(c,KX,KY-60,170,"ff9a6a",.5*p*pu)
    c.save(); c.rectangle(KX-400,KY-900,800,930); c.clip(); c.translate(KX,KY+20); c.set_line_cap(C.LINE_CAP_ROUND)
    for i in range(6):   # humo maldito
        a=i/6*2*pi; q=[(sin(a)*18+sin(t*2.2+i+j*.7)*(6+j*7)+sin(a)*j*17,-60-j*30+cos(a)*j*9) for j in range(7)]
        smooth(c,q); stroke(c,"8e1746",15-i%3*4,.5*p)
    c.rotate(.2+.015*sin(t*24)*p)
    c.move_to(-17,-118); c.line_to(17,-118); c.curve_to(22,-70,14,-20,1,34); c.curve_to(-10,-20,-20,-70,-17,-118); c.close_path(); c.set_source(lin(-18,0,20,0,[(0,hx("5d6f8d")),(.48,hx("b9cbdc")),(.52,hx("f4fbff")),(1,hx("a6bdd2"))])); c.fill()
    for i in range(4):  # runas
        y=-102+i*22; c.move_to(-6,y); c.line_to(0,y+7); c.line_to(6,y); c.move_to(0,y+7); c.line_to(0,y+15); stroke(c,"ff3355",3.6,.35+.65*p*pu)
    c.move_to(-44,-112); c.curve_to(-24,-128,24,-128,44,-112); stroke(c,"d8a64a",13); [ (c.arc(sx*46,-110,9,0,7),fill(c,"f1cf7a")) for sx in (-1,1)]
    c.move_to(0,-128); c.line_to(0,-186); stroke(c,"4a1f35",21)
    for i in range(5): c.move_to(-10,-134-i*11); c.line_to(10,-139-i*11); stroke(c,"a15a4a",4)
    c.arc(0,-198,16,0,7); fill(c,"d8a64a"); c.arc(0,-198,9.5,0,7); fill(c,"ff2d4f"); c.arc(-3,-201,3,0,7); fill(c,"ffd9df"); glow(c,0,-198,70,"ff2d4f",.8*p*pu); c.restore()
    c.move_to(KX-150,KY+44); c.curve_to(KX-70,KY+40,KX-50,KY+4,KX,KY+4); c.curve_to(KX+50,KY+4,KX+70,KY+40,KX+150,KY+44); c.curve_to(KX+80,KY+74,KX-80,KY+74,KX-150,KY+44); c.close_path(); c.set_source(lin(0,KY+4,0,KY+70,[(0,hx("4a98a6")),(.5,hx("28697e")),(1,hx("1d5369",0))])); c.fill()
def diver(c,x,y,s,t,rot):
    c.save(); c.translate(x,y); c.rotate(rot); c.scale(s,s); c.set_line_cap(C.LINE_CAP_ROUND)
    for sg in (-1,1):
        k=sin(t*6+sg*1.5)*20; c.move_to(-48,4); c.line_to(-98,8+k*.6); stroke(c,"142a4d",19); c.move_to(-98,8+k*.6); c.line_to(-150,12+k*1.7); stroke(c,"f0a03c",13)
    c.move_to(-46,0); c.line_to(24,-4); stroke(c,"1e3d69",44); c.move_to(-38,-29); c.line_to(16,-33); stroke(c,"f0c04a",23); c.move_to(-46,-29); c.line_to(-38,-29); stroke(c,"8c98ac",12)
    c.move_to(16,8); c.line_to(52,30); c.line_to(90,20); stroke(c,"1a3660",15); c.arc(92,20,8,0,7); fill(c,"e8b48c")
    c.arc(52,-10,24,0,7); fill(c,"1e3d69"); c.save(); c.translate(64,-10); c.scale(13,15); c.arc(0,0,1,0,7); c.restore(); fill(c,"9fe8f2"); c.move_to(44,8); c.curve_to(20,24,8,-6,14,-30); stroke(c,"0c1c36",6)
    c.set_operator(C.OPERATOR_ADD); poly(c,[(74,-24),(520,-130),(520,90),(74,-8)]); c.set_source(lin(74,0,520,0,[(0,hx("fff3c4",.6)),(1,hx("fff3c4",0))])); c.fill(); c.restore()
    for i in range(7):
        q=(t*1.1+i/7)%1; c.arc(x+30+14*sin(q*9+i),y-40-q*260,3+q*9,0,7); stroke(c,"d2fbff",2.2,.8*(1-q))
def splash(c,x,t):
    d=t-SPL
    if not 0<=d<1.5: return
    for k in range(46):
        r=random.Random(k); vx=r.uniform(-420,420); vy=r.uniform(500,1500); yy=-vy*d+1700*d*d
        if yy<30: c.arc(x+vx*d,yy,(4+r.random()*13)*(1-d/1.6),0,7); fill(c,"d9fbff",.9)
    for i in range(3):
        rr=90+d*(480+i*120); c.save(); c.translate(x,14); c.scale(rr,rr*.12); c.arc(0,0,1,0,7); c.restore(); stroke(c,"d9fbff",7*(1-d/1.5),.8*(1-d/1.5))
def trail(c,t):
    if t<SPL: return
    for k in range(70):
        r=random.Random(k+5); a=SPL+r.random()*1.6; d=t-a
        if d<0 or d>1.7: continue
        gx,gy=ghost2pos(a); c.arc(gx+r.uniform(-70,70)+12*sin(d*6+k),gy-d*(170+r.random()*150)+r.uniform(-50,60),(3+r.random()*13)*(1-d/1.8),0,7)
        c.set_source_rgba(*hx("d8fcff",.22)); c.fill_preserve(); stroke(c,"d8fcff",2.2,.75)
# ---------- escena principal
def main_scene(c,t):
    cam=camera(t); L=light(t); sky(c,cam,t,L)
    c.save(); c.scale(1,1)
    if L>.05: bolt(c,230 if t<5 else 300,-40,900,int(t*4)+3,L)
    c.restore()
    c.save(); cam.apply(c); end=t>23.5; under=cam.y+cam.vh/2>60
    if cam.y-cam.vh/2<150:
        sea_back(c,cam,t,L); beam(c,t,False); island(c,t,L); tower(c,t,L); lantern(c,t,1)
        balcony_floor(c); th=anger=0; brk=ss(t,12.45,12.7) if 12.4<t<19 else 0
        # fantasmas en el balcon
        talk=lambda s:.25+.75*abs(sin(t*11+s))
        if end:
            a=ss(t,24.0,24.5); w=sin(t*9)*16
            ghost(c,-125,-1150+8*sin(t*2),.62,t,1,alpha=a,arms=[(-150,-90+w),(96,26)],mouth=.5,look=0); ghost(c,130,-1145+8*sin(t*2+1),.62,t,2,alpha=a,arms=[(-118,26),(170,-80-w)],mouth=.7)
        elif t<4.2 and t>3.3:
            a=cl(1-(t-3.35)/.55)*.9; ghost(c,-120,-1145,.6,t,1,alpha=a); ghost(c,125,-1145,.6,t,2,alpha=a)
        elif t<9.62:
            a1,a2=ss(t,5.35,5.8),ss(t,5.7,6.15); r1,r2=back(t,5.35,.6),back(t,5.7,.6)
            lk=ss(t,7.6,8.4)
            ghost(c,-128,lerp(-960,-1150,r1)+9*sin(t*2.2),.72,t,1,alpha=a1,mouth=.25+.2*sin(t*3),look=lk,anger=ss(t,8.6,9.3)); ghost(c,132,lerp(-960,-1142,r2)+9*sin(t*2.2+1),.72,t,2,alpha=a2,mouth=.2,look=-lk,anger=ss(t,8.8,9.4))
        elif t<10.85:
            A=t<10.28; ghost(c,-128,-1150+5*sin(t*20)*A,.72,t,1,rot=.08*A,look=1,anger=1,mouth=talk(0) if A else .1,arms=[(-104,36),(104,-30+34*sin(t*17)*A)])
            ghost(c,132,-1142+5*sin(t*21)*(not A),.72,t,2,rot=-.08*(not A),look=-1,anger=1,mouth=talk(1) if not A else .1,arms=[(-124,-30+34*sin(t*18)*(not A)),(126,36)])
        elif t<19:
            k=ss(t,10.85,11.1); tug=sin((t-10.9)*9)*26*(t<12.2); wu=ss(t,12.0,12.3)*(1-ss(t,12.36,12.48)); ps=ss(t,12.36,12.5)
            gx=lerp(-128,-72,k)+tug-40*wu+60*ps; 
            g2=ghost2pos(t) if t>=FALLT0 else (lerp(132,78,k)+tug+20*ss(t,12.2,12.42)+52*ps,-1130)
            if t<FALLT0: ghost(c,g2[0]+4*sin(t*50),-1138,.72,t,2,rot=-.1+.1*sin(t*13),look=-1,anger=1,mouth=talk(2),arms=[(-104,-6+20*sin(t*15)),(60,-50+30*sin(t*19))])
            ghost(c,gx,-1148,.72,t,1,rot=.12+.12*sin(t*12)*(t<12.3)-.2*wu+.25*ps,look=1,anger=1,mouth=talk(0) if t<12.4 else .9,arms=[(70+40*ps,-24),(108+40*ps,-6)] if ps>.1 else [(-40+30*wu,-20),(110-60*wu,-10+20*sin(t*16))])
        railing(c,brk)
        beam(c,t,True)
        if t<4.4: visitor(c,-205+6*0,-178,.92,t,up=1)
        elif end:
            d=max(0,t-24.75); visitor(c,-205-d*150,-178+min(1,d*.8)*(70)+0,.92,t,run=1 if d>0 else 0,flip=-1 if d>0 else 1)
    if FALLT0<=t<SPL:
        gx,gy=ghost2pos(t); k=(t-FALLT0)
        c.save(); c.set_operator(C.OPERATOR_ADD)
        for i in range(7):
            q=ghost2pos(max(FALLT0,t-.05*i-.05)); c.arc(q[0],q[1],60-i*6,0,7); fill(c,"58e0d8",.10)
        for i in range(16):
            r=random.Random(i); xx=cam.x+r.uniform(-330,330); yy=cam.y+((r.random()*1400-t*2600)%1400)-700; c.move_to(xx,yy); c.line_to(xx-10,yy+190); stroke(c,"cfe8ff",3,.35*ss(t,12.9,13.4))
        c.restore()
        ghost(c,gx,gy,.72,t*2,2,rot=.35+k*2.9,mouth=1,anger=0,arms=[(-130,-70+40*sin(t*22)),(130,-70-40*sin(t*22))])
    sea_front(c,cam,t)
    if cam.y+cam.vh/2>300:
        underwater(c,cam,t); trail(c,t)
        if SPL<=t<17:
            gx,gy=ghost2pos(t); ghost(c,gx,gy,.72,t,2,rot=2.0*math.exp(-(t-SPL)*1.6),mouth=.8,alpha=1-ss(t,15.0,15.9),arms=[(-130,-60+20*sin(t*6)),(130,-60-20*sin(t*6))])
        p=ss(t,16.4,17.0); knife(c,t,.35+.65*p+1.2*ss(t,18.6,19.1))
        k=eo(t,15.0,17.3); diver(c,lerp(40,395,k),lerp(900,1262,k)+10*sin(t*2),.8,t,lerp(.75,.42,k))
    splash(c,640,t)
    c.restore()
    if t<4.6 or end or 4.6<=t<12.4: rain(c,t,.5 if t<12.4 else .5)
    if t>18.75: c.set_source_rgba(1,.25,.35,ei(t,18.75,19.1) if t<19.1 else 0); c.paint()
def rain(c,t,a):
    for k in range(70):
        r=random.Random(k+300); sp=2300+r.random()*900; x=r.random()*(W+300); y=(r.random()*2200+t*sp)%2200-150; l=50+r.random()*50
        c.move_to(x-y*.12,y); c.line_to(x-y*.12-l*.12,y+l); stroke(c,"cfe4ff",2.2,.22*a*2*r.random()+.05)
# ---------- barco por los binoculares
def ship(c,t,a):
    G="7dffc9"; c.save(); c.set_line_join(C.LINE_JOIN_ROUND); c.set_line_cap(C.LINE_CAP_ROUND)
    glow(c,0,-190,620,"39e6a0",.42*a)
    c.push_group()
    for x,h in ((-190,470),(10,560),(190,430)):
        c.move_to(x,-60); c.line_to(x+6,-h); stroke(c,"0f2b33",13)
        for j,(yy,w) in enumerate(((-h+70,95),(-h+190,122),(-h+310,135))):
            if yy>-130: continue
            b=16*sin(t*2+x+j); c.move_to(x-w,yy); c.line_to(x+w,yy); stroke(c,"143840",9)
            r=random.Random(int(x)+j*7); p=[(x-w+6,yy+4),(x+w-6,yy+4),(x+w-4+b,yy+50)]
            n=9
            for i in range(n+1): p.append((lerp(x+w-6,x-w+6,i/n)+b,yy+(98 if i%2 else 72)-r.random()*34))
            p.append((x-w+4+b,yy+50)); poly(c,p); c.set_source(lin(0,yy,0,yy+100,[(0,hx("9dd8c4",.9)),(1,hx("3f8f86",.7))])); c.fill()
            for i in range(2): c.save(); c.translate(x+r.uniform(-.6,.6)*w+b*.5,yy+35+r.random()*20); c.scale(9+r.random()*10,13); c.arc(0,0,1,0,7); c.restore(); fill(c,"10303a",.9)
        c.move_to(x,-h); c.curve_to(x+30,-h-12+8*sin(t*5),x+50,-h+14,x+84,-h+4+10*sin(t*5+1)); c.line_to(x+60,-h+20); c.line_to(x+4,-h+24); c.close_path(); fill(c,"5fb8a0",.9)
    for q in ((-190,-460,-380,-60),(10,-550,-190,-120),(10,-550,190,-110),(190,-420,430,-150)): c.move_to(q[0],q[1]); c.line_to(q[2],q[3]); stroke(c,"1c4a50",3)
    c.move_to(-390,-110); c.line_to(-345,-150); c.line_to(-235,-140); c.line_to(-215,-86); c.line_to(250,-86); c.line_to(300,-112); c.line_to(480,-166); c.line_to(330,-60); c.curve_to(300,0,260,40,220,50); c.line_to(-310,50); c.curve_to(-350,10,-380,-40,-390,-110); c.close_path()
    c.set_source(lin(0,-150,0,50,[(0,hx("2b6a68")),(.5,hx("174148")),(1,hx("0a222c"))])); c.fill_preserve(); stroke(c,"8fe8cc",3.5,.7)
    for y in (-50,-18,14): c.move_to(-360-y*.3,y); c.line_to(300-y*.6,y); stroke(c,"0c2a33",4,.8)
    for i in range(7): c.rectangle(-190+i*62,-60,28,24); fill(c,G,.65+.35*sin(t*7+i*2))
    c.new_path(); poly(c,[(60,0),(100,-20),(130,8),(170,-6),(160,40),(74,44)]); fill(c,"06161e"); 
    for i in range(3): c.move_to(84+i*28,-10); c.line_to(80+i*28,44); stroke(c,"2b6a68",6)
    c.pop_group_to_source(); c.paint_with_alpha(a)
    for i in range(7): glow(c,-176+i*62,-48,70,G,.4*a)
    glow(c,-300,-185,120,G,.8*a); c.arc(-300,-185,10,0,7); fill(c,"eafff5",a); c.restore()
def binoc(c,t):
    k=ss(t,21.55,22.15); px=-520+260*sin((t-19.1)*1.25-.4)*(1-k)+520*k+14*noise(t*2)*(1); py=16*noise(t*1.6,5); z=lerp(1.0,1.42,ss(t,22.1,23.6))
    L=0
    for a in (22.42,):
        d=t-a; L=max(L,math.exp(-d*6)+.5*math.exp(-abs(d-.2)*20) if d>=0 else 0)
    L=cl(L); hz=1010
    c.save(); c.translate(W/2,H/2); c.scale(z,z); c.translate(-W/2,-H/2+py)
    c.set_source(lin(0,300,0,hz,[(0,hx("0a1433")),(.6,hx("1d3a5e")),(1,hx("4a8390"))])); c.paint()
    if L>.02: c.set_source_rgba(.7,1,.92,.4*L); c.paint(); bolt(c,250,250,760,11,L)
    for i in range(3):
        for q in range(-1,3):
            x=q*900-px*.2+i*300+t*12; c.save(); c.translate(x,480+i*130); c.scale(420,60); c.arc(0,0,1,0,7); c.restore(); c.set_source(rad(0,0,1,[(0,(0,0,0,0)),(1,(0,0,0,0))])); c.set_source_rgba(.3,.5,.62,.13); c.fill()
    X=W/2-px
    c.save(); c.translate(X-520+520-0,hz+10+10*sin(t*1.4)); c.rotate(.025*sin(t*1.2)); c.scale(1.02,1.02); ship(c,t,ss(t,21.5,22.5)); c.restore()
    # boya
    bx=X+640; c.save(); c.translate(bx,hz+30+8*sin(t*2)); c.rotate(.12*sin(t*1.7)); poly(c,[(-26,0),(26,0),(8,-90),(-8,-90)]); fill(c,"a83a40"); c.arc(0,-98,10,0,7); fill(c,"ffd58a"); c.restore(); glow(c,bx,hz-70,110,AMB,.5+.5*sin(t*6))
    c.rectangle(-200,hz,W+400,1400); c.set_source(lin(0,hz,0,1700,[(0,hx("2f6f7c",.93)),(.2,hx("15455a")),(1,hx("081c34"))])); c.fill()
    sa=ss(t,21.7,22.6)
    c.save(); c.set_operator(C.OPERATOR_ADD)
    for i in range(34):
        yy=hz+14+i*13; w=(320-i*7)*(.6+.4*sin(t*3+i*1.7)); c.rectangle(X-w/2+14*sin(t*2+i),yy,w,4+i*.12); fill(c,"4dffb8",.20*sa*(1-i/36))
    c.restore()
    for i in range(9):
        yy=hz+20+i*i*7+i*18; xs=np.arange(-100,W+140,40); poly(c,[(x,yy+(3+i*1.8)*sin((x+px*(.6+i*.09))*.012*(1.6-i*.08)+t*1.6+i)) for x in xs],False); stroke(c,"8fd3d6",2+i*.4,.35)
    for i in range(7):   # niebla
        x=((i*330+t*(26+i*5)-px*.7)%1900)-400; yy=hz-26+(i%3)*34
        c.save(); c.translate(x,yy); c.scale(400,72); c.set_source(rad(0,0,1,[(0,hx("bfe6e4",.34)),(1,hx("bfe6e4",0))])); c.arc(0,0,1,0,7); c.fill(); c.restore()
    c.restore()
    # mascara de binoculares
    o=back(t,19.1,.45); r=500*o; sx=230; c.save(); c.set_fill_rule(C.FILL_RULE_WINDING)
    c.push_group(); c.set_source_rgba(.012,.016,.05,1); c.paint(); c.set_operator(C.OPERATOR_CLEAR)
    for s in (-1,1): c.new_path(); c.arc(W/2+s*sx,840,max(1,r),0,7); c.fill()
    c.pop_group_to_source(); c.paint()
    for s in (-1,1):
        c.new_path(); a0=math.acos(cl(sx/max(r,sx+1),-1,1)); 
        (c.arc(W/2+sx,840,r,-pi+a0,pi-a0) if s>0 else c.arc(W/2-sx,840,r,a0,2*pi-a0)); c.set_source_rgba(.03,.05,.12,.85); c.set_line_width(46); c.stroke_preserve(); stroke(c,"5f86b5",3,.45)
    c.new_path(); c.set_line_width(3); c.set_source_rgba(.8,1,.95,.5)
    for s in (-1,1): c.move_to(W/2+s*40,900); c.line_to(W/2+s*110,900); c.move_to(W/2,900+s*40); c.line_to(W/2,900+s*90)
    for i in range(1,6): c.move_to(W/2-150+i*50,1130); c.line_to(W/2-150+i*50,1130+(22 if i==3 else 12))
    c.stroke(); c.restore()
    if t<19.45: c.set_source_rgba(1,.25,.35,1-ss(t,19.1,19.4)); c.paint()
# ---------- texto
_tc={}
def txt(s,size,col,sw=None):
    k=(s,size,col)
    if k in _tc: return _tc[k]
    f=ImageFont.truetype(FD+"Inter-Black.otf",size); sw=sw or max(6,size//8); w=int(f.getlength(s))+sw*2+8; h=int(size*1.35)+sw*2
    im=Image.new("RGBA",(w,h),(0,0,0,0)); d=ImageDraw.Draw(im); d.text((w/2,h/2),s,font=f,fill="#"+col,anchor="mm",stroke_width=sw,stroke_fill="#060a1e")
    a=np.array(im).astype(np.uint16); al=a[...,3:4]; rgb=(a[...,:3]*al//255); b=np.concatenate([rgb[...,::-1],al],2).astype(np.uint8).copy()
    _tc[k]=(C.ImageSurface.create_for_data(memoryview(b.ravel()),C.FORMAT_ARGB32,w,h,w*4),w,h,f.getlength(s),b); return _tc[k]
def put(c,s,size,col,x,y,k=1.,a=1.,rot=0):
    sf,w,h,_,_=txt(s,size,col); c.save(); c.translate(x,y); c.rotate(rot); c.scale(k,k); c.set_source_surface(sf,-w/2,-h/2); c.paint_with_alpha(a); c.restore()
D=json.load(open("/tmp/faro/words.json")); CH=[]
SPLIT={1:[3,2,3,2],2:[1,2,3,2,3],3:[2,3,3,2],4:[3,2,3,2,2],5:[2,1]}
HOT={"fantasmas.","guardianes","pelean.","balcón.","cuchillo","maldito","mar.","barco","fantasma.","tira"}
for i in range(1,6):
    toks=D["lines"][i].split(); ws=D["words"][i]; assert len(toks)==len(ws),(toks,ws)
    n=0; sp=[]
    for q in SPLIT[i]:
        if n>=len(toks): break
        sp.append((n,min(len(toks),n+q))); n+=q
    if n<len(toks): sp.append((n,len(toks)))
    for a,b in sp: CH.append([[(toks[j].upper().strip(".,"),VS[i]+ws[j][1]/SP,VS[i]+ws[j][2]/SP,toks[j] in HOT) for j in range(a,b)]])
CH=[x[0] for x in CH]
for a,b in zip(CH,CH[1:]): a.append(min(b[0][1],a[-1][2]+.45))
CH[-1].append(CH[-1][-1][2]+.3)
def captions(c,t):
    for ch in CH:
        ws,en=ch[:-1],ch[-1]
        if not ws[0][1]-.04<=t<en-.04 or t>23.6: continue
        size=88; tw_=sum(txt(w[0],size,"ffffff")[3] for w in ws)+40*(len(ws)-1); q=min(1,940/tw_); k=.86+.14*back(t,ws[0][1]-.04,.2); x=W/2-tw_*q/2
        for w,a,b,hot in ws:
            l=txt(w,size,"ffffff")[3]; on=t>=a-.05; put(c,w,size,"ffc23d" if hot and on else "ffffff",x+l*q/2,1440,q*k*(1.06 if on and t<b else 1),1 if on else .55); x+=(l+40)*q
def titles(c,t):
    if t<4.1:
        k=1.0+.10*math.exp(-t*9); a=1-ss(t,3.9,4.08)
        put(c,"NO SUBAS A",150,"ffffff",W/2,215,k,a); put(c,"ESTE FARO",166,"ffc23d",W/2,372,k,a)
        tg=VS[0]+2.12/SP
        if tg<t<VS[0]+3.2/SP: put(c,'DE GTA 6',150,'ffffff',W/2,1600,back(t,tg,.22))
        tn=VS[0]+3.2/SP
        if t>tn: q=cl((t-tn)/.16); put(c,"DE NOCHE",150,"ff4d6a",W/2,1600,2.0-1.0*q**.5 if q<1 else 1,a*q,-.04)
    if t>VS[5]:
        tq=24.9
        k=back(t,VS[5]+.1,.3)
        if k>0: put(c,"¿SUBIRÍAS?",158,"ffffff",W/2,290,k)
        tc=VS[5]+D["words"][5][2][1]/SP
        if t>tc: put(c,"COMENTÁ",120,"ffc23d",W/2,1600,back(t,tc,.3))
yy,xx=np.mgrid[0:H,0:W].astype(np.float32); VG=np.clip(1.06-.42*(((xx-W/2)/(W*.75))**2+((yy-H/2)/(H*.72))**2),0,1); VG=(np.repeat(VG[...,None],3,2)*255).astype(np.uint8); del yy,xx
GR=[np.random.default_rng(i).integers(0,9,(H,W,1),dtype=np.uint8).repeat(3,2) for i in range(4)]
def frame(t):
    buf=np.zeros((H,W,4),np.uint8); sf=C.ImageSurface.create_for_data(memoryview(buf.ravel()),C.FORMAT_ARGB32,W,H,W*4); c=C.Context(sf)
    (binoc if 19.1<=t<23.6 else main_scene)(c,t); sf.flush()
    im=buf[...,:3].copy()
    if 19.1<=t<23.6:   # enfoque
        b=max(1-ss(t,19.2,19.8),sin(cl((t-21.75)/.75)*pi)*.9)
        if b>.05: s=cv2.resize(im,(W//4,H//4),interpolation=cv2.INTER_AREA); im=cv2.addWeighted(im,1-min(1,b*1.4),cv2.resize(cv2.GaussianBlur(s,(0,0),1+7*b),(W,H)),min(1,b*1.4),0)
    s=cv2.resize(im,(W//4,H//4),interpolation=cv2.INTER_AREA); s=cv2.subtract(s,np.full_like(s,150)); s=cv2.GaussianBlur(s,(0,0),13); im=cv2.addWeighted(im,1,cv2.resize(s,(W,H)),.7,0)
    im=cv2.multiply(im,VG,scale=1/255); im=cv2.add(im,GR[int(t*FPS)%4])
    if abs(t-23.6)<.12: im=cv2.addWeighted(im,1,np.full_like(im,255),.7*(1-abs(t-23.6)/.12),0)
    buf[...,:3]=im; c2=C.Context(sf); sf.mark_dirty(); captions(c2,t); titles(c2,t); sf.flush()
    return cv2.cvtColor(buf[...,:3],cv2.COLOR_BGR2RGB)
if __name__=="__main__":
    if sys.argv[1]=="still":
        import time; T=[float(x) for x in sys.argv[2].split(",")]; t0=time.time(); f=[cv2.resize(frame(x),(432,768),interpolation=cv2.INTER_AREA) for x in T]; print((time.time()-t0)/len(T),"s/frame")
        n=5; f+=[np.zeros_like(f[0])]*((-len(f))%n); Image.fromarray(np.vstack([np.hstack(f[i:i+n]) for i in range(0,len(f),n)])).save(sys.argv[3],quality=90)
    else:
        a,b,o=int(sys.argv[2]),int(sys.argv[3]),sys.argv[4]
        p=subprocess.Popen(["ffmpeg","-y","-v","error","-f","rawvideo","-pix_fmt","rgb24","-s",f"{W}x{H}","-r","30","-i","-","-c:v","libx264","-crf","18","-preset","veryfast","-pix_fmt","yuv420p",o+".tmp.mp4"],stdin=subprocess.PIPE)
        for i in range(a,b): p.stdin.write(frame(i/FPS).tobytes())
        p.stdin.close(); assert p.wait()==0; os.rename(o+".tmp.mp4",o)
