"""Alley distribution, wet street furniture and camera-visible showers."""
from math import pi, sin, cos
from random import Random
from .lantern import strokes


def utilities(k):
    k.group('44 • Quay / public works')
    iron = k.mat('Quay / steel','273342',.3,.58,pixel=.036)
    cable = k.mat('Quay / cable','141626',.39,.11)
    edge = k.mat('Quay / galvanized','74838d',.28,.63,pixel=.025)
    gold = k.mat('Quay / industrial yellow','e59f27',.32,.39,pixel=.025)
    blue = k.mat('Quay / transformer','225862',.24,.45,pixel=.038)
    glass = k.mat('Quay / porcelain','83a7aa',.23,.41)
    cyan = k.mat('Quay / worklight','96e5ff',emit=3.7)
    amber = k.mat('Quay / indicator','ffa23f',emit=3)
    red = k.mat('Quay / fire valve','bd4333',.32,.31,pixel=.025)
    for side,y in [(-1,.23),(1,3.12)]:
        x=9.87*side
        h=8.9 if side<0 else 7.1
        k.cyl('Service pole / taper',(x,y,(.15+h)/2),.133,h-.15,iron,14,top=.078)
        for z,r,d,m in [(.27,.23,.24,iron),(.51,.175,.29,edge),(.66,.18,.022,gold),
                        (1.29,.15,.11,gold),(1.43,.15,.085,gold),(3.51,.137,.19,edge),
                        (h-.15,.104,.15,edge)]:
            k.cyl('Pole / collar',(x,y,z),r,d,m,14)
        k.box('Fuse / enclosure',(x+side*.12,y-.13,1.99),(.57,.42,.89),blue,.033)
        k.box('Fuse / door',(x+side*.12,y-.359,1.99),(.52,.052,.79),iron,.016)
        k.boxes('Fuse / louvers',[((x+side*.12,y-.39,1.78+.061*j),(.37,.039,.022)) for j in range(4)],edge)
        k.box('Fuse / caution',(x+side*.12,y-.39,2.18),(.23,.025,.141),gold)
        k.label('Fuse / number','HV 08',(x+side*.12,y-.409,2.18),.066,cable,depth=.002)
        k.line('Grounding braid',[(x+.2*side,y-.22,1.56),(x+.2*side,y-.22,1.48),
                                   (x+.15*side,y-.01,1.37),(x+.142*side,y,.21)],.029,cable)
        for z in (h-1.03,h-.29):
            k.box('Power / crossarm',(x,y,z),(.23,1.43,.104),iron,.013)
            for n in (-1,0,1):
                for i in range(3):
                    k.cyl('Power / porcelain',(x,y+n*.54,z+.065+i*.053),.072-i*.007,.04,glass,8)
        spans=[]
        for j in range(5):
            a=(x,y+.54*((j%3)-1),h-(.10 if j<3 else .85))
            b=((16.51 if side>0 else -16.01),3.1+.43*j,7.6+.24*j)
            c=(x,12.6,h-.36+j*.07)
            for end in (b,c):
                points=[]
                for i in range(22):
                    t=i/21
                    points.append((x+(end[0]-x)*t,a[1]+(end[1]-a[1])*t,
                                   a[2]+(end[2]-a[2])*t-(.64+.18*j)*4*t*(1-t)))
                spans.append(points)
        strokes(k,'Power / falling bundles',spans,.018,cable)
        k.cyl('Relay / rear pole',(x,12.6,h/2),.099,h,iron)
        k.box('Relay / anchor',(x,12.6,h-.24),(.54,.28,.33),iron)
        px = x+side*.38
        k.cyl('Pole / capacitor',(px,y,h-2.16),.275,1.13,blue,16)
        for j in (-1,0,1):
            k.cyl('Can / flange',(px,y,h-2.16+j*.511),.293,.064,edge,16)
        for j in (-1,1):
            k.box('Can / strap',(x+.21*side,y,h-2.16+j*.36),(.56,.19,.089),iron)
            k.line('Can / jumper',[(px,y+j*.12,h-1.6),(px+.05*side,y+.28*j,h-1.24),
                                  (x,y+j*.54,h-.87)],.023,cable)
        if side<0:
            # Keep the lamp outside the projected fish and umbrella.
            k.line('Lamp / crook',[(x,y,4.07),(x,y-.55,4.65),(x,y-.97,4.82),(x,y-2.24,4.82)],.054,edge)
            k.rod('Lamp / brace',(x,y,3.66),(x,y-1.34,4.82),.028,iron)
            k.box('Lamp / cap',(x,y-2.31,4.79),(.4,.89,.16),iron,.052)
            k.box('Lamp / diffuser',(x,y-2.31,4.71),(.32,.77,.054),cyan,.017)
            k.light('Quay / light rain',(x,y-2.31,4.63),'73caff',236,1.1,(x+.26,y-2.98,.1))
    # Street-side interruption of the low curb, leaving both camera approaches open.
    for x in (8.68,9.24,9.80):
        for z,d,r,m in [(.215,.13,.119,iron),(.58,.68,.079,iron),(.79,.076,.081,gold),(.91,.051,.085,amber)]:
            k.cyl('Crossing / short posts',(x,-3.87,z),r,d,m)
    x,y=-9.72,-3.42
    for z,h,r,m in [(.21,.12,.205,iron),(.478,.52,.143,red),(.42,.063,.155,edge),(.754,.094,.175,red),
                    (.842,.124,.147,red),(.919,.046,.078,iron)]:
        k.cyl('Hydrant / barrel',(x,y,z),r,h,m,12)
    k.cyl('Hydrant / cap',(x,y,.894),.145,.084,red,12,top=.079)
    for j in (-1,1):
        k.cyl('Hydrant / side valve',(x+j*.164,y,.633),.091,.17,red,10,(0,pi/2,0))
        k.cyl('Hydrant / nut',(x+j*.251,y,.633),.081,.044,edge,6,(0,pi/2,0))
    k.line('Hydrant / chain',[(x+.26*cos(j*pi/16),y-.085,.63-.29*sin(j*pi/16))
             for j in range(17)],.008,iron)


