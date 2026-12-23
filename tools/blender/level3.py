"""Level 3 – Das Konzert der Tiefsee: Foyer, Hufeisensaal mit acht Logen, Bühne, Wasserorgel, Künstlergarderobe."""
import sys, os
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from kit import *
import lib
S1 = lambda a: math.sin(math.radians(a)); C1 = lambda a: math.cos(math.radians(a))
MY = 1.5; R0 = 11.5; RP = 9.7; T1, T2, DE = 3.4, 6.3, 9.6; XW = 9.75; BY = 6.9; GOLD = (1, .72, .40)
@contextmanager
def orts(th, r, z=0):
    """Punkt auf dem Bogen um die Saalmitte; lokal -Y zeigt zur Mitte."""
    with at(S1(th)*r, MY+C1(th)*r, z, rz=-th): yield
def arc(r, a0, a1, n=12): return [(S1(a0+(a1-a0)*k/n)*r, MY+C1(a0+(a1-a0)*k/n)*r) for k in range(n+1)]
def sektor(r0, r1, a0, a1, z, d, mat, n=12): plate(arc(r0, a0, a1, n)+arc(r1, a1, a0, n), (), d, mat, 'xy', y=z)
def bogenprofil(prof, mat, a0=122, a1=238, n=48): lathe(prof, 0, MY, 0, mat, n, 'z', 90-a1, 90-a0)
def falten(w, h, n=8, amp=.06, mat='velvet', raff=0, saum=.0, mm=6):
    """Faltenvorhang; oben bei z=0, hängt nach unten; raff zieht ihn auf mittlerer Höhe zusammen (-1 links, 1 rechts)."""
    for seite in (0, 1):
        bm = bmesh.new(); N = n*mm; Mz = 10 if raff else 2; V = []
        for j in range(Mz+1):
            t = j/Mz; k = 1-abs(raff)*.72*math.sin(pi*min(1, t/1.25))**1.5 if raff else 1; row = []
            for i in range(N+1):
                s = i/N; x = (s-.5)*w; x = x*k+(raff and (1 if raff > 0 else -1)*w*.5*(1-k)); y = amp*math.sin(s*n*2*pi)*(1 if not raff else .7+.3*k)+.35*amp*math.sin(s*n*2*pi*.5+1); row.append(bm.verts.new((x, y+(.004 if seite else 0), -h*t)))
            V.append(row)
        for a, b in zip(V, V[1:]):
            for i in range(N):
                f = (a[i], b[i], b[i+1], a[i+1]) if not seite else (a[i+1], b[i+1], b[i], a[i]); bm.faces.new(f).smooth = True
        commit(bm, mat)
    if saum: box(w, amp*2.2, .06, 0, 0, -h, 'gold', .01) if not raff else None
def schabracke(w, h=.7, n=5, mat='velvet'):
    """Volant mit Goldborte."""
    for k in range(n):
        x0 = -w/2+w*k/n; q = w/n; P = [(x0+q*t/8, -h*(.55+.45*math.sin(pi*t/8))) for t in range(9)]
        plate([(x0+q, 0), (x0, 0)]+P, (), .05, mat, 'xz', y=-.03); tube([(x, -.045, z) for x, z in P], .018, 'gold', 6)
        if k: lathe([(0, -.2), (.03, -.17), (.022, -.06), (.04, -.03), (0, 0)], x0, -.05, -h*.55, 'gold', 10)
def saeule(x, y, z, h, r=.17, mat='marble'):
    lathe([(r*1.7, 0), (r*1.7, .08), (r*1.35, .12), (r*1.45, .18), (r*1.05, .24), (r*.98, h*.5), (r*.88, h-.34), (r*1.1, h-.3)], x, y, z, mat, 24)
    lathe([(r*.95, h-.32), (r*1.1, h-.26), (r*1.5, h-.12), (r*1.75, h-.06), (r*1.75, h)], x, y, z, 'gold', 24)
    for k in range(8): a = k*45; blade(.2, .1, 70, 88, x+r*.95*C1(a), y+r*.95*S1(a), z+h-.32, a-90, 'gold', 4)
def ornament(w, h, mat='gold'):
    """Jugendstil-Ranke als Relief (Mitte im Ursprung, Vorderseite -Y)."""
    for sg in (-1, 1):
        tube([(sg*w*.5*t, 0, h*.32*math.sin(t*pi*1.6)) for t in [k/12 for k in range(13)]], .014, mat, 6)
        for t in (.3, .55, .8): 
            with at(sg*w*.5*t, 0, h*.32*math.sin(t*pi*1.6), ry=sg*(40+t*60)): blade(h*.42, h*.2, 20, 88, 0, 0, 0, 0, mat, 4)
    lathe([(0, -.03), (h*.12, -.022), (h*.2, 0)], 0, 0, 0, mat, 20, 'y'); ring(h*.26, .012, 0, 0, 0, mat, 24, 6)
def tafelfeld(w, h, mat='damast', z=0, x=0):
    """Wandfeld mit Goldleiste, Unterkante z."""
    box(w, .03, h, x, -.015, z, mat, 0, 1); plate(rect(x-w/2-.04, z-.04, x+w/2+.04, z+h+.04), [rect(x-w/2+.02, z+.02, x+w/2-.02, z+h-.02)], .04, 'gold', y=-.045)
