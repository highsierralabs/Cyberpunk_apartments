"""Night Shift stills. Build with node scripts/build.mjs production [--preview] [shot numbers]."""
import bpy
from scene import residences, cafe, street

CAMERAS=[
    ((-12.1,-8.8,.43),(-7.93,-3.82,1.07),36),
    ((-3.5,-10.96,2.15),(-3.25,0,1.98),35),
    ((-2.42,1.88,2.12),(-3.75,4.12,1.645),44),
    ((-5.568,2.898,1.671),(-6.309,1.096,1.394),31),
    ((-7.95,-12.42,4.16),(-3.62,-1.75,6.42),35),
    ((11.8,-13.1,3.5),(5.96,-1.65,3.59),32),
    ((1.70,-2.66,5.99),(4.37,-.12,5.74),27),
    ((-6.2,-2.21,9.52),(-1.75,.11,9.54),32),
    ((13.8,-9.05,16.45),(.52,3.22,13.25),38),
    ((-9.2,-37,7.75),(.0,0,6.85),37.5),
]

def grade(s):
    """Two scales of scatter. A narrow halo follows the tubes and a softer wash hits mist."""
    s.view_layers[0].use_pass_mist=True
    mist=s.world.mist_settings
    mist.start=14
    mist.depth=75
    mist.falloff='QUADRATIC'
    tree=bpy.data.node_groups.new('Koi • rain diffusion','CompositorNodeTree')
    s.compositing_node_group=tree
    tree.interface.new_socket(name='Image',in_out='OUTPUT',socket_type='NodeSocketColor')
    rl=tree.nodes.new('CompositorNodeRLayers')
    rl.location=(-1050,60)
    mix=tree.nodes.new('ShaderNodeMix')
    mix.data_type='RGBA'
    mix.location=(-630,60)
    tree.links.new(rl.outputs['Mist'],mix.inputs[0])
    tree.links.new(rl.outputs['Image'],mix.inputs[6])
    mix.inputs[7].default_value=(.032,.072,.135,1)
    image=mix.outputs[2]
    for i,(title,threshold,strength,size) in enumerate([
        ('Halation • edges',1.05,.54,.36),('Bloom • humidity',1.15,.41,.72)]):
        g=tree.nodes.new('CompositorNodeGlare')
        g.label=title
        g.location=(-330+260*i,60)
        for key,value in [('Type','Fog Glow'),('Quality','High'),('Threshold',threshold),('Strength',strength),('Size',size),('Saturation',1.15)]:
            g.inputs[key].default_value=value
        tree.links.new(image,g.inputs['Image'])
        image=g.outputs['Image']
    out=tree.nodes.new('NodeGroupOutput')
    out.location=(215,60)
    tree.links.new(image,out.inputs[0])
    s.render.use_compositing=True
    s.cycles.denoising_use_gpu=True

def run(k,args):
    s=k.SC
    d=k.contract('delivery')
    shots=k.contract('shots')['shots']
    assert len(shots)==len(CAMERAS)
    for module in (residences,cafe,street):
        module.build(k)
    grade(s)
    s.view_settings.exposure=.18
    s.cycles.use_adaptive_sampling=True
    s.cycles.adaptive_threshold=.018
    s.cycles.adaptive_min_samples=8
    s.cycles.samples=48
    s.render.resolution_x,s.render.resolution_y=d['still']
    s.render.filepath='//stills/'
    s.render.image_settings.compression=65
    k.group('01 • Photography')
    cameras=[]
    for shot,params in zip(shots,CAMERAS):
        camera=k.camera(shot['id'],*params)
        camera.data.passepartout_alpha=1
        camera.data.display_size=.44
        cameras.append(camera)
    s.camera=cameras[-1]
    s.frame_start=1
    s.frame_end=1
    # Open on the hero with uncluttered, material-coloured geometry. F12 uses the full grade.
    for screen in bpy.data.screens:
        for area in screen.areas:
            if area.type=='VIEW_3D':
                v=area.spaces.active
                v.region_3d.view_perspective='CAMERA'
                v.region_3d.view_camera_zoom=10
                v.overlay.show_overlays=False
                v.shading.color_type='MATERIAL'
                v.shading.light='STUDIO'
                v.clip_end=400
    root=k.ROOT
    preview='--preview' in args
    out=root/('.scratch/T05/proofs' if preview else d['gallery'])
    out.mkdir(exist_ok=True,parents=True)
    if not preview:
        bpy.ops.file.pack_all()
        bpy.ops.wm.save_as_mainfile(filepath=str(root/d['scene']),compress=True)
    if '--save-only' in args: return
    selected={int(a) for a in args if a.isdigit()}
    for i,(shot,cam) in enumerate(zip(shots,cameras),1):
        if selected and i not in selected: continue
        s.camera=cam
        print('EXPOSING',shot['id'],flush=True)
        k.render(out/(shot['id']+'.png'),1280 if preview else 3840,12 if preview else 48)
