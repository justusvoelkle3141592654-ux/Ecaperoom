"""Geräusche und Umgebungsschleifen."""
import sys; sys.path.insert(0,'tools/audio'); from synth import *
R=ir(1.3,.008,6000); H=ir(2.4)
def N(d): return rg.normal(size=int(d*SR))
def ev(y,a=.002,dc=.1): t=np.arange(len(y))/SR; return y*np.minimum(1,t/a)*np.exp(-t/dc)
def modal(fs,d,dc,v=None): t=T(d); return sum((v[i] if v else 1/(1+i*.6))*np.sin(2*np.pi*f*t+i)*np.exp(-t/(dc/(1+i*.35))) for i,f in enumerate(fs))
def mix(d,*l):
    o=np.zeros(int(d*SR))
    for y,at,g in l: i=int(at*SR); k=min(len(y),len(o)-i); o[i:i+k]+=y[:k]*g
    return o
def out(n,x,wet=.18,peak=.8,I=R,tail=.9):
    x=np.array([x,x]) if x.ndim==1 else x; y=verb(x,I,wet,tail); y*=peak/np.abs(y).max(); e=int(.05*SR); y[:,-e:]*=np.linspace(1,0,e); mp3(y,f'public/assets/audio/sfx/{n}.mp3',80)
