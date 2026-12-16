"""Night Shift stills. Build with node scripts/build.mjs production [--preview [shot numbers]]."""
import bpy
from scene import residences, cafe, street

CAMERAS=[
    ((-12.1,-8.8,.43),(-7.93,-3.82,1.18),35.5),
    ((-3.5,-10.96,2.15),(-3.25,0,1.98),35),
    ((-2.42,1.88,2.12),(-3.75,4.12,1.645),44),
    ((-5.568,2.898,1.671),(-6.309,1.096,1.394),31),
    ((-7.95,-12.42,4.16),(-3.62,-1.75,6.42),35),
    ((10.66,-13.94,3.27),(6.41,-1.65,3.24),33.5),
    ((1.70,-2.66,5.99),(4.37,-.12,5.74),27),
    ((-6.54,-2.47,9.56),(-1.75,.11,10.11),37.5),
    ((14.09,-8.98,17.1),(1.11,3.46,13.31),44),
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

def roof_lighting(k):
    """Shielded stair lights and a wet service deck above the residence."""
    from math import sin, cos, tau, pi
    k.group('15 • Cistern walk')
    patina=k.mat('Night yard • handrail','184555',.29,.6,pixel=.052)
    enamel=k.mat('Night yard • band','ef8b26',.32,.2,pixel=.035)
    iron=k.mat('Night yard • lip','1a232c',.32,.61)
    strip=k.mat('Night yard • work light','ffb553',emit=3)
    cyan=k.mat('Night yard • gauge','64eee6',emit=2.4)
    porcelain=k.mat('Night yard • ceramic','e1bd8a',.45,.16,pixel=.014)
    for i,(x,y,r,h) in enumerate([(5.282,2.528,1.036,1.864),(6.369,5.484,.788,1.301)]):
        z=12.045+h
        # Narrow maintenance track on the rolled lip. The light only faces inwards.
        ring=[(x+(r+.061)*cos(tau*j/40),y+(r+.061)*sin(tau*j/40),z-.073) for j in range(40)]
        k.line('Service strip',ring,.013,cyan if not i else strip,True)
        for j in [0,4,8,12,16]:
            t=tau*j/20
            k.box('Strip clip',(x+(r+.074)*cos(t),y+(r+.074)*sin(t),z-.043),(.047,.12,.143),iron,.01,(0,0,t))
        t=-.74
        a,b=x+(r+.071)*cos(t),y+(r+.071)*sin(t)
        k.box('Level gauge',(a,b,12.045+h*.45),(.073,.122,h*.66),iron,.008,(0,0,t))
        for j in range(13):
            k.box('Level mark',(a+.04*cos(t),b+.04*sin(t),12.045+h*(.16+j*.048)),(.014,.063 if j%4 else .11,.028),cyan if j<8-i*2 else porcelain,0,(0,0,t))
        k.cyl('Valve body',(x,y,z+.445),.093,.19,patina,10)
        k.line('Valve wheel',[(x+.17*cos(j*tau/12),y+.17*sin(j*tau/12),z+.558) for j in range(12)],.022,enamel,True)
        for j in range(3):
            t=j*tau/3
            k.rod('Valve spoke',(x,y,z+.558),(x+.17*cos(t),y+.17*sin(t),z+.558),.013,enamel)
    for x,y,z in [(2.86,1.42,13.72),(7.64,6.55,13.16)]:
        k.rod('Caged lamp stanchion',(x,y,11.32),(x,y,z),.051,patina)
        k.cyl('Baffle',(x,y,z),.24,.10,iron,12,top=.16)
        k.cyl('Sodium bulb',(x,y,z-.108),.119,.129,strip,12)
        k.light('Service amber',(x,y,z-.23),'ff994c',83,.33)
        k.cyl('Collar',(x,y,z-.20),.128,.035,iron)
    k.light('Skylight • blue rim',(4.45,7.41,17.1),'51c8ff',720,3.9,(4.7,3.42,12.1))
    k.light('Tank bounce',(8.6,1.35,14.96),'88c5fa',195,3,(6.47,4.4,12.3))
    k.light('Comms • rim',(-3,5.4,16.5),'65aaff',385,4,(-1.8,3,14))
    for i in range(5):
        x=3.11+i*.956
        k.box('Deck marker',(x,-.166,11.49),(.59,.033,.039),cyan if i in [0,4] else patina,.007)

def run(k,args):
    if args and '--preview' not in args:
        raise ValueError('Use --preview for selected views or omit arguments for a full build.')
    s=k.SC
    d=k.contract('delivery')
    shots=k.contract('shots')['shots']
    assert len(shots)==len(CAMERAS)
    for module in (residences,cafe,street):
        module.build(k)
    roof_lighting(k)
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
        if shot['id'] in ['03-Barista','04-Inside']:
            camera.data.dof.use_dof=True
            camera.data.dof.focus_distance=2.61 if shot['id']=='03-Barista' else 1.49
            camera.data.dof.aperture_fstop=4.0 if shot['id']=='03-Barista' else 3.2
            camera.data.dof.aperture_blades=7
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
    selected={int(a) for a in args if a.isdigit()}
    for i,(shot,cam) in enumerate(zip(shots,cameras),1):
        if selected and i not in selected: continue
        s.camera=cam
        print('EXPOSING',shot['id'],flush=True)
        k.render(out/(shot['id']+'.png'),1280 if preview else 3840,12 if preview else 48)
