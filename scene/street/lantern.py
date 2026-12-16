"""Two original street adverts. The fish is a loft with painted patches and ray fans."""
from math import pi, cos, sin, sqrt
from random import Random

TAU = 2 * pi


def interpolate(a, b, u):
    return tuple(x + (y - x) * u for x, y in zip(a, b))


def bez(pts, t):
    while len(pts) > 1:
        pts = [interpolate(a, b, t) for a, b in zip(pts, pts[1:])]
    return pts[0]


def curve(pts, n=24):
    return [bez(pts, i/n) for i in range(n+1)]


def strokes(k, name, paths, r, m):
    """One editable multi-spline curve per line weight and ink."""
    paths = iter(paths)
    obj = k.line(name, next(paths), r, m, n=0)
    for pts in paths:
        s = obj.data.splines.new('POLY')
        s.points.add(len(pts)-1)
        s.points.foreach_set('co', [v for p in pts for v in (*p, 1)])
    return obj


def phosphor(k, name, color, strength, alpha=1):
    """Scanlines drop out of the shell, leaving bright edges at grazing angles."""
    m = k.mat('Lantern / '+name, color)
    t = m.node_tree
    t.nodes.clear()

    def node(kind, pos):
        a = t.nodes.new('ShaderNode'+kind)
        a.location = pos
        return a

    def connect(a, b):
        t.links.new(a, b)

    def calc(op, a, b, x, y):
        v = node('Math', (x,y))
        v.operation = op
        connect(a, v.inputs[0])
        if isinstance(b, (int,float)):
            v.inputs[1].default_value = b
        elif b is not None:
            connect(b, v.inputs[1])
        return v.outputs[0]

    geo = node('NewGeometry', (-1200,300))
    split = node('SeparateXYZ', (-1000,400))
    connect(geo.outputs['Position'],split.inputs[0])
    bar = calc('MULTIPLY',split.outputs['Z'],20,-800,400)
    stripe = calc('FRACT',bar,None,-600,400)
    visible = calc('GREATER_THAN',stripe,.115,-400,400)
    mask = calc('MULTIPLY',visible,alpha,-200,400)
    layer = node('LayerWeight', (-790,-120))
    rim = calc('POWER',layer.outputs['Facing'],3,-550,-120)
    light = calc('MULTIPLY',rim,2.6,-355,-120)
    light = calc('ADD',light,.88,-160,-120)
    light = calc('MULTIPLY',light,strength,40,-120)
    air = node('BsdfTransparent',(60,240))
    glow = node('Emission',(245,10))
    glow.inputs[0].default_value=(*k.rgb(color),1)
    connect(light,glow.inputs[1])
    mix = node('MixShader',(470,260))
    connect(mask,mix.inputs[0])
    connect(air.outputs[0],mix.inputs[1])
    connect(glow.outputs[0],mix.inputs[2])
    connect(mix.outputs[0],node('OutputMaterial',(720,260)).inputs['Surface'])
    return m


# Each section gives station, elevation, lateral deflection, height and beam radii.
SPINE = [
    (0,-.25,-.04,.075,.105),(.10,-.18,-.05,.23,.24),(.35,-.025,-.07,.42,.405),
    (.72,.048,-.10,.63,.54),(1.12,.102,-.12,.805,.69),(1.7,.168,-.15,.94,.78),
    (2.39,.197,-.16,1.03,.81),(3.1,.155,-.145,.985,.77),(3.72,.08,-.07,.856,.635),
    (4.38,-.117,.044,.665,.52),(5,-.31,.141,.495,.37),(5.6,-.423,.162,.337,.255),
    (6.02,-.434,.115,.252,.18),(6.36,-.404,.033,.25,.15),(6.55,-.34,-.05,.224,.11),
]


def body(u, a, side=1, bias=0):
    v = min(int(u),len(SPINE)-2)
    t = u-v
    # Cardinal spline with reflected controls at the lips and the peduncle.
    p = SPINE[max(v-1,0)]
    b,c = SPINE[v:v+2]
    q = SPINE[min(v+2,len(SPINE)-1)]
    x,z,y,h,w = [c0+t*.5*((d-a0)+t*((2*a0-5*c0+4*d-e)+t*(3*(c0-d)+e-a0)))
                 for a0,c0,d,e in zip(p,b,c,q)]
    return (x,y-side*(w+bias)*cos(a),z+(h+bias)*sin(a))


