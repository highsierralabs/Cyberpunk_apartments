"""Wet aggregate, cut basalt, curb channels and splashes."""
from math import pi, sin, cos
from random import Random

TAU = pi*2


def wet(k, label, color, rough, metal, grain, bump, scale, variation):
    """Retain the kit's square mineral flecks under a rippled film of water."""
    mat = k.mat('Quay / '+label,color,rough,metal,pixel=grain)
    t = mat.node_tree
    link = t.links.new
    bs = next(n for n in t.nodes if n.type=='BSDF_PRINCIPLED')
    pos = next(n for n in t.nodes if n.type=='NEW_GEOMETRY')
    wave = t.nodes.new('ShaderNodeTexNoise')
    wave.location=(-875,-370)
    wave.inputs['Scale'].default_value=scale
    wave.inputs['Detail'].default_value=3.4
    wave.inputs['Roughness'].default_value=.61
    link(pos.outputs['Position'],wave.inputs['Vector'])
    relief = t.nodes.new('ShaderNodeBump')
    relief.location=(-340,-340)
    relief.inputs['Strength'].default_value=.37
    relief.inputs['Distance'].default_value=bump
    link(wave.outputs['Fac'],relief.inputs['Height'])
    link(relief.outputs[0],bs.inputs['Normal'])
    gloss = t.nodes.new('ShaderNodeMapRange')
    gloss.location=(-610,-290)
    gloss.inputs['From Min'].default_value=.26
    gloss.inputs['From Max'].default_value=.71
    gloss.inputs['To Min'].default_value=rough-variation
    gloss.inputs['To Max'].default_value=rough+variation
    link(wave.outputs['Fac'],gloss.inputs['Value'])
    link(gloss.outputs[0],bs.inputs['Roughness'])
    return mat


