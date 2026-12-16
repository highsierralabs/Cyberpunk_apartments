"""A rain-cut hillside, three layers of city and a raised tram guideway."""
from math import pi, sin, cos
from random import Random


def district(k):
    rng = Random(882)
    k.group('39 • Rain district / retaining cuts')
    materials = [k.mat('Escarpment / '+color,color,.47,.12,emit=.043,pixel=.091)
                 for color in ('444957','2c4555','28394d','515264','293743','1d3444')]
    concrete = k.mat('Escarpment / brick','3a4755',.42,.11,pixel=.071)
    moss = k.mat('Escarpment / moss','27524d',.44,.07,pixel=.054)
    for side in (-1,1):
        v,f,ids = [],[],[]
        rows,cols=11,14
        for j in range(rows):
            for i in range(cols):
                x = 13.2+i*2.1+rng.uniform(-.42,.42)
                y = -3.1+j*2.2+rng.uniform(-.4,.4)
                z = min(j*.6,i*.76,2.45)+rng.uniform(-.41,.55)
                if i==0 or j==0:
                    z=.015
                v.append((x*side,y,z))
                if i*j:
                    p = j*cols+i
                    a,b,c,d = p-cols-1,p-cols,p,p-1
                    faces = [(a,b,d),(b,c,d)] if rng.random()<.5 else [(a,b,c),(a,c,d)]
                    f.extend([face if side>0 else face[::-1] for face in faces])
                    ids.extend([rng.randrange(len(materials)) for _ in range(2)])
        bank = k.mesh('Hillside / exposed slate',v,f,materials[0])
        for mat in materials[1:]: bank.data.materials.append(mat)
        bank.data.polygons.foreach_set('material_index',ids)
        k.box('Foot of slope / cap',(side*19.6,-3.51,.11),(12.7,.32,.22),concrete,.04)
        k.box('Foot of slope / moss',(side*19.6,-3.66,.063),(12.7,.04,.075),moss)
        for i in range(8):
            k.box('Climbing wall',(side*13.8,-.6+i*1.69,.24+i*.067),(.32,1.668,.48+i*.134),concrete,.04)
        # Sparse tufts in the seams between the retaining blocks.
        for j,color in enumerate(['1b5554','2c6c63','748248']):
            v,f=[],[]
            for _ in range(48):
                x = side*rng.uniform(13.16,13.63)
                y = rng.uniform(-1.85,11)
                for _ in range(7):
                    dx,dy = rng.uniform(-.25,.25),rng.uniform(-.26,.26)
                    a=len(v)
                    v.extend([(x-.047,y,.01),(x+.045,y+.029,.01),(x+dx,y+dy,rng.uniform(.24,.8))])
                    f.append((a,a+1,a+2))
            k.mesh('Hillside / blade grass',v,f,k.mat('Escarpment / '+str(j),color,.53,emit=.056))
    tracks(k)
    skyline(k)
    cross_town(k)
    wayfinding(k)


