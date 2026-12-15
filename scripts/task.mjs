import {execute,blender} from './build.mjs';
import {readFileSync,existsSync,statSync} from 'node:fs';
import {execFileSync} from 'node:child_process';
import {strict as assert} from 'node:assert';
import {readPlans,findPlan} from './plans-check.mjs';
const id=process.argv[2], plan=findPlan(readPlans(),id);
assert(plan,'unknown plan');
const json=f=>JSON.parse(readFileSync(f,'utf8'));
const {shots,hold,fps}=json('contracts/shots.json');
const media=json('contracts/delivery.json');
const duration=(shots.reduce((n,s)=>n+s.frames,0)+hold)/fps;
const required=paths=>paths.forEach(f=>assert(existsSync(f)&&statSync(f).size>0,'missing '+f));
const source=['kit','scene/residences','scene/cafe','scene/street'][Number(id.slice(1))];
if(source){
  required([source+'/__init__.py']);
  if(id==='T00'){
    assert(shots.length>=7&&shots.length<=10 && shots.every(s=>s.frames===192) && fps===24 && hold===240);
    assert(shots.at(-1).hero && new Set(shots.map(s=>s.id)).size===shots.length);
    required(['contracts/layout.json','kit/driver.py','contracts/delivery.json']);
  }
  const snippet="import sys,pathlib,importlib; sys.dont_write_bytecode=True; sys.path.insert(0,str(pathlib.Path.cwd())); import kit as k; scene=k.setup(); ";
  const action=id==='T00'?"k.box('Sample',(0,0,0),(1,1,1),k.mat('Swatch','cc3300',pixel=.1)); assert len(scene.objects)==3":
    "k.group('Isolated'); importlib.import_module('"+source.replaceAll('/','.')+"').build(k); assert any(o.type=='MESH' for o in scene.objects); print('Built objects',len(scene.objects))";
  execute(blender,['-b','--factory-startup','--python-exit-code','1','--python-expr',snippet+action],120000);
} else if(id==='T04'){
  required(['sound/mix.mjs']);
  for(const name of ['cafe','traffic','rain','mix']){
    const f='sound/'+name+'.flac';
    const a=JSON.parse(execFileSync('ffprobe',['-v','error','-show_streams','-of','json',f])).streams[0];
    assert(a.codec_name==='flac'&&Number(a.sample_rate)===48000&&+a.duration>0,f);
    if(name==='mix')assert(a.channels===2&&Math.abs(+a.duration-duration)<.01);
    const raw=execFileSync('ffmpeg',['-v','error','-i',f,'-ac','1','-ar','8000','-f','s16le','-'],{maxBuffer:16000000});
    assert(raw.some(b=>b!==0),'silent '+f);
  }
} else if(['T05','T06'].includes(id)){
  required([media.scene,media.film,'production/shoot.py','production/edit.mjs',...shots.map(s=>media.gallery+'/'+s.id+'.png')]);
  for(const f of [media.scene,media.film])assert(statSync(f).size<100*1024*1024,'oversize '+f);
} else if(id==='T07'){
  required(['README.md','docs/BUILD.md','THIRD_PARTY.md']);
  for(const f of ['README.md','docs/BUILD.md']){
    for(const m of readFileSync(f,'utf8').matchAll(/\]\(([^)]+)\)/g)){
      if(!/^(https?:|#)/.test(m[1]))required([(f.startsWith('docs/')?'docs/':'')+decodeURIComponent(m[1].split('#')[0])]);
    }
  }
} else throw Error(id);
console.log('OK',id);