def step(hi,body,cl,dc=.05): return mix(.35,(ev(fir(N(.12),lo=80,hi=hi),.002,dc),0,1),(modal([body,body*1.7],.2,.03),0,.8),(ev(fir(N(.08),lo=1800,hi=7000),.001,.012),.004,cl),(ev(fir(N(.1),lo=200,hi=hi*.8),.004,.04),.075,.45))
click=lambda f=2400,dc=.012: mix(.12,(modal([f,f*1.51,f*2.3],.1,dc),0,.6),(ev(fir(N(.03),lo=1500),.0005,.004),0,1))
def tone(ms,step_,d=1.8,f=celesta,v=1): return mix(step_*len(ms)+d,*[(f(m,d,v),i*step_,1) for i,m in enumerate(ms)])
def shots():
    out('step_marble',step(2600,150,.8),.25); out('step_wood',mix(.35,(step(1100,120,.2,.06),0,1),(modal([210,338,512],.2,.035),0,.7)),.12); out('step_stone',step(1800,130,.4),.16); out('step_carpet',step(420,95,.02,.06),.08)
    out('click',click()); out('tick',click(3400,.007),.1); out('dial',mix(.4,*[(click(1900+60*k,.008),k*.035,.5+.1*k) for k in range(4)])); out('coin',mix(1.2,(modal([3120,4890,7010,8850],1,.28),0,1),(modal([3340,5120,7400],1,.24),.09,.8)),.12)
    out('take',mix(.6,(ev(fir(N(.25),lo=300,hi=3000),.03,.06),0,.8),(modal([1250,1980],.3,.07),.08,.3))); out('grab',mix(.4,(ev(fir(N(.2),lo=150,hi=1500),.01,.05),0,1),(modal([180,260],.2,.04),.02,.7))); x=fir(N(.5),lo=1500,hi=7500); t=T(.5); out('page',x*(np.exp(-((t-.1)/.05)**2)+.8*np.exp(-((t-.26)/.08)**2))*(1+.6*np.sin(t*190)),.1,.5)
    out('combine',mix(1.4,(click(1600,.02),0,1),(click(2100,.02),.13,1),(tone([76,83],.08,1),.2,.5))); out('deny',mix(.7,(modal([196,294],.3,.09),0,1),(modal([165,247],.35,.12),.14,1)),.15,.55); out('chime',tone([81,86],.16,2.4),.35,I=H); out('solved',tone([69,74,77,81,86],.095,2.6),.4,I=H); out('achieve',tone([74,78,81,86,90],.07,2.2),.35,I=H); out('secret',mix(4,(tone([81,81,81],.2,1.6),0,.8),(tone([77,76],.55,2.4),.85,1)),.5,I=H); out('ping',tone([88],.1,1.1),.25); out('scan',mix(1.2,(glass(86,.2,1),0,1),(glass(93,.2,1),.1,.6)),.4,.5,I=H)
    out('lever',mix(.9,(ev(fir(N(.3),lo=300,hi=2500),.05,.09),0,.5),(modal([420,710,1130,1900],.5,.07),.24,1),(ev(fir(N(.1),hi=900),.001,.03),.24,1.2))); out('unlock',mix(1.2,(click(1300,.02),0,1),(click(1500,.02),.16,1),(modal([240,390,820,1240],.6,.1),.34,1),(ev(fir(N(.1),hi=700),.001,.04),.34,1.2)))
    out('gear',mix(1.1,*[(click(900+rg.integers(300),.015),k*.09,.6+.4*(k%3==0)) for k in range(10)])); t=T(.9); out('valve',mix(1.1,(fir(N(.9),lo=500,hi=2600)*np.sin(np.pi*t/.9)**2*(1+.7*np.sin(2*np.pi*9*t)),0,1),(modal([610,930],.3,.06),.75,1.5)),.2,.6)
    t=T(2.2); out('steam',fir(N(2.2),lo=1800)*np.minimum(1,t/.05)*np.exp(-t/.7),.2,.5); t=T(1.5); w=np.sin(np.pi*np.minimum(1,t/1.5))**2; out('whoosh',fir(N(1.5),lo=200,hi=1400)*w+fir(N(1.5),lo=900,hi=3500)*w**4*.6,.25,.6); out('door',mix(1.2,(modal([92,151,243],.6,.12),.1,1),(click(1100,.02),0,.6)))
    t=T(1.6); cr=np.sin(2*np.pi*np.cumsum(150+60*np.sin(2*np.pi*.9*t)+25*np.sin(2*np.pi*13*t))/SR); out('door_open',mix(1.9,(click(1000,.02),0,1),(fir(np.sign(cr)*.3+N(1.6)*.15,lo=180,hi=900)*np.sin(np.pi*t/1.6)**2,.1,.35)),.2,.5); out('door_close',mix(1.3,(fir(N(.6),lo=150,hi=700)*np.hanning(len(T(.6))),0,.25),(modal([84,137,221,360],.5,.12),.55,1),(click(900,.02),.62,.7)),.25,.6)
    out('clockwork',mix(4.5,*[(modal([780+90*(k%2),1230,2010],.15,.03),.05+k*.25*(1-.008*k),.5+.02*k) for k in range(17)],(strings(50,3.5,.5,.2,2),0,.5)),.3,I=H); t=T(6); out('rumble',fir(N(6),hi=110)*np.minimum(1,t/.6)*np.minimum(1,(6-t)/2)*6+fir(N(6),lo=100,hi=420)*np.sin(np.pi*t/6)**2,.2); t=T(9); out('lift',(sum(np.sin(2*np.pi*np.cumsum(f*(1+.12*np.minimum(1,t/8)))/SR)/(i+1) for i,f in enumerate((82,164,247,330)))*.3+fir(N(9),lo=150,hi=700)*.5)*np.minimum(1,t/1.2)*np.minimum(1,(9-t)/1.5),.3,.5)
    a=Track(14); [a.add(strings(m,9,.6,.45,3+k*.4,3),.2+k*.35,(k-3)*.25) for k,m in enumerate((38,50,57,62,66,69,74,78))]; [a.add(harp(m,4,.5),1+k*.16,-.6+k*.08) for k,m in enumerate((50,54,57,62,66,69,74,78,81,86,90,93,98))]; [a.add(celesta(m,4,.6),3.4+t_,.2) for m,t_ in ((86,0),(86,.35),(86,.7),(90,2.1),(93,3.3))]; out('awaken',a.b,.5,.85,H,2)