def rainfall(k):
    k.group('45 • Quay / night rain')
    rng=Random(138)
    # A tapered streak, with narrower dim droplets away from the streetlamps.
    # Clip the birth volume to the outdoors, including the overhead canopy.
    for j,(count,c,emit,alpha) in enumerate([
        (5750,'8bc2ef',.71,.29),(1850,'c2e4fb',.91,.38),(540,'b5dbf7',1.28,.50)]):
        mat=k.mat('Rain / veil %d'%j,c,.19,.46,emit=emit,alpha=alpha)
        # Fade streaks within arm's reach of any lens, retaining fine rain on the façade.
        t=mat.node_tree
        camera=t.nodes.new('ShaderNodeCameraData')
        camera.location=(-680,650)
        fade=t.nodes.new('ShaderNodeMapRange')
        fade.location=(-396,632)
        for name,value in [('From Min',1.3),('From Max',4.1),('To Max',alpha)]:
            fade.inputs[name].default_value=value
        t.links.new(camera.outputs['View Distance'],fade.inputs[0])
        t.links.new(fade.outputs[0],next(n for n in t.nodes if n.type=='MIX_SHADER').inputs[0])
        verts,faces=[],[]
        for _ in range(count):
            x=rng.uniform(-18,19)
            y=rng.uniform(-16,9)
            z=rng.uniform(.6,17)
            if -8.4<x<8.7 and -.92<y: continue
            if -8.4<x<1.63 and -1.87<y and z<4.51: continue
            if j==2 and y<-10: continue
            length=rng.uniform(.077,.276)
            r=rng.uniform(.0018,.0052)
            drift=length*rng.uniform(.19,.25)
            a=len(verts)
            verts.extend([(x,y,z),(x-drift*.25-r,y,z+length*.25),
                          (x-drift,y+.017,z+length),(x-drift*.25+r,y+.001,z+length*.25)])
            faces.append((a,a+1,a+2,a+3))
        ob=k.mesh('Monsoon / '+('surface','streak','spark')[j],verts,faces,mat)
        ob.visible_shadow=False
        ob.visible_diffuse=False
        ob.visible_glossy=False
