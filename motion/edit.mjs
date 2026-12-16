// Assemble ten physically animated plates with half-second handles and the original stereo master.
import {execFileSync} from 'node:child_process';
import {readFileSync,renameSync,statSync,writeFileSync} from 'node:fs';
import {createHash} from 'node:crypto';
import {strict as assert} from 'node:assert';
const root='.scratch/T08';
const inputs=[],filters=[];
const spec=JSON.parse(readFileSync('contracts/shots.json'));
const {fps,shots,dissolve,hold}=spec;
assert(fps===24&&shots.length===10&&shots.every(s=>s.frames===192)&&hold===240&&dissolve===24);
const test=process.argv.includes('--test');
const two=n=>String(n).padStart(2,'0');
const four=n=>String(n).padStart(4,'0');
const size=test?'480:270':'1920:1080';
for(let i=0;i<shots.length;i++){
  const start=1+i*192-(i?12:0);
  const end=(i+1)*192+(i===9?hold:12);
  const path=root+'/cam'+two(i+1)+'/f';
  if(test){
    inputs.push('-framerate','24','-loop','1','-i',root+'/check'+[0,2,4,8,11,14,18,20,22,28][i]+'.jpg');
  } else {
    for(let f=start;f<=end;f++)assert(statSync(path+four(f)+'.jpg').size>1000,'incomplete frame '+f);
    inputs.push('-framerate','24','-start_number',String(start),'-threads','2','-i',path+'%04d.jpg');
  }
  filters.push('['+i+':v]trim=end_frame='+(end-start+1)+',settb=1/24,setpts=N,scale='+size+
    ':in_range=full:out_range=tv:in_color_matrix=bt601:out_color_matrix=bt709,format=yuv444p,setsar=1[v'+i+']');
  if(i)filters.push('['+(i===1?'v0':'m'+(i-1))+'][v'+i+']xfade=transition=fade:duration=1:offset='+(8*i-.5)+'[m'+i+']');
}
// Mild temporal denoising suppresses low-light scintillation while leaving the fine rain visible.
filters.push('[m9]hqdn3d=0.6:0.45:2.6:2.0,format=yuv420p[out]');
const tmp=root+(test?'/timing.mp4':'/finish.mp4');
execFileSync('ffmpeg',['-y','-nostdin','-xerror','-v','error',...inputs,'-i','sound/mix.flac',
  '-filter_complex_threads','6','-filter_complex',filters.join(';'),'-map','[out]','-map','10:a:0',
  '-frames:v','2160','-r','24','-c:v','libx264','-preset',test?'veryfast':'medium','-threads','10',
  '-crf',test?'21':'16','-maxrate','7800k','-bufsize','12000k','-colorspace','bt709',
  '-color_primaries','bt709','-color_trc','bt709','-c:a','aac','-b:a','256k','-ar','48000',
  '-metadata','title=Night Rain at Koi House','-movflags','+faststart',tmp],
  {stdio:'inherit',timeout:1200000,windowsHide:true});
const meta=JSON.parse(execFileSync('ffprobe',['-v','error','-show_streams','-of','json',tmp]));
assert(+meta.streams[0].nb_frames===2160&&Math.abs(+meta.streams[1].duration-90)<.04);
console.log('Encoded 2160 frames plus stereo',statSync(tmp).size);
if(!test){
  const film='animated/Night Rain.mp4';
  renameSync(tmp,film);
  const files=['animated/Night Rain.blend',film,'sound/mix.flac'];
  writeFileSync('animated/index.json',JSON.stringify(Object.fromEntries(files.map(path=>
    [path,createHash('sha256').update(readFileSync(path)).digest('hex')])),null,2)+'\n');
}
