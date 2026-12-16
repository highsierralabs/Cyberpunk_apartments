"""Small faceted, editable assemblies. Batch repeated detail per finish and assembly."""
from math import sin, cos, pi, tau
from mathutils import Vector, Matrix, Euler
from collections import defaultdict
import random


class Shop:
    def __init__(self, k):
        self.k = k
        self.rng = random.Random(2943)
        self.stock = {}
        self.batches = defaultdict(lambda: ([], []))
        self.matrix = Matrix.Identity(4)
        self.title = ''
        def stock(name, color, rough=.47, metal=0, emit=0, pixel=0, alpha=1):
            self.stock[name] = k.mat('Koi • '+name, color, rough, metal, emit, pixel, alpha)
        stock('oxide', '183039', .32, .54, pixel=.028)
        stock('jet', '13202a', .25, .55)
        stock('teal', '197376', .31, .33, pixel=.038)
        stock('marine', '26424a', .32, .52, pixel=.017)
        stock('brass', 'e1944a', .25, .72, pixel=.018)
        stock('gold', 'feb661', .19, .6)
        stock('steel', 'b0c8cd', .19, .9)
        stock('silver', 'a4bfc1', .32, .64)
        stock('patina', '8cc2a7', .31, .22, pixel=.023)
        stock('glass', '80bfd1', .085, .86, alpha=.082)
        stock('beads', 'acd5e2', .1, .55, alpha=.41)
        stock('fine glass', 'afdecd', .07, .64, alpha=.13)
        stock('cedar', '975432', .36, pixel=.031)
        stock('walnut', '54302b', .39, pixel=.023)
        stock('oak', 'd88b4f', .32, pixel=.014)
        stock('cherry', 'bf673f', .34, pixel=.021)
        stock('putty', '7f705d', pixel=.024)
        stock('stucco', 'c5a585', pixel=.023)
        stock('linen', 'ffe0b9', .52, pixel=.009)
        stock('bone', 'fff4d9', .18)
        stock('clay', 'ac452c', .28, pixel=.014)
        stock('jade', '478978', .23, pixel=.017)
        stock('viridian', '266458', .24, pixel=.016)
        stock('lagoon', '336f6a', .2, pixel=.012)
        stock('terrace', '644239', .26, pixel=.035)
        stock('brick', '745144', .3, pixel=.04)
        stock('toast', '8a6251', .3, pixel=.043)
        stock('persimmon', 'ef5b3c', .24, .3)
        stock('lacquer', 'b73029', .19, .28, pixel=.016)
        stock('vinyl', '923829', .4, pixel=.014)
        stock('soot', '251c24', .68, pixel=.016)
        stock('coffee', '411e19', .18)
        stock('caramel', 'b86426', .3)
        stock('pastry', 'ed9c38', .37, pixel=.006)
        stock('crust', 'bb5022', .47, pixel=.007)
        stock('butter', 'ffd781', .37, pixel=.006)
        stock('leaf', '296748', pixel=.016)
        stock('lime', '91b34d', pixel=.016)
        stock('fern', '529346', pixel=.018)
        stock('honey', 'ff9c3a', emit=2.6)
        stock('silk', 'ffc46a', emit=3.25, pixel=.022)
        stock('milk', 'ffd995', emit=5.1)
        stock('flame', 'ff6a35', emit=4.1)
        stock('coral', 'ff453f', emit=4.3)
        stock('mint', '6dfde6', emit=3.4)
        stock('rose', 'ff477d', emit=3.8)
        stock('paper', 'ffdfac', emit=.51)
        stock('dial', 'aeffeb', emit=1.2)
        stock('denim', '29324c', .72, pixel=.012)
        stock('indigo', '241d31', .65, pixel=.014)
        stock('leather', '623128', .35, pixel=.009)
        stock('peach', 'ec9969', .58)
        stock('blush', 'de7757', .56)
        stock('umber', 'a65a3b', .54)
        stock('cocoa', '673128', .58)
        stock('mouth', '892e2e')
        stock('hair', '251822', .37, pixel=.011)
        stock('plum', '502636', .34, pixel=.012)
        stock('copper', 'a13925', .42, pixel=.011)
        stock('rust', 'df642f', pixel=.012)
        stock('saffron', 'efa629', pixel=.014)
        stock('turquoise', '138683', pixel=.013)
        stock('coat', '3c596e', .32, pixel=.017)
        stock('violet', '493461', .17, .3, pixel=.025)
        stock('iris', '755681', .21, .28, pixel=.025)
        stock('wax', 'de8634', .26, pixel=.025)

    def part(self, name, origin=(0, 0, 0), angle=0):
        self.flush()
        self.title = name
        self.matrix = Matrix.Translation(origin) @ Matrix.Rotation(angle, 4, 'Z')

    def group(self, title):
        self.flush()
        self.k.group('02 • '+title)

    def flush(self):
        for key, (verts, faces) in self.batches.items():
            self.k.mesh(self.title+' / '+key, verts, faces, self.stock[key])
        self.batches.clear()

    def mesh(self, verts, faces, m):
        xyz, polys = self.batches[m]
        base = len(xyz)
        xyz.extend(tuple(self.matrix @ Vector(v)) for v in verts)
        polys.extend(tuple(i + base for i in f) for f in faces)

    def box(self, pos, size, m, rot=None, bevel=0):
        if bevel:
            matrix = self.matrix @ Matrix.Translation(pos)
            if rot:
                matrix = matrix @ Euler(rot).to_matrix().to_4x4()
            self.k.box(self.title+' / '+m, matrix.translation, size, self.stock[m],
                       bevel, matrix.to_euler())
            return
        R = Euler(rot).to_matrix() if rot else Matrix.Identity(3)
        self.mesh([Vector(pos)+R @ Vector(p) for p in self.k.corners(size)], self.k.F, m)

    def rings(self, rows, m, n=12, phase=0, tilt=None, offset=(0, 0, 0), caps=True):
        """Rows (z, xr, yr[, xc, yc]) describe a cross-section in local space."""
        v = []
        R = tilt if tilt is not None else Matrix.Identity(3)
        for z, a, b, *center in rows:
            x, y = center or (0, 0)
            for i in range(n):
                t = tau*i/n + phase
                v.append(Vector(offset) + R @ Vector((x+a*cos(t), y+b*sin(t), z)))
        f = [(j+i, j+(i+1)%n, j+(i+1)%n+n, j+i+n)
             for j in range(0, len(v)-n, n) for i in range(n)]
        if caps:
            f += [tuple(reversed(range(n))), tuple(range(len(v)-n, len(v)))]
        self.mesh(v, f, m)

    def cyl(self, pos, r, h, m, n=12, top=None):
        t = r if top is None else top
        self.rings([(-h*.5,r,r), (h*.5,t,t)], m, n, offset=pos)

    def tube(self, a, b, r, m, top=None, n=9):
        d = Vector(b)-Vector(a)
        t = r if top is None else top
        self.rings([(0,r,r), (d.length,t,t)], m, n, tilt=d.to_track_quat('Z','Y').to_matrix(), offset=a)

    def path(self, points, r, m, closed=False, n=7):
        for a, b in zip(points, points[1:] + (points[:1] if closed else [])):
            self.tube(a, b, r, m, n=n)

    def oval(self, p, size, m, rot=(0,0,0), n=12, bands=6):
        x, y, z = size
        angles = [pi*(j/bands-.5)*.945 for j in range(bands+1)]
        self.rings([(z*sin(t), x*cos(t), y*cos(t)) for t in angles], m, n,
                   tilt=Euler(rot).to_matrix(), offset=p)

    def halo(self, p, r, wire, m, axis='Z', n=20):
        x, y, z = p
        pts = [(x+r*cos(i*tau/n), y+r*sin(i*tau/n) if axis=='Z' else y,
                z if axis=='Z' else z+r*sin(i*tau/n)) for i in range(n)]
        self.path(pts, wire, m, True, 6)

    def text(self, body, p, size, m, yaw=0, align='CENTER', depth=.0015):
        rot = self.matrix.to_3x3() @ Euler((pi/2,0,yaw)).to_matrix()
        return self.k.label(self.title+' / '+body, body, self.matrix @ Vector(p),
                            size, self.stock[m], rot.to_euler(), depth, align)

    def lamp(self, name, p, color, power, size, target=None):
        self.k.light('Koi • '+name, self.matrix @ Vector(p), color, power, size,
                     self.matrix @ Vector(target) if target is not None else None)
