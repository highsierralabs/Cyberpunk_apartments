"""Street glazing, timber frame, tilework and the bent-tube wordmark."""
from math import pi, sin
from .props import plant


def shell(s):
    B, T = s.box, s.tube
    s.group('Coffee • timber & tile')
    s.part('Terracotta quilt')
    # Cut the first row back for the 40 mm rise from paving to finished floor.
    B((-3.2,4.1,.163), (9.6,7.8,.026), 'putty')
    for x,w in ((-4.8,6.4),(.8,1.6)):
        B((x,.1,.163),(w,.2,.026),'putty')
    for i in range(24):
        for j in range(20):
            edge = i in (1,22) or j in (1,18)
            inset = .2 if j==0 and 16<=i<=19 else 0
            B((-7.8+i*.4,.2+j*.4+inset*.5,.183), (.396,.396-inset,.014),
              'lagoon' if edge else s.rng.choice(('brick','brick','toast','terrace')))
    s.mesh([(-1.6,0,.15),(0,0,.15),(0,.2,.15),(-1.6,.2,.15),(0,.2,.19),(-1.6,.2,.19)],
           [(0,3,2,1),(3,5,4,2),(1,2,4),(0,5,3),(0,1,4,5)],'brass')
    s.part('Stucco and steel')
    B((-3.2,7.925,2.15),(9.6,.15,3.92),'stucco')
    B((1.525,3.93,2.15),(.15,7.86,3.92),'stucco')
    B((-3.2,4,4.095),(9.6,8,.11),'walnut')
    for i in range(38):
        B((-7.83+i*.25,4,4.003),(.237,7.92,.075),'cedar' if i%3 else 'cherry')
    for y in (.15,2.38,4.91,7.7):
        B((-3.2,y,3.87),(9.58,.22,.25),'walnut')
        B((-3.2,y-.105,3.835),(9.56,.03,.045),'brass')
    for x in (-7.85,1.44):
        for y in (.16,7.7):
            B((x,y,2.08),(.29,.31,3.8),'oxide',bevel=.022)
            for z in (.42,3.22,3.62):
                B((x,y,z),(.3,.32,.1),'brass')
    for y in (1.9,2.025,6.12):
        T((-7.87,y,3.6),(1.42,y,3.6),.041,'brass')
    for x in (-7.43,-3.55,1):
        T((x,.22,3.67),(x,7.88,3.67),.052,'oxide')
        for y in (.55,3.95,6.9):
            T((x,y,3.69),(x,y,4),.016,'jet')
            T((x,y-.033,3.67),(x,y+.033,3.67),.062,'steel')
    s.part('Glazed green backsplash')
    B((-3.2,7.83,1.91),(9.3,.06,3.42),'oxide')
    for i in range(43):
        for j in range(15):
            B((-7.715+i*.215,7.784,.34+j*.224),(.209,.032,.218),
              s.rng.choice(('viridian','lagoon','lagoon','jade','viridian')))
    for z in (.97,2.31,3.5):
        B((-3.2,7.748,z),(9.2,.034,.04),'brass')
    s.part('Sidewall wainscot')
    B((1.41,4,.88),(.09,7.76,1.38),'walnut')
    for i in range(43):
        B((1.35,.24+i*.175,.91),(.05,.16,1.19),'cedar' if i%4 else 'cherry')
    B((1.32,4,1.52),(.14,7.7,.09),'oak')
    B((1.31,4,1.467),(.13,7.7,.025),'brass')
    s.part('Sunset print', (1.405,3.55,2.53), -pi/2)
    B((0,0,0),(3.65,.08,1.75),'oxide')
    B((0,-.049,0),(3.56,.021,1.66),'gold')
    B((0,-.062,0),(3.5,.016,1.609),'marine')
    T((.52,-.073,.05),(.52,-.084,.05),.608,'rust',n=40)
    for i in range(13):
        B((.52,-.088,-.55+i*.054),(1.26,.008,.031-i*.002),'marine')
    for layer, (mat, height) in enumerate((('patina',.1), ('teal',-.05), ('oxide',-.24))):
        wave = [(i*.108-1.73,-.096-layer*.008,height+sin(i*.31+layer)*.17+sin(i*.66+layer)*.061) for i in range(33)]
        for a,b in zip(wave,wave[1:]):
            s.mesh([a,b,(b[0],b[1],-.782),(a[0],a[1],-.782)],[(3,2,1,0)],mat)
    for x,z in ((-.6,.51),(-.38,.56),(-.2,.46)):
        s.path([(x-.07,-.107,z),(x,-.107,z-.038),(x+.075,-.107,z+.02)],.009,'paper')
    s.text('N I G H T   S W I M',(-.8,-.13,-.6),.13,'paper')
    s.part('Stock room')
    B((1.345,6.71,1.46),(.16,1.39,2.54),'oxide')
    B((1.245,6.71,1.422),(.06,1.24,2.44),'teal')
    T((1.20,6.7,1.88),(1.21,6.7,1.88),.24,'brass',n=24)
    T((1.188,6.7,1.88),(1.2,6.7,1.88),.196,'jet',n=24)
    s.text('STAFF',(1.183,6.7,1.42),.13,'linen',-pi/2)
    T((1.145,6.29,1.02),(1.145,6.29,1.31),.028,'steel')
    for z in (1.02,1.31):
        T((1.145,6.29,z),(1.22,6.29,z),.02,'steel')


