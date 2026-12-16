"""Wind-driven rain, impact crowns and paired outward capillary waves."""
from random import Random
from math import tau, cos, sin, sqrt
import bpy
import kit as k
from motion.cast import loop

def build():
    rng=Random(721)
    for ob in list(k.SC.objects):
        if ob.name.startswith(('Monsoon /','Rain / concentric','Rain / glint')):
            bpy.data.objects.remove(ob,do_unlink=True)
    k.group('51 • Rain / falling through neon')
    for band,(period,count,speed) in enumerate([(48,67,.28),(60,38,.23),(40,26,.34)]):
        mat=bpy.data.materials['Rain / veil '+str(band)]
        # Each emitter is a thin layer. Wrap from below the street to above the roof.
        for j in range(period):
            vertices,faces=[],[]
            for _ in range(count):
                x=rng.uniform(-16,16)
                y=rng.uniform(-14.2,6)
                if y>-1.42 and abs(x)<9: continue
                if y>-2 and -8.5<x<1.8: continue
                if -9.24<x<-7.36 and -4.46<y<-2.84:continue
                z=rng.uniform(-.2,.2)
                length=rng.uniform(.072,.241)*(1 if band!=2 else 1.34)
                r=rng.uniform(.0026,.0057)
                a=len(vertices)
                vertices.extend([(x,y,z),(x-length*.035-r,y,z+length*.23),
                    (x-length*.159,y+.009,z+length),(x-length*.035+r,y,z+length*.23)])
                faces.append((a,a+1,a+2,a+3))
            ob=k.mesh('Veil %d / %02d'%(band,j),vertices,faces,mat)
            ob.visible_shadow=ob.visible_diffuse=ob.visible_glossy=False
            ratio=f'((frame-1+{j})%{period})/{period}'
            ob.driver_add('location',2).driver.expression='17.8-18.5*'+ratio
            ob.driver_add('location',0).driver.expression='-2.96+2.96*'+ratio
    k.group('52 • Rain / contact and spray')
    water=k.mat('Wave / cloud silver','77bdcc',.16,.57,emit=.18)
    tip=k.mat('Wave / lit bead','aadfff',.13,.44,emit=.85)
    # A full cycle has an incoming streak, a six-bead crown, then two widening rings.
    for j in range(36):
        points=[]
        for h in range(10):
            x=rng.uniform(-10.4,10.4)
            y=rng.uniform(-10.55,-4.88)
            if h<3:
                x=rng.uniform(-10.1,-4.32)
                y=rng.uniform(-7.56,-5.16)
            if h==3 or h==4:y=rng.uniform(-4.36,-2.76)
            if h==5 and j%2==1:
                x=rng.uniform(3.48,7.72)
                y=rng.uniform(.26,1.65)
                z=11.317
            else:z=.157 if y>-4.6 else .0062
            if abs(x+8.2)<.81 and abs(y+3.65)<.83: continue
            points.append((x,y,z,rng.uniform(.55,1.14),rng.random()*tau))
        # Share a local timeline per offset to avoid hundreds of independent rigs.
        faces,matids=[],[]
        for n in range(37):
            v=[]
            for x,y,z,scale,phase in points:
                age=n-6
                def quad(a,b,c,d,idx=0):
                    if not n:
                        faces.append((a,b,c,d))
                        matids.append(idx)
                for delay in (0,3):
                    t=max(0,min(1,(age-delay)/24))
                    r=scale*(.012+.221*sqrt(t))
                    dr=.0053*scale*(1-t)**.65 if age>=delay else 0
                    start=len(v)
                    for h in range(21):
                        a=tau*h/20+phase
                        for side in (-1,1):
                            rad=r+dr*side
                            v.append((x+rad*cos(a),y+rad*sin(a),z+dr*.32*(1+side)))
                        if h:
                            m=start+2*h
                            quad(m-2,m-1,m+1,m,1 if h%10 in [1,2] and not delay else 0)
                for h in range(6):
                    u=age/(6+h%3)
                    a=phase+h*tau/6
                    r=scale*.115*u
                    height=.377*u*(1-u)*scale*(.6+.2*(h%3))
                    w=.0085*scale*(1-u*.53) if 0<=u<1 else 0
                    cx,cy=x+r*cos(a),y+r*sin(a)
                    cz=z+max(0,height)
                    m=len(v)
                    v.extend([(cx-w,cy,cz),(cx,cy-w,cz),(cx+w,cy,cz),(cx,cy+w,cz),
                              (cx,cy,cz+w*1.86),(cx,cy,cz-w*1.86)])
                    for q in range(4):
                        if not n:
                            faces.extend([(m+q,m+(q+1)%4,m+4),(m+(q+1)%4,m+q,m+5)])
                            matids.extend([1,0])
                a=len(v)
                h=max(0,-age*.344)
                w=.005*scale if age<0 and n else 0
                v.extend([(x-h*.16-w,y,z+h),(x-h*.16+w,y,z+h),(x-h*.16-.035,y,z+h+.22)])
                if not n:
                    faces.append((a,a+1,a+2))
                    matids.append(1)
            if n==0:
                ob=k.mesh('Impacts / %02d'%j,v,faces,water)
                ob.data.materials.append(tip)
                ob.data.polygons.foreach_set('material_index',matids)
                ob.visible_shadow=ob.visible_diffuse=False
            block=ob.shape_key_add(name=f'Drop / {n:02d}',from_mix=False)
            block.data.foreach_set('co',[u for pt in v for u in pt])
        loop(ob,36,36,j)