def pigment(u,a):
    # Ragged kohaku islands follow the shoulder and taper down the back.
    h = sin(a)
    wobble = .074*sin(9*u+4*a)+.10*sin(6*a-4*u)+.045*cos(20*u+15*a)
    y = h + wobble
    if u<1.22: return 2
    if u<3.84 and y > .54-.24*sin((u-2.4)*3.1): return 2
    if u<5.12:
        if ((u-3.8)/1.45)**2 + ((y+.27)/.46)**2 < 1: return 1
        return 0 if y>-.62 else 4
    if ((u-5.77)/.83)**2+((y-.75)/.84)**2<1: return 2
    if ((u-6.36)/.82)**2+((y-.25)/.48)**2<1: return 3
    if ((u-7.22)/.8)**2+((y+.17)/.48)**2<1: return 1
    if ((u-8.02)/1.09)**2+((y-.73)/.76)**2<1: return 2
    if ((u-9.04)/.76)**2+((y+.1)/.64)**2<1: return 3
    if ((u-9.48)/.7)**2+((y-.26)/.55)**2<1: return 2
    if ((u-11)/.86)**2+((y-.62)/.86)**2<1: return 2
    if ((u-12.62)/.64)**2+((y+.21)/.64)**2<1: return 1
    if u>13.28: return 3
    return 4 if y<-.43 else 0