def huelle():
    with group('LM', 'boden'):
        P = arc(R0+.2, 122, 238, 24)
        plate([(-XW, MY-6.0)]+[(-XW, 3.3), (XW, 3.3), (XW, MY-6.0)]+P[:], (), .1, 'parkett', 'xy') if False else plate([(XW, 3.3)]+P+[(-XW, 3.3)], (), .1, 'parkett', 'xy')
        box(1.5, 10.6, .012, 0, -4.4, 0, 'velvet', .004); [box(.05, 10.6, .016, sx*.7, -4.4, 0, 'gold', 0) for sx in (-1, 1)]
        box(9.2, 4.6, .1, 0, -12.51, -.1, 'marmorfliesen', 0); box(2.72, .86, .1, 0, -9.95, -.092, 'marble', .004)
        plate(rect(-8.4, 3.2, 8.4, 12.4), [circle(2.84, 64, 0, BY)], .12, 'parkett', 'xy', y=1.0)
        # Bühnenkante mit Goldrelief
        plate(rect(-XW, 0, XW, 1.0), (), .2, 'mahogany', y=3.2); box(2*XW, .12, .08, 0, 3.18, .93, 'gold', .02); box(2*XW, .1, .14, 0, 3.18, 0, 'granite', .01)
        for k in range(7): x = -3.6+k*1.2; plate(rect(x-.48, .22, x+.48, .84), [rect(x-.42, .28, x+.42, .78)], .03, 'gold', y=3.17)
    with group('VC', 'boden'):
        for k in range(7):
            with at(-3.6+k*1.2, 3.18, .53): ornament(.7, .36)
        for sx in (-1, 1):       # Treppen (begehbar über eine unsichtbare Rampe)
            for k in range(5): box(1.7, .34, .2*(k+1), sx*6.0, 1.97+k*.28, 0, 'mahogany', .012); box(1.3, .3, .012, sx*6.0, 1.95+k*.28, .2*(k+1), 'velvet', .003); box(1.3, .012, .02, sx*6, 1.80+k*.28, .2*(k+1)-.012, 'gold', 0)
            for s2 in (-1, 1): lathe([(.09, 0), (.09, .05), (.05, .1), (.04, .8), (.07, .86), (.07, .92), (0, .98)], sx*6+s2*.92, 1.85, 0, 'brass', 16); tube([(sx*6+s2*.92, 1.85, .88), (sx*6+s2*.92, 3.2, 1.85)], .03, 'brass', 8); lathe([(.05, 0), (.04, .84), (0, .92)], sx*6+s2*.92, 3.2, 1, 'brass', 12)
    with group('LM', 'wand'):
        for a0, a1 in ((122, 173.2), (186.8, 238)):
            bogenprofil([(R0, T1), (R0, 1.05)], 'damast', a0, a1, 20); bogenprofil([(R0, 1.05), (R0-.09, 1.05), (R0-.09, .95), (R0-.04, .93), (R0-.04, .2), (R0-.1, .18), (R0-.1, 0)], 'mahogany', a0, a1, 20)
        bogenprofil([(R0, T1), (R0, 3.0)], 'damast', 173.2, 186.8, 4)
        for sx in (-1, 1): box(.34, .9, 3.0, sx*1.52, -9.95, 0, 'marble', .03); box(.4, .96, .16, sx*1.52, -9.95, 3.0, 'gold', .02)
        box(3.6, .9, .26, 0, -9.95, 3.12, 'marble', .03)
        # Seitenwände
        for sx in (-1, 1):
            with at(sx*XW, 0, 0, rz=-90*sx):   # lokal x: für links = y, für rechts = -y
                g = 1 if sx < 0 else -1; stuecke = [(-4.7, .4), (2.4, 3.3)] if sx < 0 else [(-3.3, 4.7)]
                for a, b in stuecke: box(b-a, .3, T1, (a+b)/2, .15, 0, 'damast', 0, 1); wainscot(a, b, 1.0)
                if sx < 0: box(2.0, .3, T1-2.4, 1.4, .15, 2.4, 'damast', 0, 1)
                box(8, .3, DE-T1, 0 if sx > 0 else 0, .15, T1, 'plaster_red', 0, 1) if False else None
                x0, x1 = (-4.7, 3.3) if sx < 0 else (-3.3, 4.7)
                box(x1-x0, .3, DE-T1, (x0+x1)/2, .15, T1, 'plaster_red', 0, 1)
                for z, h in ((T1-.12, .3), (T2-.12, .26), (DE-.35, .35)): box(x1-x0, .34, h, (x0+x1)/2, -.1, z, 'marble', .03); box(x1-x0, .38, .05, (x0+x1)/2, -.1, z+h*.5, 'gold', .012)
                for z in (T1, T2):
                    for k in range(3):
                        cx = x0+(x1-x0)*(k+.5)/3; H = 2.1; plate([(cx-.8, z+.45)]+[(cx-.8*C1(t), z+.45+H-.8+.8*S1(t)) for t in range(0, 181, 15)]+[(cx+.8, z+.45)], (), .05, 'damast', y=-.03)
                        ring(.82, .035, cx, -.05, z+.45+H-.8, 'gold', 40, 8, 'y') if False else tube([(cx-.82, -.05, z+.42)]+[(cx-.82*C1(t), -.05, z+.45+H-.8+.82*S1(t)) for t in range(0, 181, 12)]+[(cx+.82, -.05, z+.42)], .035, 'gold', 8)
        # Proszenium
        B = [(-6.6, 0), (-6.6, 6.0)]+[(-6.6*C1(t), 6.0+2.3*S1(t)) for t in range(10, 180, 10)]+[(6.6, 6.0), (6.6, 0)]
        plate([(-XW-.2, 1.0), (XW+.2, 1.0), (XW+.2, DE), (-XW-.2, DE)][::1], [], .1, 'marble', y=3.3) if False else None
        plate([(-XW-.2, 0), (-6.6, 0)]+B[1:-1]+[(6.6, 0), (XW+.2, 0), (XW+.2, DE), (-XW-.2, DE)], (), .55, 'marble', y=3.3)
        # Bühnenhaus
        for sx in (-1, 1): box(.3, 8.9, 8.6, sx*8.45, 8.1, .9, 'plaster_night', 0, 1)
        plate(rect(-8.6, .9, 8.6, 9.5), [rect(2.75, 1.0, 4.85, 3.7)], .3, 'plaster_night', y=12.25); box(17.2, 9.2, .2, 0, 8.0, 9.4, 'darkwood', 0, 1)
    with group('VC', 'wand'):
        tube([(x, 3.26, z) for x, z in B], .11, 'gold', 10); tube([(x*1.045, 3.27, z*1.035) for x, z in B], .05, 'brass', 8)
        for sx in (-1, 1):
            saeule(sx*7.6, 3.0, 1.0, 6.1, .3); saeule(sx*8.9, 3.0, 1.0, 6.1, .3); box(2.2, .7, .3, sx*8.25, 3.05, 7.1, 'marble', .03); box(2.3, .76, .08, sx*8.25, 3.05, 7.4, 'gold', .02)
            with at(sx*8.25, 3.2, 8.3): ornament(1.9, .9)
        with at(0, 3.14, 8.75): 
            ornament(4.6, .8); [ring(r, .025, 0, -.05, 0, 'gold', 40, 8) for r in (.5, .56)]; lathe([(0, -.1), (.3, -.07), (.48, 0)], 0, 0, 0, 'brass', 32, 'y')
        for z in (T1, T2):
            for a in range(126, 238, 8):
                if z == T1 and 172 < a < 188 and False: continue
        for a in (131, 145, 159, 201, 215, 229):
            with orts(a, R0): sconce(2.35)
        for sx, ys in ((-1, (-4.1, .05, 2.85)), (1, (-4.1, 1.0, 2.6))):
            for y in ys:
                with at(sx*XW, y, 0, rz=-90*sx): sconce(2.35)
    # Colliders: Bogenwand, Seitenwände, Bühnenkante
    for k in range(20):
        a = 122+5.8*(k+.5)
        if abs(a-180) < 7.4: continue
        with orts(a, R0+.15): collider(1.3, .3, 3.2)
    collider(.3, 5.2, 3, -XW-.05, -2.2, 0); collider(.3, 1, 3, -XW-.05, 2.9, 0); collider(.3, 8.3, 3, XW+.05, -.7, 0); collider(.5, .9, 3, -1.5, -9.95, 0); collider(.5, .9, 3, 1.5, -9.95, 0)
    collider(10.3, .3, 1, 0, 3.35, 0); [collider(2.8, .3, 1, sx*8.3, 3.35, 0) for sx in (-1, 1)]; [collider(3.2, .7, 6, sx*8.2, 3.3, 1) for sx in (-1, 1)]
    for sx in (-1, 1): collider(.3, 9, 4, sx*8.2, 8, 1)
    collider(11.2, .3, 4, -2.85, 12.3, 1); collider(3.6, .3, 4, 6.65, 12.3, 1)
def decke():
    cy = -2.6; r = 4.2
    with group('LM', 'decke'):
        P = arc(13.4, 122, 238, 24); plate([(XW+.3, 3.4)]+P+[(-XW-.3, 3.4)], [circle(r+.5, 60, 0, cy)], .3, 'plaster_red', 'xy', y=DE+.3)
        lathe([(r+.62, DE-.04), (r+.6, DE-.12), (r+.4, DE-.2), (r+.05, DE-.16), (r-.04, DE-.06), (r-.04, DE+.02), (r+.5, DE+.02), (r+.5, DE+.45)], 0, cy, 0, 'marble', 72); lathe([(r+.3, DE-.215), (r+.24, DE-.24), (r+.16, DE-.2)], 0, cy, 0, 'gold', 72)
    with group('VC', 'decke'):
        for k in range(20):
            a = k*18+9
            with at(S1(a)*(r+1.35), cy+C1(a)*(r+1.35), DE-.02, rz=-a, rx=90): ornament(1.0, .55) if math.hypot(S1(a)*(r+1.9), cy+C1(a)*(r+1.9)-MY) < 13 and cy+C1(a)*(r+1.9) < 3 and abs(S1(a)*(r+1.9)) < XW else None
        for k in range(20): a = k*18; prof = [((r+.5)*C1(t), DE+.4+3.0*S1(t)) for t in range(0, 91, 10)]; tube([(S1(a)*q, cy+C1(a)*q, z) for q, z in prof], .045, 'brass', 5, False)
        for t in (0, 30, 60): ring((r+.5)*C1(t), .045, 0, cy, DE+.4+3*S1(t), 'brass', 60, 6, 'z')
    with group('GLASS', 'dom'): lathe([((r+.53)*C1(t), DE+.4+3.0*S1(t)) for t in range(0, 91, 9)], 0, cy, 0, 'glass_sea', 48)
    for k in range(10):          # Deckenblätter, klappen bei der Verwandlung nach außen auf
        a = k*36; ra = r+.03; w = 2*ra*math.tan(math.radians(18))
        with at(S1(a)*ra, cy+C1(a)*ra, DE+.09, rz=-a):
            with part(f'blatt_{k}'):
                L = ra; plate([(-w/2, 0), (w/2, 0), (0, -L)], (), .05, 'damast_blau', 'xy', y=0)
                for sg in (-1, 1): tube([(sg*w/2, 0, -.055), (0, -L, -.055)], .03, 'gold', 6)
                tube([(-w/2, -.02, -.055), (w/2, -.02, -.055)], .03, 'gold', 6)
                for d, s in ((.75, .2), (1.55, .16), (2.3, .12), (2.95, .08)):
                    plate([((s if q % 2 == 0 else s*.42)*S1(q*36), -d+(s if q % 2 == 0 else s*.42)*C1(q*36)) for q in range(10)][::-1], (), .012, 'gold', 'xy', y=-.052)
    # Kronleuchter als Rad, hängt am Deckenring
    with group('VC', 'leuchter'):
        for R1, z in ((2.1, 7.35), (1.25, 7.0)): ring(R1, 0, 0, cy, z, 'gold', 64, axis='z', sq=(.07, .14)); ring(R1+.05, .02, 0, cy, z+.09, 'brass', 64, 6, 'z')
        for k in range(12):
            a = k*30; x, y = 2.1*S1(a), cy+2.1*C1(a); lathe([(0, -.16), (.03, -.13), (.05, -.04), (.075, .02), (.03, .03)], x, y, 7.42, 'gold', 14); lathe([(0, 0), (.05, .01), (.085, .09), (.06, .17), (0, .21)], x, y, 7.45, 'bulb', 14)
            for q in range(5): lathe([(0, -.04), (.018, -.01), (0, .03)], x, y, 7.16-.09*q, 'glass', 6, smooth=False) if False else lathe([(0, -.04), (.018, -.01), (0, .03)], x, y, 7.16-.09*q, 'silver', 6, smooth=False)
        for k in range(8): a = k*45; tube([(2.1*S1(a), cy+2.1*C1(a), 7.35), (1.25*S1(a), cy+1.25*C1(a), 7.0)], .018, 'gold', 6); x, y = 1.25*S1(a), cy+1.25*C1(a); lathe([(0, 0), (.04, .01), (.065, .07), (.045, .13), (0, .16)], x, y, 7.1, 'bulb', 12); [lathe([(0, -.04), (.016, -.01), (0, .03)], x, y, 6.84-.08*q, 'silver', 6, smooth=False) for q in range(6)]
        for k in range(4): a = k*90+45; tube([(2.1*S1(a), cy+2.1*C1(a), 7.4), ((r+.1)*S1(a), cy+(r+.1)*C1(a), DE-.1)], .022, 'brass', 6)
    for k in range(4): a = k*90; lamp(1.7*S1(a), cy+1.7*C1(a), 7.75, 520, GOLD, .25, .0)
    for k in range(12): a = k*30; info['halos'].append([*gl(Vector((2.1*S1(a), cy+2.1*C1(a), 7.55))), .7])
