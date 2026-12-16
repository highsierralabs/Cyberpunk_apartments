// One still per shot. Extend stills by half a dissolve on each side of each cut.
import {execFileSync} from 'node:child_process';
import {createHash} from 'node:crypto';
import {readFileSync,writeFileSync,renameSync,mkdirSync} from 'node:fs';
const json=f=>JSON.parse(readFileSync(f));
const {shots,fps,dissolve,hold}=json('contracts/shots.json');
const d=json('contracts/delivery.json');
const stills=shots.map(s=>d.gallery+'/'+s.id+'.png');
const tmp='.scratch/T05';
mkdirSync(tmp,{recursive:true});
const ff=args=>execFileSync('ffmpeg',['-nostdin','-hide_banner','-loglevel','error','-xerror','-y',...args],
  {stdio:'inherit',timeout:900000,windowsHide:true});
const filters=[], inputs=[];
const half=dissolve/2;
const out='scale=1920:1080:flags=lanczos:out_color_matrix=bt709:out_range=tv,format=yuv444p';
const last=shots.length-1;
let frames=0;
// Reuse a decoded frame. Cropping in 4:4:4 at 4K before downsampling avoids steps in the zoom.
shots.forEach(({frames:len},i)=>{
  inputs.push('-i',stills[i]);
  const span=len+(i?half:0)+(i===last?hold:half);
  let chain=out+',loop=loop='+ (span-1)+':size=1:start=0';
  if(i===last){
    const q='(0.5+0.5*cos(PI*clip((in-'+half+')/'+(len-1)+',0,1)))';
    // At the start, centre on the counter and stair foot, then ease to the full hero.
    const x='W*0.198*'+q,y='H*0.406*'+q;
    const right='W*0.274*'+q,bottom='H*0.066*'+q;
    const zoom="perspective=eval=frame:interpolation=cubic:x0='"+x+"':y0='"+y+"':x1='W-"+right+"':y1='"+y+"':x2='"+x+"':y2='H-"+bottom+"':x3='W-"+right+"':y3='H-"+bottom+"'";
    chain='scale=iw:ih:out_color_matrix=bt709:out_range=tv,format=yuv444p,loop=loop='+(len+half-1)+':size=1:start=0,'+zoom+','+out+',tpad=stop_mode=clone:stop='+hold;
  }
  filters.push('['+i+':v]'+chain+',settb=1/'+fps+',setpts=N,fps='+fps+',setsar=1[s'+i+']');
  if(i)filters.push('['+(i===1?'s0':'x'+(i-1))+'][s'+i+']xfade=transition=fade:duration='+dissolve/fps+':offset='+(frames-half)/fps+'[x'+i+']');
  frames+=len;
});
filters.push('[x'+last+']format=yuv420p[v]');
ff([...inputs,'-i',d.master,'-filter_complex_threads','8','-filter_complex',filters.join(';'),
 '-map','[v]','-map',shots.length+':a:0','-frames:v',String(frames+hold),'-r',String(fps),
 '-c:v','libx264','-preset','fast','-crf','15','-threads','10','-colorspace','bt709','-color_primaries','bt709','-color_trc','bt709',
 '-c:a','aac','-b:a','256k','-ar','48000','-movflags','+faststart','-metadata','title=Night Shift at Koi House',tmp+'/edit.mp4']);
renameSync(tmp+'/edit.mp4',d.film);
const hashes=Object.fromEntries([d.scene,...stills,d.film].map(f=>[f,createHash('sha256').update(readFileSync(f)).digest('hex')]));
writeFileSync('delivery/index.json',JSON.stringify(hashes,null,2)+'\n');
console.log('Indexed',stills.length,'shots and the scene and film.');
