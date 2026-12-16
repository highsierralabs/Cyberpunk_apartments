"""An editable swimming lattice and turntable, evaluated in world space."""
import bpy,math
from math import sin,cos,tau
from mathutils import Vector
from motion.cast import loop
import kit as k

def build():
    k.group('53 • Airborne adverts / rigs')
    lat=bpy.data.lattices.new('Hana / travelling wave')
    lat.points_u=21
    lat.points_v=3
    lat.points_w=5
    rig=k.obj('Hana / current',lat,(-3.14,-1.79,6.49))
    rig.hide_render=True
    rig.display_type='WIRE'
    rig.show_in_front=False
    base=[p.co_deform.copy() for p in lat.points]
    span=[max(v[i] for v in base)-min(v[i] for v in base) for i in range(3)]
    rig.scale=tuple(a/b for a,b in zip((10.62,3.95,4.86),span))
    for i in range(33):
        key=rig.shape_key_add(name='Swim / %02d'%i,from_mix=False)
        t=tau*i/32
        for j,v in enumerate(base):
            x,y,z=[c*s for c,s in zip(v,rig.scale)]
            u=max(0,min(1,(x+4.37)/8.99))
            wave=t-u*6.7
            fin=min(1,abs(y)*.58)*min(1,abs(z)*.84)
            dx=.142*sin(t)+(.065+.21*u**3)*cos(wave)+.082*fin*sin(2*t)
            dy=(.122+.79*u**2.6)*sin(wave)+y*.085*cos(wave*2)
            dz=.14*sin(t-.25)+.084*cos(wave)+.23*u**3*sin(wave+.4)+fin*.14*cos(t*2-u*4)
            key.data[j].co=v+Vector([a/b for a,b in zip((dx,dy,dz),rig.scale)])
    loop(rig,96,32)
    for col in k.SC.collection.children:
        if col.name[:2] in ('31','32','33'):
            for ob in col.objects:
                if ob.type in ('CURVE','MESH'):
                    ob.modifiers.new('Hana / current','LATTICE').object=rig
        if col.name.startswith('34'):
            for j,ob in enumerate(col.objects):
                if ob.name.startswith(('Floating pearls','Hologram')):
                    ob.driver_add('location',2).driver.expression=f'.12*sin((frame-1)*pi/24+{j}*.72)'
        if col.name.startswith('35'):
            turn=k.obj('Yuzu / turntable',None,(9.61,-2.14,4.25))
            turn.empty_display_type='CIRCLE'
            turn.empty_display_size=.75
            k.SC.view_layers[0].update()
            for ob in list(col.objects):
                if not ob.name.startswith('YUZU /'):
                    ob.parent=turn
                    ob.matrix_parent_inverse=turn.matrix_world.inverted()
            turn.driver_add('rotation_euler',2).driver.expression='(frame-1)*pi/72'
            turn.driver_add('location',2).driver.expression='4.25+.074*sin((frame-1)*pi/48)'
