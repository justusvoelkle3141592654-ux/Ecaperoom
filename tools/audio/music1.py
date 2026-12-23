"""Musik: Hauptmenü und Empfangshalle. Leitmotiv: drei kurze Töne, Pause, zwei lange (das Lichtsignal)."""
import sys; sys.path.insert(0,'tools/audio'); from synth import *
O='public/assets/audio/music/'; I=ir(3.4)
CH={'Dm9':(38,[57,60,64,65]),'Bbmaj7':(34,[57,62,65,69]),'Gm9':(43,[58,62,65,69]),'A7s':(45,[57,62,64,67]),'A7':(45,[57,61,64,67]),'Fmaj7':(41,[57,60,64,69]),'C6':(36,[55,60,64,69]),'Em7b5':(40,[55,58,62,64]),'Dm':(38,[57,62,65,69]),'D':(38,[57,62,66,69]),'Gmaj7':(43,[59,62,66,71]),'Bm7':(35,[57,62,66,69]),'Em9':(40,[55,59,62,66]),'A13':(45,[55,61,66,69]),'F#m7':(42,[57,61,64,69])}
def motiv(tr,f,at,b,hi,end,v,pan=0): # kurz kurz kurz – lang lang
    for k in range(3): tr.add(f(hi,1.8 if f is not clar else b*.42,v*(.8+.1*k)),at+k*b*.5,pan)
    tr.add(f(end[0],b*1.9,v),at+b*3,pan); tr.add(f(end[1],b*2.8,v*.9),at+b*5,pan)
def empfang():
    b=60/84; bar=3*b; seq=['Dm9','Bbmaj7','Gm9','A7s','Dm9','Fmaj7','Em7b5','A7','Bbmaj7','C6','Fmaj7','Dm','Gm9','Em7b5','A7s','A7']; n=len(seq)*2; L=n*bar; a=Track(L); h=Track(L)
    for i in range(n):
        r,c=CH[seq[i%16]]; t=i*bar
        if i%2==0 or seq[i%16]!=seq[(i-1)%16]:
            for k,m in enumerate(c): a.add(strings(m-12 if k==0 else m,bar*1.02,.34,.25,.9,1.2),t,(k-1.5)*.4)
        a.add(strings(r,bar,.5,.2,.6,.8),t); a.add(glass(c[(i*3)%4]+12,bar*.9,.22),t+b*.1,.5*(-1)**i)
        h.add(pizz(r if r>36 else r+12,.9),t,-.1)
        for q in (1,2): h.add(pizz(c[1]-0,.3),t+q*b,.25); h.add(pizz(c[2],.3),t+q*b,.3)
        ar=[c[0],c[1],c[2],c[3],c[2]+12,c[1]+12]
        for k,m in enumerate(ar): h.add(harp(m+(12 if i%4==3 else 0),2.6,.36*(1-.05*k)),t+k*b/2+rg.normal()*.006,-.45+.15*k)
    motiv(a,celesta,0,b,81,(77,76),.42,.2); motiv(a,celesta,8*bar,b,77,(74,72),.36,-.2); motiv(a,celesta,16*bar,b,81,(86,84),.42,.2); motiv(a,celesta,24*bar,b,82,(79,76),.36,-.2)
    mel=[(0,69,2),(2,74,1),(3,77,2),(5,76,1),(6,74,2),(8,70,1),(9,73,1.5),(10.5,74,.5),(11,76,1),(12,77,2),(14,74,1),(15,72,2),(17,69,1),(18,70,1),(19,72,1),(20,74,1),(21,73,3)]
    for off,o,f in ((8*3,0,'k'),(24*3,0,'s')):
        for q,m,d in mel:
            if f=='k': h.add(clar(m,d*b*.95,.5),(q+off)*b,.15)
            else: h.add(strings(m+12,d*b,.42,.6,.15,.35),(q+off)*b,-.15); h.add(clar(m,d*b*.95,.28),(q+off)*b,.2)
    mp3(norm(wrapverb(a.b,I,.55),.075),O+'empfang_a.mp3',loop=True); mp3(norm(wrapverb(h.b,I,.38),.085),O+'empfang_b.mp3',loop=True); loops({'music/empfang_a.mp3':L,'music/empfang_b.mp3':L}); print('empfang',round(L,1))
def menue():
    b=60/66; bar=4*b; seq=['Dm9','Bbmaj7','Gm9','A7s','D','Bm7','Gmaj7','A13','Dm9','Fmaj7','Bbmaj7','Em7b5','Gm9','D','Em9','A7']; L=16*bar; a=Track(L)
    for i,s in enumerate(seq):
        r,c=CH[s]; t=i*bar
        for k,m in enumerate(c): a.add(strings(m,bar,.36,.3+.15*(i>7),1.2,1.6),t,(k-1.5)*.45)
        a.add(strings(r,bar,.6,.2,.9,1.2),t); a.add(strings(r+12,bar,.3,.2,.9,1.2),t)
        for k in range(8): a.add(harp(c[[0,2,1,3,2,1,3,2][k]]+(12 if k%4==3 else 0),3,.3),t+k*b/2,.5-.13*k)
        a.add(glass(c[3]+12,bar*.8,.2),t+b,(-1)**i*.6)
    for k,(hi,e) in enumerate(((81,(77,76)),(81,(78,74)),(84,(81,79)),(81,(78,76)))): motiv(a,celesta,k*4*bar,b,hi,e,.5,.2*(-1)**k)
    for q,m,d in [(16,78,3),(19,76,1),(20,74,2),(22,71,2),(24,74,3),(27,78,1),(28,76,4),(48,70,3),(51,74,1),(52,78,4),(56,79,2),(58,78,1),(59,76,1),(60,73,4)]: a.add(strings(m,d*b,.5,.65,.35,.7),q*b,-.1); a.add(clar(m-12,d*b,.3),q*b,.15)
    mp3(norm(wrapverb(a.b,I,.5),.095),O+'menue_a.mp3',kb=128,loop=True); loops({'music/menue_a.mp3':L}); print('menue',round(L,1))
{'empfang':empfang,'menue':menue}[sys.argv[1]]()