def lantern(k):
    k.group('31 • KOI / phosphor lantern')
    rng = Random(3703)
    base = (-7.51,-1.79,6.49)

    def world(p):
        return tuple(a+b for a,b in zip(base,p))

    def ink(name, color, value):
        return k.mat('Lantern / '+name, color, .32,emit=value)

    def path(label, pts, radius, mat):
        return k.line(label,[world(p) for p in pts],radius,mat,n=1)

    def pen(label, ctrl, radius, mat):
        return path(label,curve(ctrl),radius,mat)

    peach = ink('Pollen','ffd59e',3.9)
    ice = ink('Silkworm','ffe4ec',4.1)
    hot = ink('Fine red','ff2261',3.2)
    rose = ink('Shock pink','ff2296',4.9)
    dark = k.mat('Lantern / elderberry','280424',.32,.27,emit=.18)
    berry = ink('Red bean','930836',.64)
    pale = ink('Pearl pink','ff88ab',2.45)
    gases = [phosphor(k, *args) for args in [
        ('Petal','ff428d',1.80),('Blush','ff1169',1.33),('Poppy','fa153c',1.34),
        ('Lacquer','b90750',.71),('Silk','ff9eaa',1.55)]]
    n = 14*13
    m = 64
    verts = [world(body(14*i/n, TAU*j/m)) for i in range(n+1) for j in range(m)]
    faces, ids = [], []
    for i in range(n):
        for j in range(m):
            a,b = i*m+j, i*m+(j+1)%m
            faces.append((a,a+m,b+m,b))
            ids.append(pigment(14*(i+.5)/n,TAU*(j+.5)/m))
    faces.extend([tuple(range(m)),tuple(reversed(range(n*m,(n+1)*m)))])
    fish = k.mesh('Hana / painted lantern • 14 stations',verts,faces,gases[0])
    for gas in gases[1:]:
        fish.data.materials.append(gas)
    fish.data.polygons.foreach_set('material_index',ids+[2,3])
    for edge in (pi*.5,-pi*.5):
        path('Koi / contour',[body(i*.08,edge) for i in range(176)],.018,pale if edge>0 else rose)

    k.group('32 • KOI / eyes, scales and barbels')
    for side in (-1,1):
        # Thin overlapping scallop rows, progressively smaller at the tail.
        glints, reds = [], []
        for row in range(-4,5):
            u = 5.34+(row%2)*.225-.16*row**2/16
            while u < 12.85:
                step = .47+max(0,u-8)*.025
                ang = row*.235
                arc = [world(body(u+step*.42*cos(a*pi/8),ang+.218*sin(a*pi/8),side,.019))
                       for a in range(-4,5)]
                (glints if rng.random()>.33 else reds).append(arc)
                u += step
        strokes(k,'Pearl lamellae',glints,.009,pale)
        strokes(k,'Ruby lamellae',reds,.011,hot)
        for u,r,color in [(4.96,.043,berry),(4.85,.026,pale),(4.60,.014,rose)]:
            path('Operculum',[body(u-.64*(t/12)**2,t*.082,side,.025) for t in range(-13,13)],r,color)
        for u,a in [(4.23,.45),(3.9,-.19),(4.17,-.27),(3.64,-.35),(2.39,.19)]:
            center = body(u,a,side,.028)
            k.cyl('Freckle', world(center), .048 if u>3 else .036,.024,peach,12,(pi/2,0,0))
        x,y,z = body(3.21,.16,side,.04)
        for j,(r,mat) in enumerate([(.208,berry),(.177,pale),(.148,dark),(.124,peach),(.089,dark)]):
            k.cyl('Gilt eye / '+str(j),world((x,y-side*j*.019,z)),r,.042,mat,28,(pi/2,0,-side*.32))
        k.cyl('Eye / moon',world((x-.04,y-side*.125,z+.045)),.036,.014,ice,12,(pi/2,0,0))
        k.cyl('Eye / dot',world((x+.027,y-side*.119,z-.038)),.017,.012,rose,8,(pi/2,0,0))
        path('Brow',[body(3.33+t*.084,.44+.09*cos(t*pi/14),side,.028) for t in range(-7,8)],.025,peach)
        path('Koi / mouth',[body(i*.085,-.27+.079*sin(i/6),side,.018) for i in range(28)],.033,berry)
        path('Koi / lip',[body(i*.085,-.40+.080*sin(i/6),side,.022) for i in range(25)],.021,peach)
        pen('Beard / long',[(.22,-side*.28,-.25),(-.43,-side*.46,-.46),
            (-.28,-side*.65,-1.35),(.98,-side*.89,-1.49),(1.15,-side*.98,-.99)],.019,pale)
        pen('Beard / short',[(.34,-side*.39,-.22),(.27,-side*.82,-.68),(.93,-side*.93,-.77),
            (.65,-side*.93,-1.10)],.014,rose)

    k.group('33 • KOI / silk fans')
    satin = phosphor(k,'Mulberry','e40067',1.24,.78)
    petal = phosphor(k,'Camellia','ff1b73',1.42,.82)
    ruby = phosphor(k,'Garnet','c60041',.76,.85)

    def fan(name, lead, trail, bulge, rays):
        def point(u,t):
            # Shorter central rays carve a scalloped, forked trailing edge.
            t *= 1 - .17*sin(pi*u)**1.4 - .018*sin(4*pi*u)**2
            return world(tuple(x+sin(pi*u)*sin(pi*t)*v for x,v in
                               zip(interpolate(bez(lead,t),bez(trail,t),u),bulge)))
        np = 22
        verts = [point(i/rays,j/np) for i in range(rays+1) for j in range(np+1)]
        faces, ids, ribs = [], [], []
        for i in range(rays+1):
            if i<rays:
                for j in range(np):
                    ind = i*(np+1)+j
                    faces.append((ind,ind+1,ind+np+2,ind+np+1))
                    ids.append(2 if j<5+i%3 else 1 if (i==0 or i==rays-1 or j>16+i%4) else 0)
            if 0<i<rays:
                ribs.append([point(i/rays,j/np) for j in range(2,np+1)])
        fin = k.mesh(name,verts,faces,satin)
        fin.data.materials.append(petal)
        fin.data.materials.append(ruby)
        fin.data.polygons.foreach_set('material_index',ids)
        strokes(k,name+' / comb',ribs,.010,hot)
        k.line(name+' / spine',[point(0,j/np) for j in range(np+1)],.022,pale)
        k.line(name+' / border',[point(1,j/np) for j in range(np+1)],.016,rose)
        k.line(name+' / hem',[point(i/rays,1) for i in range(rays+1)],.015,rose)

    fan('Fan / upper fork',[(6.1,.08,-.19),(6.95,-.09,.83),(7.62,-.53,.23),(8.95,-.16,1.61)],
        [(6.38,.05,-.42),(7.02,-.32,-.57),(7.25,-.58,-.20),(7.59,-.47,.012)],(.06,-.165,.22),14)
    fan('Fan / lower fork',[(6.12,.1,-.66),(7.21,-.18,-.83),(7.19,-.16,-1.98),(8.66,.1,-1.76)],
        [(6.38,.05,-.40),(6.91,-.32,-.51),(7.18,-.54,-.21),(7.59,-.47,.012)],(.09,-.1,-.17),13)
    fan('Fin / dorsal',[(1.71,-.05,1.01),(2.61,.25,1.91),(2.94,.5,1.69),(4.34,.42,1.68)],
        [(2.47,.0,1.08),(3.27,.14,1.03),(3.96,.17,.67),(5.10,.26,.08)],(-.24,.08,.09),16)
    for side in (-1,1):
        s = -side
        fan('Fin / pectoral',[(1.63,.75*s,-.13),(1.97,1.45*s,-.44),(2.21,1.35*s,-1.49),(3.43,1.40*s,-1.50)],
            [(1.84,.75*s,-.08),(2.69,1.12*s,.05),(2.81,1.46*s,-.65),(3.71,1.22*s,-.78)],(-.19,.11*s,-.05),12)
        fan('Fin / ventral',[(4.01,.27*s,-.61),(4.20,.48*s,-1.13),(4.71,.59*s,-1.25),(5.55,.69*s,-1.46)],
            [(4.28,.22*s,-.55),(4.77,.47*s,-.63),(4.93,.62*s,-.92),(5.51,.6*s,-1.03)],(-.11,.05*s,-.12),8)
    # Hairline trailing rays catch the turns of the fins.
    pen('Pennant',[(6.47,-.20,.12),(7.53,-.63,.73),(8.20,-.50,.92),(9.04,-.26,1.89)],.009,peach)
    pen('Pennant',[(6.19,.12,-.72),(7.02,0,-.94),(7.2,.10,-2.08),(8.28,.17,-1.89)],.009,peach)

    k.group('34 • KOI / projection and wake')
    for x,y,z,r in [(-.35,-.06,.13,.092),(-.64,.06,.45,.136),(-.53,.18,.78,.064),
                    (-.31,.24,.99,.033),(8.14,.0,-.38,.091),(8.48,.1,-.31,.044)]:
        k.line('Floating pearls',[world((x+r*cos(i*TAU/20),y,z+r*sin(i*TAU/20))) for i in range(20)],.011,pale,True)
    flecks = []
    for _ in range(90):
        x = rng.uniform(-.32,9.29)
        y = rng.uniform(-.24,.23)
        z = rng.uniform(-1.8,1.92)
        if x<5 and abs(z)<1.2: continue
        r = rng.choice([.019,.034,.053])
        flecks.append((world((x,y,z)),(r*(4 if rng.random()<.3 else 1),.013,r)))
    k.boxes('Hologram / isolated pixels',flecks,rose)
    iron = k.mat('Lantern / bronze','494056',.31,.66,pixel=.032)
    k.box('Projector / wall bracket',(-3.1,-.87,4.38),(.35,1.77,.12),iron,.025)
    for r,z,h,mat in [(.46,4.41,.16,iron),(.4,4.496,.022,hot),(.345,4.527,.046,iron),(.25,4.565,.035,pale)]:
        k.cyl('Projector / lens',(-3.1,-1.76,z),r,h,mat,24)
    for rad,z in [(.31,4.67),(.39,4.79),(.56,4.94)]:
        k.line('Focus / ring',[(-3.1+rad*cos(a*TAU/32),-1.76+rad*sin(a*TAU/32),z)
                              for a in range(32)],.012,rose,True)
    k.light('Koi / pink wall bounce',(-3.5,-1.63,6.34),'ff2676',165,4.8,(-3.56,.5,6.4))



