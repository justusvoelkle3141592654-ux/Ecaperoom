"""Level 5 – Das Herz von Abyssia: Kernhalle über drei Stockwerke, vier Erinnerungskammern, Archiv, Kabinett der Gründerin, Aussicht über die Stadt."""
import sys, os
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from level4 import *
RH = 9.0; Z1 = 4.4; Z2 = 8.2; HW = 11.8; PX = -14.2; PR = 4.2; AX0, AX1, AY = 9.4, 17.4, 4.3; BX1 = 22.6; BY = 2.7; KAM = (225, 315, 45, 135)
BUCH = ('leather', 'velvet_teal', 'darkwood', 'red_paint', 'green_paint', 'blue_paint', 'velvet')
def splitter(r, h, x=0, y=0, z=0, mat='crystal', n=6, **k):
    """Kristallnadel mit schräger Spitze."""
    with at(x, y, z, **k): lathe([(r*.86, 0), (r, h*.12), (r*.94, h*.78), (0, h)], mat=mat, n=n, smooth=False)
def buecher(w, h, rr, d=.2, x0=0, z=0, y=0):
    """Eine Reihe Bücher, Rücken zur Person (-Y)."""
    x = x0
    while x < x0+w-.03:
        b = rr.uniform(.028, .06); hh = h*rr.uniform(.72, .96)
        if rr.random() < .1: x += .05
        box(b*.94, d, hh, x+b/2, y, z, rr.choice(BUCH), 0); 
        if rr.random() < .5: box(b*.95, .004, .012, x+b/2, y-d/2-.001, z+hh*.8, 'gold', 0)
        x += b
def regal(w, h, rr, n=5, x=0, d=.34):
    """Bücherregal vor einer Wand bei y=0."""
    box(w, .02, h, x, -.01, 0, 'darkwood', 0, 1)
    for sx in (-1, 1): box(.06, d, h, x+sx*(w/2-.03), -d/2, 0, 'mahogany', .008)
    box(w+.08, d+.05, .1, x, -d/2-.01, h, 'mahogany', .015); box(w+.04, d+.03, .12, x, -d/2-.01, 0, 'mahogany', .01)
    p = (h-.12)/n
    for k in range(n):
        if k: box(w-.1, d-.02, .03, x, -d/2, .12+k*p-.03, 'mahogany', .004)
        buecher(w-.14, p-.07, rr, .2, x-w/2+.07, .12+k*p, -.15)
def bilderrahmen(name, w, h, x, z): 
    with at(x, 0, z): plate(rect(-w/2-.05, -h/2-.05, w/2+.05, h/2+.05), [rect(-w/2, -h/2, w/2, h/2)], .035, 'gold', y=-.035); 
    with part('doc_'+name, x, -.012, z): quad(w, h, mat='canvas_paper')
def in_raum(x, y, rz): return at(x, y, 0, rz=rz)
# ---------------------------------------------------------------- Kernhalle
def kanal(b):
    with orts(b, 0): yield
def halle():
    rillen = []
    for b in KAM:
        s, c = S1(b), C1(b); q = lambda t, r: (s*r+c*t, c*r-s*t); rillen.append([q(-.27, 2.95), q(.27, 2.95), q(.27, 8.6), q(-.27, 8.6)])
    with group('LM', 'halle_boden'):
        plate(circle(RH+.12, 96), [circle(2.6, 64), *rillen], .14, 'marmorfliesen', 'xy', y=0)
        for b in KAM:
            with orts(b, 5.775): box(.54, 5.65, .06, 0, 0, -.42, 'mosaik', 0, 1); [box(.05, 5.65, .4, sx*.295, 0, -.4, 'mosaik', 0, 1) for sx in (-1, 1)]; [box(.6, .05, .4, 0, sy*2.85, -.4, 'mosaik', 0, 1) for sy in (-1, 1)]
        lathe([(2.6, -.5), (0, -.5)], mat='mosaik', n=64); lathe([(2.6, 0), (2.6, -.5)], mat='mosaik', n=64)       # Beckenwand
        lathe([(2.86, 0), (2.86, .3), (2.8, .36), (2.56, .36), (2.5, .3), (2.5, -.1)], mat='marble', n=72)
        lathe([(1.5, -.5), (1.5, .5), (1.4, .58), (1.28, .6), (1.28, .72), (0, .72)], mat='granite', n=8, smooth=False)
        plate(rect(-1.5, -13.2, 1.5, -8.9), (), .14, 'marmorfliesen', 'xy', y=-.001); box(1.3, 5.9, .012, 0, -9.7, 0, 'velvet', .004); [box(.05, 5.9, .016, sx*.62, -9.7, 0, 'gold', 0) for sx in (-1, 1)]
    with group('LM', 'halle_wand'):
        def w(a0, a1, z0, z1, m): bogen([(RH, z1), (RH, z0)], m, a0, a1, max(2, round((a1-a0)/5)))
        off = [(180, 8.4), (90, 7.2), (270, 11), *[(b, 11.2) for b in KAM]]; K = sorted((b-h, b+h) for b, h in off); L = [(K[i][1], K[(i+1) % len(K)][0]+(360 if i == len(K)-1 else 0)) for i in range(len(K))]
        for a0, a1 in L:
            w(a0, a1, 1.05, 3.5, 'plaster_teal'); bogen([(RH, 1.05), (RH-.08, 1.05), (RH-.08, .97), (RH-.04, .95), (RH-.04, .2), (RH-.09, .18), (RH-.09, 0)], 'marble', a0, a1, max(2, round((a1-a0)/4)))
        w(0, 360, 3.5, Z1-.3, 'mosaik'); w(0, 360, Z1, Z2-.2, 'plaster_teal'); w(0, 360, Z2, HW, 'plaster_teal')
        for z in (Z1, Z2):       # Umgänge
            lathe([(RH, z-.3), (7.7, z-.3), (7.55, z-.22), (7.55, z-.06), (7.5, z), (7.62, z), (RH, z)][::-1], mat='marble', n=96); 
        lathe([(RH, HW+.02), (RH-.3, HW+.02), (RH-.36, HW-.14), (RH-.14, HW-.3), (RH, HW-.34)], mat='marble', n=96)
        for sx in (-1, 1):
            with at(sx*1.5, -11, 0, rz=-90*sx): box(4.4, .2, 3.2, 0, .1, 0, 'plaster_teal', 0, 1); wainscot(-2.2, 2.2, 1.0)
        box(3.2, .2, 3.3, 0, -13.3, 0, 'plaster_teal', 0, 1); box(3.4, 4.6, .2, 0, -11.1, 3.2, 'plaster_teal', 0, 1)
    rr = random.Random(8)
    with group('VC', 'halle_oben'):
        for z in (Z1, Z2):       # Geländer und Bücherwände der oberen Stockwerke
            for k in range(48):
                with orts(k*7.5, 7.62, z): lathe([(.03, 0), (.018, .08), (.022, .45), (.016, .86), (.026, .92)], mat='brass', n=8)
            ring(7.62, .03, 0, 0, z+.95, 'mahogany', 96, 8, 'z'); ring(7.62, .012, 0, 0, z+.5, 'brass', 96, 6, 'z'); ring(7.53, 0, 0, 0, z-.12, 'gold', 96, axis='z', sq=(.03, .05))
            for k in range(24):
                b = k*15
                if z == Z1 and any(abs(((b-q+180) % 360)-180) < 20 for q in KAM): continue
                with orts(b, RH-.02, z): 
                    if k % 2 == 0: regal(1.7, 2.7, rr, 4, d=.3)
                    else: box(.2, .12, 3.2, 0, -.06, 0, 'mahogany', .01); box(.28, .16, .12, 0, -.07, 3.0, 'gold', .015)
            for k in range(8):
                with orts(k*45+22.5, RH-.05, z): sconce(2.35)
        for k in range(16):       # Rippen der Kuppel
            b = k*22.5; tube([(S1(b)*(RH-.05)*C1(t), C1(b)*(RH-.05)*C1(t), HW+(RH-2.6)*S1(t)) for t in range(0, 91, 9)], .06, 'brass', 6, False)
        for t in (24, 47, 66): ring((RH-.05)*C1(t), .05, 0, 0, HW+(RH-2.6)*S1(t), 'brass', 72, 6, 'z')
        for b in (15, 30, 60, 75, 105, 120, 150, 165, 195, 210, 240, 255, 285, 300, 330, 345):    # Pfeiler unten
            with orts(b, RH): box(.3, .14, 3.7, 0, -.07, 0, 'marble', .02); box(.38, .2, .16, 0, -.08, 3.7, 'gold', .02); box(.05, .03, 2.6, 0, -.15, .8, 'gold', .005); box(.24, .34, .26, 0, -.16, 3.84, 'marble', .03)
        for b in (15, 165, 195, 345, 67.5, 112.5, 247, 293):
            with orts(b, RH-(.14 if b % 15 == 0 else 0)): sconce(2.3)
        ring(8.35, 0, 0, 0, .004, 'gold', 96, axis='z', sq=(.05, .012)); ring(3.35, 0, 0, 0, .004, 'gold', 72, axis='z', sq=(.05, .012))
        for b in KAM:      # Gitter über den Kanälen
            for k in range(26):
                with orts(b, 3.1+k*.21): box(.56, .035, .03, 0, 0, -.032, 'brass', 0)
            for sx in (-1, 1):
                with orts(b, 5.775): box(.03, 5.65, .02, sx*.27, 0, -.012, 'gold', 0)
            with orts(b, 2.68): box(.5, .4, .06, 0, 0, .36, 'brass', .015); lathe([(.09, 0), (.12, .06), (.1, .16), (0, .2)], 0, 0, .42, 'gold', 16)
        lathe([(0, 2.7), (.05, 2.72), (.11, 2.82), (.09, 2.95), (0, 3.0)], 0, -11.2, 0, 'bulb', 16); tube([(0, -11.2, 3.0), (0, -11.2, 3.2)], .015, 'brass', 6)
        for sx in (-1, 1): box(.3, .5, 3.1, sx*1.42, -8.85, 0, 'marble', .03); box(.36, .56, .14, sx*1.42, -8.85, 3.1, 'gold', .02)
        with at(0, -9.12, 3.36): ornament_(1.8, .3)
        with at(0, -9.08, 3.3, rz=180): text('DAS HERZ', .22, 0, -.02, 0, 'gold', .01)
        for k in range(4):      # Projektoren auf dem ersten Umgang, je einer gegenüber seiner Leinwand
            with orts(KAM[k]+180, 7.62, Z1+.98):
                box(.2, .34, .22, 0, 0, .1, 'brass_dark', .02); lathe([(.05, -.17), (.05, -.27), (.075, -.29), (.075, -.36), (.06, -.36)], 0, 0, .21, 'brass', 20, 'y'); tube([(0, 0, 0), (0, 0, .1)], .03, 'brass', 10); ring(.12, .012, .11, .06, .34, 'gold', 24, 6, 'x'); ring(.1, .012, .11, -.14, .32, 'gold', 24, 6, 'x')
    for k, b in enumerate(KAM):       # Leinwände über den Kammern
        with orts(b, RH-.45, Z1+1.9): rahmen(f'proj_{k}', 2.6, 1.5, 0, 0, 0, 'gold', .05, .06)
    with group('GLASS', 'dom'): lathe([(RH*C1(t), HW+(RH-2.6)*S1(t)) for t in range(0, 91, 9)], mat='glass_sea', n=48)
    for b in range(0, 360, 6):
        if any(abs(((b-q+180) % 360)-180) < h for q, h in ((180, 9), (90, 7.8), (270, 11.6), *[(q, 11.8) for q in KAM])): continue
        with orts(b, RH+.1): collider(1.05, .3, 5)
    for b in range(0, 360, 20):
        with orts(b, 2.72): collider(.98, .34, 1.3)
    for b in KAM:
        with orts(b, 5.775): collider(.6, 5.7, .1, 0, 0, -.1)
    for sx in (-1, 1): collider(.2, 4.6, 3.2, sx*1.6, -11.1, 0); collider(.34, .5, 3.1, sx*1.46, -8.85, 0)
    collider(3.2, .2, 3.2, 0, -13.3, 0); lamp(0, -11.2, 2.7, 110, GOLD, .15, .9)
    prop('potted_plant_04', -1.05, -12.6, 0, 0, .8, 2800, False); box_col(-1.05, -12.6, .35, .35, 1); prop('potted_plant_01', 1.05, -12.6, 0, 0, .8, 2800, False); box_col(1.05, -12.6, .35, .35, 1)
    view('start', 'Eingang', (0, -12.2, 1.65), (0, 0, 3.0)); view('mitte', 'Vor dem Kern', (0, -7.4, 1.65), (0, 0, 3.4)); view('nord', 'Hinter dem Kern', (-1.6, 7.6, 1.65), (0, 0, 3.2)); view('ost', 'Vor dem Archiv', (5.6, .8, 1.65), (9.4, 0, 1.7)); view('west', 'Vor der Plattform', (-5.6, .8, 1.65), (-14, 0, 1.4))