def windows(s):
    B, T = s.box, s.tube
    s.group('Coffee • rain on the windows')
    for origin, angle, spans in [((-8,0,0),0,[.21,2.873,6.58,8.06,9.38]),
                                  ((-8,8,0),-pi/2,[.27,2.71,5.31,7.8])]:
        s.part('Shopfront' if not angle else 'Corner return',origin,angle)
        for u in spans:
            B((u,.109,1.825),(.107,.145,3.27),'oxide')
            B((u,.032,1.84),(.028,.017,3.19),'brass')
        B((4.8 if not angle else 4,.103,3.633),(9.5 if not angle else 7.94,.181,.824),'marine')
        for i,(a,b) in enumerate(zip(spans,spans[1:])):
            mid, w = (a+b)*.5, b-a-.089
            door = not angle and i==2
            z0 = .29 if door else .55
            if not door:
                B((mid,.119,.347),(w,.231,.31),'oxide')
                for j in range(int(w/.15)):
                    B((a+.124+j*.15,.008,.347),(.137,.016,.24),'teal')
                B((mid,.116,.514),(w+.06,.232,.088),'oak')
            else:
                B((mid,.11,.256),(w,.15,.125),'brass')
                for x in (a+.094,b-.094,mid):
                    B((x,.101,1.47),(.075,.123,2.405),'brass')
                for x in (mid-.098,mid+.098):
                    for z in (1.01,1.48):
                        T((x,-.096,z),(x,.09,z),.025,'gold')
                    T((x,-.096,1.01),(x,-.096,1.48),.029,'gold')
                B((mid,.11,2.63),(w,.115,.105),'brass')
                s.text('COME IN',(mid,-.016,2.88),.144,'milk')
            for z,h,m in ((3.206,.108,'oxide'),(3.123,.032,'gold')):
                B((mid,.099,z),(w,.132,h),m)
            B((mid,.104,(z0+3.2)*.5),(w,.012,3.2-z0),'glass')
            # Fine, sparse rain beads cluster along the lower corners of each lite.
            for _ in range(int(w*67)):
                u = s.rng.random()
                x = a+.06+(w-.03)*(u**2 if s.rng.random()<.5 else 1-u**2)
                z = z0+.04+(3.04-z0)*s.rng.random()
                h = .0024+s.rng.random()**5*.008
                T((x,.096,z),(x,.096,z+h*(2+s.rng.random()**5*7)),h*.67,'beads',.0015,n=5)
            if not door:
                for z in (.764,.799):
                    B((mid,.094,z),(w-.09,.005,.007),'paper')
                for u in (a+.182,b-.182):
                    B((u,.091,.781),(.042,.004,.042),'paper',(0,pi/4,0))
        if not angle:
            s.text('OPEN',(8.728,.041,2.19),.331,'coral')
            for z in (2.012,2.36):
                B((8.727,.049,z),(.937,.019,.013),'mint')
            s.text('0 0   —   2 4',(8.72,.047,1.854),.112,'paper')
            s.text('KOI   /   NIGHT  ROAST',(4.725,.086,2.871),.131,'paper')
        else:
            s.text('K O I    C O F F E E',(4,.005,3.68),.47,'silk')
    s.part('Welcome mat')
    B((-.68,-.418,.159),(1.4,.79,.018),'oxide')
    for i in range(31):
        B((-1.319+i*.042,-.418,.171),(.016,.72,.007),'marine')
    for x in (-1.265,-.09):
        B((x,-.417,.178),(.039,.68,.009),'brass')
    plant(s, .751,-.516,.15,1.34,'teal')
    plant(s,-7.444,-.46,.15,1.045,'clay')
    plant(s,-5.109,-.446,.15,.855,'teal')
    plant(s,-4.732,-.512,.15,.56,'clay')


