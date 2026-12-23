"""Versunkene Stadt als ein leichtes GLB mit Punktfarben (Koordinaten wie im Spiel: x rechts, y hoch, z zur Station).
Alpha der Punktfarbe steuert den Shader: 0.2 Pflanze (wiegt sich), 0.5 fest, 0.75 Fenster (uv.x = Nummer), 1.0 Signallicht."""
import numpy as np, json, struct, math, random, os
R = random.Random(1927); ROOT = os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
class B:
    def __init__(s): s.p=[]; s.n=[]; s.u=[]; s.c=[]; s.i=[]; s.k=0
    def add(s, p, n, c, idx, a=.5, u=None):
        p=np.asarray(p,float).reshape(-1,3); n=np.asarray(n,float).reshape(-1,3); m=len(p); c=np.asarray(c,float); c=np.tile(c,(m,1)) if c.ndim==1 else c
        s.p.append(p); s.n.append(n); s.c.append(np.hstack([c,np.full((m,1),a)])); s.u.append(np.zeros((m,2)) if u is None else np.asarray(u,float).reshape(-1,2)); s.i.append(np.asarray(idx,int).reshape(-1)+s.k); s.k+=m
city=B(); ext=B(); T=[city]; wid=[0]
STONE=(.36,.42,.40); PALE=(.50,.52,.45); BRONZE=(.42,.28,.12); COPPER=(.20,.42,.36); DARK=(.10,.14,.15); GLASSY=(.12,.26,.30)
def quad(a,b,c,d,col,al=.5,u=None):
    a,b,c,d=map(np.array,(a,b,c,d)); n=np.cross(b-a,d-a); n=n/(np.linalg.norm(n)+1e-9); T[0].add([a,b,c,d],[n]*4,col,[0,1,2,0,2,3],al,u)
def box(x,y,z,w,h,d,col,rot=0,top=True):
    c,s=math.cos(rot),math.sin(rot); f=lambda px,pz:(x+px*c+pz*s, z-px*s+pz*c); q=[f(-w/2,d/2),f(w/2,d/2),f(w/2,-d/2),f(-w/2,-d/2)]; lo=tuple(v*.55 for v in col)
    for i in range(4):
        a,b=q[i],q[(i+1)%4]; n=np.array([b[1]-a[1],0,a[0]-b[0]]); n=-n/np.linalg.norm(n)*1.0
        n=np.array([(a[0]+b[0])/2-x,0,(a[1]+b[1])/2-z]); n/=np.linalg.norm(n)
        T[0].add([(a[0],y,a[1]),(b[0],y,b[1]),(b[0],y+h,b[1]),(a[0],y+h,a[1])],[n]*4,np.array([lo,lo,col,col]),[0,1,2,0,2,3])
    if top: T[0].add([(p[0],y+h,p[1]) for p in q],[(0,1,0)]*4,col,[0,1,2,0,2,3])
def windows(x,y,z,w,h,d,rot,sx=1.5,sy=2.4,ww=.62,wh=1.35):
    c,s=math.cos(rot),math.sin(rot); f=lambda px,pz:(x+px*c+pz*s, z-px*s+pz*c); ny=int(h/sy)
    for (hw,hd,nx,nz) in ((w,d,0,1),(w,d,0,-1),(d,w,1,0),(d,w,-1,0)):
        n=max(1,int((hw-.6)/sx)); N=(nx*c+nz*s,0,-nx*s+nz*c)
        for i in range(n):
            t=(i-(n-1)/2)*sx
            for j in range(ny):
                yy=y+(j+.55)*sy; wid[0]+=1; e=hd/2+.03; P=[]
                for (a,b) in ((-1,-1),(1,-1),(1,1),(-1,1)):
                    o=t+a*ww/2; px,pz=(o,nz*e) if nz else (nx*e,o); X,Z=f(px,pz); P.append((X,yy+b*wh/2,Z))
                T[0].add(P,[N]*4,(.05,.09,.1),[0,1,2,0,2,3],.75,[(wid[0]+.5,0)]*4)
