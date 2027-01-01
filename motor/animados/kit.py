"""KIT de Shorts 100% animados (cairo + OpenCV). No se ejecuta solo: cada historia es un archivo que hace
`from kit import *`, define draw(c,t), titles(c,t), post(im,t) opcional, y llama a run(). Ver plantilla.py y faro/faro.py.
Unidades: lienzo 1080x1920. Zona segura del texto: y 150-1650. c = contexto cairo, t = segundos."""
import cairocffi as C, numpy as np, cv2, math, random, json, sys, subprocess, os
from PIL import Image, ImageDraw, ImageFont
W,H,FPS=1080,1920,30; SP=1.08
HERE=os.path.dirname(os.path.abspath(__file__)); FD=os.path.join(HERE,"..","fonts","")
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
def bolt(c,x,y,h,seed,a):
    if a<.05: return
    r=random.Random(seed); p=[(x,y)]
    while p[-1][1]<y+h: p.append((p[-1][0]+r.uniform(-55,55),p[-1][1]+r.uniform(30,80)))
    c.save(); c.set_operator(C.OPERATOR_ADD); c.set_line_join(C.LINE_JOIN_ROUND)
    for w,al in [(26,.12),(12,.3),(5,1)]:
        poly(c,p,False); stroke(c,"dcebff",w,al*a)
        q=p[len(p)//3]; c.move_to(*q); c.line_to(q[0]+90,q[1]+110); c.line_to(q[0]+120,q[1]+220); stroke(c,"dcebff",w*.6,al*a)
    c.restore()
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
def rain(c,t,a):
    for k in range(70):
        r=random.Random(k+300); sp=2300+r.random()*900; x=r.random()*(W+300); y=(r.random()*2200+t*sp)%2200-150; l=50+r.random()*50
        c.move_to(x-y*.12,y); c.line_to(x-y*.12-l*.12,y+l); stroke(c,"cfe4ff",2.2,.22*a*2*r.random()+.05)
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
yy,xx=np.mgrid[0:H,0:W].astype(np.float32); VG=np.clip(1.06-.42*(((xx-W/2)/(W*.75))**2+((yy-H/2)/(H*.72))**2),0,1); VG=(np.repeat(VG[...,None],3,2)*255).astype(np.uint8); del yy,xx
GR=[np.random.default_rng(i).integers(0,9,(H,W,1),dtype=np.uint8).repeat(3,2) for i in range(4)]

def camkeys(keys,t):
    """keys = [(t,x,y,alto_visible),...] → Cam con movimiento suave."""
    for (a,*A),(b,*B) in zip(keys,keys[1:]):
        if t<=b: k=ss(t,a,b); return Cam(*[lerp(p,q,k) for p,q in zip(A,B)],rot=.006*noise(t*.7))
    return Cam(*keys[-1][1:])
def stars(c,t,dx=0,dy=0):
    for x,y,r,p in STARS: c.arc(x-dx,y-dy,r,0,7); c.set_source_rgba(.85,.93,1,.35+.35*sin(t*2+p)); c.fill()
def flash(t,hits):
    """hits=[(tiempo,fuerza)] → intensidad del relampago 0-1"""
    v=0
    for a,q in hits:
        d=t-a
        if 0<=d<.6: v=max(v,q*(math.exp(-d*9)+.6*math.exp(-abs(d-.17)*22)))
    return cl(v)
class Captions:
    """Subtitulos palabra por palabra. words = salida de voz.py; starts = inicio de cada linea; split = {linea:[palabras por grupo]};
    hot = palabras en amarillo. La linea 0 (gancho) no lleva subtitulos: va en titles()."""
    def __init__(s,data,starts,split,hot,skip=(0,)):
        s.ch=[]
        for i,l in enumerate(data["lines"]):
            if i in skip: continue
            tk=l.split(); ws=data["words"][i]; n=0
            if len(tk)!=len(ws):   # Whisper junto/separo palabras: repartir el tiempo por largo de palabra
                a,b=ws[0][1],ws[-1][2]; L=[len(q)+1 for q in tk]; acc=0; nw=[]
                for q,m in zip(tk,L): nw.append((q,a+(b-a)*acc/sum(L),a+(b-a)*(acc+m)/sum(L))); acc+=m
                ws=nw
            sp=list(split.get(i,[]))
            while n<len(tk):
                q=sp.pop(0) if sp else 3
                s.ch.append([(tk[j].upper().strip(".,"),starts[i]+ws[j][1],starts[i]+ws[j][2],tk[j].lower().strip(".,¿?¡!") in hot) for j in range(n,min(len(tk),n+q))]); n+=q
        s.end=[min(b[0][1],a[-1][2]+.45) for a,b in zip(s.ch,s.ch[1:])]+[s.ch[-1][-1][2]+.4]
    def draw(s,c,t,y=1440,size=88):
        for ws,en in zip(s.ch,s.end):
            if not ws[0][1]-.04<=t<en-.04: continue
            tw=sum(txt(w[0],size,"ffffff")[3] for w in ws)+40*(len(ws)-1); q=min(1,940/tw); k=.86+.14*back(t,ws[0][1]-.04,.2); x=W/2-tw*q/2
            for w,a,b,hot in ws:
                l=txt(w,size,"ffffff")[3]; on=t>=a-.05; put(c,w,size,"ffc23d" if hot and on else "ffffff",x+l*q/2,y,q*k*(1.06 if on and t<b else 1),1 if on else .55); x+=(l+40)*q
def frame(t,draw,over,post=None):
    buf=np.zeros((H,W,4),np.uint8); sf=C.ImageSurface.create_for_data(memoryview(buf.ravel()),C.FORMAT_ARGB32,W,H,W*4); c=C.Context(sf)
    draw(c,t); sf.flush(); im=buf[...,:3].copy()
    if post: im=post(im,t)
    s=cv2.resize(im,(W//4,H//4),interpolation=cv2.INTER_AREA); s=cv2.subtract(s,np.full_like(s,150)); s=cv2.GaussianBlur(s,(0,0),13); im=cv2.addWeighted(im,1,cv2.resize(s,(W,H)),.7,0)
    im=cv2.multiply(im,VG,scale=1/255); im=cv2.add(im,GR[int(t*FPS)%4])
    buf[...,:3]=im; sf.mark_dirty(); over(C.Context(sf),t); sf.flush()
    return cv2.cvtColor(buf[...,:3],cv2.COLOR_BGR2RGB)
def run(total,draw,over,post=None):
    """python3 X.py still 0,2.5,6 hoja.jpg   |   python3 X.py video mix.wav salida.mp4"""
    if sys.argv[1]=="still":
        f=[cv2.resize(frame(float(x),draw,over,post),(432,768),interpolation=cv2.INTER_AREA) for x in sys.argv[2].split(",")]
        n=5; f+=[np.zeros_like(f[0])]*((-len(f))%n); Image.fromarray(np.vstack([np.hstack(f[i:i+n]) for i in range(0,len(f),n)])).save(sys.argv[3],quality=90); return
    if sys.argv[1]=="part":
        a,b,o=int(sys.argv[2]),int(sys.argv[3]),sys.argv[4]
        p=subprocess.Popen(["ffmpeg","-y","-v","error","-f","rawvideo","-pix_fmt","rgb24","-s",f"{W}x{H}","-r","30","-i","-","-c:v","libx264","-crf","22","-preset","veryfast","-pix_fmt","yuv420p",o],stdin=subprocess.PIPE)
        for i in range(a,b): p.stdin.write(frame(i/FPS,draw,over,post).tobytes())
        p.stdin.close(); sys.exit(p.wait())
    n=int(total*FPS); h=n//2; out=sys.argv[3]; P=[subprocess.Popen([sys.executable,sys.argv[0],"part",str(a),str(b),f"{out}.{i}.mp4"]) for i,(a,b) in enumerate(((0,h),(h,n)))]
    assert all(p.wait()==0 for p in P); open(out+".txt","w").write("".join(f"file '{os.path.abspath(out)}.{i}.mp4'\n" for i in (0,1)))
    subprocess.run(["ffmpeg","-y","-v","error","-f","concat","-safe","0","-i",out+".txt","-i",sys.argv[2],"-map","0:v","-map","1:a","-c:v","copy","-c:a","aac","-b:a","192k","-t",str(total),"-movflags","+faststart",out],check=True)
    [os.remove(f"{out}.{i}.mp4") for i in (0,1)]; os.remove(out+".txt"); print("listo",out,round(os.path.getsize(out)/1e6,1),"MB")