# Coordinates for a single run of bent glass tubing per stroke.
GLYPHS = {
    'K': [[(0,0),(0,1)],[(.72,1),(0,.44)],[(.27,.65),(.74,0)]],
    'O': [[(.22,0),(.05,.11),(0,.27),(0,.74),(.07,.9),(.22,1),(.57,1),
           (.72,.9),(.79,.74),(.79,.27),(.73,.11),(.57,0),(.22,0)]],
    'I': [[(.25,0),(.25,1)],[(0,0),(.5,0)],[(0,1),(.5,1)]],
    'C': [[(.77,.8),(.72,.91),(.56,1),(.23,1),(.07,.9),(0,.74),(0,.26),
           (.07,.1),(.23,0),(.56,0),(.72,.09),(.77,.2)]],
    'F': [[(0,0),(0,1),(.73,1)],[(0,.537),(.61,.537)]],
    'E': [[(.74,0),(0,0),(0,1),(.74,1)],[(0,.51),(.61,.51)]],
}


def marque(s):
    B, T = s.box, s.tube
    s.group('Coffee • the night light')
    s.part('Enamel canopy', (0,.047,0))
    B((-3.2,-.456,3.602),(9.58,1.09,.53),'oxide',bevel=.041)
    B((-3.2,-.985,3.731),(9.589,.164,.737),'teal',bevel=.039)
    B((-3.2,-1.067,3.735),(9.437,.029,.612),'jet')
    for z in (3.39,4.065):
        B((-3.2,-1.077,z),(9.483,.033,.038),'brass')
    B((-3.2,-.969,3.337),(9.56,.093,.042),'honey')
    for i in range(48):
        B((-7.9+i*.2,-.438,3.319),(.188,.912,.039),'cherry' if i%4 else 'cedar')
    for x in (-7.64,-5.16,-2.39,.874):
        s.cyl((x,-.495,3.29),.131,.042,'brass',16)
        s.cyl((x,-.495,3.266),.1,.014,'milk',16)
        s.lamp('Canopy downlight',(x,-.496,3.215),'ffae69',42,.75,(x,-.73,.16))
    s.part('Bent glass • house name',(0,.047,0))
    x = -6.209
    for letter in 'KOI COFFEE':
        if letter==' ':
            x += .315
            continue
        mat = 'coral' if x < -4.07 else 'milk'
        for stroke in GLYPHS[letter]:
            pts = [(x+u*.608,-1.098,3.504+v*.465) for u,v in stroke]
            s.path(pts,.043,mat,n=9)
            for p in pts:
                s.oval(p,(.043,.043,.043),mat,n=8,bands=4)
        x += .608*max(u for seg in GLYPHS[letter] for u,v in seg)+.309
    s.part('House crest • rising steam',(-7.1,-1.051,3.718))
    s.path([(-.31,0,.082),(.207,0,.082),(.16,0,-.082),(.054,0,-.158),
            (-.154,0,-.158),(-.255,0,-.08),(-.31,0,.082)],.024,'honey')
    s.path([(.207,0,.068),(.307,0,.068),(.341,0,.002),(.273,0,-.084),(.16,0,-.082)],.021,'honey')
    s.path([(-.344,0,-.178),(-.235,0,-.232),(.18,0,-.232),(.284,0,-.178)],.024,'milk')
    for x in (-.179,-.045,.086):
        s.path([(x,0,.143),(x-.029,0,.212),(x+.017,0,.301)],.019,'coral')
    s.part('Night service badge',(0,.047,0))
    for x in (-6.58,.69):
        B((x,-1.095,3.738),(.019,.009,.505),'brass')
    s.text('24H',(1.083,-1.099,3.799),.238,'mint')
    s.text('D A I L Y',(1.083,-1.099,3.577),.105,'paper')