def wayfinding(k):
    """Low-output enamel blades along the two cuts. Keep the bright centre clear."""
    k.group('47 • Ward / quay signs')
    frame=k.mat('Quay / forged','162431',.39,.36,emit=.09,pixel=.07)
    rim=k.mat('Quay / metal','36607a',.35,.42,emit=.18,pixel=.06)
    blue=k.mat('Quay / frost','44cdff',emit=1.12)
    iris=k.mat('Quay / iris','ae83ff',emit=1.0)
    persimmon=k.mat('Quay / rust','ff6664',emit=.83)
    for side,x,y,z,ink,letters in [(-1,-14.99,-1.92,6.94,blue,'PORT'),(1,15.36,-2.46,8.92,iris,'INN')]:
        for dz in (-1.49,1.49):
            k.box('Cabinet stays',(x+side*.87,y+.16,z+dz),(1.7,.28,.16),rim,.018)
            k.rod('Angle brace',(x,y+.17,z+dz),(x+side*1.49,y+.17,z+dz+.69),.041,rim)
        k.box('Blade / cabinet',(x,y,z),(1.19,.37,4.48),frame,.095)
        for d in (-1,1):
            k.box('Blade / seam',(x+.539*d,y-.19,z),(.042,.055,4.19),rim)
            k.box('Blade / strip',(x+.531*d,y-.227,z+.23),(.022,.035,3.55),ink)
            k.box('Blade / tab',(x+.54*d,y-.218,z-1.87),(.046,.046,.32),persimmon)
        for j,c in enumerate(letters):
            k.label('Quay / '+c,c,(x,y-.198,z+.68-.77*j),.79,ink)
        for j in range(3):
            k.box('Blade / grille',(x,y-.202,z-1.79-j*.093),(.71,.041,.043),rim if j!=1 else ink)
        for j in (0,1):
            k.line('Port / orbit',[(x+(.33-.117*j)*cos(t*pi/16),y-.229,z+1.56+(.33-.117*j)*sin(t*pi/16)) for t in range(32)],.024,ink if not j else persimmon,True)
        if side==1:
            for j in range(3):
                k.line('Quay / downward',[(x-.26,y-.221,z-1.06-.17*j),(x,y-.221,z-1.18-.17*j),(x+.26,y-.221,z-1.06-.17*j)],.018,persimmon)
        k.light('Escarpment / pool',(side*14.3,-2.19,4.49),'57cce9' if side<0 else '888cff',170,2.61,(side*14.86,.4,.2))
        k.light('Escarpment / spill',(x,y-.88,z),'47bdff' if side<0 else 'a184ff',138,3.6,(x+side*2,y+.59,z))
        for j in range(5):
            k.box('Walk / seam light',(side*13.61,-.61+j*1.69,.27+j*.133),(.043,.52,.046),blue if j%3 else persimmon)
        # Distant pier numbers and service strips high above the tram.
        a=side*12.5
        b=19.8 if side<0 else 16.8
        k.label('Ward / stencil','08' if side<0 else '14',(a,b,11.73),1.84,rim)
        for j in range(2):
            k.box('Ward / marker',(a,b,10.83-j*.21),(1.92,.063,.055),rim if j else ink)


def tracks(k):
    k.group('40 • Rain district / tramway')
    girder = k.mat('Tram / web','233247',.33,.5,pixel=.09,emit=.105)
    guard = k.mat('Tram / rub rail','4b5860',.31,.48,pixel=.07,emit=.06)
    jade = k.mat('Tram / strip','33e1dc',emit=.73)
    hazard = k.mat('Tram / warning','ff693d',emit=1.5)
    k.box('Line 3 / deck',(0,14,5.49),(170,3.1,.59),girder)
    k.box('Line 3 / track',(0,14,5.87),(170,2.69,.17),guard)
    for y in (12.62,15.38):
        k.box('Line 3 / parapet',(0,y,6.13),(170,.23,.87),girder)
        k.box('Line 3 / rail',(0,y,6.61),(170,.22,.067),guard)
    k.boxes('Line 3 / supports',[((x,14,2.59),(.94,1.25,5.2)) for x in range(-77,78,11)],girder)
    k.boxes('Line 3 / capitals',[((x,14,4.96),(2.86,2.64,.51)) for x in range(-77,78,11)],guard)
    k.boxes('Line 3 / guide lights',[((x,12.47,6.08),(1.51,.07,.052)) for x in range(-80,81,4)],jade)
    k.boxes('Line 3 / reflectors',[((x,12.39,5.5),(.29,.19,.16)) for x in range(-77,78,11)],hazard)