def loge_th(i): return 180-43.5+29*(i % 4)     # vom Pult aus gesehen von links nach rechts
def logen():
    for t, z in ((0, T1), (1, T2)):
        with group('LM', 'logen'):
            sektor(RP, 13.4, 122, 238, z, .22, 'mahogany', 24); bogenprofil([(13.2, z+2.75), (13.2, z)] if t == 0 else [(RP-.1, DE+.02), (13.2, DE+.02), (13.2, z)], 'damast', n=24)
            bogenprofil([(RP+.12, z-.22), (RP-.02, z-.2), (RP-.12, z-.05), (RP-.12, z+.12), (RP-.02, z+.2), (RP-.08, z+.5), (RP-.02, z+.85), (RP-.14, z+.9), (RP-.14, z+.98), (RP+.2, z+.98), (RP+.2, z+.9), (RP+.12, z+.85), (RP+.12, z)][::-1], 'marble', n=48)
            zo = T2-.22 if t == 0 else DE; bogenprofil([(RP-.05, zo-.5), (RP+.25, zo-.5), (RP+.25, zo)], 'marble', n=24); bogenprofil([(RP-.05, zo), (RP-.05, zo-.5)], 'plaster_red', n=24)
        with group('VC', 'logen'):
            for r, h in ((RP-.13, z+.12), (RP-.15, z+.94)): lathe([(r+.03, h-.03), (r-.02, h-.01), (r-.02, h+.02), (r+.03, h+.04)][::-1], 0, MY, 0, 'gold', 48, 'z', -148, -32)
            for k in range(5):
                a = 122+29*k; a = min(max(a, 122.8), 237.2)
                with orts(a, RP+.1, z): saeule(0, 0, .98, (T2-.7-T1 if t == 0 else DE-.5-T2)-.98, .12)
                if 0 < k < 4: 
                    with orts(a, 11.7, z): box(.1, 3.2, 2.4, 0, 0, 0, 'mahogany', .01)
        for i in range(4*t, 4*t+4):
            a = loge_th(i)
            with orts(a, RP, z):
                with group('VC', 'logen'):
                    for sg in (-1, 1):
                        with at(sg*1.75, .3, 2.38): falten(1.1, 1.45, 5, .05, 'velvet', sg*.85); lathe([(0, -.05), (.05, 0), (0, .05)], sg*.42, -.03, -.72, 'gold', 10, 'y')
                    with at(0, .22, 2.4): schabracke(4.4, .42, 5)
                    for x in (-1.15, 0, 1.15): stuhl(x, 1.1, 180+u(-20, 20))
                    sconce_klein(0, 3.45, 1.7)
                    with at(-1.35, -.14, .52): ornament(1.1, .5)
                    with at(1.35, -.14, .52): ornament(1.1, .5)
                    lathe([(.03, 0), (.09, .02), (.1, .06), (.04, .08), (.04, .12)], 0, 0, .98, 'gold', 16)
                with part(f'bt_k2__loge__{i}', 0, 0, 1.1): lathe([(0, 0), (.08, .02), (.15, .14), (.13, .27), (0, .36)], mat='bulb', n=18)
                box(.92, .05, .56, 0, -.14, .23, 'gold', .02) if False else None
                with group('VC', 'logen'): box(1.0, .06, .62, 0, -.13, .2, 'gold', .03)
                canvas(f'k2_n{i}', .86, .5, 0, -.165, .51)
                with part(f'vorh_{i}', 0, .16, 2.38): falten(4.1, 1.45, 17, .06, 'velvet', 0, .06, 4)
                anchor(f'loge_{i}', 0, -.1, 1.25)
def stuhl(x, y, rz=0, z=0, s=1):
    """Kleiner Polsterstuhl mit vergoldetem Rahmen; Blickrichtung lokal -Y."""
    with at(x, y, z, rz, s=s):
        box(.44, .42, .08, 0, 0, .4, 'velvet', .035, 3); box(.46, .44, .04, 0, 0, .37, 'gold', .01)
        for sx in (-1, 1):
            for sy in (-1, 1): lathe([(.014, 0), (.018, .1), (.024, .36)], sx*.19, sy*.18, 0, 'gold', 8)
        with at(0, .2, .44, rx=-8): box(.38, .05, .42, 0, 0, .1, 'velvet', .024, 3); tube([(-.21, 0, 0), (-.22, 0, .45), (-.12, 0, .56), (0, 0, .6), (.12, 0, .56), (.22, 0, .45), (.21, 0, 0)], .016, 'gold', 6)
def sconce_klein(x, y, z): 
    with at(x, y, 0): lathe([(0, -.03), (.05, -.03), (.07, 0)], 0, 0, z, 'brass', 14, 'y'); tube([(0, 0, z), (0, -.12, z), (0, -.14, z+.06)], .01, 'brass', 6); lathe([(.03, 0), (.055, .05), (.04, .12), (0, .14)], 0, -.14, z+.07, 'bulb', 12); lamp(0, -.25, z+.2, 14, WARM, .06, .4)
def sitz(name=None, klapp=0):
    """Theatersessel, Blickrichtung lokal -Y."""
    box(.5, .46, .1, 0, -.04, .38, 'velvet', .04, 2); box(.5, .09, .52, 0, .22, .44, 'velvet', .04, 2); box(.52, .03, .62, 0, .28, .36, 'mahogany', .02, 1); box(.3, .04, .05, 0, .24, .97, 'gold', .015, 1)
def parkett():
    n = 0; reihen = [3.35, 4.4, 5.45, 6.5, 7.55, 8.6]; extra = {}
    for ri, r in enumerate(reihen):
        half = min(46, math.degrees(math.asin(min(1, 6.3/r)))); st = math.degrees(.62/r); lim = math.degrees(.78/r)+st/2; k = 0
        while lim+k*st < half:
            for sg in (-1, 1):
                a = 180+sg*(lim+k*st)
                with orts(a, r):
                    with at(0, 0, 0, rz=0):
                        with group('VC', 'sessel'):
                            sitz(); [box(.05, .42, .6, sx*.29, .02, 0, 'mahogany', .012, 1) for sx in (-1, 1)]; [box(.07, .4, .035, sx*.29, .0, .6, 'gold', .012, 1) for sx in (-1, 1)]
                        collider(.62, .62, .95)
                        if ri == 2 and k == 1 and sg == 1:
                            with part('it_blatt1', 0, -.06, .487, rz=14): notenblatt()
                            view('nah_sitz', 'Parkett, dritte Reihe', (.05, -.95, 1.55), (0, -.05, .5))
                        if ri == 0 and k == 0 and sg == -1: dokument('clara_brief', 0, -.05, .485, 170)
                        if ri == 5 and lim+(k+1)*st >= half and sg == 1:
                            with part('sec_s3_platz', 0, .06, .5, rx=18): box(.36, .12, .3, 0, 0, 0, 'velvet_teal', .06, 4)
                            view('nah_platz', 'Letzte Reihe links', (.2, -1.0, 1.5), (0, 0, .6))
            k += 1; n += 2
    print('Sessel', n)
def notenblatt(): 
    box(.3, .15, .003, 0, 0, 0, 'ivory', 0); [box(.27, .002, .0012, 0, -.05+q*.022, .003, 'black', 0) for q in range(5)]; tube([(-.13, -.02, .0045), (-.05, .03, .0045), (.04, -.04, .0045), (.13, .01, .0045)], .0025, 'gold', 5); [lathe([(0, 0), (.009, 0), (.009, .003), (0, .003)], x, y, .003, 'black', 10) for x, y in ((-.13, -.02), (-.05, .03), (.04, -.04), (.13, .01))]