def kern():
    rr = random.Random(17)
    with part('kern', 0, 0, .72):
        for k in range(6): a = k*60; splitter(.34, 10.4-rr.uniform(0, 2.2), .36*S1(a), .36*C1(a), 0, n=6, rx=rr.uniform(-1.4, 1.4), rz=rr.uniform(0, 60))
        splitter(.42, 11.2, 0, 0, 0)
        for k in range(46):
            a = rr.uniform(0, 360); z = rr.uniform(0, 8.6)**1; h = rr.uniform(.5, 1.7)*(1.15 if z < 2 else .8); r = h*rr.uniform(.08, .13)
            with at(.42*S1(a), .42*C1(a), z, rz=-a): splitter(r, h, 0, 0, 0, rx=rr.uniform(-62, -18), n=5+k % 2)
        for k in range(18):
            a = k*20+rr.uniform(-6, 6); splitter(rr.uniform(.05, .1), rr.uniform(.4, 1.0), S1(a)*rr.uniform(.8, 1.1), C1(a)*rr.uniform(.8, 1.1), 0, rx=rr.uniform(-16, 16), rz=rr.uniform(0, 360))
    with group('VC', 'kernkorb'):
        for k in range(8):
            a = k*45+22.5; tube([(1.36*S1(a), 1.36*C1(a), .6), (1.36*S1(a), 1.36*C1(a), 9.4), (1.1*S1(a), 1.1*C1(a), 10.6), (.5*S1(a), .5*C1(a), 11.6)], .035, 'brass', 8, bend=.4)
            with orts(a, 1.36, .6): lathe([(.1, 0), (.1, .08), (.05, .16)], mat='gold', n=14)
        for z in (2.3, Z1, 6.3, Z2, 9.4): ring(1.36, 0, 0, 0, z, 'gold', 64, axis='z', sq=(.05, .13)); [box(.1, .1, .17, 1.38*S1(k*45+22.5), 1.38*C1(k*45+22.5), z-.085, 'brass_dark', .01, rz=-(k*45+22.5)) for k in range(8)]
        ring(.52, .05, 0, 0, 11.6, 'gold', 40, 8, 'z')
        for k in range(8): a = k*45; box(.5, .05, .26, 1.4*S1(a), 1.4*C1(a), .12, 'gold', .01, rz=-a)
    for i, (n, r, z, m) in enumerate((('r', 1.62, 1.75, 'copper'), ('g', 1.78, 1.75, 'brass'), ('b', 1.94, 1.75, 'silver'))):       # drei Farbringe des Finales
        with part('kring_'+n, 0, 0, z+(i-1)*.16): ring(r, 0, mat=m, n=72, axis='z', sq=(.05, .1)); [box(.12, .05, .15, (r+.02)*S1(k*60), (r+.02)*C1(k*60), -.075, 'gold', .01, rz=-k*60) for k in range(6)]
    with group('VC', 'kernkorb'):
        for k in range(6):
            a = k*60+30; tube([(1.36*S1(a), 1.36*C1(a), 2.3), (1.95*S1(a), 1.95*C1(a), 2.3)], .02, 'brass', 8); lathe([(.05, 0), (.08, .04), (.09, .07)], 1.95*S1(a), 1.95*C1(a), 2.27, 'gold', 16)
    collider(3.0, 3.0, 5, 0, 0, 0)
    for z, p in ((2.6, 260), (6.4, 300), (9.8, 300)):
        for a in (0, 120, 240): lib.lights.append((Vector((1.7*S1(a+z*10), 1.7*C1(a+z*10), z)), p*.4, (.45, .92, 1), .35))
    lib.info['halos'].append([*lib.gl(Vector((0, 0, 3.4))), 2.4]); lib.info['halos'].append([*lib.gl(Vector((0, 0, 7.4))), 2.8])