def soda(k):
    k.group('35 • YUZU / marble soda')
    mint = k.mat('Yuzu / mint','41f2e6',emit=3.4)
    lemon = k.mat('Yuzu / lemon rind','ffbc25',emit=3)
    white = k.mat('Yuzu / brightness','fff4a9',emit=3)
    enamel = k.mat('Yuzu / enamel','175765',.30,.45,pixel=.03)
    bronze = k.mat('Yuzu / bronze','4a3b42',.34,.6,pixel=.022)
    soda = phosphor(k,'Bottle','00cccc',.60,.57)
    rind = phosphor(k,'Rind','ff7819',1.3,.86)
    # Local X points towards camera right and +Z leans to the left.
    def pt(x,y,z):
        xx = x*.965-z*.259
        return (9.61+.91*xx+.415*y,-2.14-.415*xx+.91*y,4.25+.259*x+.965*z)

    def ring(name,r,y,z,mat,w=.018):
        return k.line(name,[pt(r*cos(TAU*i/32),y,z+r*sin(TAU*i/32)) for i in range(32)],w,mat,True)

    profile = [(.32,-1.06),(.414,-1.0),(.422,-.24),(.375,-.03),(.21,.19),(.19,.37),
               (.288,.52),(.288,.633),(.204,.77),(.203,.97),(.278,1.01),(.278,1.19),(.24,1.245)]
    n=24
    v = [pt(rad*cos(i*TAU/n),rad*sin(i*TAU/n),z) for rad,z in profile for i in range(n)]
    f = [(i*n+j,i*n+(j+1)%n,(i+1)*n+(j+1)%n,(i+1)*n+j) for i in range(len(profile)-1) for j in range(n)]
    k.mesh('Ramune / lemon soda',v,f,soda)
    for s in (-1,1):
        k.line('Bottle / contour',[pt(s*r,0,z) for r,z in profile],.028,mint)
    for r,z in [profile[i] for i in [0,1,6,9,11,12]]:
        k.line('Bottle / bands',[pt(r*cos(i*TAU/n),r*sin(i*TAU/n),z) for i in range(n)],.018,
               lemon if z>.95 else mint,True)
    k.line('Bottle / highlight',[pt(-.26,-.33,-.15),pt(-.24,-.33,-.32),pt(-.24,-.33,-.76)],.018,white)
    ring('Marble',.12,-.2,.554,white)
    k.mesh('Citrus medallion',[pt(.317*cos(TAU*i/24),-.44,-.48+.317*sin(TAU*i/24)) for i in range(24)],
           [tuple(range(24))],rind)
    ring('Peel',.316,-.451,-.48,lemon,.036)
    strokes(k,'Pith', [[pt(.038*cos(a),-.46,-.48+.038*sin(a)),pt(.25*cos(a),-.46,-.48+.25*sin(a))]
                         for a in [j*TAU/7 for j in range(7)]],.015,white)
    for x,z,r in [(-.67,.03,.1),(.57,.43,.077),(.49,.85,.04),(.82,.68,.13),(-.47,1.25,.042),(.67,-.19,.04)]:
        k.line('Carbonation',[pt(x+r*cos(i*TAU/15),-.13,z+r*sin(i*TAU/15)) for i in range(15)],.014,mint,True)
    k.line('Orbit',[pt(.94*cos(i*TAU/40),.56*sin(i*TAU/40),-.12-.49*cos(i*TAU/40)) for i in range(41)],.015,lemon)
    k.label('YUZU / lettering','Y U Z U',(9.61,-2.16,2.76),.48,mint,(pi/2,0,-.408))
    k.box('YUZU / base',(9.61,-2.14,.22),(.92,.84,.14),bronze,.045)
    k.box('YUZU / steel trunk',(9.61,-2.14,1.27),(.53,.52,2.05),enamel,.055)
    k.box('YUZU / power panel',(9.61,-2.419,1.27),(.4,.045,.85),bronze,.02)
    k.boxes('YUZU / slots',[((9.61,-2.45,1.1+i*.055),(.27,.018,.018)) for i in range(7)],enamel)
    for z,h,r,m in [(2.27,.12,.45,bronze),(2.345,.035,.425,mint),(2.414,.1,.46,enamel),(2.48,.036,.28,mint)]:
        k.cyl('YUZU / transmitter',(9.61,-2.14,z),r,h,m,16)
    k.light('YUZU / mint spill',(9.55,-2.18,2.65),'49fff4',74,1.15)
