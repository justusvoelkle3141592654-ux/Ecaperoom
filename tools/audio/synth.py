"""Klangbausteine: gestrichen, gezupft, angeschlagen, geblasen; dazu Raumhall. Alles rein rechnerisch erzeugt."""
import numpy as np, subprocess, os, json
SR=44100; rg=np.random.default_rng(1927)
def T(d): return np.arange(int(d*SR))/SR
def hz(m): return 440*2**((m-69)/12)
def fir(x,lo=None,hi=None):            # Frequenzfilter im Spektrum, weiche Flanken
    n=len(x); X=np.fft.rfft(x); f=np.fft.rfftfreq(n,1/SR); g=np.ones_like(f)
    if hi: g/=np.sqrt(1+(f/hi)**6)
    if lo: g*=1/np.sqrt(1+(lo/np.maximum(f,1e-3))**6)
    return np.fft.irfft(X*g,n)
def celesta(m,d=3.2,v=1):
    t=T(d); f=hz(m); y=np.zeros_like(t)
    for k,a,dc in ((1,1,1.5),(2.0,.12,1.1),(4.02,.33,.5),(6.8,.06,.16),(9.4,.03,.08)): y+=a*np.sin(2*np.pi*f*k*t)*np.exp(-t/dc*(f/500)**.45)
    y+=.05*rg.normal(size=len(t))*np.exp(-t/.004); return y*v*.5*np.minimum(1,t/.002)*np.minimum(1,(d-t)/.1)
def harp(m,d=3.5,v=1):                  # Saite nach Karplus und Strong, blockweise berechnet
    f=hz(m); P=SR/f; N=int(P); n=int(d*SR); b=fir(rg.uniform(-1,1,N*4),hi=min(9000,f*9))[:N]; b-=b.mean(); out=np.zeros(n+N); out[:N]=b; rho=.5**(1/(f*(.9 if m>60 else 1.7)))
    i=N
    while i<n: j=min(n,i+N-1); a=out[i-N:j-N]; c=np.concatenate([[out[i-N-1] if i>N else 0],a[:-1]]); out[i:j]=rho*(.62*a+.38*c); i=j
    t=T(d); return out[:n]/(np.abs(out[:n]).max()+1e-9)*v*.6*np.minimum(1,(d-t)/.25)
def strings(m,d,v=1,bright=.5,att=.5,rel=.9):
    t=T(d+rel); f=hz(m); y=np.zeros_like(t)
    for k in range(7):
        det=(k-3)*.0011+rg.normal()*.0004; vib=.0022*np.sin(2*np.pi*(4.7+rg.random()*1.1)*t+rg.random()*6)*np.minimum(1,t/1.2); ph=2*np.pi*np.cumsum(f*(1+det+vib))/SR+rg.random()*6; H=min(26,int(9000/f))
        for h in range(1,H+1): y+=np.sin(ph*h)/h**(1.95-bright*.75)/7
    y+=fir(rg.normal(size=len(t)),lo=1500,hi=5000)*.012; e=np.minimum(1,t/att)**1.5*np.minimum(1,np.maximum(0,(d+rel-t))/rel)**1.3; return y*e*v*.33
def pizz(m,v=1): t=T(1.1); f=hz(m); y=sum(np.sin(2*np.pi*f*k*t+.3*k)/k**1.5*np.exp(-t*(3.2+k*1.9)) for k in range(1,9)); return y*v*.5*np.minimum(1,t/.004)
def clar(m,d,v=1): 
    t=T(d+.2); f=hz(m); ph=2*np.pi*np.cumsum(f*(1+.0025*np.sin(2*np.pi*4.9*t)*np.minimum(1,t/.8)))/SR; y=sum(np.sin(ph*h)*a for h,a in ((1,1),(2,.05),(3,.42),(4,.05),(5,.2),(6,.04),(7,.1),(9,.05)))+fir(rg.normal(size=len(t)),lo=800,hi=4000)*.03; return y*v*.3*np.minimum(1,t/.07)*np.minimum(1,(d+.2-t)/.2)*(1+.07*np.sin(2*np.pi*.4*t))
def glass(m,d,v=1): t=T(d+1.4); f=hz(m); y=np.sin(2*np.pi*f*t+.5*np.sin(2*np.pi*.23*t))+.22*np.sin(2*np.pi*f*2.003*t)+.05*np.sin(2*np.pi*f*3.01*t); return y*v*.35*np.minimum(1,t/1.0)**1.4*np.minimum(1,(d+1.4-t)/1.4)*(1+.16*np.sin(2*np.pi*(3+m%3*.4)*t))
def ir(sec=2.6,pre=.018,hi=5200): 
    n=int(sec*SR); t=np.arange(n)/SR; o=[]
    for _ in range(2): x=rg.normal(size=n)*np.exp(-t*6.9/sec); a=fir(x,lo=120,hi=hi); b=fir(x,lo=120,hi=1500); w=np.minimum(1,t/(sec*.5)); y=a*(1-w)+b*w; y[:int(pre*SR)]=0; o.append(y/np.sqrt((y**2).sum()))
    return np.array(o)
def wrapverb(x,I,wet):                  # Hall mit umlaufendem Ende: nahtlose Schleife
    n=x.shape[1]; k=np.zeros((2,n)); m=min(n,I.shape[1]); k[:,:m]=I[:,:m]; return x*(1-wet*.35)+np.fft.irfft(np.fft.rfft(x)*np.fft.rfft(k),n)*wet
def verb(x,I,wet,tail=1.5): n=x.shape[1]+int(tail*SR); y=np.zeros((2,n)); y[:,:x.shape[1]]=x; return wrapverb(y,I,wet)
class Track:
    def __init__(s,sec): s.n=int(round(sec*SR)); s.b=np.zeros((2,s.n))
    def add(s,y,at,pan=0,g=1): i=(int(at*SR)+np.arange(len(y)))%s.n; l,r=np.cos((pan+1)*np.pi/4),np.sin((pan+1)*np.pi/4); np.add.at(s.b[0],i,y*l*g*1.2); np.add.at(s.b[1],i,y*r*g*1.2)
def norm(x,rms=None,peak=.89): 
    if rms: x=x*(rms/np.sqrt((x**2).mean()))
    p=np.abs(x).max(); return np.tanh(x/peak*.9)/np.tanh(.9)*peak if p>peak else x
def mp3(x,path,kb=112,loop=False):      # Schleifen erhalten 0,25 s Vor- und Nachlauf; das Spiel schneidet sample-genau
    x=np.atleast_2d(x)
    if loop: q=int(.25*SR); x=np.concatenate([x[:,-q:],x,x[:,:q]],1)
    os.makedirs(os.path.dirname(path),exist_ok=True); subprocess.run(['ffmpeg','-loglevel','error','-y','-f','f32le','-ar',str(SR),'-ac',str(len(x)),'-i','-','-b:a',f'{kb}k',path],input=x.T.astype(np.float32).tobytes(),check=True)
LO='public/assets/audio/loops.json'
def loops(d): j=json.load(open(LO)) if os.path.exists(LO) else {}; j.update(d); json.dump(j,open(LO,'w'))