def fins(x,y,z,w,h,d,rot,col,st=1.5,t=.22,o=.22):
    c,s=math.cos(rot),math.sin(rot)
    for hw,ax in ((w,0),(d,1)):
        n=max(1,int((hw-.6)/st))+1
        for i in range(n):
            p=(i-(n-1)/2)*st
            for sg in (-1,1):
                px,pz=(p,sg*(d/2+o/2)) if ax==0 else (sg*(w/2+o/2),p); box(x+px*c+pz*s,y,z-px*s+pz*c,t if ax==0 else o,h,o if ax==0 else t,col,rot)
def lathe(x,y,z,prof,col,n=24,a0=0,a1=2*math.pi,al=.5,wf=None):
    prof=np.array(prof,float); m=len(prof); full=abs(a1-a0-2*math.pi)<1e-6; P=[];N=[];I=[]; tg=np.gradient(prof,axis=0); nn=np.stack([tg[:,1],-tg[:,0]],1); nn/=np.linalg.norm(nn,axis=1,keepdims=True)+1e-9
    for k in range(n+1):
        a=a0+(a1-a0)*k/n; ca,sa=math.cos(a),math.sin(a)
        for j in range(m): P.append((x+prof[j,0]*ca,y+prof[j,1],z+prof[j,0]*sa)); N.append((nn[j,0]*ca,nn[j,1],nn[j,0]*sa))
    for k in range(n):
        for j in range(m-1): a=k*m+j; b=a+m; I+=[a,a+1,b,b,a+1,b+1]
    T[0].add(P,N,col,I,al)
def pipe(pts,r,col,n=8,al=.5):
    pts=np.array(pts,float); m=len(pts); tg=np.gradient(pts,axis=0); P=[];N=[];I=[]
    for i in range(m):
        t=tg[i]/(np.linalg.norm(tg[i])+1e-9); up=np.array([0,1,0]) if abs(t[1])<.95 else np.array([1,0,0]); a=np.cross(t,up); a/=np.linalg.norm(a); b=np.cross(a,t)
        for k in range(n): q=2*math.pi*k/n; d=a*math.cos(q)+b*math.sin(q); P.append(pts[i]+d*r); N.append(d)
    for i in range(m-1):
        for k in range(n): a=i*n+k; b=i*n+(k+1)%n; I+=[a,a+n,b,b,a+n,b+n]
    T[0].add(P,N,col,I,al)
def dome(x,y,z,r,col,ribs=20,rings=5,flat=1.0,t=.28,glass=True):
    for k in range(ribs):
        a=2*math.pi*k/ribs; pipe([(x+r*math.cos(q)*math.cos(a),y+r*flat*math.sin(q),z+r*math.cos(q)*math.sin(a)) for q in np.linspace(0,math.pi/2*.97,14)],t,col,5)
    for j in range(rings): q=math.pi/2*(j+.0)/rings; pipe([(x+r*math.cos(q)*math.cos(a),y+r*flat*math.sin(q),z+r*math.cos(q)*math.sin(a)) for a in np.linspace(0,2*math.pi,ribs*2+1)],t*.8,col,5)
    lathe(x,y+r*flat*.97,z,[(r*.16,0),(r*.16,r*.05),(r*.09,r*.08),(r*.09,r*.16),(.05,r*.24)],BRONZE,16)
def noise(x,z):
    return (math.sin(x*.051+1.3)*math.cos(z*.043-.7)*3.2+math.sin(x*.13+z*.09)*1.2+math.sin(x*.29-z*.23+2)*.45+math.sin(x*.61+z*.47)*.18)
