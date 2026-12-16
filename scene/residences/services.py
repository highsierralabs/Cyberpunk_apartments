"""Outside the doors, down to the post boxes and up to the water tank."""
from math import cos, sin, pi
from .homes import Wall, pot


def face_disc(w, name, x, y, z, r, thick, mat, n=12):
    return w.k.cyl(name, (x, y, z), r, thick, mat, n, (pi/2, 0, 0))


def meter(w, x, y, z):
    k = w.k
    k.box('Smart meter', (x, y, z), (.316, .177, .46), w.stone, .021)
    w.trim('Meter lid', (x, y-.095, z), (.25, .02, .412), w.tile)
    face_disc(w, 'Seal', x, y-.114, z+.037, .108, .039, w.soot, 16)
    face_disc(w, 'Consumption', x, y-.138, z+.037, .087, .015, w.bone, 16)
    k.rod('Needle', (x, y-.151, z+.037), (x+w.rng.uniform(-.044, .044), y-.151, z+.099), .006, w.brick)
    w.trim('Counter', (x, y-.123, z-.113), (.175, .045, .064), w.seal)
    for i in range(4):
        w.trim('Counter digits', (x-.047+i*.031, y-.148, z-.114), (.016, .007, .028), w.mint)
    for dx in [-.118, .118]:
        for dz in [-.18, .18]:
            w.trim('Meter screws', (x+dx, y-.116, z+dz), (.02, .027, .02), w.iron)


