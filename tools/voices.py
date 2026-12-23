"""Zerlegt lange Sprachaufnahmen an den Pausen in einzelne Zeilen (dynamische Zuordnung nach Textlänge) und schreibt MP3.
Aufruf: python tools/voices.py LEVEL  –  erwartet .cache/voice/<name>.wav und die Zeilen aus tools/voice-lines.ts"""
import sys, json, subprocess, wave, numpy as np, os, math
NR=int(sys.argv[1])
L=json.loads(subprocess.run(['npx','tsx','tools/voice-lines.ts',str(NR)],capture_output=True,text=True).stdout); ALLE={i:t for v in L.values() for i,t in v}
# Auftragsliste .cache/voice/jobs<N>.json: [[wav-datei, [ids oder "präfix*"], klang], …]
def ids(l):
    r=[]
    for x in l: r+=[k for k in ALLE if k.startswith(x[:-1])] if x.endswith('*') else [x]
    return r
JOBS=[(n,[(i,ALLE[i]) for i in ids(l)],fx) for n,l,fx in json.load(open(f'.cache/voice/jobs{NR}.json'))]
out='public/assets/audio/voice'; os.makedirs(out,exist_ok=True)
FX={'':'highpass=f=70','hoch':'asetrate=24000*1.09,aresample=24000,atempo=0.94,highpass=f=90','walze':'highpass=f=260,lowpass=f=3600,acompressor=threshold=0.1:ratio=5,volume=1.2'}
for name,lines,fx in JOBS:
    w=wave.open(f'.cache/voice/{name}.wav'); sr=w.getframerate(); a=np.frombuffer(w.readframes(1<<30),np.int16).astype(float)/32768; assert w.getnchannels()==1
    f=int(sr*.01); e=np.sqrt((a[:len(a)//f*f].reshape(-1,f)**2).mean(1)); q=e<max(.004,np.percentile(e,95)*.03); gaps=[];i=0
    while i<len(q):
        if q[i]:
            j=i
            while j<len(q) and q[j]: j+=1
            if j-i>=22: gaps.append((i,j))
            i=j
        else: i+=1
    s0=gaps[0][1] if gaps and gaps[0][0]==0 else 0; e0=gaps[-1][0] if gaps and gaps[-1][1]>=len(q)-1 else len(q); g=[x for x in gaps if x[0]>s0 and x[1]<e0]; n=len(lines); ch=np.array([len(t) for _,t in lines],float); rate=(e0-s0)/ch.sum()
    INF=1e18; best=[{} for _ in range(n)]; best[0]={-1:(0,None)}   # Schnitt k = Lücke k; Kosten: Längenabweichung minus Bonus für lange Pausen
    def cost(a_,b_,k): return ((b_-a_)-ch[k]*rate)**2/(ch[k]*rate)/8
    P=[(s0,s0)]+g; dp=[[INF]*len(P) for _ in range(n+1)]; pr=[[0]*len(P) for _ in range(n+1)]; dp[0][0]=0
    for k in range(1,n):
        for j in range(1,len(P)):
            for i in range(j):
                if dp[k-1][i]<INF:
                    c=dp[k-1][i]+cost(P[i][1],P[j][0],k-1)-min(120,P[j][1]-P[j][0])*.35
                    if c<dp[k][j]: dp[k][j]=c; pr[k][j]=i
    fin=min(range(len(P)),key=lambda j:dp[n-1][j]+cost(P[j][1],e0,n-1)); cut=[fin]
    for k in range(n-1,0,-1): cut.append(pr[k][cut[-1]])
    cut=cut[::-1]; seg=[(P[cut[k]][1],P[cut[k+1]][0] if k+1<n else e0) for k in range(n)]
    for (id_,t),(x,y) in zip(lines,seg):
        x=max(0,x-6); y=min(len(q),y+14); b=a[x*f:y*f].copy(); r=int(sr*.02); b[:r]*=np.linspace(0,1,r); b[-r:]*=np.linspace(1,0,r); b*=min(1/ (np.abs(b).max()+1e-9)*.9, .11/(np.sqrt((b**2).mean())+1e-9))
        fl=FX['walze'] if id_.startswith(('doc_ton','doc_walze')) else FX[fx if fx in FX else '']
        subprocess.run(['ffmpeg','-loglevel','error','-y','-f','s16le','-ar',str(sr),'-ac','1','-i','-','-af',fl,'-b:a','64k',f'{out}/{id_}.mp3'],input=(b*32767).astype(np.int16).tobytes(),check=True)
        print(f'{id_:22s} {(y-x)/100:6.2f}s  {len(t)/((y-x)/100):5.1f} Zeichen/s')
