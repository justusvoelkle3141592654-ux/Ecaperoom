"""Musik der Level 2 bis 5 und Einzeltöne der Instrumente. Aufruf: python tools/audio/music2.py garten|konzert|sterne|herz|finale|toene|amb"""
import sys; sys.path.insert(0,'tools/audio'); from synth import *
O='public/assets/audio/'; I=ir(3.6)
def ch(r,*o): return (r,[r+x for x in o])
def motiv(tr,f,at,b,hi,e,v,pan=0,kurz=1.6):
    for k in range(3): tr.add(f(hi,kurz,v*(.8+.1*k)),at+k*b*.5,pan)
    tr.add(f(e[0],b*1.9,v),at+b*3,pan); tr.add(f(e[1],b*2.8,v*.9),at+b*5,pan)
def out(n,a,h,L,wa=.55,wh=.4,ra=.072,rh=.085):
    mp3(norm(wrapverb(a.b,I,wa),ra),O+f'music/{n}_a.mp3',loop=True); mp3(norm(wrapverb(h.b,I,wh),rh),O+f'music/{n}_b.mp3',loop=True); loops({f'music/{n}_a.mp3':L,f'music/{n}_b.mp3':L}); print(n,round(L,1))
def orgel(m,d,v=1): t=T(d+.5); f=hz(m); y=sum(np.sin(2*np.pi*f*k*t+.7*k)*g for k,g in ((1,1),(2,.55),(3,.28),(4,.2),(6,.1),(8,.07))); e=np.minimum(1,t/.12)*np.minimum(1,(d+.5-t)/.5); return y*e*v*.24*(1+.05*np.sin(2*np.pi*5.2*t))
def horn(m,d,v=1): t=T(d+.35); f=hz(m); y=sum(np.sin(2*np.pi*f*k*t+.4*k)*np.exp(-k*.42) for k in range(1,9)); e=np.minimum(1,t/.09)*np.minimum(1,(d+.35-t)/.35); return y*e*v*.42
def floete(m,d,v=1): t=T(d+.3); f=hz(m)*(1+.004*np.sin(2*np.pi*5*t)*np.minimum(1,t/.5)); p=2*np.pi*np.cumsum(f)/SR; y=np.sin(p)+.22*np.sin(2*p)+.05*np.sin(3*p)+.02*fir(rg.normal(size=len(t)),lo=1200,hi=5000)*3; return y*v*.4*np.minimum(1,t/.09)*np.minimum(1,(d+.3-t)/.3)
def garten():   # F-Lydisch, 6/8, hell und wachsend
    b=60/63; bar=2*b; seq=[ch(41,12,16,19,23),ch(43,9,14,17,21),ch(45,12,15,19,22),ch(41,12,16,21,23),ch(38,12,15,19,24),ch(43,9,12,17,21),ch(36,12,16,19,26),ch(48-12,12,17,19,24)]; n=32; L=n*bar; a=Track(L); h=Track(L)
    for i in range(n):
        r,c=seq[(i//2 if i<16 else i)%8]; t=i*bar
        for k,m in enumerate(c): a.add(strings(m,bar*1.05,.26,.3,.8,1.2),t,(k-1.5)*.4)
        a.add(strings(r,bar,.4,.2,.5,.8),t); 
        for k in range(6): a.add(harp(c[[0,1,2,3,2,1][k]]+(12 if (i+k)%5==0 else 0),2.8,.3-.02*k),t+k*b/3+rg.normal()*.008,-.5+.18*k)
        h.add(pizz(r if r>40 else r+12,.7),t,-.1); [h.add(pizz(c[1+(k%3)]+12,.24),t+k*b/3,.3) for k in (2,3,5)]
        if i%2: h.add(celesta(c[(i*3)%4]+24,2.2,.16),t+b*1.33,.5)
    motiv(a,celesta,0,b,84,(79,81),.36,.2); motiv(a,celesta,16*bar,b,81,(76,77),.34,-.2)
    mel=[(0,72,2),(2,76,1),(3,77,1),(4,79,3),(7,77,1),(8,76,2),(10,74,1),(11,72,1),(12,71,2),(14,74,2),(16,76,2),(18,79,1),(19,81,1),(20,83,3),(23,81,1),(24,79,2),(26,76,2),(28,74,2),(30,72,2)]
    for off,f,g in ((0,floete,.42),(32,floete,.46)):
        for q,m,d in mel: h.add(f(m,d*b*.94,g),(q+off)*b,.12); off and h.add(strings(m-12,d*b,.3,.5,.2,.4),(q+off)*b,-.2)
    out('garten',a,h,L)
def konzert():  # g-Moll, langsamer Walzer
    b=60/76; bar=3*b; seq=[ch(43,12,15,19,22),ch(39,12,16,19,24),ch(36,12,15,19,24),ch(38,12,16,18,21),ch(43,12,15,19,22),ch(41,12,16,19,21),ch(46-12,12,16,19,24),ch(38,12,16,19,22),ch(39,12,16,19,23),ch(41,9,12,16,21),ch(34,12,16,19,26),ch(43,7,12,15,22),ch(36,12,15,19,22),ch(45,3,6,10,15),ch(38,12,17,19,24),ch(38,12,16,18,24)]; n=32; L=n*bar; a=Track(L); h=Track(L)
    for i in range(n):
        r,c=seq[i%16]; t=i*bar
        for k,m in enumerate(c): a.add(strings(m,bar*1.03,.34,.3,.7,1.1),t,(k-1.5)*.45)
        a.add(strings(r,bar,.55,.25,.5,.8),t); a.add(glass(c[(i*2)%4]+12,bar,.2),t+b,.6*(-1)**i); h.add(orgel(r-0,bar*.95,.4),t); 
        for q in (1,2): [h.add(pizz(m,.3),t+q*b,.2) for m in c[1:3]]
        [h.add(harp(c[k%4]+12*(k//4),2.4,.26),t+k*b/2,-.5+.15*k) for k in range(6)]
    motiv(a,celesta,0,b,82,(79,78),.4,.2); motiv(a,celesta,16*bar,b,82,(86,84),.4,-.2)
    mel=[(0,74,2),(2,75,1),(3,74,1.5),(4.5,72,.5),(5,70,1),(6,72,2),(8,75,1),(9,74,3),(12,70,2),(14,74,1),(15,77,2),(17,75,1),(18,74,1.5),(19.5,72,.5),(20,70,1),(21,69,3),(24,67,1),(25,70,1),(26,74,1),(27,72,2),(29,69,1),(30,70,2),(32,74,1),(33,79,3),(36,77,1.5),(37.5,75,.5),(38,72,1),(39,75,2),(41,72,1),(42,70,2),(44,69,1),(45,66,3)]
    for off,f,g in ((0,lambda m,d,v:strings(m,d,v,.65,.12,.35),.62),(48,lambda m,d,v:strings(m,d,v,.7,.12,.35),.6)):
        for q,m,d in mel: h.add(f(m,d*b,g),(q+off)*b,-.12); off and h.add(horn(m-12,d*b*.95,.34),(q+off)*b,.3)
    out('konzert',a,h,L)
def sterne():   # schwebend, 5/4, wenig Grundton
    b=60/70; bar=5*b; seq=[ch(40,12,18,23,26),ch(36,16,23,26,30),ch(45,7,14,18,23),ch(47-12,14,19,23,26),ch(42,10,15,19,24),ch(38,16,20,25,28),ch(40,11,16,18,23),ch(47-12,12,18,21,28)]; n=16; L=n*bar; a=Track(L); h=Track(L)
    for i in range(n):
        r,c=seq[i%8]; t=i*bar
        for k,m in enumerate(c): a.add(glass(m+12,bar*.95,.24),t+k*.12,(k-1.5)*.55); a.add(strings(m,bar*1.05,.2,.2,1.6,1.8),t,(1.5-k)*.4)
        a.add(strings(r,bar,.45,.15,1.2,1.4),t)
        for k in range(5): a.add(celesta(c[(k*3+i)%4]+12*(1+(k%2)),3,.2),t+k*b+rg.normal()*.01,.7*np.sin(i*2+k))
        for k in range(10): h.add(harp(c[[0,2,1,3,2,0,1,3,2,1][k]]+(12 if k in (3,7) else 0),2.6,.3),t+k*b/2,-.6+.13*k)
        h.add(pizz(r if r>38 else r+12,.7),t); h.add(pizz(c[0],.35),t+3*b,.2)
    motiv(a,celesta,0,b,88,(83,85),.36,.3); motiv(a,celesta,8*bar,b,88,(90,87),.36,-.3)
    mel=[(0,76,3),(3,78,2),(5,83,4),(9,81,1),(10,78,3),(13,76,2),(15,74,5),(20,73,3),(23,76,2),(25,81,4),(29,80,1),(30,78,3),(33,74,2),(35,75,5)]
    for off in (0,40):
        for q,m,d in mel: h.add(clar(m-12,d*b*.96,.42),(q+off)*b,.15); off and h.add(strings(m,d*b,.36,.55,.4,.7),(q+off)*b,-.2)
    out('sterne',a,h,L,.65,.5)
def herz(n='herz'):     # Choral: alle Themen kehren wieder
    b=60/(58 if n=='herz' else 76); bar=4*b; seq=[ch(38,12,15,19,24),ch(34,12,16,19,23),ch(41,12,16,19,24),ch(36,12,16,19,26),ch(43,7,12,15,22),ch(38,12,15,19,24),ch(40,3,10,15,18),ch(45,7,12,16,19),ch(34,12,16,19,28),ch(36,12,16,19,24),ch(45,3,7,12,15),ch(38,12,15,22,24),ch(43,7,12,15,21),ch(36,12,16,22,26),ch(41,7,12,16,19),ch(38,12,16,19,24)]; N_=16; L=N_*bar; a=Track(L); h=Track(L)
    for i in range(N_):
        r,c=seq[i]; t=i*bar
        for k,m in enumerate(c): a.add(strings(m,bar*1.04,.42,.35,.9,1.3),t,(k-1.5)*.45); h.add(orgel(m,bar*.97,.16),t,(1.5-k)*.3)
        a.add(strings(r,bar,.6,.25,.7,1),t); a.add(strings(r-0+12,bar,.3,.25,.7,1),t); a.add(glass(c[3]+12,bar*.9,.2),t+b,(-1)**i*.6)
        for k in range(8): h.add(harp(c[[0,1,2,3,2,3,1,2][k]]+12*(k in (3,5)),2.8,.32),t+k*b/2,-.5+.14*k)
        if n=='finale': [h.add(pizz(r if r>38 else r+12,.7),t+q*b) for q in (0,2)]; [h.add(pizz(c[1]+12,.25),t+(q+.5)*b,.3) for q in range(4)]
    motiv(a,celesta,0,b,86,(81,84),.44,.2); motiv(a,celesta,8*bar,b,82,(81,77),.42,-.2); motiv(h,horn,4*bar,b,70,(74,72),.4,.3,b*.4); motiv(h,horn,12*bar,b,74,(77,78),.42,.3,b*.4)
    mel=[(0,69,3),(3,72,1),(4,74,3),(7,70,1),(8,72,2),(10,77,2),(12,76,4),(16,74,2),(18,79,2),(20,77,3),(23,74,1),(24,76,2),(26,73,2),(28,76,4),(32,78,3),(35,74,1),(36,79,2),(38,76,2),(40,72,2),(42,76,2),(44,74,4),(48,79,3),(51,81,1),(52,82,2),(54,79,2),(56,81,2),(58,77,2),(60,78,4)]
    for q,m,d in mel: h.add(strings(m,d*b,.62,.7,.2,.5),q*b,-.1); h.add(floete(m+12,d*b*.96,.16),q*b,.2); n=='finale' and h.add(horn(m-12,d*b*.9,.3),q*b,.35)
    out(n,a,h,L,.55,.45,.08,.09)
def modal(fs,d,dc): t=T(d); return sum(1/(1+i*.6)*np.sin(2*np.pi*f*t+i)*np.exp(-t/(dc/(1+i*.35))) for i,f in enumerate(fs))
def toene():
    J=ir(1.8)
    for n,y in (('ton_glas',glass(72,1.6,1.3)),('ton_orgel',orgel(60,1.2,1.2)),('ton_spiel',celesta(72,2.2,1)),('ton_harfe',harp(60,2.6,1)),('ton_streich',strings(60,1.3,1,.6,.1,.4)),('ton_klar',clar(60,1.1,1)),('ton_horn',horn(55,1.1,1)),('ton_floete',floete(72,1.1,1)),('ton_pauke',modal([92,148,196,240],.9,.28)*1.2)):
        t=Track(len(y)/SR+.3); t.add(y,0); mp3(norm(verb(t.b,J,.25,.9),None,.8),O+f'sfx/{n}.mp3',96)
def rauschen(L): return rg.normal(size=int(L*SR))
def amb():
    L=20; n=int(L*SR); t=np.arange(n)/SR
    tr=Track(L); s=np.array([fir(rauschen(L),lo=500,hi=3000)*(1+.6*np.sin(2*np.pi*t*2/L+k))*.02 for k in (0,2)])      # Blätterrauschen und Tropfen
    for _ in range(46): f=rg.uniform(900,2400); q=T(.09); tr.add(np.sin(2*np.pi*(f*q+f*2.4*q*q))*np.exp(-q*38),rg.random()*L,rg.uniform(-1,1),rg.uniform(.04,.13))
    for _ in range(9):
        at=rg.random()*L; f=rg.uniform(2100,3300); pan=rg.uniform(-1,1)
        for k in range(rg.integers(2,5)): q=T(.11); tr.add(np.sin(2*np.pi*np.cumsum(f*(1+.12*np.sin(np.pi*q/.11)))/SR)*np.hanning(len(q)),at+k*.17,pan,.05)
    mp3(norm(s+wrapverb(tr.b,ir(1.6),.5),.028),O+'amb/garten.mp3',80,True)
    L=10; n=int(L*SR); w=fir(rauschen(L),lo=120,hi=5200)*.4+fir(rauschen(L),lo=60,hi=500)*1.2; mp3(norm(w[None],.07),O+'amb/wasserfall.mp3',80,True)
    L=16; n=int(L*SR); t=np.arange(n)/SR; tr=Track(L); [tr.add(glass(m,6,.5),k*2.0,(-1)**k*.6) for k,m in enumerate((62,69,74,67,76,69,71,64))]; mp3(norm(np.array([fir(rauschen(L),lo=80,hi=420)*.25]*2)+wrapverb(tr.b,I,.7),.03),O+'amb/saal.mp3',80,True)
    tr=Track(L); [tr.add(celesta(m,2.5,.3),1.1+k*2.7,np.sin(k*2.1)) for k,m in enumerate((95,90,97,88,93,100))]; mp3(norm(np.array([fir(rauschen(L),lo=300,hi=1200)*(.2+.1*np.sin(2*np.pi*t/L+k)) for k in (0,1.6)])+wrapverb(tr.b,I,.8),.026),O+'amb/kuppel.mp3',80,True)
    puls=sum(np.exp(-((t%4-c)/.16)**2)*g for c,g in ((.5,1),(1.0,.6))); y=(np.sin(2*np.pi*55*t)+.5*np.sin(2*np.pi*82.5*t)+.25*np.sin(2*np.pi*110*t))*(.35+.65*puls); mp3(norm(np.array([y+fir(rauschen(L),hi=300)*1.2]*2),.05),O+'amb/kern.mp3',80,True)
    loops({'amb/garten.mp3':20,'amb/wasserfall.mp3':10,'amb/saal.mp3':16,'amb/kuppel.mp3':16,'amb/kern.mp3':16})
    J=ir(2.4); tr=Track(3.4); [tr.add(harp(m,2.4,.5),k*.09,-.5+k*.08) for k,m in enumerate((60,64,67,71,72,76,79,83,84,88))]; [tr.add(celesta(m,2,.25),.9+k*.12,.4) for k,m in enumerate((84,88,91))]; mp3(norm(verb(tr.b,J,.4,1.2),None,.8),O+'sfx/garten_auf.mp3',96)
def wal():
    '''Walgesang: weiche, gleitende Töne mit langem Nachhall.'''
    tr=Track(9.5)
    for at,d,f0,f1,g in ((0,1.0,170,330,.8),(1.35,.9,190,340,.75),(2.6,1.0,180,300,.8),(4.3,1.9,330,150,1),(6.5,2.1,300,118,1)):
        q=T(d); u=q/d; f=f0*(f1/f0)**(u**1.4)*(1+.012*np.sin(2*np.pi*5.2*q)); ph=2*np.pi*np.cumsum(f)/SR; y=(np.sin(ph)+.45*np.sin(2*ph+.4)+.22*np.sin(3*ph)+.1*np.sin(4.01*ph))*np.sin(np.pi*np.minimum(1,u))**.7; tr.add(y,at,0,g*.5)
    mp3(norm(verb(tr.b,ir(4.5),.65,3),None,.8),O+'sfx/wal.mp3',96)
{'wal':wal,'garten':garten,'konzert':konzert,'sterne':sterne,'herz':herz,'finale':lambda:herz('finale'),'toene':toene,'amb':amb}[sys.argv[1]]()