# ---------------------------------------------------------------- Pulte rund um den Kern
def pulte():
    # Finale: großes Pult im Süden
    with at(0, -3.75, 0):
        with group('LM', 'pulte'): pult(2.5, .95, .92, 24, 'marble')
        with auf_pult(.95, .92, 24): rahmen('h8', 2.1, .88, 0, -.02, .5, 'gold', .035, .035)
        with group('VC', 'pulte'):
            for sx in (-1, 1): lathe([(.08, 0), (.1, .05), (.05, .1), (.04, .5), (.1, .56), (0, .6)], sx*1.12, .3, 1.2, 'gold', 18)
        with part('signallampe', .98, .3, 1.8): lathe([(.05, 0), (.11, .02), (.12, .06), (.12, .2), (.1, .26), (.03, .32), (0, .33)], mat='brass', n=20); ring(.085, .014, 0, -.12, .13, 'gold', 24, 6, 'y')
        with at(-.98, .28, 1.8): rahmen('finaltafel_s', .01, .01, 0, 0, 0) if False else None
        view('h8', 'Der Pulsschlag von Abyssia', (0, -1.18, 2.12), (0, .18, 1.08)); view('kern', 'Am Kern', (-.2, -2.1, 1.65), (0, 3.75, 3.4))
    with orts(209, 4.35):       # Notenständer mit der Tafel der Fünf Schläge
        with group('VC', 'pulte'): standfuss(0, 0, 1.02, .025); 
        with at(0, 0, 1.06, rx=-28): 
            with group('VC', 'pulte'): box(.52, .025, .66, 0, .02, 0, 'mahogany', .01); box(.52, .06, .03, 0, -.02, 0, 'brass', .005)
            with part('doc_finaltafel', 0, -.004, .35): quad(.46, .57, mat='canvas_paper')
    # Hängebahn der Erinnerungen
    with orts(150, 4.6):
        with at(rz=0):
            with group('LM', 'pulte'): pult(1.5, .72, .9, 24)
            with auf_pult(.72, .9, 24): rahmen('h2', 1.24, .62, 0, -.02, .38, 'brass', .03, .03)
            dokument('kammertext', .92, 0, 1.0, 8) if False else None
        with group('VC', 'pulte'): standfuss(.98, .1, .98, .03); box(.34, .28, .02, .98, .1, .98, 'mahogany', .006)
        dokument('kammertext', .98, .1, 1.002, 6)
        view('h2', 'Hängebahn der Erinnerungen', (0, -.86, 1.92), (0, .1, 1.04)); collider(.3, .3, 1, .98, .1, 0)
    # Resonanzpult
    with orts(248, 4.3):
        with group('LM', 'pulte'): pult(1.7, .75, .9, 26)
        with auf_pult(.75, .9, 26): rahmen('h5', 1.42, .66, 0, -.02, .4, 'brass', .03, .03)
        with group('VC', 'pulte'):
            for k in range(5): lathe([(0, 0), (.06, .02), (.03, .1), (.05, .22+.05*k), (.09, .3+.05*k), (.085, .3+.05*k), (.04, .22+.05*k)], -.68+k*.34, .28, 1.22, 'gold', 18)
            standfuss(-1.08, .1, .96, .03); box(.34, .28, .02, -1.08, .1, .96, 'mahogany', .006)
        dokument('resonanzheft', -1.08, .1, .982, -8); collider(.3, .3, 1, -1.08, .1, 0)
        view('h5', 'Resonanzpult', (0, -.98, 1.98), (0, .12, 1.06))
    # Kristalltafel im Norden
    with orts(0, RH-.16):
        with group('VC', 'pulte'):
            box(4.3, .1, 3.0, 0, .08, .5, 'slate', .02); box(4.6, .5, .5, 0, -.1, 0, 'marble', .03)
            plate(rect(-2.2, .52, 2.2, 3.5), [rect(-1.9, .74, 1.9, 3.3)], .1, 'gold', y=-.06)
            for sx in (-1, 1):
                for z in (.62, 3.4): stern(.1, sx*2.05, -.09, z, 'brass', 8)
                for k in range(9): splitter(.04+.02*(k % 3), .3+.12*(k % 4), sx*(1.75+.06*k), -.18-.05*(k % 3), .5, rz=k*40, rx=(k % 5-2)*7)
        canvas('h4', 3.8, 2.56, 0, -.02, 2.02); view('h4', 'Kristalltafel', (0, -3.15, 1.95), (0, 0, 2.0)); collider(4.6, .7, 3.4, 0, .02, 0)
        lamp(0, -1.3, 3.9, 60, GOLD, .12, 0)
    with orts(22.6, RH-.06):
        with at(0, 0, 0): bilderrahmen('netzregeln', .5, .62, 0, 1.66)
# ---------------------------------------------------------------- Erinnerungskammern
def sockel(x, y, h=1.02):
    lathe([(.24, 0), (.24, .06), (.18, .1), (.16, .16), (.15, h-.16), (.19, h-.06), (.21, h-.04), (.21, h), (0, h)], x, y, 0, 'marble', 24); ring(.2, .01, x, y, h-.01, 'gold', 28, 6, 'z')
def kammern():
    for k, b in enumerate(KAM):
        Z = f'kammer{k}'; W = ('damast', 'plaster_teal', 'velvet', 'damast_blau')[k] if False else ('mahogany', 'green_paint', 'damast', 'damast_blau')[k]
        with orts(b, RH):
            with group('LM', Z):
                box(3.5, 3.3, .1, 0, 1.55, -.102, ('parkett', 'mosaikboden', 'parkett', 'slate')[k], 0, 1); box(3.7, 3.4, .12, 0, 1.6, 3.4, 'plaster_night' if k == 3 else 'plaster', 0, 1)
                for sx in (-1, 1): box(.12, 3.3, 3.5, sx*1.81, 1.6, 0, W, 0, 1)
                box(3.7, .12, 3.5, 0, 3.26, 0, W, 0, 1)
            with group('VC', Z):
                for sx in (-1, 1): box(.26, .34, 3.3, sx*1.76, .02, 0, 'marble', .03); box(.32, .4, .12, sx*1.76, .02, 3.3, 'gold', .02)
                box(3.9, .34, .3, 0, .02, 3.4, 'marble', .03); 
                with at(0, -.18, 3.55): ornament_(2.4, .22)
                for sx in (-1, 1): box(.05, 3.0, .1, sx*1.74, 1.6, 0, 'gold', .005); box(.05, 3.0, .06, sx*1.74, 1.6, 3.3, 'gold', .005)
                box(3.4, .05, .06, 0, 3.18, 3.3, 'gold', .005)
                for j in range(3): sockel((j-1)*.98, 1.95)
                lathe([(0, 2.72), (.06, 2.74), (.13, 2.86), (.1, 2.98), (0, 3.02)], 0, 1.4, 0, 'bulb', 16); tube([(0, 1.4, 3.02), (0, 1.4, 3.4)], .014, 'brass', 6)
            for j in range(3): anchor(f'h2_{k}_{j}', (j-1)*.98, 1.95, 1.02)
            with at(0, 3.19, 0): rahmen(f'h2_t{k}', 2.5, .72, 0, 0, 2.42, 'gold', .04, .045)
            collider(3.5, .24, 1.1, 0, 1.95, 0); collider(3.6, .2, 3.4, 0, 3.3, 0); [collider(.2, 3.3, 3.4, sx*1.86, 1.6, 0) for sx in (-1, 1)]
            lamp(0, 1.3, 2.6, 95, GOLD if k != 3 else (.8, .85, 1), .14, .8); view(f'nah_kammer{k}', ('Kammer der Zeit', 'Kammer des Lichts', 'Kammer des Klangs', 'Kammer des Raums')[k], (0, -.9, 1.7), (0, 2.6, 1.6))
            with group('VC', Z): einrichtung(k)
