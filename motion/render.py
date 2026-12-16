"""Render an individual shot with dissolve handles, or review selected timeline frames."""
from pathlib import Path
import bpy,sys,time
root=Path(__file__).resolve().parents[1]
s=bpy.context.scene
p=root/'.scratch/T08'
p.mkdir(exist_ok=True,parents=True)
s.render.resolution_percentage=100
s.render.use_persistent_data=True
s.render.image_settings.file_format='JPEG'
s.render.image_settings.quality=97
s.cycles.samples=5
s.cycles.use_adaptive_sampling=False
s.cycles.max_bounces=3
s.cycles.use_denoising=True
s.cycles.denoising_use_gpu=True
s.render.compositor_device='GPU'
s.render.compositor_precision='AUTO'
s.cycles.device='GPU'
prefs=bpy.context.preferences.addons['cycles'].preferences
devices=prefs.get_devices_for_type('OPTIX')
if any(d.type=='OPTIX' for d in devices):
    prefs.compute_device_type='OPTIX'
    for d in devices:d.use=d.type=='OPTIX'
else: s.cycles.device='CPU'
for n in s.compositing_node_group.nodes:
    if n.type=='GLARE':n.inputs['Quality'].default_value='Low'
s.cycles.use_animated_seed=False
args=sys.argv[sys.argv.index('--')+1:]
cams=sorted([o for o in s.objects if o.type=='CAMERA'],key=lambda c:c.name)
if args[0]=='study':
    s.render.resolution_percentage=40
    for n,f in enumerate(map(int,args[1:])):
        s.frame_set(f)
        print('FRAME',f,s.camera.name,flush=True)
        s.render.filepath=str(p/f'check{n}.jpg')
        bpy.ops.render.render(write_still=True)
else:
    for marker in list(s.timeline_markers):s.timeline_markers.remove(marker)
    i=int(args[0])-1
    assert 0<=i<10
    # Shard-level exclusion if two resumable queues meet while writing the same shot.
    if sys.platform=='win32':
        import msvcrt
        lock=open(p/f'cam{i+1:02d}.lock','a+b')
        lock.seek(0)
        for attempt in range(360):
            try:
                msvcrt.locking(lock.fileno(),msvcrt.LK_NBLCK,1)
                break
            except OSError:
                time.sleep(5)
        else: raise TimeoutError('active shot still rendering')
    s.camera=cams[i]
    s.render.use_overwrite=False
    s.render.use_placeholder=False
    s.frame_start=i*192+1-(12 if i else 0)
    s.frame_end=(i+1)*192+(12 if i<9 else 240)
    if len(args)>1:s.frame_end=s.frame_start+int(args[1])-1
    s.render.filepath=str(p/f'cam{i+1:02d}'/'f')
    print('SHOT',s.camera.name,s.frame_start,s.frame_end,flush=True)
    bpy.ops.render.render(animation=True)
