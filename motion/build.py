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
from motion import signs, weather, cameras
from time import perf_counter
cast.build()
signs.build()
weather.build()
cameras.compose(s)
s.render.resolution_x,s.render.resolution_y=1920,1080
s.render.resolution_percentage=100
s.render.fps=24
s.render.filepath='//frames/KOI_'
s.render.use_persistent_data=True
s.cycles.samples=24
s.cycles.use_animated_seed=False
s.cycles.adaptive_min_samples=4
s.cycles.max_bounces=4
s.render.image_settings.file_format='PNG'
s.render.image_settings.compression=20
s.render.compositor_device='GPU'
for n in s.compositing_node_group.nodes:
    if n.type=='GLARE': n.inputs['Quality'].default_value='Medium'
s.frame_set(1)
for screen in bpy.data.screens:
    for area in screen.areas:
        if area.type=='VIEW_3D':
            area.spaces.active.overlay.show_overlays=False
            area.spaces.active.region_3d.view_perspective='CAMERA'
            area.spaces.active.region_3d.view_camera_zoom=10
out=root/'animated'
out.mkdir(exist_ok=True)
bpy.ops.wm.save_as_mainfile(filepath=str(out/'Night Rain.blend'),compress=True)
print('BUILT',len(s.objects),len(bpy.data.shape_keys),flush=True)
