"""Ten slow physical camera moves with 12 frames of overlap for each dissolve."""
from mathutils import Vector
import bpy,math

def compose(s):
    cams=sorted([o for o in s.objects if o.type=='CAMERA'],key=lambda c:c.name)
    # Preserve the exact final eye point, optics and framing of the still.
    hero=cams[-1]
    end=tuple(hero.location)
    lens=hero.data.lens
    moves=[
       ((-12.47,-9.18,.36),(-11.82,-8.47,.53),(-8.04,-3.6,1.04),(-7.72,-3.43,1.32),36,35),
       ((-6.54,-5.81,1.55),(-7.22,-5.99,1.61),(-8.09,-3.69,1.44),(-8.17,-3.77,1.52),47,51),
       ((-2.28,1.71,2.14),(-2.56,1.96,2.05),(-3.73,4.115,1.65),(-3.72,4.102,1.636),44,44),
       ((-5.63,2.99,1.677),(-5.49,2.825,1.632),(-6.31,1.079,1.395),(-6.29,1.102,1.371),31,30),
       ((-8.44,-12.89,4.42),(-6.99,-12.27,4.08),(-3.7,-1.76,6.40),(-3.41,-1.76,6.53),35,35),
       ((11.82,-12.82,3.03),(10.25,-13.84,3.49),(7.17,-1.89,3.42),(6.41,-1.65,3.29),35,33),
       ((1.56,-2.65,5.94),(2.04,-2.73,5.97),(4.2,-.08,5.75),(4.51,-.10,5.77),27,28),
       ((-6.67,-2.49,9.56),(-6.26,-2.52,9.48),(-1.75,.11,10.11),(-1.26,.11,10.13),37,36),
       ((14.87,-8.34,16.77),(13.15,-10.17,17.78),(1.46,3.41,13.27),(1.08,3.2,13.15),44,44),
       ((-4.71,-12.71,2.31),end,(-3.33,.0,2.52),(0,0,6.85),lens,lens)]
    for i,(cam,(a,b,c,d,f,g)) in enumerate(zip(cams,moves)):
        first=i*192+1
        s.timeline_markers.new(cam.name,frame=first).camera=cam
        start=first-(12 if i else 0)
        stop=first+191+(12 if i<9 else 0)
        for frame in range(start,stop+1):
            u=(frame-start)/(stop-start)
            if i==9:
                u=max(0,(frame-first)/191)
                # Ease in log distance to keep the last half of the reveal moving.
                u=(1-math.cos(math.pi*u))/2
                u=(math.exp(1.05*u)-1)/(math.exp(1.05)-1)
            else:
                u=.63*u+.37*(.5-.5*math.cos(math.pi*u))
            cam.location=Vector(a).lerp(Vector(b),u)
            target=Vector(c).lerp(Vector(d),u)
            if i in (1,4,5,8):
                cam.location.y-=.105*math.sin(math.pi*u)
            cam.rotation_euler=(target-cam.location).to_track_quat('-Z','Y').to_euler()
            cam.data.lens=f+(g-f)*u
            if i==2:
                cam.data.dof.focus_distance=(Vector((-3.437,4.02,1.62))-cam.location).length
                cam.data.dof.aperture_fstop=5.6
                cam.data.dof.keyframe_insert('focus_distance',frame=frame)
            cam.keyframe_insert('location',frame=frame)
            cam.keyframe_insert('rotation_euler',frame=frame)
            cam.data.keyframe_insert('lens',frame=frame)
    s.camera=cams[0]
    s.frame_start=1
    s.frame_end=2160
    s.frame_set(1)