def mehr():
    out('glass',mix(.9,(modal([2650,4130,6320],.6,.12),0,1),(modal([1980,3300],.4,.09),.05,.5),(ev(fir(N(.12),lo=2500),.01,.03),0,.25)),.2,.5); out('insert',mix(.6,(ev(fir(N(.2),lo=400,hi=3000),.05,.05),0,.5),(click(1450,.02),.14,1),(modal([520,860],.2,.05),.15,.6)),.15,.65)
    t=T(.7); out('drawer',mix(1.2,(fir(N(.7),lo=180,hi=1100)*np.sin(np.pi*t/.7)**2,0,.6),(modal([150,240,410],.4,.08),.62,1),(click(900,.02),0,.4)),.2,.6); out('ratchet',mix(.7,*[(click(1500+90*(k%2),.01),k*.06,.55+.09*k) for k in range(6)]),.12,.6)
    t=T(1.3); out('stone',mix(1.8,(fir(N(1.3),lo=60,hi=480)*np.sin(np.pi*t/1.3)**.7*(1+.4*np.sin(2*np.pi*11*t)),0,1),(modal([70,112,190],.5,.12),1.2,1.1)),.3,.6); t=T(2.6); out('gate',mix(3.6,(fir(N(2.6),lo=50,hi=380)*np.sin(np.pi*t/2.6)**.6*(1+.3*np.sin(2*np.pi*7*t)),0,.9),(modal([58,93,151,240],.9,.2),2.45,1.4),(click(800,.03),.05,.8)),.35,.7,I=H)
    a=Track(5); [a.add(strings(m,3.2,.6,.35,1.6,1.2),0,(k-1)*.5) for k,m in enumerate((38,50,57))]; a.add(glass(86,2.6,.5),.6,.3); a.add(glass(93,2.2,.35),1.1,-.3); out('power',a.b,.4,.7,H,1.5)
def signal():
    for n,d in (('short',.16),('long',.62)): out(n,mix(d+.5,(clar(74,d,1),0,.6),(glass(86,.05,.6),0,.4),(click(1500,.02),0,.5)),.2,.5)
def amb():
    L=24; n=L*SR; t=np.arange(n)/SR; c=lambda x: x  # Rauschen im Spektrum gefiltert ist von selbst umlaufend
    w=lambda k,p=0: 1+.5*np.sin(2*np.pi*k*t/L+p); s=np.array([fir(N(L),hi=170)*w(2,i)*5+fir(N(L),lo=170,hi=600)*w(3,i+1)*.5 for i in range(2)]); tr=Track(L)
    for _ in range(26):    # Blasen
        at=rg.random()*L; f0=rg.uniform(380,900)
        for k in range(rg.integers(2,7)): q=T(.07); tr.add(np.sin(2*np.pi*np.cumsum(f0*(1+.25*k*.3)+q*3500)/SR)*np.hanning(len(q)),at+k*rg.uniform(.06,.13),rg.uniform(-1,1),rg.uniform(.05,.16))
    for at,f,p in ((5,176,-.6),(15.5,132,.6)):   # ferner Walgesang
        q=T(4.2); y=np.sin(2*np.pi*np.cumsum(f*(1+.35*np.sin(np.pi*q/4.2)**2+.05*np.sin(2*np.pi*.8*q)))/SR); tr.add((y+.3*y**3)*np.sin(np.pi*q/4.2)**2,at,p,.2)
    b=norm(s*.16+wrapverb(tr.b,H,1.0),.05); mp3(b,'public/assets/audio/amb/sea.mp3',80,True)
    m=fir(N(8),hi=220)*2+.35*np.sin(2*np.pi*50*np.arange(8*SR)/SR)+.2*np.sin(2*np.pi*100*np.arange(8*SR)/SR); tr=Track(8); [tr.add(ev(fir(N(.35),lo=250,hi=1800),.05,.1),k*1.0,0,.35) for k in range(8)]; [tr.add(modal([140,230],.3,.05),k*1.0+.5,0,.6) for k in range(8)]; mp3(norm((m*.3+tr.b[0])[None],.06),'public/assets/audio/amb/machine.mp3',64,True)
    tr=Track(8); [tr.add(modal([1900 if k%2 else 1500,2950,4300],.12,.018),k*.5,0,.5) for k in range(16)]; [tr.add(modal([420,640],.12,.02),k*.5,0,.4) for k in range(16)]; mp3(norm(tr.b[:1],.03),'public/assets/audio/amb/clock.mp3',64,True); loops({'amb/sea.mp3':L,'amb/machine.mp3':8,'amb/clock.mp3':8})
{'mehr':mehr,'signal':signal,'shots':shots,'amb':amb}[sys.argv[1]]()