def foyer():
    with group('LM', 'foyer'):
        for sx in (-1, 1):
            with at(sx*4.5, -12.4, 0, rz=-90*sx): box(4.6, .3, 3.5, 0, .15, 0, 'damast', 0, 1); wainscot(-2.3, 2.3, 1.0)
        with at(0, -14.6, 0, rz=180): box(9.2, .3, 3.5, 0, .15, 0, 'damast', 0, 1); wainscot(-4.5, -1.3, 1.0); wainscot(1.3, 4.5, 1.0)
        for sx in (-1, 1): box(3.2, .3, 3.5, sx*3.05, -10.3, 0, 'damast', 0, 1); 
        with at(-3.05, -10.45, 0): wainscot(-1.4, 1.3, 1.0)
        with at(3.05, -10.45, 0): wainscot(-1.3, 1.4, 1.0)
        box(9.2, 4.6, .2, 0, -12.4, 3.5, 'plaster', 0, 1); [box(9.0, .12, .14, 0, y, 3.36, 'gold', .02) for y in (-14.5, -10.55)]; [box(.12, 4.2, .14, sx*4.4, -12.4, 3.36, 'gold', .02) for sx in (-1, 1)]
        with at(0, -14.5, 0, rz=180):
            for sx in (-1, 1): box(.3, .3, 2.8, sx*1.15, 0, 0, 'marble', .03)
            box(2.8, .4, .34, 0, 0, 2.8, 'marble', .03); box(2.0, .1, 2.8, 0, .06, 0, 'mahogany', .02)
            for sx in (-1, 1):
                for z, h in ((.2, .8), (1.15, 1.4)): plate(rect(sx*.5-.38, z, sx*.5+.38, z+h), [rect(sx*.5-.32, z+.06, sx*.5+.32, z+h-.06)], .03, 'gold', y=-.02)
                lathe([(0, -.05), (.03, -.045), (.035, 0)], sx*.09, 0, 1.15, 'brass', 14, 'y')
    collider(9, .3, 3, 0, -14.5, 0); [collider(.3, 4.6, 3, sx*4.55, -12.4, 0) for sx in (-1, 1)]; [collider(3.1, .4, 3, sx*3.1, -10.3, 0) for sx in (-1, 1)]
    with group('VC', 'foyer'):
        with at(0, -9.45, 3.45, rz=0): pass
        with at(0, -10.42, 3.24): text('DAS KONZERT DER TIEFSEE', .17, 0, 0, 0, 'gold', .012)
        for y in (-13.6, -11.2):
            for sx in (-1, 1):
                with at(sx*4.35, y, 0, rz=-90*sx): sconce(2.2)
        ring(.5, 0, 0, -12.4, 2.75, 'gold', 40, axis='z', sq=(.05, .09)); [tube([(.5*C1(a), -12.4+.5*S1(a), 2.8), (0, -12.4, 3.45)], .01, 'brass', 5) for a in (0, 120, 240)]
        for k in range(6): a = k*60; lathe([(0, 0), (.04, .01), (.06, .07), (.04, .13), (0, .15)], .5*C1(a), -12.4+.5*S1(a), 2.8, 'bulb', 12)
        # Garderobentresen mit Mänteln
        box(.7, 2.3, 1.02, 3.75, -12.9, 0, 'mahogany', .02); box(.84, 2.44, .05, 3.75, -12.9, 1.02, 'marble', .015); 
        tube([(4.25, -13.9, 1.95), (4.25, -11.9, 1.95)], .02, 'brass', 8)
        for k, m in enumerate(('velvet_teal', 'darkwood', 'damast_blau', 'velvet', 'iron', 'mahogany')):
            with at(4.2, -13.75+k*.33, 1.9, rz=u(-8, 8)): 
                tube([(-.02, -.12, -.1), (0, 0, 0), (.02, .12, -.1)], .01, 'brass', 5)
                with at(rz=90): falten(.26, u(.85, 1.1), 2, .05, m)
        box(.3, .4, .02, 3.7, -12.4, 1.07, 'ivory', .002)
    collider(.8, 2.4, 1.05, 3.75, -12.9, 0); lamp(0, -12.4, 2.6, 130, GOLD, .15, .9)
    prop('antique_ceramic_vase_01', 3.75, -13.75, 1.07, 0, .8, 2000, False); prop('Sofa_01', 0+2.6, -10.95, 0, 0, .8) if False else prop('Ottoman_01', 2.4, -11.1, 0, 0, .9)
    dokument('chor', 3.62, -12.45, 1.095, -80)
    prop('gothic_coffee_table', -2.9, -11.1, 0, 90, .8, 3000) if False else None
    # Tisch mit Walzenspieler
    with at(-3.95, -11.3, 0, rz=90):
        prop('side_table_01', 0, 0, 0, 0, 1); z = ph('side_table_01')[1].z
        with part('doc_ton_probe', 0, 0, z):
            box(.34, .24, .1, 0, 0, 0, 'mahogany', .01); lathe([(.05, -.11), (.05, .11)], .0, 0, .16, 'black', 24, 'x'); lathe([(.052, -.02), (.052, .02)], 0, 0, .16, 'gold', 24, 'x'); [box(.02, .08, .14, sx*.13, 0, .08, 'brass', .004) for sx in (-1, 1)]
            tube([(.02, .0, .22), (.02, .06, .3), (.02, .1, .42)], .012, 'brass', 8); lathe([(.014, 0), (.03, .08), (.07, .18), (.14, .25), (.135, .25), (.06, .175)], .02, .1, .4, 'brass', 24)
    for sx, k in ((-1, 0), (1, 1)): pass
    canvas('plakat0', .8, 1.15, -2.9, -14.26, 1.95, rz=180); canvas('plakat1', .8, 1.15, 2.9, -14.26, 1.95, rz=180)
    with group('VC', 'foyer'):
        for sx in (-1, 1): 
            with at(sx*2.9, -14.28, 1.95, rz=180): plate(rect(-.45, -.63, .45, .63), [rect(-.4, -.575, .4, .575)], .05, 'gold', y=-.03)
    prop('potted_plant_04', 1.75, -14.0, 0, 0, .9, 5000, False); box_col(1.75, -14.0, .4, .4, 1); prop('potted_plant_04', -1.75, -14.0, 0, 120, .9, 5000, False); box_col(-1.75, -14.0, .4, .4, 1)
def musikdose():
    with at(-3.85, -12.75, 0, rz=90):       # lokal -Y zeigt in den Raum
        with group('LM', 'stationen'): box(1.7, .72, .06, 0, .1, .8, 'marble', .015); box(1.6, .64, .1, 0, .1, .7, 'mahogany', .015)
        with group('VC', 'stationen'):
            for sx in (-1, 1):
                for sy in (-1, 1): lathe([(.03, 0), (.05, .04), (.03, .1), (.045, .5), (.03, .7)], sx*.74, .1+sy*.26, 0, 'mahogany', 14)
            # Kasten, Deckel, Kamm
            box(1.24, .5, .05, 0, .1, .86, 'mahogany', .012); [box(.05, .5, .36, sx*.6, .1, .88, 'mahogany', .012) for sx in (-1, 1)]; box(1.24, .05, .36, 0, .33, .88, 'mahogany', .012); box(1.24, .05, .1, 0, -.14, .88, 'mahogany', .012)
            with at(0, .35, 1.24, rx=-14): box(1.24, .04, .56, 0, .01, 0, 'mahogany', .012); plate(rect(-.6, .04, .6, .52), [rect(-.56, .08, .56, .48)], .01, 'gold', y=-.015); box(1.1, .012, .4, 0, -.006, .08, 'velvet_teal', 0)
            box(1.0, .03, .05, 0, -.06, 1.0, 'steel', .004); [box(.012, .13, .008, -.44+k*.11, .0, 1.05, 'steel', .001) for k in range(9)]
        with part('k1_walze', 0, .13, 1.06): 
            lathe([(0, -.54), (.12, -.54), (.125, -.53), (.125, .53), (.12, .54), (0, .54)], mat='brass', n=40, axis='x'); [ring(.126, .003, x, 0, 0, 'brass_dark', 40, 5, 'x') for x in [-.5+k*.125 for k in range(9)]]
            for _ in range(60): a = u(0, 360); x = u(-.5, .5); lathe([(.004, 0), (.003, .012)], x, .124*C1(a), .124*S1(a), 'steel', 5) if False else box(.006, .006, .006, x, .127*C1(a), .127*S1(a)-.003, 'steel', 0)
        with part('taenzerin_fig', 0, .13, 1.24): taenzerin(1.9)
        with group('VC', 'stationen'): lathe([(.07, 0), (.075, .02), (.05, .035), (0, .04)], 0, .13, 1.2, 'gold', 20)
        with at(.67, .13, 1.06):
            with part('bt_k1__spiel'): cyl(.014, .1, 0, 0, 0, 'brass', 12, 'x'); box(.014, .03, .16, .09, 0, -.02, 'brass', .006); lathe([(0, -.0), (.018, .005), (.022, .04), (.015, .075), (0, .08)], .1, 0, .13, 'ivory', 14, 'x')
        with at(0, -.56, .72, rx=-56): 
            with group('VC', 'stationen'): box(1.44, .03, .54, 0, .02, -.02, 'brass_dark', .01); [box(.03, .16, .5, sx*.7, .09, 0, 'mahogany', .008) for sx in (-1, 1)]
            canvas('k1', 1.36, .47, 0, 0, .25)
        with at(0, .325, 1.5, rx=-14): 
            with part('doc_dosenzettel', -.33, -.02, .02): quad(.22, .27, mat='canvas_paper')
        view('k1', 'Musikdose', (0, -1.4, 1.95), (0, -.16, 1.06)); collider(1.7, .75, 1.3, 0, .1, 0); anchor('k1', 0, -.2, 1)
def taenzerin(s=1, mat='porcelain'):
    with at(s=s):
        lathe([(0, 0), (.004, 0), (.004, .05), (.006, .055)], mat=mat, n=8); lathe([(.045, .062), (.05, .066), (.03, .075), (.01, .082), (.008, .09), (.011, .1), (.012, .112), (.004, .12), (.003, .126), (.009, .132), (.01, .141), (0, .15)], mat=mat, n=20)
        tube([(.008, 0, .112), (.03, 0, .13), (.018, 0, .16)], .0028, mat, 6); tube([(-.008, 0, .112), (-.03, 0, .13), (-.018, 0, .16)], .0028, mat, 6); tube([(0, 0, .06), (.02, .01, .05), (.01, .015, .03)], .0035, mat, 6); lathe([(0, .148), (.004, .151), (0, .158)], 0, .004, 0, mat, 8)
def echopult():
    with at(0, .35, 0, rz=180):
        with group('LM', 'stationen'): pult(1.0, .5, 1.02, 18)
        with auf_pult(.5, 1.02, 18):
            with part('bt_k2__ruf', .34, -.03, .3): lathe([(0, -.1), (.02, -.095), (.05, -.06), (.075, -.01), (.09, 0), (.085, .005)], mat='gold', n=28, axis='y'); lathe([(0, -.115), (.012, -.11), (.012, -.1)], mat='brass', n=12, axis='y')
            canvas('k2_r', .2, .07, .34, -.012, .15); canvas('k2_l', .2, .07, .34, -.012, .06)
            with part('doc_echoheft', -.12, -.012, .25): quad(.34, .4, mat='canvas_paper')
        with group('VC', 'stationen'): box(.3, .02, .1, .28, -.262, .72, 'mahogany', .01); lathe([(0, -.02), (.012, -.018), (.015, 0)], .28, -.27, .77, 'brass', 12, 'y'); lathe([(.02, 0), (.02, .03)], -.36, -.02, 1.12, 'brass', 12)
        with part('it_stabspitze', -.36, -.02, 1.13, rx=12): stabspitze()
        view('nah_pult', 'Pult', (0, -1.0, 1.7), (0, 0, 1.1))
    view('k2', 'Logen vom Pult aus', (0, 2.75, 2.05), (0, -8.2, 3.75))