def doors(w):
    w.group('10   The neighbours')
    k = w.k
    box = k.box
    for index, x in enumerate([3.902, 5.96]):
        meter(w, x, -.112, 5.95)
        for dx, thick, mat in [(-.077, .024, w.iron), (.026, .018, w.rust)]:
            k.line('Meter drop', [(x+dx, -.106, 6.135), (x+dx, -.106, 6.449),
                                  (x+dx+.113, -.106, 6.555), (x+dx+.113, -.106, 7.132)],
                   thick, mat)
            k.line('Feed', [(x+dx, -.106, 5.768), (x+dx, -.106, 5.489),
                            (x+dx-.092, -.106, 5.389), (x+dx-.092, -.106, 4.463)], thick, mat)
            for z in [4.69, 5.226, 6.32, 6.689, 6.975]:
                shift = -.092 if z<5.3 else .113 if z>6.6 else 0
                w.trim('Cable straps', (x+dx+shift, -.096, z), (.085, .12, .035), w.zinc)
        box('Breakers', (x+.097, -.118, 5.058), (.242, .156, .405), w.patina, .018)
        for i in range(3):
            w.trim('Vents', (x+.093, -.203, 5.168-i*.044), (.157, .012, .017), w.soot)
        box('Latch', (x+.168, -.21, 4.967), (.031, .041, .073), w.ochre, .006)
        # The cable meets the raceway above the exterior lights.
    k.rod('Main raceway', (1.85, -.094, 7.129), (7.755, -.094, 7.129), .052, w.iron)
    for x in [2.88, 4.93, 6.96]:
        w.trim('Junction', (x, -.122, 7.112), (.215, .177, .151), w.zinc)
        w.trim('Lighting tails', (x, -.138, 7.00), (.069, .059, .232), w.iron)
        for j in range(5):
            w.trim('Lamp guard', (x+(j-2)*.131, -.373, 6.861), (.009, .023, .112), w.soot)
        for dx in [-.324, .324]:
            for dz in [-.081, .081]:
                face_disc(w, 'Plate screws', x+dx, -.253, 5.835+dz, .011, .007, w.zinc, 8)
        for dz in [-.714, .56]:
            k.cyl('Hinge', (x-.499, -.246, 5.579+dz), .018, .155, w.zinc, 8)
        # Keep the gallery free. Personal belongings occupy the jamb recesses.
        for dx in [-.335, -.253, -.171, .171, .253, .335]:
            w.trim('Shoe plate knurls', (x+dx, -.243, 4.74), (.031, .018, .119), w.slate)
        box('Letter slot', (x-.083, -.239, 5.171), (.471, .042, .092), w.iron, .01)
        w.trim('Slot flap', (x-.083, -.262, 5.182), (.421, .011, .055), w.zinc)
    # Resident 201 has a favourite pair of muddy boots and a shade plant.
    pot(w, 2.142, -.334, 4.456, .55, w.brick)
    pot(w, 7.67, -.392, 4.456, .789, w.jade)
    pot(w, 3.973, -.267, 4.456, .315, w.ochre)
    for x in [3.558, 3.709]:
        box('Sole', (x, -.293, 4.487), (.125, .269, .054), w.soot, .02)
        box('Toe', (x, -.293, 4.538), (.119, .25, .09), w.ochre, .026)
        k.cyl('Boot shaft', (x, -.233, 4.629), .064, .212, w.ochre, 9, top=.078)
        k.cyl('Rubber cuff', (x, -.233, 4.732), .08, .024, w.soot, 9)
    # Resident 202 has a potted cutting, a token and a packet from downstairs.
    box('Parcel', (5.721, -.288, 4.556), (.288, .246, .196), w.rust, .009)
    w.trim('Tape', (5.703, -.288, 4.555), (.065, .252, .203), w.ochre)
    w.trim('Delivery slip', (5.791, -.415, 4.559), (.131, .012, .098), w.bone)
    for i in range(8):
        w.trim('Barcode', (5.747+i*.012, -.423, 4.566), (.003+(i%3)*.002, .005, .048), w.seal)
    for x, z, mat in [(4.651, 5.57, w.ochre), (4.760, 5.539, w.bone), (6.722, 5.58, w.tv)]:
        box('Note', (x, -.229, z), (.097, .01, .129), mat, .003, (0, w.rng.uniform(-.17, .17), 0))
        face_disc(w, 'Magnet', x, -.24, z+.051, .012, .01, w.brick)
        for i in range(3):
            w.trim('Ink', (x, -.237, z+.012-i*.018), (.061-i*.009, .007, .006), w.iron)
    # A three-colour braided pull by 203.
    k.line('Bell string', [(7.391, -.235, 6.448), (7.455, -.286, 6.105),
                           (7.445, -.289, 5.951)], .006, w.ochre)
    for i, mat in enumerate([w.brick, w.ochre, w.patina]):
        k.cyl('Bell', (7.445, -.289, 5.962-i*.097), .052, .066, mat, 8, top=.016)
    # Plate centered on the outside guard of the upper landing, visible on approach.
    box('Gallery marker', (2.613, -2.413, 5.014), (.836, .059, .529), w.iron, .016)
    box('Marker face', (2.613, -2.446, 5.014), (.764, .024, .461), w.ochre, .009)
    k.label('Gallery index', '02', (2.568, -2.47, 5.01), .469, w.seal)
    for i in range(3):
        w.trim('Station stripes', (2.869, -2.466, 4.902+i*.113), (.072, .018, .065), w.seal)


