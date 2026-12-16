"""The night windows, courtyard, laundry and small domestic details."""
from math import cos, sin, pi


class Wall:
    """A facade in (street-right, outward distance, height) coordinates."""

    def __init__(self, work, offset=0, west=False):
        self.w = work
        self.offset = offset
        self.west = west

    def at(self, x, d, z):
        return (-8-d, -x, z) if self.west else (x, self.offset-d, z)

    def rect(self, name, x, d, z, l, t, h, mat):
        self.w.trim(name, self.at(x, d, z), (t, l, h) if self.west else (l, t, h), mat)

    def window(self, x, z, width, height, lights, shade, lattice=False):
        w = self.w
        r = self.rect
        top = z+height/2
        bottom = z-height/2
        count = len(lights)
        step = (width-.18)/count
        left = x-width/2+.09
        r('Shadow boxes', x, .050, z, width+.12, .12, height+.14, w.iron)
        r('Window laps', x, .095, z, width, .08, height+.02, w.seal)
        r('Lintel', x, .173, top+.097, width+.23, .35, .09, w.patina)
        r('Window sills', x, .157, bottom-.058, width+.205, .33, .089, w.zinc)
        for i in range(count+1):
            r('Glazing bars', left+i*step, .169, z, .044, .057, height, w.iron)
            r('Glazing beads', left+i*step-.012, .2, z, .011, .014, height, w.zinc)
        for j, light in enumerate(lights):
            xp = left+(j+.5)*step
            r('Night panes', xp, .145, z, step-.019, .025, height-.071, light)
            # Cloth folds and the shadow of the pelmet break up lit rooms.
            if light in [w.peach, w.tea, w.tv]:
                count_c = w.rng.choice([2, 3, 5, 7])
                side = w.rng.choice([-1, 1])
                for i in range(count_c):
                    mat = w.tea if light==w.peach else w.dusk if light==w.tv else w.oak
                    r('Pleats', xp+side*(step/2-.041-i*.042), .16, z,
                      w.rng.uniform(.022, .043), .009, height-.094, mat)
                r('Pelmet shadow', xp, .16, top-.105, step-.05, .01, .122, w.iron)
            if lattice:
                # Asanoha-style proportions without fractional texture seams.
                for i in range(1, 4):
                    r('Wooden muntins', xp+(i/4-.5)*step, .178, z, .016, .023, height-.056, w.oak)
                for i in range(1, 8):
                    r('Paper screens', xp, .178, bottom+i*height/8, step-.036, .024, .014, w.oak)
            else:
                r('Vent transom', xp, .195, top-.365, step, .035, .043, w.iron)
                r('Window latch', xp+step*.40, .206, z-.157, .024, .069, .16, w.zinc)
            if shade[j]:
                n = int((height-.04)/.085*shade[j])
                for i in range(n):
                    r('Half drawn blinds', xp, .219, top-.071-i*.085,
                      step-.008, .059, .061 if not lattice else .045, w.iron if not lattice else w.rust)
                for side in [-1, 1]:
                    r('Blind ladders', xp+side*step*.32, .249, top-.085*n/2,
                      .009, .009, n*.085, w.slate)
                r('Blind weight', xp, .217, top-n*.085-.035, step, .064, .031, w.zinc)

    def screen(self, x, z, width, height, d, mat):
        r = self.rect
        for dz in [-height*.43, height*.43]:
            r('Screen battens', x, d-.041, z+dz, width, .075, .063, self.w.iron)
        for i in range(int(width/.083)):
            r('Cedar fins', x-width/2+(i+.5)*.083, d, z, .047, .083, height, mat)

    def grille(self, x, z, width, d, mat, fill=False):
        r = self.rect
        w = self.w
        n = round(width/.85)
        for i in range(n+1):
            r('Balustrade', x-width/2+width*i/n, d, z+.532, .052, .052, 1.064, mat)
        if fill:
            for i in range(n):
                r('Cast wind screens', x-width/2+width*(i+.5)/n, d-.02, z+.495,
                  width/n-.036, .045, .765, w.patina)
            for i in range(int(width/.073)):
                r('Flutes', x-width/2+.025+i*.073, d+.017, z+.495, .019, .043, .73, mat)
        else:
            for i in range(int(width/.134)):
                r('Balcony bars', x-width/2+.068+i*.134, d, z+.496, .019, .024, .82, mat)
        for h in [.09, .905, 1.048]:
            r('Storm rails', x, d, z+h, width+.046, .068, .051, mat)
        r('Steel cap', x, d, z+1.081, width+.046, .082, .021, w.zinc)

    def cooler(self, x, z, d=.27):
        w = self.w
        r = self.rect
        k = w.k
        r('Cooling box', x, d, z, 1.01, .41, .68, w.stone)
        r('Service panel', x+.327, d+.213, z, .28, .035, .635, w.tile)
        r('Serial tag', x+.328, d+.24, z+.16, .19, .015, .071, w.iron)
        r('Indicator', x+.281, d+.256, z+.16, .041, .023, .016, w.mint)
        for i in range(7):
            r('Compressor fins', x+.324, d+.235, z-.265+.035*i, .205, .016, .014, w.iron)
        for dx in [-.398, .393]:
            r('Drain pans', x+dx, d-.075, z-.372, .067, .684, .072, w.iron)
            r('Isolators', x+dx, d-.275, z-.183, .065, .073, .485, w.iron)
        a = x-.157
        k.rod('Fan well', self.at(a, d+.202, z), self.at(a, d+.225, z), .294, w.seal, 24)
        k.rod('Hub', self.at(a, d+.225, z), self.at(a, d+.257, z), .063, w.zinc, 12)
        for i in range(10):
            ang = i*pi/5
            k.rod('Fan vanes', self.at(a+.08*cos(ang), d+.231, z+.08*sin(ang)),
                  self.at(a+.225*cos(ang+.33), d+.231, z+.225*sin(ang+.33)), .033, w.iron)
        for radius in [.13, .191, .247, .292]:
            k.line('Fan grille', [self.at(a+radius*cos(i*pi/12), d+.272, z+radius*sin(i*pi/12))
                                 for i in range(24)], .009, w.zinc, cyclic=True, n=0)
        for i in range(-2, 3):
            r('Fan guard', a, d+.28, z+i*.097, (.29**2-(.097*i)**2)**.5*2, .015, .014, w.slate)
        k.line('Coolant return', [self.at(x+.48, d, z+.09), self.at(x+.592, d, z+.09),
                                  self.at(x+.67, d, z-.01), self.at(x+.67, d, z-.356),
                                  self.at(x+.61, d, z-.411), self.at(x+.61, -.03, z-.411)],
               .025, w.soot)