def stabspitze(): lathe([(0, 0), (.004, 0), (.0035, .16), (.0018, .29), (0, .295)], mat='ivory', n=10); lathe([(.0032, -.018), (.004, 0)], mat='brass', n=8)
def stabgriff(): lathe([(0, -.055), (.008, -.052), (.013, -.03), (.011, -.005), (.006, .012), (.005, .02), (0, .02)], mat='ivory', n=16)
def glaeser():
    with at(-XW+.62, -2.25, 0, rz=90):
        with group('LM', 'stationen'): box(3.5, .8, .06, 0, 0, .84, 'marble', .015); box(3.4, .7, .12, 0, 0, .72, 'mahogany', .015); box(3.4, .05, 1.0, 0, .42, .9, 'mahogany', .015); box(3.5, .1, .05, 0, .42, 1.9, 'gold', .01)
        with group('VC', 'stationen'):
            for sx in (-1, 0, 1):
                for sy in (-1, 1): lathe([(.035, 0), (.055, .04), (.035, .1), (.05, .5), (.035, .72)], sx*1.6, sy*.28, 0, 'mahogany', 14)
            for i in range(6): 
                x = (i-2.5)*.56; cyl(.17, .012, x, -.02, .9, 'brass', 32); cyl(.155, .004, x, -.02, .912, 'black', 32)
        for i in range(6):
            x = (i-2.5)*.56
            with part(f'k3_g{i}', x, .19, .9): lathe([(.055, 0), (.055, .006), (.012, .014), (.009, .02), (.009, .11), (.03, .13), (.075, .18), (.09, .26), (.085, .34), (.08, .4), (.077, .4), (.082, .34), (.087, .26), (.072, .183), (.028, .134), (0, .13)], mat='glas_farbe', n=28)
            with part(f'k3_w{i}', x, .19, 1.035): lathe([(0, 0), (.03, .001), (.068, .05), (.081, .12), (.078, .2), (.072, .25), (0, .25)], mat='pet_blau', n=24)
            with at(x, -.02, .918, rx=-90): canvas(f'k3_s{i}', .3, .3)
            canvas(f'k3_c{i}', .34, .34, x, .39, 1.62); canvas(f'k3_{i}', .5, .16, x, -.45, .84, rx=-38)
        with at(1.62, -.36, .92): 
            with group('VC', 'stationen'): box(.1, .1, .26, .22, 0, 0, 'brass_dark', .01)
            hebel('k3__streich', .22, -.06, .26, .22, 'red_paint', False)
        with group('VC', 'stationen'): tube([(-1.75, .3, 1.42), (1.75, .3, 1.42)], .012, 'brass', 8); [tube([(sx*1.75, .3, .9), (sx*1.75, .3, 1.42)], .012, 'brass', 8) for sx in (-1, 1)]
        with part('k3_bogen', -1.45, .29, 1.44): box(.5, .02, .03, 0, 0, 0, 'mahogany', .006); [box(.5, .003, .003, 0, -.012+q*.006, -.012, 'ivory', 0) for q in range(4)]; box(.07, .03, .05, -.26, 0, -.012, 'black', .008)
        lathe([(.03, 0), (.05, .02), (.09, .1), (.07, .2), (.04, .24), (.05, .27)], -1.66, .1, .9, 'glas_farbe', 24) if False else None
        with at(-2.05, -.1, 0): 
            with group('VC', 'stationen'): standfuss(0, 0, 1.0, .035); box(.4, .32, .03, 0, 0, 1, 'mahogany', .01)
            dokument('glasblatt', 0, 0, 1.035, -8, True, .24, .33); collider(.35, .35, 1)
        with part('it_blatt3', 1.55, .12, .905, rz=-24): notenblatt()
        view('k3', 'Singende Gläser', (0, -1.75, 1.95), (0, .05, 1.12)); collider(3.5, .9, 1.9, 0, .1, 0)
def orchester():
    with part('buehne', 0, BY, 1.0):          # hebt sich bei der Verwandlung
        lathe([(2.8, -1.9), (2.8, 0), (2.72, .02), (1.4, .02), (0, .02)], mat='parkett', n=72); [ring(2.81, .03, 0, 0, z, 'gold', 72, 8, 'z') for z in (-.04, -.6, -1.2)]
        for k in range(24): a = k*15; 
        for k in range(24):
            with at(2.8*S1(k*15), 2.8*C1(k*15), -.32, rz=180-k*15): ornament(.6, .3) if k % 2 else None
        with at(0, 1.0, .02): plate([(2.35*C1(t), 1.35*S1(t)-.35) for t in range(0, 181, 12)], (), .26, 'parkett', 'xy', y=.26); tube([(2.35, -.35, .24), (-2.35, -.35, .24)], .02, 'gold', 6)
        for i in range(6):
            x, y, z = (i % 3-1)*1.65, (-.95 if i < 3 else .95), (.02 if i < 3 else .28); stuhl(x, y+.15, 0, z, 1.05)
            tube([(x+.42, y-.42, z), (x+.42, y-.42, z+.85)], .012, 'brass', 8); [tube([(x+.42, y-.42, z+.12), (x+.42+.18*C1(a), y-.42+.18*S1(a), z)], .01, 'brass', 6) for a in (90, 210, 330)]
            with at(x+.42, y-.42, z+.92, rx=-22, rz=14): plate(rect(-.2, -.13, .2, .14), [rect(-.15, -.09, -.02, .1), rect(.02, -.09, .15, .1)], .01, 'brass_dark'); box(.42, .05, .012, 0, -.02, -.14, 'brass', .003); box(.3, .006, .22, 0, -.012, -.11, 'ivory', .001)
        for k in range(12): a = k*30+15; lathe([(.05, 0), (.06, .02), (.03, .05), (.022, .1), (.03, .11)], 2.62*S1(a), 2.62*C1(a), .02, 'brass', 12)
    for i in range(6):
        x, y, z = (i % 3-1)*1.65, BY+(-.95 if i < 3 else .95), (1.02 if i < 3 else 1.28); 
        with part(f'cv_k4_{i}', x, y-.12, z+1.0): quad(1.15, 1.35)
        canvas(f'k4_n{i}', .72, .15, x, y-.36, z+.2)
    for k in range(12):
        with at(0, BY, 0, rz=k*30): collider(1.5, .3, 2.6, 0, 2.6, 0)
    anchor('buehne', 0, BY, 1)
    view('k4', 'Das Orchester', (0, 2.75, 3.45), (0, 6.9, 2.0), )
def konsole():
    with at(-1.5, 4.3, 1.0):      # Klingel des Konzertmeisters
        with group('VC', 'fluegel'): lathe([(.15, 0), (.14, .03), (.05, .06), (.022, .12), (.022, .92), (.05, .95), (.12, .97), (.12, .99), (0, .99)], mat='brass', n=20)
        with part('bt_k4__probe', 0, 0, 1.0): lathe([(.085, 0), (.09, .012), (.078, .05), (.045, .075), (.016, .082), (.016, .1), (.02, .108), (0, .118)], mat='gold', n=28)
        canvas('k4_p', .5, .12, 0, -.17, .9, rx=-35)
    with at(0, 3.72, 1.0):
        for s in (0,):
            with group('LM', 'stationen'): box(1.86, .42, .1, 0, .3, 0, 'granite', .015); box(1.7, .32, .62, 0, .3, .1, 'mahogany', .02); [box(.09, .36, .64, sx*.84, .3, .1, 'marble', .015) for sx in (-1, 1)]
            with at(0, .12, .72, rx=-60):
                with group('VC', 'stationen'): box(1.86, .05, .5, 0, .03, -.02, 'brass_dark', .012); [plate(rect((i-2)*.33-.155, .13, (i-2)*.33+.155, .44), [rect((i-2)*.33-.14, .145, (i-2)*.33+.14, .425)], .02, 'gold', y=-.012) for i in range(5)]
                for i in range(5): canvas(f'k8_{i}', .28, .28, (i-2)*.33, -.002, .285)
                canvas('k8_s', .7, .085, -.32, -.002, .06)
                with group('VC', 'stationen'): lathe([(.0, -.005), (.12, -.012), (.14, -.03), (.145, -.02), (.13, 0)], .38, 0, .06, 'gold', 8) if False else box(.44, .03, .07, .42, -.0, .03, 'velvet', .012)
                with part('k8_stab', .3, -.03, .07, ry=82): stabgriff(); [stabspitze() for _ in (0,)]
            hebel('k8__einsatz', 1.05, .16, .75, .28, 'red_paint', False)
            with group('VC', 'stationen'): box(.1, .14, .72, 1.05, .24, 0, 'brass_dark', .015)
            collider(2.0, .42, 1.0, 0, .3, 0)
    view('k8', 'Dirigentenkonsole', (0, 2.82, 2.75), (0, 4.15, 1.86))