def ground(w):
    w.group('11   Post, shutter & transformer')
    k = w.k
    box = k.box
    front = Wall(w)
    for x in [1.752, 4.527, 7.838]:
        box('Spandrel pier', (x, -.092, 2.157), (.277, .212, 3.98), w.iron, .024)
        w.trim('Footings', (x, -.111, .366), (.297, .271, .42), w.stone)
    box('Kick course', (4.804, -.047, .332), (6.367, .119, .353), w.iron, .024)
    box('Loading bay', (5.732, -.078, 1.61), (1.87, .164, 2.89), w.iron, .03)
    box('Roller', (5.732, -.168, 1.641), (1.663, .079, 2.69), w.patina, .022)
    for j in range(28):
        w.trim('Rolling slats', (5.732, -.226, .403+j*.092), (1.68, .065, .043), w.slate)
    box('Shutter box', (5.731, -.239, 3.026), (1.953, .399, .329), w.iron, .047)
    box('Oil sill', (5.731, -.218, .219), (1.785, .394, .126), w.zinc, .023)
    for dx in [-.656, .656]:
        for j in range(4):
            box('Slide stripe', (5.73+dx, -.276, .424+j*.18), (.153, .018, .079), w.ochre,
                rot=(0, -.41, 0))
    for j in range(6):
        x = 2.303+j*.347
        w.trim('Tiled piers', (x, -.042, 1.601), (.322, .107, 2.836), w.stone if j%2 else w.patina)
    box('Post', (3.18, -.185, 1.48), (1.862, .321, 1.822), w.soot, .034)
    for i in range(3):
        for j in range(4):
            x = 2.612+i*.563
            z = .823+j*.376
            mat = w.rng.choice([w.tile, w.stone, w.jade, w.patina])
            box('Post box', (x, -.36, z), (.53, .068, .344), mat, .014)
            w.trim('Post slot', (x, -.399, z+.061), (.406, .023, .051), w.seal)
            w.trim('Post flap', (x, -.413, z+.078), (.429, .033, .03), w.zinc)
            w.trim('Tenant label', (x-.08, -.398, z-.069), (.231, .019, .078), w.iron)
            k.label('Tenant', str((j+2)*100+i+1) if j<3 else chr(65+i),
                    (x-.08, -.413, z-.07), .072, w.bone, depth=.003)
            face_disc(w, 'Key hole', x+.161, -.404, z-.065, .034, .028, w.iron)
            if (i, j) in [(1, 2), (0, 0), (2, 3)]:
                box('Paper envelope', (x, -.458, z+.03), (.219, .155, .029), w.bone,
                    rot=(.39, 0, 0))
    box('Post canopy', (3.18, -.239, 2.469), (2.05, .537, .124), w.patina, .019)
    w.trim('Post light', (3.18, -.492, 2.4), (1.794, .116, .039), w.rice)
    k.light('Mail slot light', (3.189, -.67, 2.36), 'ffae61', 28, 1.063, (3.19, -.24, 1.39))
    box('Post index', (3.18, -.158, 2.799), (1.741, .228, .381), w.iron, .023)
    k.label('Mail', 'K O I   /   P O S T', (3.18, -.282, 2.804), .154, w.bone)
    # Meter pairs run up to the service conduits.
    for x in [7.106, 7.516]:
        meter(w, x, -.135, 1.53)
        k.rod('Power drop', (x, -.132, 1.675), (x, -.132, 3.611), .043, w.iron)
        k.rod('Power drop', (x, -.132, .202), (x, -.132, 1.38), .038, w.zinc)
    for z in [3.51, 3.662, 3.816]:
        k.line('Surface conduit', [(1.79, -.155, z), (6.65, -.155, z),
                                  (7.04, -.155, z+.096), (7.81, -.155, z+.096)], .041, w.iron)
    for x in [2.36, 3.17, 4.016, 5.042, 5.928, 6.539, 7.43]:
        w.trim('Wall clamps', (x, -.156, 3.69), (.073, .143, .563), w.zinc)
    front.screen(7.276, 2.657, .88, 1.327, .208, w.soot)
    # Fixed illuminated directory on the outer, downhill side of the first stringer.
    box('Directory', (3.628, -3.726, 1.096), (.812, .082, .431), w.seal, .027)
    k.label('Directory', '201 - 203', (3.533, -3.773, 1.109), .145, w.rice, depth=.004)
    k.line('Up', [(3.84, -3.775, 1.045), (3.958, -3.775, 1.164), (3.862, -3.775, 1.164),
                  (3.958, -3.775, 1.164), (3.958, -3.775, 1.069)], .017, w.mint)
    for x in [3.273, 3.988]:
        w.trim('Directory frame', (x, -3.682, 1.093), (.036, .107, .337), w.iron)
    # Paint chips and rust blooms collect on the joint between steel and pavement.
    for x, y in [(2.1, -2.21), (7.83, -3.54), (7.83, -1.37)]:
        for i in range(15):
            w.trim('Salt scars', (x+w.rng.uniform(-.065, .065), y-.074, w.rng.uniform(.683, 1.481)),
                   (w.rng.choice([.012, .032]), .006, w.rng.uniform(.012, .074)), w.rust if i%3 else w.jade)
    pot(w, 2.431, -1.777, .15, 1.433, w.brick)
    pot(w, 1.931, -1.559, .15, .867, w.jade)
    pot(w, 6.781, -.67, .15, .817, w.ochre)