def ground(x,z):
    d=math.hypot(x,z+110); base=-13+ (max(0,d-62)/60)**1.6*9; st=max(0,1-math.hypot(max(0,abs(x)-20),max(0,abs(z)-22))/22); st=st*st*(3-2*st); h=base+noise(x,z)*(.35+min(1,abs(d-30)/70)); far=max(0,math.hypot(x,z+60)-120); h+=far**1.25*.16
    return h*(1-st)+(-5.2+noise(x*2,z*2)*.12)*st
def terrain():
    n=170; S=210; xs=np.linspace(-S,S,n); zs=np.linspace(-S-60,S-60,n); P=[];C=[]
    H=np.array([[ground(x,z) for x in xs] for z in zs]); gx=np.gradient(H,xs,axis=1); gz=np.gradient(H,zs,axis=0); N=np.stack([-gx,np.ones_like(H),-gz],-1); N/=np.linalg.norm(N,axis=-1,keepdims=True)
    for j,z in enumerate(zs):
        for i,x in enumerate(xs):
            r=R.random(); s=N[j,i,1]; sand=np.array([.42,.40,.30]); rock=np.array([.13,.17,.17]); k=min(1,max(0,(s-.72)/.2)); P.append((x,H[j,i],z)); C.append((rock*(1-k)+sand*k)*(.72+.3*r))
    I=[]
    for j in range(n-1):
        for i in range(n-1):
            if abs(xs[i])<17.5 and abs(zs[j]+2)<16: continue
            a=j*n+i; I+=[a,a+n,a+1,a+1,a+n,a+n+1]
    T[0].add(P,N.reshape(-1,3),np.array(C),I)
def rock(x,z,r,sy=.7):
    y=ground(x,z); n,m=9,6; ph=[R.random()*7 for _ in range(3)]; P=[];
    for j in range(m+1):
        q=math.pi*j/m
        for i in range(n+1): a=2*math.pi*(i%n)/n; k=r*(1+.22*math.sin(a*2+ph[0]+q*2)+.16*math.sin(a*3+ph[1]-q*3)); P.append((x+math.sin(q)*math.cos(a)*k,y+math.cos(q)*k*sy+r*.15,z+math.sin(q)*math.sin(a)*k))
    P=np.array(P); N=P-np.array([x,y,z]); N/=np.linalg.norm(N,axis=1,keepdims=True)+1e-9; I=[]
    for j in range(m):
        for i in range(n): a=j*(n+1)+i; I+=[a,a+1,a+n+1,a+1,a+n+2,a+n+1]
    g=R.uniform(.10,.2); T[0].add(P,N,(g,g*1.12,g*1.05),I)
def kelp(x,z,h):
    y=ground(x,z); a=R.random()*6.3; w=R.uniform(.12,.28); P=[];U=[];I=[]; m=7; g=R.uniform(.6,1.1); ca,sa=math.cos(a)*w,math.sin(a)*w; ox=oz=0
    for j in range(m):
        t=j/(m-1); ox+=R.uniform(-.2,.2); oz+=R.uniform(-.2,.2); k=1-.8*t**3
        for s in (-1,1): P.append((x+ox+s*ca*k,y+h*t,z+oz+s*sa*k)); U.append((0,t*h*.35))
    for j in range(m-1): q=j*2; I+=[q,q+1,q+2,q+1,q+3,q+2]
    T[0].add(P,[(-sa/w,.4,ca/w)]*len(P),(.07*g,.17*g,.06*g),I,.2,U)
def coral(x,z,s):
    y=ground(x,z); c=R.choice([(.5,.16,.12),(.55,.32,.12),(.42,.18,.34),(.2,.42,.4)])
    for _ in range(6):
        a=R.random()*6.3; l=s*R.uniform(.6,1.1); e=(x+math.cos(a)*l*.6,y+l,z+math.sin(a)*l*.6); pipe([(x,y-.1,z),((x+e[0])/2+R.uniform(-.1,.1),y+l*.6,(z+e[2])/2),e],s*.09,c,5)