def notenwand():
    with at(XW-.1, -1.5, 0, rz=-90):
        rahmen('k5', 3.3, 1.35, 0, -.05, 1.62, 'gold', .05, .06); 
        with group('VC', 'stationen'):
            with at(0, -.08, 2.52): ornament(1.6, .5)
            for sx in (-1, 1): tube([(sx*1.3, -.05, 2.42), (sx*1.3, -.36, 2.5), (sx*1.3, -.42, 2.44)], .012, 'brass', 8, bend=.08); lathe([(.02, .1), (.05, .07), (.1, 0), (.095, 0), (.045, .065)], sx*1.3, -.42, 2.36, 'green_paint', 20)
        with group('LM', 'stationen'): box(3.4, .34, .05, 0, -.2, .74, 'marble', .012); [box(.07, .28, .2, x, -.18, .54, 'gold', .02) for x in (-1.4, 0, 1.4)]
        collider(3.4, .4, .8, 0, -.18, 0); view('k5', 'Notenwand', (0, -2.35, 1.66), (0, 0, 1.6)); anchor('k5', 0, -.06, 1.62)
        prop('book_encyclopedia_set_01', 1.0, -.2, .79, 0, .8, 2500, False)
    # Büfett am rechten Rand
    with at(XW-.4, 1.35, 0, rz=-90): d = ph('GothicCommode_01')[1]; prop('GothicCommode_01', 0, 0, 0, 0, .9, 5000); prop('marble_bust_01', 0, 0, d.z*.9, 0, .9, 4000, False)
def garderobe():
    with at(-XW-.15, 1.4, 0, rz=90):       # Tür: lokal x = Welt y
        with group('LM', 'garderobe'): 
            for sx in (-1, 1): box(.14, .42, 2.4, sx*1.02, 0, 0, 'mahogany', .02)
            box(2.3, .46, .16, 0, 0, 2.34, 'mahogany', .02); box(2.0, .5, .04, 0, 0, -.03, 'mahogany', 0)
        for k, sx in (('l', -1), ('r', 1)):
            with part(f'door_garderobe_{k}', sx*.95, 0, .02):
                g = -sx; box(.94, .07, 2.3, g*.475, 0, 0, 'mahogany', .012)
                for z, h in ((.15, .7), (.98, 1.18)): [plate(rect(g*.475-.36, z, g*.475+.36, z+h), [rect(g*.475-.31, z+.05, g*.475+.31, z+h-.05)], .02, 'gold', y=y) for y in (-.05, .03)]
                [lathe([(0, -.045), (.025, -.04), (.028, 0)], g*.86, s*.035, 1.02, 'brass', 14, 'y') if s < 0 else None for s in (-1, 1)]
        anchor('door_garderobe', 0, 0, 0); schild('gard', .7, .14, 0, -.25, 2.62)
        with group('VC', 'garderobe'): ring(.07, .012, .32, -.05, 1.35, 'gold', 24, 6); lathe([(0, -.045), (.065, -.04)], .32, 0, 1.35, 'steel', 24, 'y') if False else None
    # Raum x -14.6..-9.9, y -1.6..3.6
    with group('LM', 'garderobe'):
        box(4.8, 5.2, .1, -12.3, 1.0, -.1, 'woodfloor', 0); box(4.8, 5.2, .1, -12.3, 1.0, 3.0, 'plaster', 0)
        for rz, x, y, w in ((90, -14.6, 1.0, 5.2), (0, -12.3, 3.6, 4.8), (180, -12.3, -1.6, 4.8)):
            with at(x, y, 0, rz=rz): box(w, .2, 3.0, 0, .1, 0, 'damast_blau', 0, 1); wainscot(-w/2, w/2, .9)
        for a, b in ((-1.6, .4), (2.4, 3.6)):
            with at(-10.05, (a+b)/2, 0, rz=-90): box(b-a, .1, 3.0, 0, .05, 0, 'damast_blau', 0, 1); wainscot(-(b-a)/2, (b-a)/2, .9)
        with at(-10.05, 1.4, 0, rz=-90): box(2.0, .1, .6, 0, .05, 2.4, 'damast_blau', 0, 1)
        box(2.4, 3.2, .015, -12.3, 1.0, 0, 'velvet_teal', .004)
    collider(.3, 5.4, 3, -14.7, 1, 0); collider(5, .3, 3, -12.3, 3.7, 0); collider(5, .3, 3, -12.3, -1.7, 0); collider(.2, 1.9, 3, -10, -.6, 0); collider(.2, 1.1, 3, -10, 3.0, 0)
    with at(-14.25, 1.05, 0, rz=90):       # Metronom
        with group('LM', 'garderobe'):
            box(2.9, .6, .7, 0, 0, 0, 'mahogany', .02); box(3.0, .7, .06, 0, 0, .7, 'marble', .015); box(2.9, .08, 1.75, 0, .26, .76, 'mahogany', .015); [box(.12, .5, 1.75, sx*1.4, .02, .76, 'mahogany', .02) for sx in (-1, 1)]; box(3.05, .66, .12, 0, 0, 2.5, 'mahogany', .02); box(3.1, .7, .04, 0, 0, 2.62, 'gold', .01)
        with group('VC', 'garderobe'): tube([(-1.35, -.02, 2.36), (1.35, -.02, 2.36)], .022, 'brass', 10); [plate([(x-.18+.36*k/8, 0) for k in range(0)] or rect(x-.004, .95, x+.004, 2.3), (), .006, 'brass_dark', y=.2) for x in (-1.05, -.35, .35, 1.05)]
        for i in range(4):
            x = (i-1.5)*.7
            with part(f'k6_s{i}', x, -.02, 2.36): lathe([(0, -.035), (.03, -.03), (.03, .03), (0, .035)], mat='brass', n=16, axis='y'); tube([(0, 0, 0), (0, 0, -1.0)], .007, 'steel', 8)
            with part(f'k6_b{i}', x, -.02, 1.3): lathe([(0, -.035), (.05, -.03), (.095, 0), (.05, .03), (0, .035)], mat='gold', n=28, axis='y')
            canvas(f'k6_{i}', .56, .2, x, -.36, .6)
        with group('VC', 'garderobe'): box(.12, .12, .3, 1.32, -.24, .76, 'brass_dark', .01)
        hebel('k6__los', 1.32, -.32, 1.04, .24, 'red_paint', False); anchor('k6', 0, -.02, 2.36); view('k6', 'Metronom', (0, -2.3, 1.7), (0, 0, 1.45)); collider(3, .7, 2.6)
    with at(-12.2, -1.32, 0, rz=180):      # Schminktisch
        with group('LM', 'garderobe'): box(1.5, .5, .05, 0, 0, .74, 'marble', .012); [box(.4, .46, .74, sx*.53, 0, 0, 'mahogany', .015) for sx in (-1, 1)]
        with group('VC', 'garderobe'):
            for sx in (-1, 1): [lathe([(0, -.02), (.012, -.018), (.015, 0)], sx*.53, -.24, z, 'brass', 12, 'y') for z in (.2, .42, .62)]
            box(1.24, .04, 1.0, 0, .2, .86, 'gold', .02); box(1.12, .02, .88, 0, .175, .92, 'spiegel', 0)
            for k in range(5):
                for sx in (-1, 1): lathe([(0, -.05), (.03, -.035), (.035, -.01), (.02, 0)], sx*.59, .17, .95+k*.2, 'bulb', 12, 'y')
            for k in range(5): lathe([(0, -.05), (.03, -.035), (.035, -.01), (.02, 0)], -.4+k*.2, .17, 1.84, 'bulb', 12, 'y')
            for x, h, r, m in ((-.55, .1, .03, 'glas_farbe'), (-.46, .14, .025, 'copper'), (-.38, .07, .035, 'porcelain'), (.5, .09, .04, 'porcelain')): lathe([(0, 0), (r, 0), (r, h*.6), (r*.4, h*.8), (r*.5, h), (0, h)], x, .06, .79, m, 16)
            stuhl(.2, -.62, 180)
        lamp(0, -.2, 1.5, 60, GOLD, .12, .0); collider(1.5, .6, 1.2)
        with part('it_stabgriff', .18, -.08, .803, rx=90, ry=0, rz=30): stabgriff()
        with part('doc_spiegelzettel', -.33, .155, 1.5): quad(.24, .3, mat='canvas_paper')
        with part('doc_foto_garderobe', .36, .155, 1.35): quad(.26, .19, mat='canvas_paper')
        view('nah_schmink', 'Schminktisch', (0, -1.5, 1.62), (0, .1, 1.15))
    with at(-10.75, -1.25, 0, rz=180):
        prop('vintage_cabinet_01', 0, .05, 0, 0, .62, 4000) if False else None
        with group('VC', 'garderobe'): box(1.1, .55, 1.7, 0, 0, 0, 'mahogany', .02); box(1.2, .62, .06, 0, 0, 1.7, 'mahogany', .02); [plate(rect(sx*.27-.22, .15, sx*.27+.22, 1.55), [rect(sx*.27-.18, .19, sx*.27+.18, 1.51)], .02, 'gold', y=-.29) for sx in (-1, 1)]; [lathe([(0, -.03), (.015, -.025), (.018, 0)], sx*.05, -.28, .9, 'brass', 12, 'y') for sx in (-1, 1)]
        collider(1.15, .6, 1.8)
        with group('VC', 'garderobe'): cyl(.17, .16, .15, 0, 1.76, 'velvet_teal', 28)
        with part('sec_s3_spiegel', .15, 0, 1.92): cyl(.18, .05, 0, 0, 0, 'velvet_teal', 28); ring(.181, .006, 0, 0, .012, 'gold', 28, 6, 'z'); tube([(-.1, 0, .05), (-.05, 0, .09), (0, 0, .055), (.05, 0, .09), (.1, 0, .05)], .008, 'gold', 6)
        view('nah_schrank', 'Schrank', (-.25, -1.55, 1.75), (.1, 0, 1.75))
    with at(-12.3, 3.2, 0):                # Kostümständer
        with group('VC', 'garderobe'):
            [tube([(sx*1.2, 0, .05), (sx*1.2, 0, 1.75)], .02, 'brass', 8) for sx in (-1, 1)]; tube([(-1.25, 0, 1.75), (1.25, 0, 1.75)], .02, 'brass', 8); [box(.06, .5, .05, sx*1.2, 0, 0, 'brass_dark', .01) for sx in (-1, 1)]
            for k in range(11):
                with at(-1.0+k*.2, 0, 1.7, rz=90+u(-10, 10)): falten(.4, u(.9, 1.35), 3, .035, ('velvet', 'pet_blau', 'velvet_teal', 'gold', 'plaster_red', 'ivory', 'damast_blau', 'pet_orange', 'velvet', 'leaf3', 'pet_rosa')[k])
        collider(2.6, .45, 1.6)
    prop('Sofa_01', -10.75, 2.95, 0, 0, .55) if False else None; prop('throw_pillows_01', -13.9, 3.1, .0, 20, .8, 2500, False); prop('vintage_suitcase', -13.8, -1.1, 0, 200, 1, 3000)
    with group('VC', 'garderobe'):
        ring(.35, 0, -12.3, 1, 2.62, 'gold', 32, axis='z', sq=(.04, .07)); [tube([(-12.3+.35*C1(a), 1+.35*S1(a), 2.65), (-12.3, 1, 3.0)], .008, 'brass', 5) for a in (0, 120, 240)]; [lathe([(0, 0), (.04, .01), (.06, .07), (.04, .13), (0, .15)], -12.3+.35*C1(a), 1+.35*S1(a), 2.66, 'bulb', 12) for a in range(0, 360, 72)]
    lamp(-12.3, 1, 2.5, 110, GOLD, .15, .8)