def pipe(w, x, y, a, b, r, color, west=False):
    k = w.k
    k.cyl('Rainwater leader', (x, y, (a+b)/2), r, b-a, color, 10)
    for j in range(round((b-a)/1.18)+1):
        z = a+.141+(b-a-.282)*j/max(1, round((b-a)/1.18))
        k.cyl('Slip joint', (x, y, z), r*1.26, .114, w.iron, 10)
        k.cyl('Coupling', (x, y, z+.038), r*1.29, .023, w.zinc, 10)
        if west:
            w.trim('Pipe bracket', (x+(.14 if x<0 else -.075), y, z), (.32, .079, .054), w.iron)
        else:
            w.trim('Pipe bracket', (x, y+.111, z), (.079, .27, .054), w.iron)


def drains(w):
    w.group('12   Stormwater & service risers')
    k = w.k
    for x, r, mat in [(1.785, .094, w.rust), (7.884, .093, w.patina)]:
        pipe(w, x, -.293, .232, 7.87, r, mat)
        k.line('Running trap', [(x, -.293, .30), (x, -.404, .192), (x, -.527, .192)], r, mat)
        k.line('Upper swan neck', [(x, -.293, 7.85), (x, -.293, 8.093),
                                   (x, -.177, 8.202), (x, .29, 8.202), (x, .409, 8.32),
                                   (x, .409, 11.143)], r, mat)
    for y, r, mat in [(.221, .093, w.rust), (7.826, .113, w.patina), (4.612, .068, w.iron)]:
        pipe(w, -8.24, y, 4.386, 11.197, r, mat, True)
        k.line('West drain shoe', [(-8.24, y, 4.446), (-8.147, y, 4.328), (-7.948, y, 4.328)], r, mat)
    # A pair of conduits turns the corner, tied to the outside of the ceramic band.
    for j in range(2):
        z = 7.619-.084*j
        k.line('Trunk cable', [(-8.331, 7.93, z), (-8.331, .054, z), (-8.269, -.212, z),
                               (-8.10, -.347, z), (-5.13, -.347, z), (-4.739, -.222, z),
                               (-4.47, -.126, z)], .027, w.iron if j else w.patina)
        for y in [.54, 1.88, 3.11, 4.46, 5.67, 6.92]:
            w.trim('Cable mount', (-8.186, y, z), (.383, .054, .053), w.iron)
    for z, mat in [(5.09, w.iron), (7.196, w.zinc)]:
        for y in [1.0, 3.2, 4.8, 7.1]:
            w.trim('West support', (-8.161, y, z), (.33, .073, .049), mat)
    k.light('West light escape', (-8.46, 2.31, 6.22), 'ff9d49', 25, 1.99, (-8.61, 2.31, 5.07))
    k.light('West lantern', (-8.43, 5.72, 9.39), 'ffa75f', 29, 1.14, (-8.74, 5.72, 8.38))
    for y in [1.66, 2.78, 6.67]:
        pot(w, -8.29, y, 8.094, .717, w.brick if y<2.5 else w.patina)
    # Corner's east return is mostly in shadow, but visible behind the staircase.
    for y in [.275, 3.59, 7.77]:
        pipe(w, 8.11, y, .211, 11.214, .078, w.iron, True)
    for y in [2.12, 5.71]:
        for z in [2.152, 6.075, 9.555]:
            w.trim('East ventilation', (8.066, y, z), (.146, 2.075, 1.247), w.iron)
            for i in range(12):
                w.trim('East grille', (8.149, y, z-.544+i*.095), (.052, 1.893, .042), w.patina)