def tower(x,z,h,w,rot,crown):
    y=ground(x,z)-2; col=R.choice([STONE,PALE,(.40,.40,.36),(.30,.38,.38)]); st=R.choice([2,3,3,4]); cy=y; ww=w; hh=h*.5
    box(x,y,z,w*1.35,3.2,w*1.35,DARK,rot)
    cy+=3.2
    for i in range(st):
        box(x,cy,z,ww,hh,ww,col,rot); windows(x,cy,z,ww,hh,ww,rot); fins(x,cy,z,ww,hh+.5,ww,rot,tuple(v*.8 for v in col),st=3); box(x,cy+hh,z,ww+.5,.35,ww+.5,BRONZE,rot); cy+=hh+.35; ww*=.72; hh*=.55
        if ww<1.6: break
    if crown==0: lathe(x,cy,z,[(ww*.62,0),(ww*.6,ww*.3),(ww*.42,ww*.7),(.12,ww),(.07,ww*2.2),(0,ww*2.3)],COPPER,14)
    elif crown==1:
        for k in range(3): box(x,cy+k*ww*.35,z,ww*(.8-.25*k),ww*.35,ww*(.8-.25*k),BRONZE,rot+math.pi/4*k)
        pipe([(x,cy+ww,z),(x,cy+ww*3,z)],.09,BRONZE,5)
    else: dome(x,cy,z,ww*.6,COPPER,10,3,1.0,.08)
def tube(a,b,sag=3,r=1.5):
    a,b=np.array(a,float),np.array(b,float); n=max(8,int(np.linalg.norm(b-a)/2.2)); pts=[a+(b-a)*t+np.array([0,math.sin(math.pi*t)*sag,0]) for t in np.linspace(0,1,n)]; pipe(pts,r,GLASSY,12)
    for i in range(0,n,2):
        t=pts[min(n-1,i+1)]-pts[max(0,i-1)]; t/=np.linalg.norm(t); u=np.cross(t,[0,1,0]); u/=np.linalg.norm(u); v=np.cross(u,t); pipe([pts[i]+(u*math.cos(q)+v*math.sin(q))*(r+.12) for q in np.linspace(0,2*math.pi,15)],.14,BRONZE,4)
        if i%4==0 and i<n-1:
            m=(pts[i]+pts[i+1])/2; wid[0]+=1
            for s in (-1,1): c=m+u*s*(r+.04); T[0].add([c-t*.45-v*.35,c+t*.45-v*.35,c+t*.45+v*.35,c-t*.45+v*.35],[u*s]*4,(.05,.09,.1),[0,1,2,0,2,3],.75,[(wid[0]+.5,0)]*4)
    for i in range(4,n-2,7): p=pts[i]; g=ground(p[0],p[2]); box(p[0],g-1,p[2],.7,p[1]-g-r+1,.7,STONE)
def lamp(x,z,h=3.2):
    y=ground(x,z); pipe([(x,y,z),(x,y+h,z)],.07,BRONZE,5); wid[0]+=1; k=.28
    for a in range(4): q=a*math.pi/2; n=(math.cos(q),0,math.sin(q)); t=(-n[2],0,n[0]); c=(x+n[0]*k,y+h+.3,z+n[2]*k); T[0].add([(c[0]-t[0]*k,c[1]-.35,c[2]-t[2]*k),(c[0]+t[0]*k,c[1]-.35,c[2]+t[2]*k),(c[0]+t[0]*k,c[1]+.35,c[2]+t[2]*k),(c[0]-t[0]*k,c[1]+.35,c[2]-t[2]*k)],[n]*4,(.1,.1,.08),[0,1,2,0,2,3],.75,[(wid[0]+.5,0)]*4)
