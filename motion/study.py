from pathlib import Path
import sys, bpy, math
root=Path(__file__).resolve().parents[1]
sys.path.insert(0,str(root))
sys.dont_write_bytecode=True
import kit as k
from motion import cast
s=bpy.context.scene
k.SC=s
p=root/'.scratch/T08'
bpy.context.preferences.filepaths.save_version=0
s.render.resolution_percentage=50
s.render.use_persistent_data=True
s.render.image_settings.file_format='JPEG'
s.render.image_settings.quality=96
s.cycles.samples=4
s.cycles.use_adaptive_sampling=False
s.cycles.max_bounces=3
s.cycles.use_denoising=True
s.cycles.denoising_use_gpu=True
s.render.compositor_device='GPU'
s.render.compositor_precision='AUTO'
s.cycles.device='GPU'
prefs=bpy.context.preferences.addons['cycles'].preferences
prefs.compute_device_type='OPTIX'
for d in prefs.get_devices_for_type('OPTIX'):d.use=d.type=='OPTIX'
for n in s.compositing_node_group.nodes:
    if n.type=='GLARE':n.inputs['Quality'].default_value='Low'
s.cycles.use_animated_seed=False
cast.build()
s.render.resolution_percentage=25
s.frame_end=2100
from mathutils import Vector
for i,num,f in [(0,'03-Barista',48),(1,'03-Barista',103),(2,'04-Inside',48),(3,'04-Inside',112),(4,'01-Gutter',36),(5,'02-Window',64)]:
    s.frame_set(f)
    cam=s.camera=bpy.data.objects[num]
    if i==5:
        cam.location=(-6.77,-5.65,1.54)
        cam.rotation_euler=(Vector((-8.1,-3.72,1.49))-cam.location).to_track_quat('-Z','Y').to_euler()
        cam.data.lens=46
    s.render.filepath=str(p/f'pose{i}.jpg')
    bpy.ops.render.render(write_still=True)