def water(w, x, y, radius, h, siding):
    k = w.k
    # Steel trestle with diagonal joint plates under a ribbed galvanised tank.
    z = 11.31
    for dx in [-.676, .676]:
        for dy in [-.676, .676]:
            w.trim('Tank legs', (x+dx*radius, y+dy*radius, z+.336), (.149, .149, .672), w.iron)
            w.trim('Concrete foot', (x+dx*radius, y+dy*radius, z+.074), (.303, .303, .148), w.stone)
        w.spans('Trestle brace', (x+dx*radius, y-.676*radius, z+.102),
                (x+dx*radius, y+.676*radius, z+.597), .068, .063, w.patina)
        w.spans('Trestle brace', (x-.676*radius, y+dx*radius, z+.102),
                (x+.676*radius, y+dx*radius, z+.597), .068, .063, w.patina)
    k.cyl('Tank cradle', (x, y, z+.669), radius+.085, .146, w.iron, 20)
    k.cyl('Storage tank', (x, y, z+.735+h/2), radius, h, siding, 20)
    for v in [.044, .141, .281, .737, .833, .954]:
        k.cyl('Ribbed steel', (x, y, z+.735+h*v), radius+.027, .046, w.zinc, 20)
    for j in range(20):
        a = j*pi/10
        k.cyl('Vertical seam', (x+radius*cos(a), y+radius*sin(a), z+.73+h/2),
              .016, h, w.slate, 6)
    k.cyl('Tank waist', (x, y, z+.735+h*.504), radius+.032, .376*h, w.patina, 20)
    k.cyl('Safety yellow', (x, y, z+.735+h*.644), radius+.04, .093*h, w.ochre, 20)
    k.cyl('Rolled rim', (x, y, z+.733+h), radius+.072, .095, w.iron, 20)
    k.cyl('Conical cover', (x, y, z+.905+h), radius+.057, .302, w.patina, 20, top=.232)
    k.cyl('Maintenance hatch', (x, y, z+1.087+h), .273, .085, w.zinc)
    if radius>.83:
        k.box('Inspection plate', (x, y-radius-.047, z+.735+h*.447), (.983, .058, .456), w.iron, .017)
        k.label('Water service', 'W  /  04', (x, y-radius-.084, z+.735+h*.447), .234, w.bone)
    for dx in [-.23, .23]:
        k.rod('Ladder rail', (x+dx, y+radius+.138, z+.124),
              (x+dx, y+radius+.138, z+1.051+h), .028, w.zinc)
    for j in range(int((h+.885)/.26)):
        k.rod('Ladder rung', (x-.233, y+radius+.138, z+.294+j*.26),
              (x+.233, y+radius+.138, z+.294+j*.26), .018, w.zinc)
    for zp in [z+.868, z+h+.634]:
        for dx in [-.23, .23]:
            k.rod('Ladder support', (x+dx, y+radius+.138, zp), (x+dx, y+radius-.085, zp), .025, w.iron)
    k.line('Overflow', [(x+radius*.82, y, z+h+.264), (x+radius+.128, y, z+h+.264),
                        (x+radius+.233, y, z+h+.15), (x+radius+.233, y, z+.37),
                        (x+radius+.098, y, z+.223), (x, y, z+.223), (x, y, z)], .073, w.rust)


def antenna(w, x, y, z, h):
    k = w.k
    k.cyl('Mast ballast', (x, y, z+.127), .229, .254, w.stone, 8)
    k.cyl('Radio mast', (x, y, z+h/2), .084, h, w.iron, 10, top=.029)
    for side in [-1, 1]:
        k.rod('Guy', (x+side*.85, y+.741, z), (x, y, z+h*.659), .009, w.iron, 6)
    for a, v in [(.17, .89), (-.74, .689)]:
        for u in [-1, 1]:
            k.rod('Yagi boom', (x, y, z+h*v), (x+u*.86*cos(a), y+u*.86*sin(a), z+h*v), .022, w.zinc)
        for i in range(7):
            u = (i-3)*.24
            d = .281-.023*i
            k.rod('Antenna element', (x+u*cos(a)+d*sin(a), y+u*sin(a)-d*cos(a), z+h*v),
                  (x+u*cos(a)-d*sin(a), y+u*sin(a)+d*cos(a), z+h*v), .012, w.zinc, 6)
    k.cyl('Obstruction light', (x, y, z+h+.073), .062, .147, w.ember, 8)


