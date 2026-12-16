// Check the independent release files. Optional movie argument is for an isolated negative control.
import {readFileSync,statSync} from 'node:fs';
import {execFileSync} from 'node:child_process';
import {strict as assert} from 'node:assert';
import {createHash} from 'node:crypto';
import {execute,blender} from '../scripts/build.mjs';
const film=process.argv[2]||'animated/Night Rain.mp4';
const source='animated/Night Rain.blend';
const run=(cmd,args)=>execFileSync(cmd,args,{windowsHide:true,maxBuffer:64000000,timeout:240000});
if(!process.argv[2]){
  const idx=JSON.parse(readFileSync('animated/index.json'));
  for(const f of [source,film,'sound/mix.flac']){
    assert.equal(idx[f],createHash('sha256').update(readFileSync(f)).digest('hex'),f);
    assert(statSync(f).size>1000000,f);
  }
  execute(blender,['-b','--factory-startup',source,'--python-exit-code','1','-P','motion/check.py'],120000);
}
const {streams:[v,a]}=JSON.parse(run('ffprobe',['-v','error','-show_streams','-of','json',film]));
assert(v.codec_name==='h264'&&v.width===1920&&v.height===1080&&v.r_frame_rate==='24/1');
assert(+v.nb_frames===2160&&+v.duration===90&&a.codec_name==='aac'&&a.channels===2&&a.sample_rate==='48000'&&Math.abs(+a.duration-90)<.04);
const raw=(file,args)=>run('ffmpeg',['-hide_banner','-v','error','-xerror','-i',file,...args,'-']);
const frames=raw(film,['-an','-vf','fps=4,scale=192:108','-pix_fmt','rgb24','-f','rawvideo']);
const each=192*108*3;
assert.equal(frames.length,360*each);
function distance(t,u){
  let total=0;
  for(let i=0;i<each;i++)total+=Math.abs(frames[t*each+i]-frames[u*each+i]);
  return total/each;
}
for(let i=0;i<10;i++){
  const start=32*i+4;
  const d=distance(start,start+23);
  console.log('Shot',i+1,'change',d.toFixed(2));
  assert(d>1,'no discernible camera move in shot '+(i+1));
}
const tail=distance(325,353);
assert(tail>.08&&tail<12,'expected action with stable hero framing');
console.log('Held framing, subject change',tail.toFixed(3));
const mono=f=>raw(f,['-vn','-ar','8000','-ac','1','-f','s16le']);
const track=mono(film),reference=mono('sound/mix.flac');
let xx=0,yy=0,xy=0;
for(let j=0;j<Math.min(track.length,reference.length);j+=2){
  const x=track.readInt16LE(j),y=reference.readInt16LE(j);
  xx+=x*x; yy+=y*y; xy+=x*y;
}
const corr=xy/Math.sqrt(xx*yy);
assert(corr>.96,'sound mismatch '+corr);
console.log('PASS. Stereo 48 kHz, 2160 frames. Mono correlation with field recording master',corr.toFixed(4));