def orgel():
    y0 = 11.55
    with group('LM', 'orgel'):
        box(3.3, .7, .9, 0, y0-.12, 1.0, 'mahogany', .02); box(3.4, .8, .06, 0, y0-.12, 1.9, 'marble', .015); [box(.22, .6, 3.2, sx*1.6, y0+.05, 1.96, 'mahogany', .02) for sx in (-1, 1)]; box(3.5, .7, .2, 0, y0+.05, 5.12, 'mahogany', .03); box(3.6, .76, .06, 0, y0+.05, 5.3, 'gold', .015)
    with at(0, y0+.28, 3.5): canvas('k7', 2.9, 3.0, 0, 0, 0)
    with group('VC', 'orgel'):
        with at(0, y0-.32, 5.62): ornament(2.4, .7)
        for i in range(5): x = (i-2)*.54; lathe([(.17, 0), (.17, .06), (.14, .1)], x, y0-.02, 1.96, 'gold', 24); lathe([(.14, 0), (.17, .03), (.17, .1), (.08, .16), (.05, .28)], x, y0-.02, 4.42, 'gold', 24); tube([(x, y0-.02, 4.68), (x, y0-.02, 5.1)], .03, 'brass', 8); [ring(.133, .006, x, y0-.02, 2.1+.55*k, 'gold', 28, 6, 'z') for k in range(5)]
    with group('GLASS', 'pfeifen'): [lathe([(.13, 0), (.13, 2.42)], (i-2)*.54, y0-.02, 2.05, 'glass', 28) for i in range(5)]
    for i in range(5):
        with part(f'k7_w{i}', (i-2)*.54, y0-.02, 2.08): lathe([(0, 0), (.118, 0), (.118, 1), (0, 1)], mat='lamp_teal', n=28, smooth=True)
    for i in range(4):
        x = (i-1.5)*.6
        with at(x, y0-.49, 1.62):
            with group('VC', 'orgel'): ring(.075, .014, mat='gold', n=28, m=8)
            with part(f'bt_k7__zug__{i}'): lathe([(0, -.14), (.045, -.135), (.06, -.11), (.05, -.085), (.02, -.075), (.02, .02)], mat='ivory', n=24, axis='y')
        canvas(f'k7_r{i}', .52, .2, x, y0-.485, 1.34)
    with at(1.48, y0-.48, 1.62):
        with part('bt_k7__leer'): handwheel(.11, 'blue_paint', 5)
    canvas('k7_l', .3, .1, 1.45, y0-.485, 1.34)
    anchor('k7', 0, y0-.02, 2.08); view('k7', 'Wasserorgel', (0, 7.75, 3.0), (0, y0, 2.86)); collider(3.4, .9, 4, 0, y0, 1)
    dokx = -2.45
    with at(dokx, 10.6, 1.0):
        with group('VC', 'orgel'): standfuss(0, 0, 1.0, .035); box(.42, .34, .03, 0, 0, 1, 'mahogany', .01)
        dokument('orgelheft', 0, 0, 1.035, 8, True, .24, .33); collider(.35, .35, 1)
    # Prospektpfeifen in zwei Flügeln; der rechte gleitet bei der Verwandlung zur Seite
    for nm, sg in (('orgel_l', -1), ('orgel_r', 1)):
        with part(nm, sg*3.8, 11.75, 1.0):
            box(3.5, .5, .85, 0, 0, 0, 'mahogany', .02); box(3.6, .56, .07, 0, 0, .85, 'gold', .015)
            for z in (.16,): [plate(rect(x-.45, z, x+.45, z+.55), [rect(x-.4, z+.05, x+.4, z+.5)], .02, 'gold', y=-.27) for x in (-1.1, 0, 1.1)]
            for k in range(15):
                x = -1.6+k*3.2/14; h = 3.2+2.6*(.5+.5*math.cos((x*sg+1.7)*1.05))+.5*math.cos(k*pi); r = .075+.018*(h/4)
                lathe([(.02, 0), (r, .3), (r, h), (r*.9, h+.01)], x, -.02 if k % 2 else .1, .92, 'silver' if k % 2 else 'gold', 16); box(r*1.1, .02, .09, x, (-.02 if k % 2 else .1)-r, 1.26, 'black', .004)
            tube([(-1.75, -.14, 3.0), (0, -.16, 3.35), (1.75, -.14, 3.0)], .05, 'mahogany', 8); [box(.14, .4, 4.6, sx*1.75, .02, .9, 'mahogany', .02) for sx in (-1, 1)]; [lathe([(0, 0), (.09, .03), (.1, .12), (.04, .2), (0, .3)], sx*1.75, .02, 5.5, 'gold', 16) for sx in (-1, 1)]
    collider(3.6, .7, 4, -3.8, 11.75, 1)
    with part('ausgang', 3.8, 12.75, 1.0):
        box(2.0, .1, 2.7, 0, 0, 0, 'damast_blau', .02); [plate(rect(sx*.48-.42, .1, sx*.48+.42, 2.6), [rect(sx*.48-.37, .15, sx*.48+.37, 2.55)], .03, 'gold', y=-.07) for sx in (-1, 1)]
        for (x, z) in ((-.5, 1.9), (.4, 2.1), (.55, 1.2), (-.4, 1.0), (-.6, .5), (.3, .6)): plate([(x+(.09 if q % 2 == 0 else .035)*S1(q*36), z+(.09 if q % 2 == 0 else .035)*C1(q*36)) for q in range(10)], (), .02, 'gold', y=-.08)
    with group('LM', 'orgel'): [box(.2, .9, 2.8, 3.8+sx*1.1, 12.5, 1.0, 'mahogany', .02) for sx in (-1, 1)]; box(2.4, .9, .16, 3.8, 12.5, 3.7, 'mahogany', .02); box(2.2, .8, .12, 3.8, 12.45, .88, 'parkett', 0)
    collider(2.2, .2, 3, 3.8, 12.9, 1); lamp(3.8, 12.3, 3.3, 26, WARM, .08, .0)