def einrichtung(k):
    if k == 0:       # Bahnsteig im Kleinen
        for sx in (-1, 1):
            with at(sx*1.72, 2.55, 1.9, rz=-90*sx): lathe([(.34, 0), (.38, -.04), (.36, -.1), (.32, -.1), (.32, -.04), (0, -.04)], mat='brass', n=36, axis='y'); lathe([(0, -.05), (.31, -.05)][::-1], mat='ivory', n=36, axis='y'); [box(.014, .006, .05 if q % 3 else .09, .27*S1(q*30), -.056, .27*C1(q*30)-.03, 'black', 0) for q in range(12)]; box(.022, .008, .2, 0, -.062, 0, 'black', 0, ry=40); box(.016, .008, .27, 0, -.066, 0, 'black', 0, ry=-60)
        with at(-1.72, 1.0, 1.7, rz=90):
            for (x, z, t) in ((0, 0, 24), (.29, .1, 14), (-.24, .22, 18)):
                with at(x, -.03, z): gear(t, 'brass', .02, .03, .04)
        prop('vintage_suitcase', 1.3, .9, 0, 70, .9, 2500, False); prop('vintage_suitcase', 1.32, .88, ph('vintage_suitcase')[1].z*.9, 95, .7, 2500, False); prop('mantel_clock_01', -1.45, 2.9, 0, 20, 1, 2500, False) if False else None
        for sx in (-1, 1): box(.07, 3.1, .02, sx*.36, 1.55, 0, 'steel', .004)
        [box(1.0, .14, .012, 0, .2+q*.42, 0, 'darkwood', .004) for q in range(8)]
    if k == 1:       # Garten
        with at(0, 2.85, 0): beet([(-1.7, -.35), (1.7, -.35), (1.7, .3), (-1.7, .3)], .4)
        for q in range(9): x = -1.5+q*.375; fern(x, 2.9, .36, .5+.16*(q % 3), 9, ('leaf', 'leaf2', 'leaf3')[q % 3])
        for q in range(8): bluete(-1.4+q*.4, 2.68, .52+.1*(q % 3), ('pet_blau', 'pet_rosa', 'pet_weiss', 'pet_orange')[q % 4], .09)
        for sx in (-1, 1): ranke([(sx*1.7, .4, 0), (sx*1.72, .6, 1.1), (sx*1.7, 1.2, 2.0), (sx*1.72, 2.2, 2.7), (sx*1.7, 3.0, 3.1)], 16, .9); topf(sx*1.42, .75, 0, .2, .36, 'copper'); busch(sx*1.42, .75, .3, .55, 'leaf2', 14, .5)
    if k == 2:       # Konzertsaal
        for q in range(9): h = 1.2+.16*(4-abs(q-4)); lathe([(.045, 0), (.045, .1), (.055, .14), (.055, h), (.048, h)], -1.0+q*.25, 3.08, .1, 'gold' if q % 2 == 0 else 'brass', 14)
        box(2.4, .24, .1, 0, 3.08, 0, 'mahogany', .015)
        for sx in (-1, 1):
            with at(sx*1.35, .85, 0, rz=sx*20): standfuss(0, 0, 1.05, .02); box(.46, .03, .34, 0, 0, 1.02, 'mahogany', .006, rx=-20); quad(.2, .27, -.11, -.055, 1.21, 'paper', rx=-20); quad(.2, .27, .11, -.055, 1.21, 'paper', rx=-20)
            with at(sx*1.74, 1.6, 0, rz=-90*sx): [box(.42, .05, 2.4, x, -.03, .7, 'velvet', .02) for x in (-1.1, 1.0)]
    if k == 3:       # Sternwarte
        for sx in (-1, 1):
            with at(sx*1.74, 1.5, 1.75, rz=-90*sx): plate([(.42*C1(t), .85*S1(t)) for t in range(0, 360, 10)], (), .02, 'spiegel', y=-.03); plate([(.48*C1(t), .92*S1(t)) for t in range(0, 360, 10)], [[(.41*C1(t), .84*S1(t)) for t in range(0, 360, 10)]], .05, 'gold', y=-.05)
        rr = random.Random(3); P = [(rr.uniform(-1.6, 1.6), rr.uniform(.3, 1.4)) for _ in range(9)]
        for x, z in P: stern(rr.uniform(.03, .07), x, 3.17, z)
        with at(0, 1.5, 3.05): [ring(.5+.16*q, 0, mat='gold', n=48, axis='z', sq=(.016, .03)) for q in range(3)]; [lathe([(.05*S1(t), -.05*C1(t)) for t in range(0, 181, 20)], (.5+.16*q)*S1(q*130), (.5+.16*q)*C1(q*130), 0, ('copper', 'blue_paint', 'gold')[q], 14) for q in range(3)]
        prop('vintage_microscope', 1.4, .8, 0, -30, 1.6, 3000, False) if False else prop('wooden_stool_01', 1.35, .8, 0, 0, .8, 1500, False); prop('binoculars', 1.35, .8, ph('wooden_stool_01')[1].z*.8, 40, 1, 2000, False)