def roof(w):
    w.group('13   Water towers & boiler yard')
    k = w.k
    box = k.box
    water(w, 5.282, 2.528, 1.036, 1.864, w.stone)
    water(w, 6.369, 5.484, .788, 1.301, w.jade)
    for x in [3.524, 4.252]:
        box('Heat pump', (x, 5.854, 11.989), (.664, 1.946, 1.35), w.stone, .05)
        for y in [5.374, 6.367]:
            k.cyl('Fan', (x, y, 12.685), .293, .095, w.iron, 16)
            for i in range(-3, 4):
                w.trim('Fan cover', (x+i*.065, y, 12.737), (.024, 2*(.293**2-(.065*i)**2)**.5, .021), w.zinc)
        for j in range(9):
            w.trim('Intake', (x, 4.873, 11.627+j*.092), (.583, .036, .055), w.iron)
    for j in range(3):
        z = 11.448+j*.179
        k.line('Hot water riser', [(2.454, 3.607, z), (3.058, 3.607, z), (3.446, 3.218, z),
                                   (3.446, 1.371, z), (3.756, 1.061, z), (5.237, 1.061, z),
                                   (5.56, 1.372, z), (5.56, 2.457, z)],
               .068, w.rust if j==1 else w.iron)
    for x in [3.844, 4.941]:
        w.trim('Riser saddle', (x, 1.059, 11.611), (.078, .188, .602), w.zinc)
    for x in [-7.9, 7.9]:
        box('Roof kerb', (x, 3.851, 11.493), (.19, 7.921, .369), w.patina, .014)
        w.rail_run((x, .026, 11.53), (x, 7.71, 11.53), 9, height=.744)
    for x, span in [(-7.001, 1.97), (5.226, 5.321)]:
        box('Front parapet', (x, -.056, 11.492), (span, .189, .364), w.patina, .018)
        w.rail_run((x-span/2+.05, -.056, 11.529), (x+span/2-.05, -.056, 11.529), max(2, round(span)), height=.743)
    w.rail_run((-7.82, 7.869, 11.31), (7.82, 7.869, 11.31), 14)
    for x in [-7.11, -6.61]:
        k.cyl('Kitchen exhaust', (x, 3.399, 12.458), .194, 2.296, w.zinc, 12)
        for z in [11.441, 12.126, 13.284]:
            k.cyl('Crimp', (x, 3.399, z), .215, .073, w.iron, 12)
        for i in range(3):
            k.cyl('Cowl', (x, 3.399, 13.599+i*.099), .243, .052, w.slate, 12, top=.182)
    w.group('14   Radio nights')
    antenna(w, -4.851, 2.887, 14.09, 1.917)
    antenna(w, 7.367, 4.197, 11.31, 3.584)
    # Catenary dips between the mast foot and the two shorter roof pinnacles.
    for x, y, z in [(1.792, 2.784, 15.397), (-7.131, 5.221, 13.883)]:
        bottom = 11.31 if x<0 else 14.09
        k.cyl('Service pole', (x, y, (z+bottom)/2), .055, z-bottom, w.iron, 10)
        for j in range(2):
            pts = []
            for i in range(15):
                t = i/14
                pts.append((-4.851+t*(x+4.851), 2.887+t*(y-2.887),
                            15.639+t*(z-15.639)-(.37+.095*j)*4*t*(1-t)-j*.117))
            k.line('Overhead copper', pts, .012, w.iron, n=0)
    box('Storm lip', (-1.703, .832, 14.187), (9.14, .144, .199), w.patina, .011)
    box('Roof cap', (-1.703, .825, 14.294), (9.181, .169, .047), w.zinc, .008)
    receiver(w)
    # West penthouse relief.
    box('Penthouse vent', (-6.004, 4.27, 12.564), (.158, 3.556, 1.583), w.iron, .017)
    for j in range(17):
        w.trim('Penthouse fins', (-6.125, 4.269, 11.851+j*.087), (.122, 3.414, .041), w.patina)
    for dx in [-2.57, -.789, 1.035]:
        k.cyl('Roof vent', (dx, 5.689, 14.395), .129, .615, w.iron, 10)
        k.cyl('Vent cap', (dx, 5.689, 14.725), .213, .145, w.zinc, 10, top=.083)
    k.light('Pump work light', (3.201, 1.071, 12.645), 'ff933a', 46, .44)
    box('Pump wall lamp', (2.616, 1.746, 12.905), (.314, .449, .192), w.iron, .021)
    box('Lamp diffuser', (2.666, 1.746, 12.792), (.217, .403, .054), w.sodium, .011)