def leaves(w, x, y, z, scale, n=21, drop=False):
    """Folded broad leaves. Batch the individual planes in one faceted mesh."""
    vertices, faces = [], []
    for i in range(n):
        u = w.rng.uniform(0, 2*pi)
        reach = w.rng.uniform(.21, .54)*scale
        high = w.rng.uniform(.23, .61)*scale
        b = w.rng.uniform(.035, .116)*scale
        if drop:
            reach *= .52
            high *= -.28  # End the hanging fronds above the koi clearance plane.
        p = len(vertices)
        for t, j, off in [(0, 0, 0), (.53, -b, .73), (.56, 0, .87), (.53, b, .73),
                          (1, 0, w.rng.uniform(.38, 1.18))]:
            vertices.append((x+t*reach*cos(u)-j*sin(u), y+t*reach*sin(u)+j*cos(u), z+high*off))
        faces.extend([(p, p+1, p+2), (p, p+2, p+3), (p+1, p+4, p+2), (p+2, p+4, p+3)])
    mesh = w.k.mesh('Bird’s nest fern', vertices, faces, w.plant)
    mesh.data.materials.append(w.sprout)
    mesh.data.materials.append(w.fern)
    for f in mesh.data.polygons:
        f.material_index = (f.index//4 + (f.index%2))%3


def pot(w, x, y, z, size, color):
    h = .32*size
    k = w.k
    k.cyl('Glazed pot', (x, y, z+h*.50), .145*size, h, color, 10, top=.21*size)
    k.cyl('Pot lip', (x, y, z+h), .228*size, .058*size, color, 10)
    k.cyl('Soil', (x, y, z+h+.025*size), .195*size, .025*size, w.seal, 10)
    leaves(w, x, y, z+h, size)


def basket(w, x, y, z, length, color):
    w.k.box('Flower box', (x, y, z), (length, .258, .21), color, .016)
    w.trim('Planter rim', (x, y, z+.085), (length+.034, .284, .037), w.zinc)
    w.trim('Potting mix', (x, y, z+.112), (length-.047, .197, .024), w.seal)
    for j in range(round(length/.245)):
        xp = x-length/2+.114+j*.245
        leaves(w, xp, y, z+.117, w.rng.uniform(.39, .77), 14)
        if j%2==0:
            leaves(w, xp, y-.142, z+.10, w.rng.uniform(.69, 1.38), 12, True)
    for dx in [-length*.37, length*.37]:
        w.trim('Flower hooks', (x+dx, y+.049, z-.123), (.043, .39, .048), w.iron)
        w.trim('Flower hooks', (x+dx, y+.22, z-.026), (.043, .043, .233), w.iron)


def windows(w):
    w.group('05   Midnight / street elevation')
    low = Wall(w)
    # A cool, unlit sweep for the koi to cross. Only thin reflected lines here.
    low.window(-6.33, 6.20, 2.31, 1.87, [w.glass, w.dusk, w.glass], [.87, .55, .55])
    low.window(-3.29, 6.14, 2.58, 1.56, [w.glass, w.glass, w.glass], [.18, .18, .65])
    low.window(-.02, 6.14, 2.72, 1.56, [w.dusk, w.glass, w.glass], [.73, .23, .23])
    low.screen(-6.87, 6.18, 1.41, 2.775, .354, w.iron)
    low.grille(-6.34, 4.60, 2.66, .445, w.patina)
    low.screen(-.011, 4.931, 2.70, .56, .14, w.iron)
    low.screen(-3.23, 4.931, 2.67, .56, .14, w.iron)
    low.cooler(-3.32, 7.31)
    for j in range(3):
        low.rect('Pipe guard', -1.43+j*.076, .116, 6.105, .049, .097, 3.27, w.soot)
    w.group('06   Rice paper / shared garden')
    land = Wall(w, .96)
    land.window(-6.37, 9.512, 2.49, 1.94, [w.tv, w.glass, w.dusk], [.31, .31, .7])
    land.window(-3.073, 9.26, 2.822, 2.20, [w.tea, w.peach, w.peach, w.tea], [0, .12, .12, 0], True)
    land.window(1.36, 9.32, 2.85, 2.39, [w.glass, w.dusk, w.glass], [.05, .05, .41])
    land.window(5.38, 9.45, 2.72, 1.76, [w.glass, w.tea, w.peach], [.82, .38, .27])
    land.screen(3.66, 9.433, .40, 2.75, .309, w.iron)
    land.cooler(7.303, 9.78)
    land.cooler(-.799, 10.565)
    for x, width, mat, solid in [(-6.35, 2.93, w.patina, True), (-2.61, 4.44, w.iron, False),
                                 (1.65, 4.035, w.patina, True), (5.76, 4.18, w.iron, False)]:
        land.grille(x, 8.005, width, 1.31, mat, solid)
    for x in [-7.86, -4.85, -.37, 3.68, 7.83]:
        for y in [.01, .70]:
            w.trim('Screen channels', (x, y, 9.532), (.066, .066, 3.08), w.iron)
        if x in [-4.85, 3.68]:
            w.trim('Privacy panels', (x, .36, 9.47), (.051, .695, 2.83), w.patina)
            for i in range(4):
                w.trim('Screen braces', (x, .36, 8.245+.809*i), (.081, .791, .065), w.zinc)
    w.k.light('Shoji spill', (-3.045, .54, 9.35), 'ff9344', 59, 1.98, (-2.94, -.62, 8.61))
    w.k.light('Late drama', (-6.82, .59, 9.47), '60d8ff', 31, 1.18, (-6.17, -.54, 8.87))
    w.k.light('Kitchen spill', (5.89, .55, 9.38), 'ffad60', 38, 1.13, (5.51, -.63, 8.33))
    w.group('07   West / rain shutters')
    west = Wall(w, west=True)
    west.window(-2.1, 6.10, 2.44, 1.85, [w.glass, w.peach, w.tea], [.84, .29, .29])
    west.window(-6.02, 6.345, 2.519, 1.42, [w.tea, w.dusk, w.glass], [.72, .7, .13])
    west.window(-2.64, 9.41, 2.44, 2.27, [w.dusk, w.tv, w.glass], [.1, .46, .46], True)
    west.window(-6.03, 9.41, 2.54, 2.27, [w.peach, w.peach, w.tea], [.12, 0, 0], True)
    for z in [4.537, 8.034]:
        west.rect('West catwalk', -4.19, .237, z, 7.35, .57, .105, w.iron)
        west.grille(-4.27, z, 7.12, .49, w.patina)
    west.screen(-.6, 6.055, .59, 2.986, .298, w.patina)
    west.screen(-4.15, 9.455, .74, 2.982, .349, w.oak)
    west.cooler(-4.00, 6.08)
    for z in [4.53, 7.979, 11.22]:
        west.rect('Return fascias', -4, .093, z, 8, .195, .142, w.patina)
    w.group('08   Fourth floor / set back')
    top = Wall(w, 1.50)
    top.window(-4.292, 12.535, 2.60, 1.68, [w.tea, w.peach, w.tea], [.70, .41, .43])
    top.window(-.22, 12.412, 2.935, 1.899, [w.glass, w.glass, w.dusk, w.tv], [.1, .1, .23, .80])
    top.screen(-2.319, 12.55, .827, 2.52, .312, w.oak)
    top.screen(1.94, 12.55, .919, 2.52, .31, w.iron)
    top.grille(-1.71, 11.31, 8.53, 1.359, w.patina)
    top.cooler(-1.962, 11.86)
    w.k.light('Upper window', (-4.35, 1.05, 12.55), 'ff9c4c', 31, 1.48, (-4.57, -.20, 11.64))


def paper_lamp(w, x, y, z, color):
    """Wire-bound, ribbed and slightly flattened oval shade on a braided cord."""
    k = w.k
    k.rod('Lantern drop', (x, y, 11.095), (x, y, z+.263), .014, w.soot)
    rim = [.096, .154, .186, .199, .204, .204, .199, .186, .154, .096]
    for i, radius in enumerate(rim):
        zp = z+(i-4.5)*.055
        if i:
            k.cyl('Paper shade', (x, y, zp-.0275), rim[i-1], .055, color, 16, top=radius)
        k.cyl('Bamboo hoop', (x, y, zp), radius+.004, .009, w.rust, 16)
    for side in [-1, 1]:
        k.cyl('Lacquer cap', (x, y, z+side*.271), .105, .052, w.seal, 12)
    k.rod('Tassel', (x, y, z-.29), (x, y, z-.376), .009, w.ochre)
    k.cyl('Red silk', (x, y, z-.427), .026, .11, w.brick, 10, top=.012)


def drying(w):
    k = w.k
    # The clothesline and towels live inside the roof, away from the rain.
    for x in [.07, 3.08]:
        k.rod('Drop for clothes pole', (x, .028, 11.07), (x, .028, 10.177), .024, w.zinc)
        k.cyl('Rope lock', (x, .028, 10.236), .052, .067, w.ochre)
    k.rod('Drying pole', (-.094, .028, 10.21), (3.23, .028, 10.21), .026, w.zinc)
    for j, (x, width, h, mat, stripe) in enumerate([
            (.52, .628, 1.08, w.lacquer, w.ochre), (1.175, .44, .72, w.bone, w.brick),
            (1.68, .431, .768, w.cotton, w.iron), (2.511, .748, 1.194, w.jade, w.bone)]):
        verts, faces = [], []
        for r, t in enumerate([0, .09, .29, .64, .831, .87, .915, .939, 1]):
            for c in range(13):
                a = c/12
                verts.append((x+(a-.5)*width+.05*t*t, -.006-.085*t*t+.029*cos(6*pi*a+.46*t+j),
                              10.21-h*t+.023*t*sin(4*pi*a+j)))
                if r and c:
                    p = len(verts)-1
                    faces.append((p-14, p-1, p, p-13))
        cloth = k.mesh('Striped bath linen', verts, faces, mat)
        cloth.data.materials.append(stripe)
        for f in cloth.data.polygons:
            if f.index//12 in [4, 6]:
                f.material_index = 1
        for sign in [-1, 1]:
            w.trim('Clothespins', (x+sign*width*.37, -.015, 10.205), (.027, .069, .16), w.ochre)
    # A little hanging bell in the empty bay. Bent wind sail suspended on thread.
    x, y = -1.68, -.073
    k.rod('Cord', (x, y, 11.076), (x, y, 10.188), .005, w.iron)
    k.cyl('Bronze bell', (x, y, 10.20), .086, .137, w.ochre, top=.04)
    k.rod('Thread', (x, y, 10.18), (x-.021, y, 9.978), .005, w.iron)
    k.box('Wind paper', (x-.04, y, 9.845), (.077, .009, .265), w.brick, rot=(0, .15, -.36))


def garden(w):
    w.group('09   Kitchen herbs & washing')
    k = w.k
    for x, y, z, s, mat in [(-7.18, .113, 8.01, 1.52, w.rust), (-6.63, .09, 8.01, .96, w.jade),
                             (-4.47, .15, 8.01, 1.25, w.brick), (-3.97, .223, 8.01, .66, w.tile),
                             (3.345, .192, 8.01, .842, w.lacquer), (7.47, .13, 8.01, 1.26, w.ochre),
                             (4.12, .18, 8.01, 1.56, w.jade), (-5.588, .518, 11.31, 1.38, w.patina),
                             (-4.985, .55, 11.31, .96, w.rust), (2.174, .521, 11.31, 1.49, w.rust)]:
        pot(w, x, y, z, s, mat)
    basket(w, -6.75, -.543, 9.067, 1.55, w.brick)
    basket(w, -2.02, -.543, 9.064, 1.348, w.patina)
    basket(w, 4.71, -.543, 9.065, 1.20, w.ochre)
    basket(w, 6.403, -.543, 9.065, 1.57, w.lacquer)
    basket(w, -.089, -.06, 12.352, 1.33, w.brick)
    drying(w)
    paper_lamp(w, -4.343, -.06, 10.39, w.sodium)
    paper_lamp(w, 6.71, -.08, 10.26, w.peach)
    k.light('Lantern bounce', (-4.36, -.31, 10.34), 'ff7a35', 13, .31)
    k.light('Firefly', (6.71, -.33, 10.17), 'ff853e', 9, .28)
    # A small terrace tea table and stackable stools.
    for x, y, h, radius, mat in [(-2.29, .171, .62, .364, w.oak), (-2.99, .133, .394, .20, w.brick),
                                   (-1.55, .192, .394, .20, w.ochre)]:
        k.cyl('Cedar top', (x, y, 8.01+h), radius, .062, mat, 12)
        for a in [.39, 2.48, 4.57]:
            k.rod('Stool legs', (x+radius*.79*cos(a), y+radius*.79*sin(a), 8.01),
                  (x+radius*.63*cos(a), y+radius*.63*sin(a), 8.01+h), .025, w.iron)
    for x in [-2.48, -2.123]:
        k.cyl('Stoneware', (x, .09, 8.726), .038, .11, w.tile, 10, top=.054)
        k.cyl('Tea', (x, .09, 8.782), .043, .002, w.oak, 10)
    k.cyl('Kettle', (-2.275, .30, 8.77), .103, .197, w.iron, 10, top=.08)
    k.cyl('Lid', (-2.275, .30, 8.879), .091, .032, w.ochre)
    k.line('Handle', [(-2.375, .30, 8.819), (-2.375, .30, 8.965), (-2.34, .30, 9.013),
                      (-2.21, .30, 9.013), (-2.175, .30, 8.965), (-2.175, .30, 8.819)], .012, w.oak)
    k.rod('Spout', (-2.346, .28, 8.759), (-2.432, .224, 8.868), .027, w.iron)
    # A sagging cable with bulbs and insulators under the eave.
    for left, right, depth in [(-7.81, -4.88, .27), (-4.88, -.365, .44), (-.365, 3.69, .25), (3.69, 7.83, .26)]:
        pts = []
        for j in range(11):
            u = j/10
            pt = (left+u*(right-left), -.267, 10.986-4*depth*u*(1-u))
            pts.append(pt)
            if j in [1, 3, 5, 7, 9]:
                x, y, z = pt
                k.cyl('Festoon socket', (x, y, z-.042), .026, .079, w.iron, 8)
                k.cyl('Pilot light', (x, y, z-.104), .036, .061, w.sodium if j!=7 else w.tea, 8, top=.025)
        k.line('Festoon cord', pts, .009, w.iron, n=0)