def buehnenbild():
    with group('VC', 'vorhang'):
        for sx in (-1, 1):
            with at(sx*5.35, 3.95, 8.6): falten(2.9, 7.55, 13, .11, 'velvet', 0, .1)
            for k, (y, w) in enumerate(((5.6, 1.7), (8.0, 1.5), (10.2, 1.3))):
                with at(sx*(7.95-w/2+.3), y, 9.0): falten(w, 7.98, 6, .08, 'damast_blau')
            tube([(sx*3.95, 3.9, 3.1), (sx*4.6, 3.8, 2.85), (sx*5.4, 3.78, 2.8), (sx*6.4, 3.8, 3.0)], .035, 'gold', 8); lathe([(0, -.35), (.06, -.3), (.045, -.1), (.08, -.05), (0, 0)], sx*3.95, 3.85, 3.1, 'gold', 12)
        with at(0, 3.75, 8.7): schabracke(13.2, 1.5, 9)
        for y in (6.0, 8.6): 
            with at(0, y, 9.2): falten(15.4, 1.6, 40, .08, 'damast_blau', 0, 0, 4)
    # Flügel
    with at(-5.35, 6.2, 1.0, rz=58):
        with group('VC', 'fluegel'):
            K = [(-.75, -.95), (.75, -.95), (.75, -.1), (.68, .35), (.42, .62), (.12, .85), (-.08, 1.15), (-.4, 1.3), (-.68, 1.15), (-.75, .8)]
            plate(K, (), .3, 'black', 'xy', y=.98); plate([(x*1.02, y*1.01) for x, y in K], [[(x*.9, y*.92) for x, y in K]], .03, 'gold', 'xy', y=.99) if False else None
            box(1.42, .3, .06, 0, -1.05, .66, 'black', .01); box(1.24, .16, .03, 0, -1.08, .72, 'ivory', .003); [box(.018, .09, .02, -.58+q*.0345, -1.04, .75, 'black', .003) for q in range(35) if q % 7 not in (2, 6)]
            for x, y in ((-.6, -.7), (.6, -.7), (-.4, .95)): lathe([(.03, 0), (.04, .05), (.035, .1), (.055, .5), (.06, .7)], x, y, 0, 'black', 14)
            with at(-.76, 0, 1.0, ry=-52): plate([(x+.76, y) for x, y in K], (), .025, 'black', 'xy', y=.03)
            tube([(.55, .2, .98), (.12, .25, 1.75)], .012, 'brass', 6); box(.7, .02, .24, 0, -.72, 1.0, 'black', .006); box(.5, .01, .3, 0, -.735, 1.02, 'ivory', .002)
            box(.75, .36, .07, 0, -1.65, .44, 'velvet', .03); [lathe([(.02, 0), (.025, .44)], sx*.32, -1.65+sy*.13, 0, 'black', 8) for sx in (-1, 1) for sy in (-1, 1)]
        with part('it_blatt2', .1, .15, .01, rz=30): notenblatt()
        collider(1.5, 1.1, 1.3, 0, -.45, .0) if False else collider(1.3, .3, 1.3, 0, -1.0, .6); collider(.8, .4, .5, 0, -1.65, 0); collider(1.4, 1.6, .5, 0, .0, .65)
        view('nah_fluegel', 'Unter dem Flügel', (1.75, .2, .95), (.15, .15, .1))
    with at(2.45, 3.75, 1.0):        # Notiz des Konzertmeisters
        with group('VC', 'fluegel'): tube([(0, 0, 0), (0, 0, 1.0)], .014, 'brass', 8); [tube([(0, 0, .14), (.22*C1(a), .22*S1(a), 0)], .012, 'brass', 6) for a in (90, 210, 330)]
        with at(0, -.02, 1.12, rx=-24):
            with group('VC', 'fluegel'): box(.48, .02, .36, 0, .012, -.18, 'mahogany', .006); box(.5, .06, .015, 0, -.02, -.19, 'brass', .003)
            with part('doc_konzertmeister', 0, -.008, 0): quad(.26, .33, mat='canvas_paper')
        collider(.2, .2, 1.2)
    with at(-2.35, 3.42, 1.0):       # Kasten der Souffleuse
        with group('VC', 'fluegel'): box(.8, .1, .06, 0, .0, 0, 'mahogany', .01)
        with part('sec_s3_souffleur', 0, 0, .04): lathe([(.38, 0), (.36, .1), (.28, .22), (.15, .29), (0, .31)], mat='brass', n=24, a0=0, a1=180); [tube([(.375*C1(t), .375*S1(t), .0) for t in range(0, 181, 15)], .014, 'gold', 6)]; box(.76, .02, .03, 0, 0, 0, 'gold', .004)
        view('nah_souffleur', 'Bühnenrand', (0, -1.4, .75), (0, 0, .15))
    # Instrumente am Rand
    prop('Megaphone_01', 5.6, 4.9, 1.0, 40, 1, 2500, False)
    with group('VC', 'fluegel'):
        for x, y, r in ((5.7, 7.6, .42), (6.5, 6.9, .36)):  # Pauken
            lathe([(0, .3), (r*.45, .33), (r*.85, .5), (r, .78), (r*1.03, .8), (r*1.03, .84), (r*.98, .85)], x, y, 1.0, 'copper', 28); lathe([(r*.98, .85), (0, .86)], x, y, 1.0, 'ivory', 28); [tube([(x+r*.9*C1(a), y+r*.9*S1(a), 1), (x+r*.95*C1(a), y+r*.95*S1(a), 1.8)], .014, 'brass', 6) for a in (30, 150, 270)]
            collider(r*1.8, r*1.8, .9, x, y, 1.0)
        with at(5.9, 9.4, 1.0):  # Harfe
            tube([(-.35, 0, .1), (-.42, 0, 1.0), (-.38, 0, 1.75), (-.2, 0, 1.85), (0, 0, 1.68), (.2, 0, 1.6), (.36, 0, 1.62)], .035, 'gold', 10); tube([(-.35, 0, .1), (.36, 0, 1.62)], .06, 'mahogany', 10); box(.8, .3, .1, 0, 0, 0, 'mahogany', .03)
            for k in range(14): t = (k+1)/15; a = Vector((-.35+.71*t, 0, .1+1.52*t)); tube([a, (a.x-.02, 0, 1.62+.12*math.cos(t*4+2.6))], .0025, 'silver', 4, False)
            collider(.9, .4, 1.8)
    for (x, y) in ((-6.2, 9.4), (6.6, 10.6)): prop('wooden_crate_01', x, y, 1.0, 20, .8, 1500)
def lose():
    for i, (m, x, y, z, s) in enumerate((('wooden_stool_01', 7.0, 5.0, 1.02, .9), ('wooden_stool_01', -12.9, .6, .03, .85), ('wicker_basket_01', 8.7, .2, .02, .7), ('vintage_suitcase', 2.3, -12.6, .02, .8), ('brass_vase_01', -3.2, 11.0-1.4, 1.02, .8), ('wooden_bucket_01', -6.8, 8.6, 1.02, .9), ('throw_pillows_01', -8.2, .1, .02, .7))): prop(m, x, y, z, i*37, s, 1500, False, name=f'dyn_{m}_{i}')
def teile():
    with at(0, 0, -60):
        x = [0]
        def L_(n): x[0] += 3; return part('lib_'+n, x[0], 0, 0)
        with L_('notenblatt'): 
            with at(rx=90): notenblatt()
        with L_('stabgriff'): stabgriff()
        with L_('stabspitze'):
            with at(0, 0, -.14): stabspitze()
        with L_('stab'):
            with at(0, 0, -.12): stabgriff(); [None]; 
            with at(0, 0, -.1): stabspitze()
        with L_('taenzerin'):
            with at(0, 0, -.08): taenzerin()
def build():
    R.seed(31); huelle(); decke(); logen(); parkett(); foyer(); musikdose(); echopult(); glaeser(); orchester(); konsole(); notenwand(); garderobe(); orgel(); buehnenbild(); lose(); teile()
    for x, y, z, p in ((-3.4, 4.8, 7.4, 330), (3.4, 4.8, 7.4, 330), (0, 9.6, 7.6, 430), (0, 4.6, 7.0, 170)): lib.lights.append((Vector((x, y, z)), p, (1, .84, .62), .3))
    view('start', 'Foyer', (0, -13.6, 1.65), (0, -4, 2.2)); view('mitte', 'Mittelgang', (0, -8.6, 1.65), (0, 6, 3)); view('vorn', 'Vor der Bühne', (1.6, 1.4, 1.65), (0, 8, 2.4)); view('links', 'Linker Seitengang', (-7.4, -.2, 1.65), (-9.4, -1.6, 1.4)); view('rechts', 'Rechter Seitengang', (7.4, 0, 1.65), (9.6, -1.5, 1.6)); view('hinten', 'Unter den Logen', (-7.2, -4.4, 1.65), (0, 2, 3))
    view('bl', 'Bühne links', (-4.0, 4.6, 2.65), (0, 8, 2.4), 1); view('br', 'Bühne rechts', (3.9, 5.0, 2.65), (0, 8, 2.4), 1); view('orgelplatz', 'Vor der Orgel', (1.2, 10.2, 2.65), (0, 11.5, 2.8), 1); view('ausgang', 'Rechter Orgelflügel', (3.8, 10.2, 2.65), (3.8, 12, 2.5), 1); view('garderobe', 'Garderobe', (-11.3, 1.4, 1.65), (-14, 1, 1.4)); view('foyer', 'Foyer links', (-1.8, -12.2, 1.65), (-4, -12.4, 1.2))
if __name__ == '__main__':
    from pipeline import run
    SEA = (.30, .62, .9)
    amb = [(('AREA', (0, -2.6, 9.2), 620, SEA), dict(size=6, look=(0, -2.6, 0))), (('AREA', (0, 6.5, 9.1), 420, (.35, .55, .95)), dict(size=5, look=(0, 7, 0)))]
    for x, y, z, p in ((0, -12.4, 2.6, 60), (-9.0, -2.2, 2.4, 26), (9.0, -1.5, 2.5, 26), (0, .6, 2.6, 20), (-12.3, 1, 2.4, 60), (0, 10.4, 5.0, 40), (0, 4.2, 4.4, 26), (0, -8.6, 2.6, 22), (-5, 5.6, 4, 16), (3.8, 12.2, 3.2, 8)): amb.append((('POINT', (x, y, z), p, (1, .62, .32)), dict(r=.12)))
    pv = [((0, -8.6, 1.7), (0, 6, 3.6)), ((0, 2.75, 2.05), (0, -8.2, 3.75)), ((0, -13.6, 1.7), (0, -4, 2)), ((-2.45, -12.75, 1.95), (-3.69, -12.75, 1.06)), ((-7.4, -2.25, 1.95), (-9.2, -2.25, 1.1)), ((0, 2.75, 3.45), (0, 6.9, 2)), ((7.3, -1.5, 1.66), (9.7, -1.5, 1.6)), ((-11.9, 1.05, 1.7), (-14.3, 1.05, 1.45)), ((0, 7.75, 3.0), (0, 11.55, 2.86)), ((0, 2.82, 2.75), (0, 4.15, 1.86)), ((-12.2, .3, 1.62), (-12.2, -1.4, 1.2)), ((-4, 1.5, 5), (0, -2.6, 9.6)), ((6, 4.6, 2.65), (-5, 7.5, 2))]
    run('level3', build, amb, (0, -3, 2.6), pv)