def receiver(w):
    """Dished aerial with a faceted reflector, spiders, feed horn and clamped pedestal."""
    k = w.k
    x, y, z = -.394, 3.746, 15.035

    def point(radius, angle, offset):
        u = radius*cos(angle)
        v = radius*sin(angle)
        return (x+.773*u-.331*v+.54*offset, y+.634*u+.403*v-.66*offset, z+.852*v+.522*offset)

    count = 24
    verts = [(x, y, z)]
    faces = []
    for j in range(1, 6):
        radius = .171*j
        for i in range(count):
            verts.append(point(radius, i*2*pi/count, .39*radius**2))
        a = 1+count*(j-1)
        for i in range(count):
            b, c = a+i, a+(i+1)%count
            faces.append((0, b, c) if j==1 else (b-count, b, c, c-count))
    panel = k.mesh('Parabolic reflector', verts, faces, w.stone)
    panel.data.materials.append(w.tile)
    for f in panel.data.polygons:
        if f.index%count in [2, 3, 16, 17]:
            f.material_index = 1
    k.line('Dish rim', verts[-count:], .024, w.zinc, cyclic=True)
    for i in range(3):
        k.rod('Feed spider', point(.801, 2*pi*i/3+.31, .25), point(0, 0, .707), .018, w.iron)
    k.rod('Feed horn', point(0, 0, .575), point(0, 0, .793), .087, w.ochre)
    k.rod('Coax seal', point(0, 0, .787), point(0, 0, .844), .067, w.iron)
    k.cyl('Azimuth bolt', (x-.145, y+.174, 14.224), .31, .283, w.patina)
    k.cyl('Pedestal', (x-.145, y+.174, 14.62), .079, .88, w.zinc)
    k.rod('Saddle', point(0, 0, -.38), point(0, 0, .05), .161, w.iron)
    k.line('Receiver cable', [point(0, 0, -.297), (x-.189, y+.28, 14.49),
                              (x-.25, y+.361, 14.174), (x-.551, y+.622, 14.123),
                              (-3.441, 4.372, 14.123), (-4.851, 2.887, 14.123)], .023, w.iron)
    # Roof seams and rain channels remain visible between the silhouettes.
    for i in range(11):
        w.trim('Roof seam', (-5.756+i*.805, 4.23, 14.102), (.035, 6.572, .027), w.iron)
    for dx in [-2.08, 2.166]:
        w.trim('Storm channel', (dx, 4.211, 14.108), (.117, 6.609, .038), w.patina)
    for j in range(4):
        w.trim('Roof patch', (-3.922+j*.353, 5.75, 14.111), (.326, .91, .033), w.slate)
    # A closed maintenance hatch on the tank side of the penthouse.
    k.box('Plant hatch', (2.599, 2.576, 12.401), (.125, 1.207, 2.173), w.iron, .016)
    k.box('Hatch door', (2.671, 2.576, 12.401), (.039, 1.053, 1.999), w.patina, .013)
    for j in range(6):
        w.trim('Hatch louver', (2.708, 2.577, 12.994-j*.066), (.073, .798, .039), w.soot)
    w.trim('Latch plate', (2.713, 2.969, 12.291), (.058, .103, .371), w.iron)
    k.rod('Hatch grip', (2.787, 2.969, 12.253), (2.787, 2.774, 12.253), .025, w.ochre)
    k.rod('Hatch grip', (2.787, 2.969, 12.253), (2.699, 2.969, 12.253), .025, w.ochre)
    for j in range(3):
        k.rod('Cableway', (2.659, 3.407+j*.114, 11.311), (2.659, 3.407+j*.114, 13.815),
              .035, w.iron if j else w.rust)
    for j in range(4):
        w.trim('Cableway cleat', (2.657, 3.522, 11.712+j*.6), (.136, .386, .073), w.zinc)