def signal(x,y,z,r):
    lathe(x,y,z,[(r,0),(r*1.05,r*.5),(r*.8,r*1.3),(r*.3,r*1.8),(0,r*1.9)],(.9,.7,.4),20,al=1.0); lathe(x,y-.4*r,z,[(r*1.5,0),(r*1.5,r*.3),(r*1.1,r*.4)],BRONZE,20); lathe(x,y+1.9*r,z,[(r*.4,-.1*r),(r*.2,r*.4),(.05,r*1.4)],BRONZE,12)
    for k in range(8): a=k*math.pi/4; pipe([(x+r*1.12*math.cos(a),y,z+r*1.12*math.sin(a)),(x+r*1.14*math.cos(a),y+r*.6,z+r*1.14*math.sin(a)),(x+r*.8*math.cos(a),y+r*1.45,z+r*.8*math.sin(a)),(x,y+r*1.95,z)],r*.05,BRONZE,5)
def build():
    terrain(); C=(0,-110)
    # Zentralkuppel mit Turm und Signalleuchte
    y=ground(*C)+.5; lathe(0,y-3,-110,[(33,0),(33,2.4),(31,2.6),(31,4),(29,4.2),(29,6)],STONE,48); dome(0,y+3,-110,28,BRONZE,28,6,.92,.34)
    for k in range(16):
        a=2*math.pi*k/16; r=17; hh=R.uniform(6,13); box(r*math.cos(a),y+3,-110+r*math.sin(a),4.4,hh,4.4,PALE,-a); windows(r*math.cos(a),y+3,-110+r*math.sin(a),4.4,hh,4.4,-a)
    yy=y+3; w=9
    for i in range(6): h=[14,9,7,5,4,3][i]; box(0,yy,-110,w,h,w,PALE,math.pi/4*(i%2)); windows(0,yy,-110,w,h,w,math.pi/4*(i%2)); fins(0,yy,-110,w,h+.6,w,math.pi/4*(i%2),BRONZE,st=3); yy+=h; w*=.8
    signal(0,yy+1,-110,2.6)
    # Konzerthaus: gestaffelte Muscheln
    x0,z0=-52,-82; g=ground(x0,z0); lathe(x0,g-2,z0,[(17,0),(17,5),(15.5,5.2),(15.5,7)],PALE,40)
    for k in range(6):
        r=14-k*1.7
        for s in range(13): a=math.pi*s/12; a2=math.pi*(s+1)/12
        P=[];N=[];I=[]; m=18
        for i in range(m+1):
            a=math.pi*i/m
            for dz,rr in ((0,r),(3.4,r*.93)): P.append((x0+rr*math.cos(a),g+5+rr*math.sin(a)*1.15,z0+8-k*2.6-dz)); N.append((math.cos(a),math.sin(a),.25))
        for i in range(m): a=i*2; I+=[a,a+2,a+1,a+1,a+2,a+3]
        T[0].add(P,N,COPPER if k%2 else PALE,I); pipe([(x0+r*math.cos(a),g+5+r*math.sin(a)*1.15,z0+8-k*2.6) for a in np.linspace(0,math.pi,22)],.22,BRONZE,5)
    for k in range(18): a=2*math.pi*k/18; lx,lz=x0+15.6*math.cos(a),z0+15.6*math.sin(a); box(lx,g+3,lz,.8,4,.8,BRONZE,-a)
    windows(x0,g-1,z0,33.4,4,1,0,2,2.6)
    # Gärten: Gewächshaus-Tonnen
    x0,z0=50,-80; g=ground(x0,z0)
    for q in range(3):
        zc=z0+(q-1)*13; box(x0,g-2,zc,34,4,11,STONE); windows(x0,g-1.6,zc,34,3.2,11,0,2.2,3)
        for i in range(12): X=x0-16.5+i*3; pipe([(X,g+2+5.5*math.sin(a)*1.25,zc+5.5*math.cos(a)) for a in np.linspace(0,math.pi,14)],.16,BRONZE,5)
        for a in np.linspace(.2,math.pi-.2,6): pipe([(x0-16.5,g+2+5.5*math.sin(a)*1.25,zc+5.5*math.cos(a)),(x0+16.5,g+2+5.5*math.sin(a)*1.25,zc+5.5*math.cos(a))],.1,BRONZE,4)
        for i in range(26): px,pz=x0+R.uniform(-15,15),zc+R.uniform(-4,4); hh=R.uniform(1.5,4.8); lathe(px,g+2,pz,[(.1,0),(R.uniform(.7,1.6),hh*.55),(R.uniform(.5,1.2),hh*.8),(0,hh)],(.06,R.uniform(.2,.36),.08),7)
    # Observatorium auf dem Fels
    x0,z0=34,-150; g=ground(x0,z0)+9
    for k in range(9): rock(x0+R.uniform(-9,9),z0+R.uniform(-9,9),R.uniform(7,11),1.1)
    lathe(x0,g-6,z0,[(11,0),(10,8),(9.4,8.2),(9.4,13),(10,13.2),(10,14)],PALE,32); lathe(x0,g+8,z0,[(9.4*math.cos(a),9.4*math.sin(a)) for a in np.linspace(0,math.pi/2,10)],COPPER,32,.35,2*math.pi-.05); pipe([(x0+2,g+10,z0),(x0+13,g+17,z0+1)],1.1,BRONZE,12)
    # Türme
    pos=[]; tries=0
    while len(pos)<58 and tries<4000:
        tries+=1; a=R.random()*2*math.pi; d=R.uniform(37,84); x,z=d*math.cos(a),-110+d*math.sin(a)
        if z>-40 and abs(x)<30: continue
        if any(math.hypot(x-p[0],z-p[1])<9.5 for p in pos) or math.hypot(x+52,z+82)<23 or (abs(x-50)<23 and abs(z+80)<24) or math.hypot(x-34,z+150)<17: continue
        if abs(x)<8 and z>-85: continue
        pos.append((x,z)); f=1-(d-37)/60; tower(x,z,R.uniform(12,20)+f*18,R.uniform(5,8.5),R.choice([0,math.pi/8,math.pi/4,-a]),R.randrange(3))
    # Verbindungsröhren
    for a,b in (((0,-3.4,-18),(0,-5,-80)),((-29,-6,-104),(-42,-5,-92)),((29,-6,-104),(40,-5,-92)),((14,-5,-134),(28,-1,-143)),((-20,-5,-130),(-52,-4,-150)),((-60,-4,-66),(-80,-3,-40)),((60,-4,-62),(84,-3,-36))): tube(a,b)
    for _ in range(150): a=R.random()*6.3; d=R.uniform(34,75); x,z=d*math.cos(a),-110+d*math.sin(a); lamp(x,z)
    for i in range(16): lamp((-1)**i*4.4,-24-i*3.4)
    n=0
    while n<230:
        x,z=R.uniform(-120,120),R.uniform(-200,70)
        if math.hypot(x,z+110)<36 or (abs(x)<20 and -20<z<18): continue
        rock(x,z,R.uniform(.5,3.4) if R.random()<.85 else R.uniform(4,8)); n+=1
    for _ in range(95):
        cx,cz=R.uniform(-90,90),R.uniform(-150,55)
        if (abs(cx)<21 and -21<cz<19) or math.hypot(cx,cz+110)<36: continue
        for _ in range(16): kelp(cx+R.gauss(0,2),cz+R.gauss(0,2),R.uniform(3,11))
    for s in (-1,1):      # dichter Bewuchs direkt vor den Hallenfenstern
        for _ in range(70): kelp(s*R.uniform(20,30),R.uniform(-18,16),R.uniform(4,12))
        for _ in range(45): coral(s*R.uniform(19,27),R.uniform(-20,16),R.uniform(.5,1.6))
        for _ in range(12): rock(s*R.uniform(21,30),R.uniform(-20,18),R.uniform(1,3))
    for _ in range(70): coral(R.uniform(-14,14),R.uniform(-42,-19),R.uniform(.4,1.3))
    for _ in range(60): kelp((-1)**R.randrange(2)*R.uniform(6,18),R.uniform(-46,-20),R.uniform(2,7))
    # Außenhülle der Empfangsstation: nur im Menü sichtbar
    T[0]=ext; box(0,-5.4,-1,20,5.2,31,STONE); box(-12.8,-5.4,-1,9,9,26,STONE); box(12.8,-5.4,-1,9,9,26,STONE); windows(0,-.2,-1,20,5,31,0,2.6,4.4,1.1,3)
    P=[];N=[];I=[]; m=24
    for i in range(m+1):
        a=math.pi*i/m
        for z in (-16.5,14.5): P.append((10*math.cos(a),4.6+5.6*math.sin(a),z)); N.append((math.cos(a),math.sin(a),0))
    for i in range(m): a=i*2; I+=[a,a+1,a+2,a+1,a+3,a+2]
    T[0].add(P,N,COPPER,I); box(0,-.2,-1,20,4.8,31,PALE)
    for z in np.linspace(-16.5,14.5,8): pipe([(10.1*math.cos(a),4.6+5.7*math.sin(a),z) for a in np.linspace(0,math.pi,26)],.3,BRONZE,6)
    windows(-12.8,-.4,-1,9,4,26,0,2.6,3.6,1.2,1.8); windows(12.8,-.4,-1,9,4,26,0,2.6,3.6,1.2,1.8); lathe(0,2.2,15,[(3,0),(3,.4)],BRONZE,24); pipe([(0,1.6,14.5),(0,1.6,19)],1.7,BRONZE,16)