def skyline(k):
    """Cluster light by household. Leave service bays, plant floors and rooflines dark."""
    rng = Random(722)
    decks = [
        [(-21,4,10,11,12),(-25,20,12,9,23),(-13,24,9,8,14),(1,23,13,10,9),
         (14,22,10,10,13),(24,22,8,11,21),(23,5,13,14,13),(35,6,8,13,18),
         (-36,5,11,14,21),(-50,6,12,12,31),(49,8,13,13,22)],
        [(-46,34,14,12,43),(-31,36,11,14,30),(-19,42,10,15,40),(-6,38,12,14,15),
         (9,36,13,13,17),(26,41,14,14,36),(41,36,10,14,46),(55,34,11,11,23),
         (-46,-16,12,12,18),(47,-17,12,12,21),(-61,-16,13,12,32),(64,-13,10,12,26)],
        []]
    # Camera approaches are clear to -40. A return block closes the reverse angle.
    for x in range(-80,82,13):
        decks[2].extend([(x,72+rng.uniform(-6,6),rng.uniform(10,13),14,rng.uniform(27,67)),
                         (x,-61+rng.uniform(-6,6),rng.uniform(10,13),14,rng.uniform(16,55))])
    for side in (-1,1):
        for y in range(-45,53,16):
            decks[2].append((side*rng.uniform(78,86),y,13,15,rng.uniform(21,58)))
    beacon = k.mat('Ward / aviation','fe3344',emit=2.7)
    for layer,blocks in enumerate(decks):
        k.group('%d • Ward / '%(41+layer)+('tenement roofs','tower blocks','outer harbour')[layer])
        mass = [k.mat('Ward / '+str(layer)+' '+c,c,rough=.47,metal=.25,emit=(.175,.32,.49)[layer],
                      pixel=.158 if layer==0 else 0)
                for c in [('192938','172436','202c3c'),('1c3149','182d4b','1b3547'),
                          ('253f5b','223858','243a56')][layer]]
        detail = k.mat('Ward / awnings '+str(layer),('2c4052','20354e','243952')[layer],
                        .36,.27,emit=(.14,.29,.42)[layer])
        luminous = [k.mat('Ward / lights '+str(layer)+c,c,emit=(.39,.26,.175)[layer]*mult)
                    for c,mult in [('57bbc7',.73),('a3d9ff',.79),('5185be',.49),('e79756',1.05),
                                   ('568fa0',.28),('f56570',.81),('4aeadd',1.35),('aba1ee',.44)]]
        bulk=[[],[],[]]
        rails,pins,shadow,trim = [],[],[],[]
        charcoal = k.mat('Ward / lintels '+str(layer),'101823',.39,.25,emit=.08)
        worn = k.mat('Ward / coolers '+str(layer),'425775',.36,.5,emit=.22)
        windows=[[] for _ in luminous]

        def face(x,y,z,w,h,code,axis,s):
            size=(w,.075,h) if axis==0 else (.075,w,h)
            windows[code].append(((x,y,z),size))
            if min(w,h)<.46 or layer>1:
                return

            def piece(items,offset,height,width,span,depth,thickness):
                ox,oy=(depth*s,offset) if axis else (offset,depth*s)
                size=(thickness,width,span) if axis else (width,thickness,span)
                items.append(((x+ox,y+oy,z+height),size))

            # A setback, sash and upper transom interrupt the simple luminous planes.
            piece(shadow,0,0,w+.19,h+.19,-.026,.10)
            piece(shadow,w*.095,0,.053,h,.069,.078)
            if layer==0:
                piece(shadow,0,h*.27,w,.045,.059,.047)
                piece(rails,0,-h*.54,w+.29,.115,.13,.36)
                index=round(x*9+y*3+z*5)
                if index%3==1:
                    for i in range(4):
                        piece(rails,0,h*(.45-.11*i),w,.041,.13,.09)
                if index%5<2:
                    # Balcony rail with a projecting condenser cage below the sill.
                    piece(rails,0,-.125*h,w+.21,.045,.31,.057)
                    for i in (-.44,-.22,0,.22,.44):
                        piece(rails,i*w,-.31*h,.027,.38*h,.31,.036)
                    piece(trim,-.24*w,-h*.51-.26,.63,.42,.16,.32)
                    for i in (-1,0,1):
                        piece(shadow,-.24*w,-h*.51-.26+i*.093,.52,.041,.33,.035)

        for idx,(x,y,w,d,h) in enumerate(blocks):
            style = idx%4
            cat = rng.randrange(3)
            bulk[cat].append(((x,y,h*.5-.16),(w,d,h+.32)))
            top = h*rng.uniform(.04,.16)
            crown = (.13*w if idx%2 else -.12*w)
            bulk[(cat+1)%3].append(((x+crown,y,h+top*.5),(.52*w,.69*d,top)))
            bulk[(cat+2)%3].append(((x-.31*w,y+.05*d,h+.55),(.22*w,.56*d,1.1)))
            if layer==0:
                # Secondary canopy, access cage and rooftop tank on steel cradles.
                tx,ty=x-.26*w,y-.17*d
                rails.append(((x,y,h), (w+.51,d+.46,.23)))
                for j in (-1,1):
                    rails.append(((tx+j*.64,ty,h+1.1),(.18,.89,1.96)))
                k.cyl('Cistern / tank',(tx,ty,h+2.72),1,1.87,detail,12)
                k.cyl('Cistern / lid',(tx,ty,h+3.78),1.1,.32,mass[1],12,top=.32)
                for j in (-1,0,1):
                    k.cyl('Cistern / hoop',(tx,ty,h+2.72+j*.74),1.027,.068,worn,12)
                for j in range(4):
                    rails.append(((x+.34*w,y-.3*d+.31*j,h+.76),(.91,.19,1.36)))
            if style!=2:
                mast = rng.uniform(2.8,6.4)
                rails.append(((x+crown,y,h+top+.5*mast),(.14,.14,mast)))
                pins.append(((x+crown,y,h+top+mast),(.19,.19,.21)))
                rails.append(((x+crown,y,h+top+.69*mast),(1.39,.12,.088)))
            floors = max(3,round(h/rng.uniform(2.5,3.25)))
            pitch = h/floors
            # Each return faces towards the central crossroads.
            for axis in (0,1):
                s = (-1 if y>0 else 1) if not axis else (-1 if x>0 else 1)
                sx = x+s*(w*.5+.035) if axis else x
                sy = y+s*(d*.5+.035) if not axis else y
                width = d if axis else w
                count = round(width/rng.uniform(1.32,2.33))
                cell = (width-.71)/count

                def at(offset):
                    return (sx,sy+offset) if axis else (sx+offset,sy)

                for f in range(floors):
                    z = (f+.59)*pitch
                    cold = rng.choice([0,1,2,4,7])
                    if (f+1)%4==0 or layer==0:
                        a,b = at(0)
                        rails.append(((a,b,z-pitch*.37),((.56,width,.21) if axis else (width,.56,.21))))
                    if f%5==4 and style in [0,2]: continue
                    for j in range(count):
                        if rng.random()>(.48,.31,.26)[layer]: continue
                        a,b=at((j-(count-1)*.5)*cell)
                        tint = 3 if rng.random()<.15 else cold
                        if f==0 and layer==0:
                            face(a,b,2.69,cell*.92,.103,6 if idx%3 else 5,axis,s)
                            face(a,b,1.59,cell*.78,1.42,4,axis,s)
                        else:
                            cell_h = (.34,.20,.41,.28)[style]*pitch
                            face(a,b,z,cell*(.65,.87,.42,.65)[style],cell_h,tint,axis,s)
                            if style==2 and rng.random()>.5:
                                a,b=at((j-(count-1)*.5+.34)*cell)
                                face(a,b,z,cell*.09,cell_h,tint,axis,s)
                # A light seam or a cluster of enclosed balconies breaks the grid.
                if style==0 or (style==3 and axis==0):
                    a,b = at(width*.454)
                    for j in range(3):
                        face(a,b,h*(.59+.125*j),.153,h*.109,6 if idx%3 else 5,axis,s)
                if layer==0:
                    # A deeper plant-floor ledge and concrete lobby arcade.
                    for fz,thickness,projection in [(2.46,.16,1.34),(2.91,.31,.71),(h-.46,.29,.67)]:
                        a,b = at(0)
                        rails.append(((a,b,fz),((projection,width+.15,thickness) if axis else
                                               (width+.15,projection,thickness))))
                    for j in range(4):
                        a,b = at((j/3-.5)*(width-.69))
                        rails.append(((a,b,1.26),(.42,.42,2.52)))
                    a,b = at(width*.36)
                    rails.append(((a,b,h*.59),((.7,.84,h*.685) if axis else (.84,.7,h*.685))))
                    for j in range(2):
                        a,b = at((-.31+j*.51)*width)
                        rails.append(((a,b,h*.46),((.38,.19,h*.92) if axis else (.19,.38,h*.92))))
                    face(*at(-.21*width),h-.26,width*.54,.084,2,axis,s)
                    if style==3:
                        face(*at(-.21*width),h-.49,width*.54,.057,0,axis,s)
        for j,v in enumerate(bulk):
            k.boxes('Towers / envelopes %d'%j,v,mass[j])
        k.boxes('Towers / balconies, risers and antennas',rails,detail)
        k.boxes('Towers / red pins',pins,beacon)
        k.boxes('Towers / sashes and lintels',shadow,charcoal)
        k.boxes('Towers / condenser cages',trim,worn)
        for j,v in enumerate(windows):
            k.boxes('Occupied / light %d'%j,v,luminous[j])



