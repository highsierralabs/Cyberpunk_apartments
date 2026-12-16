"""Read back animation data in a clean Blender process without running project modules."""
import bpy,sys,math
from mathutils import Vector
s=bpy.context.scene
assert s.frame_start==1 and s.frame_end==2160 and s.render.fps==24
assert (s.render.resolution_x,s.render.resolution_y)==(1920,1080)
assert not bpy.data.libraries and not bpy.utils.blend_paths()
cams=sorted([o for o in s.objects if o.type=='CAMERA'],key=lambda c:c.name)
assert len(cams)==len(s.timeline_markers)==10
for i,cam in enumerate(cams):
    s.frame_set(1+i*192)
    assert s.camera==cam
    a=cam.matrix_world.copy()
    s.frame_set(192+i*192)
    assert (cam.location-a.translation).length>.08
s.frame_set(1920)
hero=s.camera.matrix_world.copy()
assert (hero.translation-Vector((-9.2,-37,7.75))).length<.002
assert abs(s.camera.data.lens-37.5)<.001
s.frame_set(2160)
assert all(abs(a-b)<.00001 for left,right in zip(hero,s.camera.matrix_world) for a,b in zip(left,right))
def sample(name,f):
    s.frame_set(f)
    graph=bpy.context.evaluated_depsgraph_get()
    obj=s.objects[name].evaluated_get(graph)
    vs=obj.data.vertices
    return [obj.matrix_world@vs[i].co for i in range(0,len(vs),max(1,len(vs)//1500))]
def diff(xs,ys):
    return max((x-y).length for x,y in zip(xs,ys))
for name,period,min_dist in [('Emi / milk and rosetta',120,.07),('Ren / glazed toast',120,.18),
                            ('Aya / pastry',144,.18),('Nao / messages in the rain',96,.01),
                            ('Hana / painted lantern • 14 stations',96,.13),
                            ('Ramune / lemon soda',288,.4),('Veil 0 / 00',48,1),('Impacts / 00',36,.03)]:
    poses=[sample(name,1+i*period//4) for i in range(5)]
    span=max(diff(poses[0],p) for p in poses)
    seam=diff(poses[0],poses[-1])
    print(name,'span',round(span,4),'loop error',round(seam,5),flush=True)
    assert span>min_dist and seam<.001
print('Animation check passed',len(s.objects),'objects, ten camera moves, moving geometry and stable hero framing')