def write(path):
    bufs=[];views=[];acc=[];meshes=[];nodes=[];off=0
    def put(a,ct,ty,tg,mm=False):
        nonlocal off; b=a.tobytes(); b+=b'\0'*(-len(b)%4); views.append({'buffer':0,'byteOffset':off,'byteLength':len(b),'target':tg}); off+=len(b); bufs.append(b); d={'bufferView':len(views)-1,'componentType':ct,'count':len(a) if a.ndim>1 else a.size,'type':ty}
        if a.dtype in (np.uint8,np.int8): d['normalized']=True
        if mm: d['min']=a.min(0).tolist(); d['max']=a.max(0).tolist()
        acc.append(d); return len(acc)-1
    for nm,b in (('stadt',city),('station_ext',ext)):
        p=np.vstack(b.p).astype(np.float32); n=np.vstack(b.n); n/=np.linalg.norm(n,axis=1,keepdims=True)+1e-9; c=np.clip(np.vstack(b.c),0,1); i=np.concatenate(b.i).astype(np.uint32); n8=np.zeros((len(n),4),np.int8); n8[:,:3]=np.round(n*127)
        print(nm,len(p),'Punkte',len(i)//3,'Dreiecke')
        va=views; ni=put(n.astype(np.float32),5126,'VEC3',34962); pr={'attributes':{'POSITION':put(p,5126,'VEC3',34962,True),'NORMAL':ni,'TEXCOORD_0':put(np.vstack(b.u).astype(np.float32),5126,'VEC2',34962),'COLOR_0':put(np.round(c*255).astype(np.uint8),5121,'VEC4',34962)},'indices':put(i,5125,'SCALAR',34963)}; meshes.append({'primitives':[pr]}); nodes.append({'name':nm,'mesh':len(meshes)-1})
    j=json.dumps({'asset':{'version':'2.0','generator':'Abyssia'},'scene':0,'scenes':[{'nodes':list(range(len(nodes)))}],'nodes':nodes,'meshes':meshes,'accessors':acc,'bufferViews':views,'buffers':[{'byteLength':off}]}).encode(); j+=b' '*(-len(j)%4); B_=b''.join(bufs)
    with open(path,'wb') as f: f.write(struct.pack('<III',0x46546C67,2,28+len(j)+len(B_))+struct.pack('<II',len(j),0x4E4F534A)+j+struct.pack('<II',len(B_),0x4E4942)+B_)
build(); write(os.path.join(ROOT,'public/assets/city/city.glb'))
