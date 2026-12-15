"""Blender background entry point. Task previews are intentionally isolated."""
from pathlib import Path
import sys, bpy, importlib
sys.dont_write_bytecode=True
root=Path(__file__).resolve().parents[1]
sys.path.insert(0,str(root))
import kit as k
mode,*args=sys.argv[sys.argv.index('--')+1:]
s=k.setup()
def fixture():
    k.group('Fixture')
    stone=k.mat('Wet','35465a',.16,.26,pixel=.15)
    amber=k.mat('Amber','ff9a42',emit=3)
    steel=k.mat('Grid','136476',pixel=.05)
    glass=k.mat('Glass','7fcce9',.09,.8,alpha=.15)
    k.box('Curb',(0,0,-.1),(12,9,.2),stone,.015)
    k.box('Pier',(-1,0,1.4),(1,.9,2.8),steel,.03)
    k.box('Pane',(.72,-.1,1.31),(2.36,.02,2.61),glass)
    k.box('Lightbox',(.72,.8,1.45),(2,.1,2.35),amber)
    k.cyl('Scale • coat',(.7,-.6,.94),.27,.84,steel,8,top=.18)
    k.cyl('Scale • head',(.7,-.6,1.53),.155,.32,steel,8)
    for x in [.59,.81]: k.rod('Boot',(x,-.6,0),(x,-.6,.7),.08,steel)
    k.camera('Fixture',(-2,-7,2.1),(0,0,1.17))
views={
'T01':[((-10,-31,7),(0,0,6),39),((8.6,-8.4,3.5),(4.75,-1,3.75),32)],
'T02':[((-8.4,-10,2.15),(-3.1,0,2),33),((-6.8,-2.9,1.55),(-3.2,2.6,1.45),32)],
'T03':[((-9,-30,7),(0,0,5.6),38),((-6,-12,5.6),(-3.1,-1.75,6.6),36)]}
if mode=='fixture':
    fixture()
    out=root/'.scratch/T00'
    out.mkdir(exist_ok=True,parents=True)
    bpy.ops.wm.save_as_mainfile(filepath=str(out/'fixture.blend'),compress=True)
    k.render(out/'fixture.png',640,6)
elif mode=='preview':
    task=args[0]
    part={'T01':'residences','T02':'cafe','T03':'street'}[task]
    out=root/'.scratch'/task
    out.mkdir(exist_ok=True,parents=True)
    k.group(part)
    importlib.import_module('scene.'+part).build(k)
    print('BUILT',task,len(s.objects),flush=True)
    k.group('Preview')
    if task!='T03':
        k.box('Grade',(0,0,.04),(50,50,.22),k.mat('Grade','29334a',.23))
    else:
        k.box('Mass',(0,4,6),(16,8,12),k.mat('Mass','1a2534'))
    for i,v in enumerate(views[task]):
        k.camera(f'View {i}',*v)
        k.render(out/f'preview{i}.png',1056,8)
elif mode=='production':
    import production.shoot as shoot
    shoot.run(k,args)
else: raise ValueError(mode)
