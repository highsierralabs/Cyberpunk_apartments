import {readFileSync,writeFileSync} from 'node:fs';
import {createHash} from 'node:crypto';
import {strict as assert} from 'node:assert';
import {execFileSync} from 'node:child_process';
import {execute,blender} from './build.mjs';
const load=f=>JSON.parse(readFileSync(f,'utf8'));
const {shots,fps,hold}=load('contracts/shots.json'), d=load('contracts/delivery.json');
const dir=process.argv[2]||'.', path=f=>dir+'/'+f;
const probe=f=>JSON.parse(execFileSync('ffprobe',['-v','error','-show_streams','-of','json',f])).streams;
const raw=(...args)=>execFileSync('ffmpeg',['-v','error','-xerror',...args],{timeout:180000,maxBuffer:48000000});
const cases=[];
function verifyIndex(){
  const index=load(path('delivery/index.json'));
  for(const f of [d.scene,d.film,...shots.map(s=>d.gallery+'/'+s.id+'.png')]){
    assert.equal(index[f],createHash('sha256').update(readFileSync(path(f))).digest('hex'),f);
  }
}
function check(id,fn){
  try{fn(); cases.push({id,outcome:'pass',subject:'artifact'});console.log(id,'PASS')}
  catch(e){console.error(id,e.message.slice(-400));cases.push({id,outcome:'fail',subject:'artifact'});process.exitCode=1}
}
const film=path(d.film), n=shots.length*192+hold;
const thumb=f=>raw('-i',f,'-vf','scale=96:54','-frames:v','1','-pix_fmt','rgb24','-f','rawvideo','-');
const distance=(a,b)=>{assert(a.length&&a.length===b.length);let v=0;for(let i=0;i<a.length;i++)v+=Math.abs(a[i]-b[i]);return v/a.length;};
const stills=shots.map(s=>path(d.gallery+'/'+s.id+'.png'));
check('inventory',verifyIndex);
check('scene',()=>execute(blender,['-b','--factory-startup','--disable-autoexec',path(d.scene),'--python-exit-code','1','--python-expr',
 "import bpy; s=bpy.context.scene; print(s.camera.name,len(s.objects)); assert 'hero' in s.camera.name.lower(); assert len([o for o in s.objects if o.type=='CAMERA'])>="+shots.length+"; assert len([o for o in s.objects if o.type=='MESH'])>10; assert len(s.collection.children)>2; assert not bpy.data.libraries; assert all(i.packed_file for i in bpy.data.images if i.source=='FILE' and i.filepath)"]));
check('gallery',()=>{
  assert(shots.length>=7&&shots.length<=10&&shots.at(-1).hero);
  const images=[];
  for(const f of stills){
    const [a]=probe(f);
    assert(a.width===3840&&a.height===2160&&a.codec_name==='png',f);
    const im=thumb(f); assert(im.length===96*54*3&&images.every(x=>distance(x,im)>1),'empty or duplicate '+f); images.push(im);
  }
});
check('edit',()=>{
  const v=probe(film).find(s=>s.codec_type==='video');
  assert(v.width===1920&&v.height===1080&&v.r_frame_rate==='24/1'&&+v.nb_frames===n);
  const size=96*54*3;
  const frames=raw('-i',film,'-an','-vf','scale=96:54,fps=2','-pix_fmt','rgb24','-f','rawvideo','-');
  const frame=i=>frames.subarray(i*size,(i+1)*size);
  assert(frames.length===size*n/12);
  for(let i=0;i<shots.length-1;i++)assert(distance(thumb(stills[i]),frame(i*16+8))<6,'incorrect shot '+i);
  const hero=thumb(stills.at(-1)), end=n/12;
  assert(distance(frame(end-34),hero)>3,'no closing move');
  for(let i=end-20;i<end;i++)assert(distance(frame(i),hero)<5,'incorrect hold '+i);
});
check('sound',()=>{
  const a=probe(film).find(s=>s.codec_type==='audio');
  assert(a.channels===2&&+a.sample_rate===48000&&Math.abs(+a.duration-n/fps)<.06);
  const buf=raw('-i',film,'-vn','-ar','48000','-ac','2','-f','f32le','-');
  const samples=new Float32Array(buf.buffer,buf.byteOffset,buf.length/4);
  let peak=0,sum=0;for(const s of samples){peak=Math.max(peak,Math.abs(s));sum+=s*s}
  console.log('decoded peak / rms',peak,Math.sqrt(sum/samples.length));
  assert(samples.length>=n/fps*96000-2048&&peak<1&&sum/samples.length>0.000001);
});
if(process.env.GCG_RESULT)writeFileSync(process.env.GCG_RESULT,JSON.stringify({schema:'gcg-result/1',environment:{platform:process.platform},cases}));