def paving(k):
    rng=Random(413)
    k.group('36 • Rain district / basalt and tactile paving')
    road = wet(k,'Wet aggregate','232c3b',.265,.23,.024,.0087,6.6,.145)
    stone = [wet(k,'Paver %d'%i,c,.265,.17,.035,.0053,7.9,.137)
             for i,c in enumerate(['46515a','374554','4d5461','3c495a'])]
    granite = k.mat('Quay / storm channel','151f2d',.30,.32,pixel=.04)
    curb = k.mat('Quay / kerb stone','737d80',.29,.23,pixel=.045)
    iron = k.mat('Quay / grates','303b44',.28,.73,pixel=.015)
    brass = k.mat('Quay / wear brass','ae7743',.32,.56,pixel=.024)
    tactile = k.mat('Quay / mustard ceramic','bd862a',.32,.26,pixel=.021)
    white = k.mat('Quay / faded paint','acb9b3',.37,.15,pixel=.038)
    black = k.mat('Quay / drain recess','090e15',.48)
    glow = k.mat('Quay / green glass','2cddd3',.12,.4,emit=2.4)
    # Road and foundation cap terminate behind all surrounding blocks.
    k.box('Street / eight lane loop',(0,-9.8,-.21),(220,169,.42),road)
    k.box('Quay / subgrade',(0,3.575,.0595),(21,16.35,.119),granite)

    cells = [[] for _ in stone]
    # A 12 mm deep joint visually separates individual paving slabs.
    for row in range(25):
        y = -4.32+(row+.5)*.64
        for col in range(24):
            x = (col-11.5)*.875
            cells[rng.randrange(len(stone))].append(((x,y,.133),(.866,.631,.034)))
    for i,items in enumerate(cells):
        k.boxes('Basalt / cut %d'%i,items,stone[i])
    curbs, edge, enamel, tread, facets = [],[],[],[],[]
    for i in range(30):
        x = (i-14.5)*.70
        curbs.append(((x,-4.46,.075),(.691,.279,.15)))
        edge.append(((x,-4.65,.008),(.694,.084,.016)))
        if i%5==0:
            enamel.append(((x,-4.607,.082),(.31,.02,.038)))
    k.boxes('Curb / joints',curbs,curb)
    k.boxes('Channel / flange',edge,iron)
    k.boxes('Curb / reflectors',enamel,glow)
    for i in range(54):
        x=(i-26.5)*.367
        tread.append(((x,-4.086,.152),(.358,.33,.004)))
        if i in (0,1,25,26,27,28,52,53):
            facets.extend([((x+.078*j,-4.086+.075*h,.157),(.04,.04,.008))
                           for j in (-1.5,-.5,.5,1.5) for h in (-1.5,-.5,.5,1.5)])
        else:
            facets.extend([((x,-4.086+.074*j,.157),(.285,.034,.009)) for j in (-1.5,-.5,.5,1.5)])
    k.boxes('Tactile / modules',tread,tactile)
    k.boxes('Tactile / raised guides',facets,brass)
    k.group('37 • Rain district / storm sewer and markings')
    recess, bars, bolts, stripes, paint = [],[],[],[],[]
    for x in (-9.61,-5.48,-1.35,2.78,6.91,9.61):
        recess.append(((x,-4.92,.003),(.92,.42,.006)))
        bars.extend([((x+j*.074,-4.92,.011),(.027,.38,.018)) for j in range(-5,6)])
        bars.extend([((x,-4.92+j*.196,.013),(.9,.032,.022)) for j in (-1,1)])
        bars.extend([((x+j*.437,-4.92,.012),(.028,.42,.024)) for j in (-1,1)])
        bolts.extend([((x+j*.421,-4.92+z*.175,.025),(.033,.037,.009)) for j in (-1,1) for z in (-1,1)])
    k.boxes('Stormwater / slots',recess,black)
    k.boxes('Stormwater / grid',bars,iron)
    k.boxes('Stormwater / pins',bolts,brass)
    for x,y in [(-4.28,-7.71),(6.63,-6.35),(-9.41,-2.81),(1.31,-16.1)]:
        z=.15 if y>-4.6 else 0
        for r,d,mat in [(.443,.004,black),(.42,.006,iron),(.38,.008,granite),(.338,.010,iron)]:
            k.cyl('Rain sewer / access',(x,y,z+d*.5),r,d,mat,36)
        for j in range(12):
            a=j*TAU/12
            k.cyl('Rain sewer / rivet',(x+.401*cos(a),y+.401*sin(a),z+.006),.012,.007,brass,6)
        k.boxes('Cover / waffle',[((x+.066*j,y+.052*h,z+.011),(.044,.025,.006))
                 for j in range(-5,6) for h in range(-6,7) if (.066*j)**2+(.052*h)**2 < .312**2],granite)
    for j in range(113):
        x=(j-56)*.514
        for y in (-5.39,-5.57):
            if abs(x)>11 or j%11<9:
                stripes.append(((x,y,.001),(.511,.082,.002)))
        if j%8<4: paint.append(((x,-10.77,.001),(.513,.114,.002)))
    for s in (-1,1):
        for j in range(10):
            paint.append(((11.94*s,-6.03-j*.88,.001),(2.24,.43,.002)))
    k.boxes('Yellow / curb lanes',stripes,tactile)
    k.boxes('Porcelain / pedestrian crossing',paint,white)
    chips = []
    for _ in range(560):
        x = rng.uniform(-15.2,15.2)
        y = rng.choice((-5.39,-5.57,-10.77))
        chips.append(((x,y+rng.uniform(-.043,.043),.0024),(rng.uniform(.013,.089),rng.uniform(.009,.044),.001)))
    k.boxes('Paint / pixel erosion',chips,road)
    # Puddles vary their boundary but remain flat enough to image the lantern.
    k.group('38 • Rain district / mirrors and ripples')
    water = wet(k,'Oil blue puddles','243957',.087,.48,.042,.0021,5.2,.049)
    clean = wet(k,'Standing water','243553',.074,.38,.031,.0019,6.2,.041)
    rim = k.mat('Quay / silver edge','536376',.14,.39)
    glint = k.mat('Quay / capillary crest','92dff9',.09,.65,emit=.18)
    pools = [
        (-8.43,-6.35,2.5,.88),(-5.32,-6.23,1.62,.72),(-8.18,-9.04,3.52,1.6),
        (-3.10,-8.89,2.93,1.1),(1.57,-6.49,2.92,1.15),(5.72,-8.27,2.7,1.42),
        (8.59,-5.98,1.28,.67),(-6.76,-13.95,5.97,2.91),(3.28,-12.7,4.38,2.15),
        (-.72,-17.5,3.45,1.53),(-6.31,-2.76,1.62,.6),(-8.32,-1.55,.99,.42),
        (-3.5,-3.17,1.66,.54),(-.73,-2.36,1.26,.62),(4.29,-3.44,.93,.28)]
    for i,(x,y,rx,ry) in enumerate(pools):
        z = (.15 if y>-4.6 else 0)+.003+.00012*i
        edge = []
        for j in range(64):
            a=j*TAU/64
            r = 1+.137*sin(5*a+i)+.068*cos(11*a)+.09*sin(3*a-i)+rng.uniform(-.055,.055)
            edge.append((x+rx*r*cos(a),y+ry*r*sin(a),z))
        v = [(x,y,z)]+edge
        f = [(0,j+1,(j+1)%64+1) for j in range(64)]
        k.mesh('Reflecting pool %02d'%i,v,f,clean if y>-4.6 else water)
    k.box('Gutter / standing water',(0,-4.895,.0005),(44,.43,.001),water)
    vertices,faces,crest,cf = [],[],[],[]
    for (x,y,rx,ry) in pools:
        for j in range(round(5+rx*ry*3.75)):
            # Off-centre elliptical caps burst into double rings of broken ripples.
            a = rng.random()*TAU
            d = rng.random()**.5*.82
            cx = x+d*rx*cos(a)
            cy = y+d*ry*sin(a)
            z = (.15 if cy>-4.6 else 0)+.0054
            rad = rng.uniform(.032,.166)
            for radius in (rad,rad*.72):
                offset = rng.uniform(0,TAU)
                f = len(vertices)
                for h in range(21):
                    t = offset+TAU*h/20
                    vertices.extend([(cx+(radius+dr)*cos(t),cy+(radius+dr)*sin(t),z+dz)
                                     for dr,dz in [(-.0045,0),(0,.0022),(.004,0)]])
                    if h:
                        m = f+h*3
                        faces.extend([(m-3,m,m+1,m-2),(m-2,m+1,m+2,m-1)])
                        if 4<=h<=9 or h>=17:
                            idx = len(crest)
                            crest.extend((vertices[m-2],vertices[m+1],
                                (vertices[m+1][0]+.003*cos(t),vertices[m+1][1]+.003*sin(t),z+.0019)))
                            cf.append((idx,idx+1,idx+2))
    k.mesh('Rain / concentric wavelets',vertices,faces,rim)
    k.mesh('Rain / glint on broken arcs',crest,cf,glint)
    leaves(k,rng)


def leaves(k,rng):
    """Windblown paper scraps and ginkgo fans accumulated on the channel lip."""
    for i,c in enumerate(('b16537','d59739','64754d','be714f')):
        mat = k.mat('Ginkgo / '+c,c,.31,pixel=.018)
        verts, faces = [],[]
        for _ in range(39):
            a = rng.uniform(-pi,pi)
            x = rng.uniform(-10.4,10.4)
            y = rng.choice([rng.uniform(-4.32,-2.61),rng.uniform(-4.83,-4.65),rng.uniform(-6.37,-4.91)])
            z = .162 if y>-4.6 else .023
            r = rng.uniform(.044,.13)
            m = len(verts)
            verts.append((x,y,z))
            for j in range(-3,4):
                rad = r*(.64 if j==0 else 1)
                verts.append((x+rad*cos(a+j*.29),y+rad*sin(a+j*.29),z+r*(.06+.04*abs(j))))
                if j>-3: faces.append((m,m+3+j,m+4+j))
        k.mesh('Ginkgo / fan litter',verts,faces,mat)
