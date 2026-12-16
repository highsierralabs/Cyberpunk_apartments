"""Koi House front and west elevations. Metres, floor levels at finished surface."""
from collections import defaultdict
from math import atan2
from .homes import windows, garden
from .services import doors, ground, drains, roof
from random import Random


class Works:
    """Batch small parts by trade and finish, keeping the main pieces editable."""

    def __init__(self, kit):
        self.k = kit
        self.rng = Random(1419)
        self.parts = defaultdict(list)
        for key, color, rough, metal, pixel in [
            ('soot', '192436', .38, .4, .04), ('iron', '2c3b47', .25, .64, .06),
            ('seal', '111924', .44, .05, .03), ('slate', '445466', .56, .13, .095),
            ('jade', '568885', .44, .21, .06), ('tile', '8ca99c', .36, .08, .05),
            ('stone', '617681', .54, .08, .115), ('zinc', '91a3ab', .28, .57, .035),
            ('patina', '317575', .36, .36, .045), ('enamel', '119b95', .25, .4, .038),
            ('rail', '48c9b8', .2, .48, .033), ('brick', 'be5940', .54, .14, .04),
            ('rust', '855841', .52, .34, .035), ('ochre', 'eea136', .39, .24, .032),
            ('bone', 'e3d5ab', .4, .2, .04), ('oak', '835042', .32, .08, .036),
            ('glass', '213347', .145, .52, .055), ('lacquer', '803446', .27, .35, .026),
            ('plant', '1f6853', .38, 0, .025), ('sprout', '6caa73', .42, 0, .05),
            ('fern', '357c62', .5, 0, .035), ('cotton', '698999', .7, 0, .05),
        ]:
            setattr(self, key, kit.mat('02 / '+key, color, rough, metal, pixel=pixel))
        for key, color, power in [
            ('tube', '5affea', 3.5), ('mint', '64ffdc', .95), ('sodium', 'ffad4e', 4),
            ('rice', 'ffdc9b', 3.5), ('ember', 'ff5151', 4.3), ('peach', 'ffa460', .95),
            ('tea', 'da7043', .28), ('tv', '79d9e3', .59), ('dusk', '576598', .18),
        ]:
            setattr(self, key, kit.mat('02 / '+key, color, rough=.34, emit=power,
                                      pixel=.05 if key in ('tea', 'peach', 'tv', 'dusk') else 0))

    def group(self, name):
        self.flush()
        self.k.group('02 • '+name)

    def trim(self, name, pos, size, mat):
        self.parts[name, mat].append((pos, size))

    def flush(self):
        for (name, mat), items in self.parts.items():
            self.k.boxes(name, items, mat)
        self.parts.clear()

    def spans(self, name, a, b, width, depth, mat):
        """A square-edged member sloping in elevation."""
        dx, dy, dz = (q-p for p, q in zip(a, b))
        center = tuple((p+q)/2 for p, q in zip(a, b))
        length = (dx*dx + dy*dy + dz*dz)**.5
        self.k.box(name, center, (length, width, depth), mat, .006,
                   (0, -atan2(dz, (dx*dx+dy*dy)**.5), atan2(dy, dx)))

    def shell(self):
        self.group('01   Transfer slab & stepped tenement')
        box = self.k.box
        box('Utility rooms', (4.8, 4, 2.15), (6.4, 8, 4), self.slate, .035)
        box('Cafe ceiling transfer', (0, 4, 4.30), (16, 8, .3), self.iron, .032)
        box('02   Deep blue ceramic', (0, 4, 6.115), (16, 8, 3.33), self.slate, .045)
        box('03   Recessed garden deck', (0, 3.77, 7.895), (16, 8.46, .23), self.soot, .04)
        box('03   Setback', (0, 4.48, 9.545), (16, 7.04, 3.09), self.jade, .045)
        box('04   Eave', (0, 3.75, 11.19), (16, 8.5, .24), self.iron, .035)
        box('04   Penthouse', (-1.7, 4.55, 12.58), (8.5, 6.1, 2.56), self.stone, .045)
        box('04   Projecting cap', (-1.7, 4.18, 13.975), (9.25, 7.26, .23), self.soot, .04)
        for z, y, w, x in [(4.32, -.065, 16, 0), (7.92, -.48, 16, 0),
                            (11.25, -.54, 16, 0), (14.02, .50, 9.28, -1.7)]:
            box('Rolled coping', (x, y, z), (w, .12, .093), self.patina, .018)
            self.trim('Staggered drip edge', (x, y, z-.065), (w, .115, .028), self.zinc)
            for j in range(12):
                self.trim('Cover straps', (x-w/2+(j+.5)*w/12, y, z-.02), (.06, .145, .165), self.iron)
        # The front bays carry a stronger vertical rhythm than the slab bands.
        for x in [-7.84, -4.85, -1.7, 1.66, 7.83]:
            box('Column', (x, -.085, 6.11), (.26, .28, 3.31), self.iron, .022)
            self.trim('Ceramic reveals', (x, -.235, 6.08), (.155, .045, 3.27), self.patina)
        for x in [-7.84, -4.85, -.38, 3.68, 7.83]:
            box('Balcony pier', (x, -.17, 9.53), (.20, .24, 3.06), self.tile, .015)
            self.trim('Pier kick', (x, -.17, 8.25), (.22, .26, .46), self.iron)
            self.trim('Shoe', (x, -.17, 10.94), (.31, .38, .29), self.patina)
        for x in [-7.67, -4.6, -1.3, 1.82]:
            self.trim('Joints', (x, -.043, 6.11), (.035, .09, 3.25), self.soot)
        for z in [4.55, 7.47]:
            self.trim('Ribbon course', (-3.17, -.05, z), (9.56, .15, .14), self.iron)

    def rail_run(self, a, b, n, ribbon=False, height=1.015):
        """Guard between walking-surface coordinates. End posts touch both decks."""
        lerp = lambda u, dz: tuple(p+(q-p)*u+(dz if i==2 else 0)
                                   for i, (p, q) in enumerate(zip(a, b)))
        for j in range(n+1):
            self.trim('Guard uprights', lerp(j/n, height/2-.015), (.055, .055, height+.03), self.enamel)
            self.trim('Guard boots', lerp(j/n, .07), (.091, .091, .15), self.iron)
            self.trim('Brass ferrules', lerp(j/n, height-.065), (.064, .064, .043), self.ochre)
        for h in [.23, .44, .65]:
            self.k.rod('Infill', lerp(0, h), lerp(1, h), .014, self.patina)
        self.spans('Rail', lerp(0, height), lerp(1, height), .097, .082, self.rail)
        if ribbon:
            self.spans('Diffuser', lerp(.015, height-.052), lerp(.985, height-.052),
                       .076, .026, self.tube)

    def stair(self):
        self.group('02   Switchback / twenty-four rises')
        box = self.k.box
        h = (4.45-.15)/24
        run = (6.73-3.2)/11
        for flight, (x0, z0, y, direction) in enumerate([(3.2, .15, -3.105, 1), (6.73, 2.30, -1.80, -1)]):
            x1 = x0 + direction * run * 11
            for i in range(11):
                x = x0 + direction * run * (i+.5)
                z = z0 + h*(i+1)
                box('Tread %02d' % (flight*12+i+1), (x, y, z-.041), (run+.012, 1.22, .082), self.enamel, .012)
                for j in range(4):
                    self.trim('Non-slip bars', (x+(j-1.5)*.051*direction, y, z+.003),
                              (.019, 1.13, .006), self.iron)
                nose = x - direction * run * .46
                self.trim('Nosing', (nose, y, z-.015), (.046, 1.228, .035), self.rail)
                for dy in [-.48, .48]:
                    self.trim('Nosing tabs', (nose, y+dy, z-.015), (.049, .12, .037), self.ochre)
                self.trim('Tread side', (x, y-.616, z-.052), (.236, .024, .025), self.mint)
            for sign in [-1, 1]:
                edge = y+sign*.565
                self.spans('Folded stringer', (x0, edge, z0-.095), (x1, edge, z0+11*h-.095),
                           .115, .2, self.patina)
                self.spans('Stringer edge', (x0, edge, z0-.19), (x1, edge, z0+11*h-.19),
                           .135, .033, self.enamel)
                self.rail_run((x0, edge, z0+h), (x1, edge, z0+12*h), 4,
                              ribbon=sign == -1)
        self.group('03   Turn & gallery')
        for name, x, y, z, w, d in [('U-turn', 7.365, -2.4525, 2.30, 1.27, 2.525),
                                     ('Top', 2.57, -1.79, 4.45, 1.26, 1.20),
                                     ('Access', 4.97, -.595, 4.45, 6.06, 1.19)]:
            box(name, (x, y, z-.09), (w, d, .18), self.patina, .019)
            self.trim('Landing skirt', (x, y, z-.185), (w-.035, d-.035, .085), self.iron)
            self.trim('Wet marine plate', (x, y, z-.007), (w-.045, d-.03, .023), self.iron)
            for j in range(int(w/.085)):
                self.trim('Drain slots', (x-w/2+.047+j*.085, y-d/2+.094, z+.006), (.032, .103, .004), self.seal)
        for x, y, z in [(7.83, -3.54, 2.11), (7.83, -1.37, 2.11), (2.10, -2.21, 4.26),
                        (2.10, -.32, 4.26), (7.82, -.87, 4.26), (4.96, -.86, 4.26)]:
            box('Galvanized post', (x, y, (z+.15)/2), (.144, .144, z-.15), self.enamel, .015)
            for dz, w, hh, mat in [(.255, .235, .21, self.iron), (.452, .155, .13, self.ochre),
                                  (.60, .157, .06, self.ochre), (z-.10, .176, .20, self.patina)]:
                self.trim('Post shoe', (x, y, dz), (w, w, hh), mat)
        for y in [-3.54, -1.37]:
            self.spans('Knee brace', (7.83, y, 1.28), (6.8, y, 2.136), .095, .105, self.iron)
        for a, b, n in [
            ((6.73, -3.67, 2.30), (7.94, -3.67, 2.30), 2),
            ((7.94, -3.67, 2.30), (7.94, -1.235, 2.30), 3),
            ((7.94, -1.235, 2.30), (6.73, -1.235, 2.30), 2),
            ((3.2, -2.365, 4.45), (2, -2.365, 4.45), 2),
            ((2, -2.365, 4.45), (2, -.11, 4.45), 3),
            ((3.2, -1.145, 4.45), (7.94, -1.145, 4.45), 6),
            ((7.94, -1.145, 4.45), (7.94, -.11, 4.45), 2)]:
            self.rail_run(a, b, n, ribbon=a[1]==b[1])
        for x, y, z in [(7.35, -3.69, 2.24), (2.564, -2.39, 4.39)]:
            self.trim('Turn fascia', (x, y, z), (1.22, .044, .09), self.enamel)
            self.trim('Turn LEDs', (x, y-.03, z), (1.05, .02, .028), self.tube)
        self.k.light('Turn glow', (7.41, -3.04, 3.04), '26ffdb', 42, .39)
        self.k.light('Under rail', (4.87, -3.11, 1.83), '28ffda', 31, .45)
        self.k.light('Landing wash', (2.59, -1.92, 5.09), '36ffdf', 30, .45)
        self.k.light('Under deck', (4.47, -.84, 3.96), '37edd6', 65, 1.52, (4.47, -.55, 1))

    def entrance(self):
        self.group('04   Apartment thresholds')
        box = self.k.box
        box('Long rain hood', (4.87, -.665, 7.40), (6.23, 1.4, .165), self.patina, .026)
        for x in [1.96, 4.14, 6.18, 7.85]:
            self.spans('Canopy brace', (x, -.05, 6.91), (x, -1.12, 7.35), .065, .065, self.iron)
        for j, (x, mat) in enumerate([(2.88, self.brick), (4.93, self.patina), (6.96, self.ochre)]):
            number = str(201+j)
            box('Steel frame '+number, (x, -.065, 5.63), (1.29, .15, 2.36), self.iron, .03)
            box('Closed / '+number, (x, -.149, 5.56), (1.08, .06, 2.19), mat, .016)
            box('Inset '+number, (x, -.186, 5.55), (.94, .025, 1.94), self.soot, .01)
            box('Panel '+number, (x, -.204, 5.55), (.90, .025, 1.90), mat, .012)
            for dx in [-.55, .55]:
                self.trim('Door jambs', (x+dx, -.202, 5.56), (.045, .078, 2.21), self.zinc)
            box('Sill', (x, -.158, 4.466), (1.17, .32, .032), self.zinc, .007)
            box('Boot plate', (x, -.224, 4.74), (.86, .023, .195), self.iron, .007)
            box('Louver', (x, -.228, 6.205), (.8, .024, .35), self.iron, .01)
            for i in range(5):
                self.trim('Slats', (x, -.247, 6.08+i*.062), (.732, .028, .025), self.zinc)
            box('Port plate', (x+.328, -.24, 5.506), (.136, .043, .37), self.iron, .008)
            box('Reader', (x+.328, -.27, 5.614), (.078, .017, .039), self.mint, .004)
            self.k.rod('Lever', (x+.32, -.30, 5.46), (x+.145, -.30, 5.46), .021, self.zinc)
            self.k.rod('Hub', (x+.32, -.30, 5.46), (x+.32, -.23, 5.46), .032, self.iron)
            box('Room plate', (x, -.232, 5.835), (.76, .028, .285), self.seal, .015)
            self.k.label('Number '+number, number, (x, -.253, 5.833), .309, self.rice)
            box('Caged luminaire', (x, -.19, 6.91), (.81, .33, .17), self.iron, .035)
            box('Fluorescent', (x, -.25, 6.854), (.679, .231, .085), self.rice, .019)
            self.k.light('Porch '+number, (x, -.49, 6.77), 'ffb268', 37, .62, (x, -.16, 5.23))


def build(k):
    w = Works(k)
    w.shell()
    w.stair()
    w.entrance()
    windows(w)
    garden(w)
    doors(w)
    ground(w)
    drains(w)
    roof(w)
    w.flush()