def cross_town(k):
    """Carry incident light and scale into the alleys and the shop's reverse view."""
    k.group('46 • Ward / night service')
    graphite = k.mat('Express / girders','192e43',.33,.41,emit=.14,pixel=.126)
    plate = k.mat('Express / canopy','344e60',.37,.27,emit=.15,pixel=.091)
    mint = k.mat('Express / platform','49c1dc',emit=1.19)
    warm = k.mat('Express / sodium','ff9964',emit=1.53)
    cool = k.mat('Express / strip','74a7c7',emit=.47)
    iron, roof, panels, sodium, lamps = [],[],[],[],[]
    for side in (-1,1):
        for j in range(6):
            x=side*(17.64+8.87*j)
            iron.append(((x,-3.93,2.41),(.116,.116,4.82)))
            roof.append(((x,-4.81,4.75),(.106,1.91,.13)))
            iron.append(((x,-5.79,4.69),(.48,1.06,.16)))
            (sodium if j%3==1 else lamps).append(((x,-5.79,4.58),(.36,.89,.09)))
            for z in (.8,1.43,3.63):
                roof.append(((x,-3.93,z),(.16,.16,.19)))
            if j>=3:
                roof.append(((x,-3.43,.125),(8.86,1.21,.25)))
                iron.append(((x,-2.95,.67),(8.86,.14,.83)))
                for i in (-1,1):
                    panels.append(((x+i*2.22,-3.04,.77),(.29,.055,.089)))
        # A distant gantry and receding shafts of light close the cross street.
        for i in range(3):
            x=(28+18*i)*side
            iron.append(((x,-8.67,6.24),(.73,20.11,.49)))
            roof.append(((x,-8.67,6.61),(.46,20.11,.24)))
            for y in (-17,-3.38):
                iron.append(((x,y,3),(.51,.63,6.0)))
            for j in range(5):
                panels.append(((x-side*.395,-6.16-j*2,6.21),(.087,1.44,.077)))
    # From the counter the elevated platform sits beyond the camera's clear run.
    iron.append(((0,-44.1,5.37),(136,3.52,.84)))
    for j in (-1,1):
        roof.append(((0,-44.1+j*1.65,6.16),(136,.29,.86)))
    for i in range(-8,9):
        x=i*7.58
        iron.extend([((x,-44.1,2.51),(.69,1.39,5.02)),((x,-44.1,4.64),(1.91,2.89,.69))])
        panels.append(((x,-42.26,6.37),(4.87,.067,.086)))
        lamps.append(((x+.5,-42.29,5.35),(.6,.05,.097)))
        if i%5==1: continue
        # Lit waiting platforms with narrow slots, passengers' screens and guide lamps.
        roof.append(((x+3.79,-44.1,9.71),(7.58,4.39,.38)))
        iron.append(((x+.79,-43,7.65),(.25,.22,4.09)))
        panels.append(((x+3.79,-42.03,9.46),(6.64,.14,.13)))
        for j in range(5):
            a=x+j*1.27+1.19
            iron.append(((a,-44.3,7.6),(1.17,.66,2.94)))
            (sodium if (i+j)%6==0 else panels).append(((a,-43.95,8.02),(.87,.041,.91)))
            iron.append(((a,-43.9,7.94),(.083,.064,.97)))
        # Interleave passing gates, ribbed storage bays and lit route maps.
        if i%4==0:
            iron.append(((x+3.79,-44,1.86),(6.89,.56,3.72)))
            for j in range(11):
                roof.append(((x+3.79,-43.61,.31+j*.263),(6.65,.23,.108)))
            panels.append(((x+3.79,-43.47,3.35),(6.64,.14,.084)))
            for j in range(5):
                sodium.append(((x+1.23+j*.368,-43.46,3.13),(.211,.15,.13)))
            continue
        if i%4==2:
            roof.append(((x+3.79,-44,2.07),(6.29,.51,3.03)))
            iron.append(((x+3.79,-43.63,2.07),(6.03,.25,2.82)))
            for j in range(5):
                a=x+1.54+j*1.19
                h=1.84+.29*(j>=2)
                lamps.append(((a,-43.46,h),(.181,.097,.181)))
                if j<4:
                    panels.append(((a+.59,-43.45,h),(1.09,.074,.039)))
                panels.append(((a,-43.45,h-.236),(.51,.04,.051)))
            sodium.append(((x+3.22,-43.44,2.88),(4.08,.07,.11)))
            continue
        for j in range(3):
            a=x+1.5+j*2.23
            roof.append(((a,-44.5,1.66),(1.99,1.24,3.32)))
            iron.append(((a,-43.88,1.54),(1.86,.21,2.76)))
            (sodium if (i+j)%3==1 else panels).append(((a,-43.75,2.56),(1.71,.074,.46)))
            lamps.append(((a,-43.71,1.38),(.97,.023,.09)))
    for name,items,mat in [('Steel frames',iron,graphite),('Platform awnings',roof,plate),
                           ('Transfer gates',panels,cool),('Sodium lamps',sodium,warm),
                           ('Street lanterns',lamps,mint)]:
        k.boxes('Cross-town / '+name,items,mat)