# zwölf Erinnerungsstücke, Drehpunkt auf der Standfläche
def dinge():
    D = [ding_uhr, ding_karte, ding_pfeife, ding_kanne, ding_bluete, ding_tuete, ding_gabel, ding_noten, ding_takt, ding_lupe, ding_stern, ding_spiegel]; V0 = [4, 1, 8, 0, 11, 5, 6, 3, 10, 9, 2, 7]
    for p, i in enumerate(V0):
        with orts(KAM[p//3], RH):
            with part(f'h2_o{i}', (p % 3-1)*.98, 1.95, 1.02): D[i]()
def ding_uhr():
    with at(0, .02, .17, rx=-12): lathe([(0, .02), (.12, .02), (.135, 0), (.13, -.025), (.115, -.025), (.115, -.012), (0, -.012)], mat='gold', n=40, axis='y'); lathe([(0, -.014), (.113, -.014)][::-1], mat='ivory', n=40, axis='y'); [box(.006, .003, .02, .095*S1(q*30), -.017, .095*C1(q*30)-.01, 'black', 0) for q in range(12)]; box(.008, .004, .06, 0, -.019, 0, 'black', 0, ry=50); box(.006, .004, .085, 0, -.021, 0, 'black', 0, ry=-20); lathe([(.02, 0), (.022, .03), (0, .034)], 0, 0, .135, 'gold', 14); ring(.03, .006, 0, 0, .185, 'gold', 20, 6)
    box(.16, .09, .03, 0, .02, 0, 'velvet', .008)
def ding_karte(): box(.3, .1, .03, 0, .02, 0, 'mahogany', .006); quad(.34, .2, 0, 0, .13, 'canvas_paper', rx=-10); box(.34, .006, .2, 0, .006, .03, 'ivory', .001, rx=-10); [box(.24-.05*q, .003, .012, -.02*q, -.004-.0, .17-q*.035, 'red_paint' if q == 0 else 'black', 0, rx=-10) for q in range(3)]
def ding_pfeife():
    lathe([(0, -.045), (.055, -.045), (.06, -.038), (.06, .038), (.055, .045), (0, .045)], -.05, 0, .09, 'silver', 28, 'y'); box(.17, .06, .04, .07, 0, .108, 'silver', .006); box(.03, .05, .006, -.0, 0, .149, 'black', 0); ring(.022, .004, -.12, 0, .1, 'gold', 18, 6); box(.14, .1, .03, -.03, 0, 0, 'velvet', .008)
def ding_kanne():
    lathe([(0, 0), (.12, 0), (.125, .01), (.11, .2), (.1, .22), (.09, .22), (.1, .19)], mat='copper', n=28); tube([(.1, 0, .05), (.22, 0, .14), (.29, 0, .27)], .016, 'copper', 10, bend=.05); lathe([(.016, 0), (.05, .05), (.045, .055), (0, .05)], .29, 0, .27, 'copper', 16); tube([(-.1, 0, .18), (-.19, 0, .2), (-.18, 0, .08), (-.115, 0, .04)], .01, 'brass', 8, bend=.04); tube([(-.08, 0, .21), (0, 0, .33), (.08, 0, .21)], .01, 'brass', 8, bend=.06)
def ding_bluete():
    lathe([(.09, 0), (.09, .02), (.02, .05)], mat='gold', n=20); tube([(0, 0, .04), (.02, 0, .15), (0, 0, .26)], .008, 'glas_farbe', 8)
    for q in range(8): blade(.13, .07, 40, 40, 0, 0, .25, q*45, 'glas_farbe', 6)
    lathe([(0, 0), (.02, .01), (.014, .04), (0, .05)], 0, 0, .25, 'pet_gelb', 12)
def ding_tuete(): box(.2, .06, .27, 0, 0, 0, 'paper', .012); box(.21, .065, .05, 0, 0, .24, 'green_paint', .008); box(.12, .003, .1, 0, -.032, .09, 'green_paint', 0); [lathe([(0, 0), (.012, .004), (0, .016)], .13+.03*q, -.06+.03*q, 0, 'bark', 8) for q in range(3)]
def ding_gabel():
    box(.16, .1, .06, 0, 0, 0, 'mahogany', .008); tube([(0, 0, .05), (0, 0, .15)], .009, 'steel', 10); tube([(-.035, 0, .36), (-.035, 0, .18), (0, 0, .145), (.035, 0, .18), (.035, 0, .36)], .009, 'steel', 10, bend=.03)
def ding_noten(): quad(.24, .32, 0, 0, .19, 'paper', rx=-12); box(.24, .006, .32, 0, .006, .03, 'ivory', .001, rx=-12); [box(.2, .003, .003, 0, -.001-.0*q, .08+q*.012+(q//5)*.03, 'black', 0, rx=-12) for q in range(15)]; [lathe([(0, 0), (.008, .004), (0, .008)], -.08+q*.032, -.01+.01*(q % 3), .1+.03*(q % 4), 'black', 8) for q in range(6)]; box(.26, .1, .03, 0, .02, 0, 'mahogany', .006)
def ding_takt():
    box(.4, .09, .03, 0, 0, 0, 'velvet', .01)
    with at(-.17, 0, .06, ry=84): lathe([(0, -.05), (.016, -.04), (.022, 0), (.012, .04), (.005, .05), (.003, .36), (0, .362)], mat='ivory', n=14)
def ding_lupe():
    with at(0, 0, .22, rx=-14): ring(.09, .01, mat='brass', n=36); lathe([(0, .004), (.082, .002), (.082, -.002), (0, -.008)], mat='glas_farbe', n=32, axis='y'); lathe([(.012, -.09), (.017, -.13), (.016, -.2), (.01, -.215)][::-1], mat='mahogany', n=14)
    box(.12, .1, .03, 0, .03, 0, 'mahogany', .006)
def ding_stern(): quad(.36, .26, 0, 0, .16, 'night', rx=-12); box(.36, .006, .26, 0, .006, .03, 'ivory', .001, rx=-12); [stern(.018 if q % 3 else .03, -.14+q*.036, -.016-.003*(q % 5)-.006, .08+.04*((q*3) % 5), 'gold', 5, .002) for q in range(8)]; box(.3, .1, .03, 0, .02, 0, 'mahogany', .006)
def ding_spiegel():
    with at(0, 0, .24, rx=-12): plate([(.085*C1(t), .11*S1(t)) for t in range(0, 360, 12)], (), .006, 'spiegel', y=-.008); plate([(.105*C1(t), .13*S1(t)) for t in range(0, 360, 12)], (), .014, 'gold', y=0); lathe([(.012, 0), (.016, .06), (.012, .1), (.02, .12)], 0, 0, -.24, 'gold', 14)
    box(.14, .1, .03, 0, .03, 0, 'velvet', .008)
# ---------------------------------------------------------------- Archiv der Stimmen
def archiv():
    rr = random.Random(12); W = AX1-AX0; mx = (AX0+AX1)/2
    with group('LM', 'archiv'):
        box(W+.6, 2*AY+.2, .1, mx-.2, 0, -.1, 'parkett', 0, 1); box(W+.6, 2*AY+.4, .12, mx-.2, 0, 4.1, 'plaster', 0, 1); box(4.4, 3.0, .014, 13.4, 0, 0, 'damast', .004)
        with at(mx, AY, 0): box(W+.2, .12, 4.1, 0, .06, 0, 'plaster_red', 0, 1)
        with at(mx, -AY, 0, rz=180): box(W+.2, .12, 4.1, 0, .06, 0, 'plaster_red', 0, 1)
        with at(AX0, 0, 0, rz=90): [box(AY-1.1, .3, 4.1, s*(AY+1.1)/2, .1, 0, 'plaster_red', 0, 1) for s in (-1, 1)]; box(2.2, .3, 1.4, 0, .1, 2.7, 'plaster_red', 0, 1)
        with at(AX1, 0, 0, rz=-90): [box(AY-.98, .16, 4.1, s*(AY+.98)/2, .08, 0, 'plaster_red', 0, 1) for s in (-1, 1)]; box(1.96, .16, 1.7, 0, .08, 2.4, 'plaster_red', 0, 1)
    with group('VC', 'archiv'):
        for s in (-1, 1): box(.5, .2, 2.7, 9.2, s*1.06, 0, 'marble', .02)
        box(.56, 2.4, .22, 9.2, 0, 2.7, 'marble', .02)
        with at(8.9, 0, 3.1, rz=-90): text('ARCHIV DER STIMMEN', .17, 0, 0, 0, 'gold', .012)
        for y in (-AY+.02, AY-.02): box(W, .08, .14, mx, y, 3.94, 'gold', .01)
        for x in (AX0+1.3, AX0+4, AX0+6.7): box(.18, 2*AY, .16, x, 0, 3.92, 'mahogany', .015)
        # Regale: Ostwand beiderseits der Tür, Westwand, Restflächen
        for s in (-1, 1):
            with at(AX1-.02, s*2.65, 0, rz=-90): regal(2.5, 3.5, rr, 7)
            with at(AX0+.32, s*2.7, 0, rz=90): regal(2.4, 3.5, rr, 7)
        for x in (AX0+.95, AX1-.95):
            for s in (-1, 1):
                with at(x, s*AY, 0, rz=0 if s > 0 else 180): regal(1.0, 3.5, rr, 7)
        # Leiter
        with at(16.6, 2.4, 0, rz=-90, rx=0):
            with at(0, .1, 0, rx=-9): [tube([(sx*.22, -.75, 0), (sx*.22, -.75, 3.2)], .02, 'mahogany', 8) for sx in (-1, 1)]; [tube([(-.22, -.75, .3+q*.32), (.22, -.75, .3+q*.32)], .014, 'mahogany', 8) for q in range(9)]
    for s in (-1, 1): collider(.4, 2.5, 3.5, AX1-.2, s*2.65, 0); collider(.4, AY-1.1, 3.5, AX0+.12, s*(AY+1.1)/2, 0); collider(W, .2, 4, mx, s*(AY+.1), 0); [collider(1.0, .4, 3.5, x, s*(AY-.18), 0) for x in (AX0+.95, AX1-.95)]
    collider(.3, 2.2, 1.4, 9.2, 0, 2.75)
    # H1: Walzenschrank Nordwand
    with at(mx, AY, 0):
        with group('VC', 'archiv'):
            box(4.6, .42, 1.0, 0, -.21, 0, 'mahogany', .015); box(4.7, .5, .05, 0, -.23, 1.0, 'marble', .012); box(4.6, .3, .7, 0, -.15, 2.72, 'mahogany', .015); box(4.75, .4, .1, 0, -.18, 3.42, 'mahogany', .02)
            for sx in (-1, 1): box(.62, .3, 1.68, sx*1.99, -.15, 1.05, 'mahogany', .012)
            def lade(x, z, w=.3, h=.24, y=-.42): box(w-.03, .025, h-.03, x, y-.006, z, 'mahogany', .006); lathe([(0, -.03), (.014, -.026), (.016, 0)], x, y-.016, z+h*.36, 'brass', 10, 'y'); box(.1, .006, .05, x, y-.022, z+h*.55, 'brass', .002)
            for r in range(3):
                for c in range(14): lade(-2.1+c*.323, .08+r*.3, .32, .29)
            for r in range(2):
                for c in range(14): lade(-2.1+c*.323, 2.76+r*.32, .32, .31, -.3)
            for sx in (-1, 1):
                for r in range(5): 
                    if not (sx > 0 and r == 2): lade(sx*1.99, 1.1+r*.32, .5, .31, -.3)
        rahmen('h1', 3.24, 1.3, 0, -.1, 2.0, 'gold', .04, .04)
        with part('sec_s5_leer', 1.99, -.3, 1.74): box(.47, .025, .28, 0, -.006, 0, 'mahogany', .006); lathe([(0, -.035), (.016, -.03), (.018, 0)], 0, -.016, .1, 'gold', 12, 'y'); box(.42, .26, .2, 0, .14, .03, 'darkwood', .003)
        view('h1', 'Walzenschrank', (0, -2.0, 1.95), (0, 0, 1.9)); view('nah_schrank', 'Schubfächer rechts', (1.6, -1.5, 1.75), (2.0, 0, 1.75)); collider(4.7, .5, 3.4, 0, -.23, 0); lamp(0, -1.5, 3.3, 70, GOLD, .1, .4)
        for i in range(5):
            with part(f'doc_walze{i+1}', -1.56+i*.78, -.25, 1.05): 
                with at(s=.55): walze('')
                box(.12, .004, .08, 0, -.092, .005, 'ivory', 0)
    # H3: Kupferbuch Südwand
    with at(mx, -AY, 0, rz=180):
        with group('VC', 'archiv'):
            box(4.6, 1.0, .7, 0, -.5, 0, 'mahogany', .02); box(4.7, 1.08, .06, 0, -.53, .7, 'marble', .015)
            with at(0, -.74, .76, rx=-15): box(3.9, .1, 1.7, 0, .1, 0, 'copper', .03); [box(1.86, .05, 1.6, s*.95, .035, .05, 'ivory', .01) for s in (-1, 1)]
            for sx in (-1, 1): lathe([(.1, 0), (.12, .05), (.05, .12), (.04, .8), (.09, .9)], sx*2.15, -.4, .76, 'gold', 18)
        with at(0, -.74, .76, rx=-15): rahmen('h3', 3.5, 1.4, 0, 0, .86, 'copper', .025, .03)
        for sx in (-1, 1):
            with group('VC', 'archiv'): lathe([(0, 0), (.09, .02), (.11, .12), (.07, .22), (0, .24)], sx*2.15, -.4, 1.66, 'bulb', 16)
            lamp(sx*2.0, -.8, 1.9, 34, GOLD, .08, .5)
        view('h3', 'Die mechanische Chronik', (0, -2.75, 1.95), (0, -.5, 1.55)); collider(4.7, 1.12, 2.4, 0, -.56, 0)
        with group('VC', 'archiv'): box(.5, .03, .6, 2.62, -.03, 1.4, 'mahogany', .01)
        with part('doc_chroniknotiz', 2.62, -.05, 1.7): quad(.38, .48, mat='canvas_paper')
    with at(AX1-1.95, AY, 0): bilderrahmen('kalender', .72, .9, .0, 1.75) if False else None
    with at(mx-2.75, AY, 0):
        with group('VC', 'archiv'): box(.6, .03, .8, -.02, -.02, 1.35, 'mahogany', .01)
        with part('doc_kalender', -.02, -.04, 1.75): quad(.52, .7, mat='canvas_paper')
    # Hörtisch in der Mitte
    with at(13.4, 0, 0):
        prop('round_wooden_table_01', 0, 0, 0, 0, 1.1, 2600); zt = ph('round_wooden_table_01')[1].z*1.1
        with part('doc_ton_archiv', -.12, .05, zt): walze('')
        prop('vintage_oil_lamp', .32, .2, zt, 0, 1, 2500, False); prop('tea_set_01', .25, -.25, zt, 30, .8, 2600, False); lamp(.32, .2, zt+.3, 20, GOLD, .05, .4)
        for a in (70, 190, 310): prop('ArmChair_01', 1.45*S1(a), 1.45*C1(a), 0, 180-a, .92, 3600)
    prop('Chandelier_02', 13.4, 0, 4.1-ph('Chandelier_02')[1].z*.8, 0, .8, 4500, False); lamp(13.4, 0, 3.2, 170, GOLD, .25, .9)
    for x, y, m, s in ((10.4, 1.7, 'potted_plant_02', .7), (10.4, -1.7, 'potted_plant_02', .7), (16.4, -1.5, 'marble_bust_01', 1)):
        if m == 'marble_bust_01':
            with group('VC', 'archiv'): sockel(x, y, 1.1)
            prop(m, x, y, 1.1, 90, 1, 3500, False)
        else: prop(m, x, y, 0, 0, s, 2800, False)
        box_col(x, y, .36, .36, 1.3)
    prop('vintage_telephone_wall_clock', 9.62, 1.0, 1.4, 90, 1, 3000, False) if False else None
    for i, (m, x, y, z, s) in enumerate((('wooden_stool_01', 15.3, 2.9, .02, .85), ('book_encyclopedia_set_01', 13.2, .3, .9, .01), ('wicker_basket_01', 11.2, -3.0, .02, .7), ('throw_pillows_01', 12.1, .5, .6, .6))):
        if s > .1: prop(m, x, y, z, i*40, s, 1500, False, name=f'dyn_{m}_{i}')
    view('archiv', 'Im Archiv', (10.4, -.6, 1.65), (15, .6, 1.6))
# ---------------------------------------------------------------- Kabinett der Gründerin
def kabinett5():
    mx = (AX1+BX1)/2; rr = random.Random(31); W = BX1-AX1
    with at(AX1, 0, 0, rz=-90):
        for k, sx in (('l', -1), ('r', 1)):
            with part(f'door_kabinett_{k}', sx*.88, .04, .02):
                g = -sx; box(.87, .07, 2.36, g*.44, 0, 0, 'mahogany', .012)
                for z, h in ((.15, .8), (1.1, 1.1)): [plate(rect(g*.44-.32, z, g*.44+.32, z+h), [rect(g*.44-.27, z+.05, g*.44+.27, z+h-.05)], .02, 'gold', y=y) for y in (-.05, .03)]
                lathe([(0, -.075), (.025, -.07), (.028, -.03)], g*.8, 0, 1.05, 'brass', 14, 'y')
        anchor('door_kabinett', 0, 0, 0)
        with group('VC', 'kabinett'): [box(.16, .3, 2.45, s*.96, .06, 0, 'marble', .02) for s in (-1, 1)]; box(2.1, .3, .16, 0, .06, 2.4, 'marble', .02); box(1.0, .02, .24, 0, -.12, 2.62, 'brass', .006)
        canvas('schild_kab', .94, .2, 0, -.135, 2.74)
    with group('LM', 'kabinett'):
        box(W+.2, 2*BY+.2, .1, mx+.1, 0, -.1, 'woodfloor', 0, 1); box(W+.2, 2*BY+.2, .12, mx+.1, 0, 3.0, 'plaster', 0, 1); box(3.0, 2.2, .014, mx-.2, -.2, 0, 'velvet_teal', .004)
        with at(mx, BY, 0): box(W, .12, 3.0, 0, .06, 0, 'plaster_teal', 0, 1); wainscot(-W/2, W/2, .95)
        with at(mx, -BY, 0, rz=180): box(W, .12, 3.0, 0, .06, 0, 'plaster_teal', 0, 1); wainscot(-W/2, W/2, .95)
        with at(BX1, 0, 0, rz=-90): plate(rect(-BY, 0, BY, 3.0), [[(1.2*C1(t), 1.65+1.05*S1(t)) for t in range(0, 360, 10)]], .16, 'plaster_teal', y=0)
        with at(AX1+.16, 0, 0, rz=90): [box(BY-.98, .04, 3.0, s*(BY+.98)/2, 0, 0, 'plaster_teal', 0, 1) for s in (-1, 1)]; box(1.96, .04, .6, 0, 0, 2.4, 'plaster_teal', 0, 1)
    with group('VC', 'kabinett'):
        with at(BX1, 0, 1.65, rz=-90):       # Bullauge aufs Meer
            plate([(1.32*C1(t), 1.17*S1(t)) for t in range(0, 360, 10)], [[(1.17*C1(t), 1.02*S1(t)) for t in range(0, 360, 10)]], .22, 'brass', y=-.05); [box(.04, .05, 2.05, x, .05, -1.02, 'brass', .005) for x in (-.4, .4)]; bolts([(1.245*C1(t), -.06, 1.095*S1(t)) for t in range(0, 360, 20)], .02)
        with at(AX1+.18, 1.85, 0, rz=90): regal(1.5, 2.3, rr, 5)
        with at(AX1+.18, -1.85, 0, rz=90): regal(1.5, 2.3, rr, 5)
        # Garderobe mit Mantel
        with at(18.6, BY-.02, 0): box(1.3, .04, .5, 0, -.08, 1.55, 'mahogany', .01); [tube([(x, -.08, 1.78), (x, -.2, 1.76), (x, -.21, 1.84)], .012, 'brass', 8, bend=.02) for x in (-.45, 0, .45)]; lathe([(.02, 0), (.2, .01), (.21, .03), (.12, .05), (.115, .13), (0, .15)], .45, -.22, 1.83, 'leather', 24)
    with at(18.6, BY-.02, 0):
        with part('sec_s5_mantel', -.12, -.23, 1.76):
            R0 = [(.05, 0), (.13, -.07), (.2, -.16), (.2, -.45), (.19, -.7), (.24, -1.18)]
            with at(s=1):
                lathe([(r, z) for r, z in R0][::-1], mat='blue_paint' if False else 'velvet_teal', n=20); 
                for sx in (-1, 1): tube([(sx*.16, 0, -.1), (sx*.24, -.01, -.4), (sx*.23, -.02, -.72)], .06, 'velvet_teal', 10, bend=.1); box(.1, .02, .08, sx*.1, -.215, -.72, 'velvet_teal', .008)
                [lathe([(0, -.012), (.014, -.008), (.016, 0)], .03, -.2-.004*q, -.3-q*.16, 'gold', 10, 'y') for q in range(4)]; lathe([(.06, 0), (.1, .03), (.09, .06), (.05, .04)], 0, 0, -.06, 'bark', 16)
    with group('GLASS', 'kabinett'):
        with at(BX1+.08, 0, 1.65, rz=-90): plate([(1.18*C1(t), 1.03*S1(t)) for t in range(0, 360, 10)], (), 0, 'glass_sea', y=0)
    # Schreibtisch vor dem Fenster, Rahmen mit Buchstabenquadrat
    with at(21.4, 0, 0, rz=-90):
        with group('VC', 'kabinett'):
            box(2.3, 1.0, .06, 0, 0, .74, 'mahogany', .015); [box(.5, .86, .72, sx*.85, 0, .02, 'mahogany', .015) for sx in (-1, 1)]; box(1.5, .74, .008, 0, -.04, .8, 'velvet', .002)
            for sx in (-1, 1):
                for z in (.08, .3, .52): box(.42, .02, .19, sx*.85, -.44, z, 'mahogany', .008); lathe([(0, -.03), (.018, -.025), (.02, 0)], sx*.85, -.45, z+.09, 'gold', 12, 'y')
            lathe([(0, 0), (.05, .003), (.055, .08), (.05, .085)], .92, .25, .8, 'brass', 14); [tube([(.92+.02*C1(a), .25+.02*S1(a), .82), (.92+.06*C1(a), .25+.05*S1(a), 1.0)], .004, 'ivory', 5) for a in (0, 130, 250)]
            for z in range(3): box(.26, .18, .035, -.95, .28, .8+z*.036, BUCH[z], .003, rz=z*9)
        with at(0, -.14, .82, rx=-62): rahmen('h7', 1.14, .57, 0, 0, .34, 'gold', .03, .035)
        dokument('drehzettel', -.92, -.18, .805, 10, True, .22, .28); view('h7', 'Schreibtisch der Gründerin', (0, -.6, 1.86), (0, .14, 1.0))
        with at(.95, -.15, .8): lathe([(.09, 0), (.09, .02), (.02, .05), (.016, .34)], mat='brass', n=20); lathe([(.05, .44), (.16, .32)][::-1], mat='green_paint', n=24)
        lamp(.95, -.2, 1.15, 26, GOLD, .06, .5); collider(2.3, 1.0, .84, 0, 0, 0)
        prop('dining_chair_02', -.1, -1.0, 0, 200, 1, 3000, False) if False else None
    with at(mx-.3, -BY, 0, rz=180):
        prop('Sofa_01', -.2, -.55, 0, 0, .8, 3500)
        with at(0, -.06, 0): [bilderrahmen(n, .3, .22, x, 1.7) for n, x in (('foto_kern', -.75), ('foto_kabinett', .35))]
    with at(19.9, BY, 0):
        prop('vintage_cabinet_01', .9, -.3, 0, 0, .9, 2800); z = ph('vintage_cabinet_01')[1].z*.9
    prop('side_table_01', 18.2, -1.0, 0, 0, .9); z = ph('side_table_01')[1].z*.9
    with at(18.2, -1.0, 0, rz=60):
        with part('doc_ton_helene5', 0, 0, z): walze('')
    prop('dutch_ship_medium', 21.9, 2.0, 1.2, 60, .25, 4500, False) if False else None
    with group('VC', 'kabinett'): lathe([(0, 2.4), (.09, 2.43), (.18, 2.56), (.14, 2.72), (0, 2.76)], mx-.2, -.1, 0, 'bulb', 18); tube([(mx-.2, -.1, 2.76), (mx-.2, -.1, 3.0)], .014, 'brass', 6)
    lamp(mx-.2, -.1, 2.35, 120, GOLD, .16, .8); prop('potted_plant_01', 22.0, -2.1, 0, 0, .75, 2800, False); box_col(22.0, -2.1, .35, .35, 1)
    for s in (-1, 1): collider(W+.2, .2, 3, mx, s*(BY+.1), 0); collider(.3, BY-.96, 3, AX1+.08, s*(BY+.96)/2, 0); collider(.4, 1.5, 2.3, AX1+.36, s*1.85, 0)
    collider(.3, 2*BY, 3, BX1+.1, 0, 0); view('kabinett', 'Im Kabinett', (18.3, -.3, 1.65), (22.4, .2, 1.4)); view('nah_garderobe', 'Garderobe', (18.6, .9, 1.6), (18.6, 2.6, 1.3))
# ---------------------------------------------------------------- Aussichtsplattform
def plattform():
    with group('LM', 'plattform'):
        plate(circle(PR+.1, 64, PX, 0), (), .16, 'marmorfliesen', 'xy', y=0); box(2.6, 3.0, .16, -9.85, 0, -.161, 'marmorfliesen', 0, 1)
        for s in (-1, 1): box(1.9, .2, 3.1, -9.9, s*1.55, 0, 'marble', .01)
        box(2.0, 3.3, .2, -9.9, 0, 3.1, 'marble', .01)
    a0, a1 = 108, 432
    with group('VC', 'plattform'):
        for k in range(19):
            b = a0+(a1-a0)*k/18; tube([(PX+S1(b)*PR, C1(b)*PR, 0), (PX+S1(b)*PR, C1(b)*PR, 2.7), *[(PX+S1(b)*PR*C1(t), C1(b)*PR*C1(t), 2.7+2.6*S1(t)) for t in range(15, 91, 15)]], .045, 'brass', 8, False)
        for z, r in ((.02, .06), (1.0, .035), (2.7, .06)): tube([(PX+x, y, z) for x, y in arc(PR, a0, a1, 72)], r, 'gold' if z == 1.0 else 'brass', 8)
        for t in (30, 60): ring(PR*C1(t), .035, PX, 0, 2.7+2.6*S1(t), 'brass', 60, 6, 'z')
        lathe([(0, -.25), (.2, -.2), (.34, 0), (.25, .1)], PX, 0, 5.3, 'gold', 20); ring(3.4, 0, PX, 0, .004, 'gold', 64, axis='z', sq=(.05, .012))
        for b in (150, 180, 215, 270, 325, 0, 30): 
            if b not in (0, 180): 
                with orts(b, PR-.35, 0, PX): bank_(1.1)
        # Unterbau der Halbkugel, von außen sichtbar
        lathe([(0, -2.6), (1.4, -2.2), (3.4, -1.0), (PR+.1, -.16)], PX, 0, 0, 'brass_dark', 32)
    with group('GLASS', 'plattform'):
        bogen([(PR, 2.7), (PR, 0)], 'glass_sea', a0, a1, 54, PX); lathe([(PR*C1(t), 2.7+2.6*S1(t)) for t in range(0, 91, 10)], PX, 0, 0, 'glass_sea', 48)
    for k in range(27):
        b = a0+(a1-a0)*(k+.5)/27
        with orts(b, PR+.1, 0, PX): collider(.95, .24, 2.7)
    for s in (-1, 1): collider(2.0, .24, 3.1, -9.9, s*1.56, 0)
    # H6: Stadtmodell
    with at(PX, 0, 0, rz=90):
        with group('LM', 'plattform'): lathe([(1.25, 0), (1.25, .1), (1.1, .16), (.7, .26), (.6, .4), (.7, .6), (1.2, .74), (1.35, .78), (1.35, .86), (0, .86)], mat='granite', n=48)
        with group('VC', 'plattform'):
            ring(1.33, .03, 0, 0, .87, 'gold', 72, 8, 'z'); lathe([(1.29, .863), (0, .863)], mat='night', n=48)
            rr = random.Random(9); O = [(-.72, .1), (-.38, .62), (.38, .62), (.76, .1), (0, .12)]; H = ('teal', 'leaf', 'red', 'blue', 'wood')
            for i, (x, y) in enumerate(O):
                lathe([(.3, .875), (0, .875)], x, y, 0, 'stone', 24); ring(.3, .012, x, y, .876, 'brass', 30, 6, 'z')
                if i == 0: box(.3, .12, .08, x, y, .876, 'marble', .004); lathe([(.09*C1(t), .09*S1(t)) for t in range(0, 91, 15)], x, y, .955, 'copper', 16); [box(.02, .02, .1, x+q*.06, y-.08, .876, 'gold', 0) for q in (-2, -1, 1, 2)]
                if i == 1: lathe([(.2*C1(t), .2*S1(t)) for t in range(0, 91, 15)], x, y, .876, 'glas_farbe', 20); [lathe([(0, 0), (.04, .03), (0, .1)], x+.12*S1(q*72), y+.12*C1(q*72), .88, 'leaf2', 8) for q in range(5)]
                if i == 2: lathe([(.2, 0), (.2, .08), (.16, .1), (.15, .16), (0, .22)], x, y, .876, 'mahogany', 20); [lathe([(.012, 0), (.012, .16+.03*(q % 3))], x-.1+q*.04, y-.16, .876, 'gold', 8) for q in range(6)]
                if i == 3: lathe([(.13, 0), (.13, .16), (.15, .17)], x, y, .876, 'marble', 20); lathe([(.14*C1(t), .14*S1(t)) for t in range(0, 91, 15)], x, y, 1.045, 'silver', 20); tube([(x, y, 1.1), (x+.1, y-.12, 1.26)], .018, 'gold', 8)
                if i == 4: [box(.05+.02*rr.random(), .05, .06+.12*rr.random(), x+rr.uniform(-.2, .2), y+rr.uniform(-.17, .17), .876, rr.choice(('marble', 'plaster', 'copper', 'brass')), .002) for q in range(20)]
            for i, (x, y) in enumerate(O): tube([(0, -.42, .885), (x*.6, y*.5-.1, .885), (x, y-.28, .885)], .012, 'copper', 6)
            for i in range(18): a = i*20; lathe([(0, 0), (.03+.02*(i % 3), .02), (.02, .07), (0, .1+.05*(i % 3))], 1.14*S1(a), 1.14*C1(a), .865, 'rock', 7) if 40 < a < 320 or True else None
            [standfuss(sx*.62, -1.3, .74, .03) for sx in (-1, 1)]
        with at(0, -1.46, .86, rx=-42): rahmen('h6', 1.7, .6, 0, 0, .22, 'gold', .035, .035)
        for i, (x, y) in enumerate(O): anchor(f'h6_{i}', x, y, 1.0)
        view('h6', 'Das Modell der Stadt', (0, -2.35, 2.2), (0, -.75, 1.02)); collider(2.4, 2.4, .9, 0, 0, 0); collider(1.8, .6, 1.2, 0, -1.4, 0)
    # Fernrohr und Bedarfstafel
    with orts(292, 3.15, 0, PX):
        with part('sec_s5_licht', 0, 0, 0):
            for a in (0, 120, 240): tube([(0, 0, 1.18), (.42*S1(a), .42*C1(a), 0)], .022, 'mahogany', 8)
            lathe([(.05, 0), (.06, .06), (.03, .1)], 0, 0, 1.16, 'brass', 16)
            with at(0, 0, 1.36, rx=8): lathe([(.035, -.5), (.045, -.48), (.045, -.3), (.055, -.28), (.055, .1), (.07, .12), (.07, .55), (.085, .56), (.085, .66), (.07, .66)], mat='brass', n=24, axis='y'); [ring(.058, .008, 0, y, 0, 'gold', 24, 6) for y in (-.28, .1, .5)]
        collider(.5, .5, 1.3)
    with orts(238, 3.3, 0, PX):
        with group('VC', 'plattform'): standfuss(0, 0, 1.05, .025); box(.62, .03, .8, 0, .03, 1.05, 'mahogany', .01, rx=-14)
        with part('doc_bedarfstafel', 0, -.02, 1.46, rx=-14): quad(.54, .7, mat='canvas_paper')
        collider(.4, .3, 1.7)
    for b in (120, 60): 
        with orts(b, 3.6, 0, PX): prop('potted_plant_04', 0, 0, 0, b, .8, 2800, False); box_col(0, 0, .35, .35, 1)
    with group('VC', 'plattform'):
        for s in (-1, 1): lathe([(0, 0), (.08, .03), (.1, .12), (.06, .22), (0, .24)], -9.9, s*1.3, 2.3, 'bulb', 14); lathe([(.05, 0), (.03, .1), (.1, .16)], -9.9, s*1.3, 2.14, 'brass', 12)
    lamp(-9.9, 0, 2.5, 60, GOLD, .1, .5); lib.lights.append((Vector((PX, 0, 4.6)), 420, GOLD, .3)); view('plattform', 'Aussicht über die Stadt', (-11.6, 1.2, 1.65), (-18, -1.5, .4)); view('nah_fernrohr', 'Fernrohr', (-14.6, -1.6 if False else .1, 1.7), (PX+S1(292)*3.15, C1(292)*3.15, 1.35))
def bank_(w): box(w, .36, .06, 0, -.05, .42, 'velvet_teal', .02); box(w+.04, .4, .04, 0, -.05, .38, 'mahogany', .01); [tube([(sx*(w/2-.08), -.05, .38), (sx*(w/2-.08), -.05, .0)], .025, 'brass', 8) for sx in (-1, 1)]; collider(w, .36, .45, 0, -.05, 0)
def ausstattung5():
    for b in (15, 345): pass
    with orts(67, 7.9): prop('Ottoman_01', 0, 0, 0, 20, .8, 2500)
    for b, m, s in ((112, 'GothicCommode_01', .85), (295, 'vintage_cabinet_01', .85), (200, 'Sofa_01', .8), (160, 'Sofa_01', .8)):
        with orts(b, RH-.5): prop(m, 0, 0, 0, 0, s, 2800)
    with orts(112, RH-.5): prop('bronze_ray_statue', 0, 0, ph('GothicCommode_01')[1].z*.85, 0, .9, 3500, False)
    for b in (24, 336, 172, 188, 100, 80, 258, 282):
        with orts(b, 8.1): prop('potted_plant_0'+('1' if b % 3 else '2'), 0, 0, 0, b, .8, 2600, False); box_col(0, 0, .34, .34, 1)
    for b, m, s, f in ((330, 'dutch_ship_medium', .3, 5000), (30, 'horse_statue_01', .9, 2500), (112.5+45, None, 0, 0), (247.5-45, None, 0, 0)):      # Vitrinen
        if not m: continue
        with orts(b, 7.7):
            with group('VC', 'halle_oben'): box(.9, .6, .86, 0, 0, 0, 'mahogany', .02); box(.96, .66, .05, 0, 0, .86, 'marble', .01); [box(.03, .03, .95, sx*.44, sy*.29, .91, 'brass', .004) for sx in (-1, 1) for sy in (-1, 1)]; box(.93, .63, .04, 0, 0, 1.86, 'brass', .01); box(.5, .02, .1, 0, -.31, .7, 'gold', .004)
            d = ph(m)[1]; prop(m, 0, 0, .91, 90 if b == 330 else 0, .78/max(d.x, d.y, d.z), f, False); collider(.96, .66, 1.9)
    for b in (52.5+15, 292.5):
        with orts(b, 6.4): prop('round_wooden_table_01', 0, 0, 0, 0, .8, 2500); z = ph('round_wooden_table_01')[1].z*.8; prop('chess_set' if b < 100 else 'tea_set_01', 0, 0, z, 20, .8, 4500, False); [prop('dining_chair_02', .85*sx, .1, 0, 90*sx, 1, 2600) for sx in (-1, 1)]
    for i, (m, x, y, z, s) in enumerate((('wooden_stool_01', 3.2, 6.6, .02, .85), ('vintage_suitcase', -1.0, -11.0, .02, .8), ('brass_goblets', 5.2, 4.0, .02, .01), ('moon_rock_01', -5.0, 3.2, .1, .6), ('lifebuoy', -11.2, -1.0, .3, .7))):
        if s > .1: prop(m, x, y, z, i*40, s, 1500, False, name=f'dyn_{m}_{i}')
    for x, y, z, p in ((-5.6, -5.6, 3.6, 70), (5.6, -5.6, 3.6, 70), (-5.6, 5.6, 3.6, 70), (5.6, 5.6, 3.6, 70), (0, -6.2, 6.6, 160), (0, 6.2, 6.6, 160), (-6, 0, 10, 160), (6, 0, 10, 160)): lib.lights.append((Vector((x, y, z)), p, (1, .80, .56), .3))
def schablone_(n, halb=0):
    L = [5, 12, 18, 19, 21, 24, 25, 26, 29]; g = .02; t = .003
    for q in range(n*n):
        x, y = q % n, q//n
        if halb and (y < n//2) != (halb == 1): continue
        if q in L: [box(g, g*.16, t, (x-n/2+.5)*g, (n/2-.5-y)*g+s*g*.42, 0, 'brass', 0) for s in (-1, 1)]
        else: box(g, g, t, (x-n/2+.5)*g, (n/2-.5-y)*g, 0, 'brass', 0)
    ys = [n/2*g] if halb == 1 else [-n/2*g] if halb == 2 else [n/2*g, -n/2*g]; [box(n*g+.01, .006, t*2, 0, y, 0, 'gold', .001) for y in ys]
    y0, y1 = (0 if halb == 1 else -n/2*g), (0 if halb == 2 else n/2*g); [box(.006, y1-y0, t*2, s*n/2*g, (y0+y1)/2, 0, 'gold', .001) for s in (-1, 1)]
def teile5():
    with at(0, 0, -60):
        x = [0]
        def L_(n): x[0] += 3; return part('lib_'+n, x[0], 0, 0)
        for n, h in (('schablone_a', 1), ('schablone_b', 2), ('schablone', 0)):
            with L_(n):
                with at(rx=60): schablone_(6, h)
        with L_('hausschluessel'):
            with at(rx=0): ring(.014, .003, 0, 0, .05, 'steel', 24, 8); tube([(0, 0, .036), (0, 0, -.03)], .003, 'steel', 10); box(.012, .003, .01, .007, 0, -.03, 'steel', .0005); box(.008, .003, .006, .005, 0, -.016, 'steel', .0005); tube([(0, 0, .063), (.012, 0, .075), (.02, 0, .06)], .001, 'iron', 6); box(.022, .002, .034, .024, 0, .026, 'ivory', .001)
def ausgang5():
    with part('ausgang', 0, -2.45, 1.2): box(.01, .01, .01, 0, 0, 0, 'gold', 0)
def build5():
    R.seed(51); halle(); kern(); pulte(); kammern(); dinge(); archiv(); kabinett5(); plattform(); ausstattung5(); teile5()
if __name__ == '__main__':
    from pipeline import run
    SEA = (.22, .5, 1.0)
    amb = [(('AREA', (0, 0, 17.5), 1100, SEA), dict(size=10, look=(0, 0, 0))), (('AREA', (PX-5, 0, 6), 320, SEA), dict(size=5, look=(PX, 0, 0)))]
    for x, y, z, p in ((0, -11.2, 2.6, 60), (0, -5, 3.4, 50), (13.4, 0, 3.2, 150), (12, 3, 2.6, 40), (15, -3, 2.6, 40), (20, 0, 2.5, 90), *[(S1(b)*10.3, C1(b)*10.3, 2.7, 34) for b in KAM], (0, 6.3, 3.4, 50), (-9.9, 0, 2.6, 40), (0, 0, 6.5, 120)): amb.append((('POINT', (x, y, z), p, (1, .66, .36) if (x or y) else (.35, .8, 1)), dict(r=.12)))
    K0 = lambda b, r, z: (S1(b)*r, C1(b)*r, z)
    pv = [((0, -12.2, 1.65), (0, 0, 3.6)), ((0, -7.4, 1.65), (0, 0, 5.6)), ((0, -4.93, 2.12), (0, -3.57, 1.08)), (K0(225, 6.6, 1.7), K0(225, 11.6, 1.6)), (K0(315, 6.6, 1.7), K0(315, 11.6, 1.6)), (K0(45, 6.6, 1.7), K0(45, 11.6, 1.6)), (K0(135, 6.6, 1.7), K0(135, 11.6, 1.6)), ((10.2, -1.2, 1.65), (15, 1.6, 1.7)), ((13.4, AY-2.05, 1.85), (13.4, AY, 1.86)), ((13.4, -AY+2.3, 1.95), (13.4, -AY+.2, 1.5)), ((18.1, -1.6, 1.7), (21.6, .9, 1.2)), ((20.68, 0, 1.72), (21.46, 0, .92)), ((-10.8, 1.2, 1.7), (-16, -.8, 1.0)), ((PX+2.35, 0, 2.2), (PX+.75, 0, 1.02)), ((0, 6.5, 1.95), (0, 8.84, 1.98)), ((-5.5, 6.5, 1.7), (2, -3, 4.0)), ((21.8, -1.8, 1.7), (18.4, 1.6, 1.3)), ((0, -7.8, 1.6), (0, 2, 11))]
    run('level5', build5, amb, (0, -4.6, 2.6), pv)
