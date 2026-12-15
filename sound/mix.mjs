// Master from the three prepared recordings. Gain envelopes blend across the edits.
import {readFileSync} from 'node:fs';
import {execFileSync} from 'node:child_process';
const {shots,fps,hold}=JSON.parse(readFileSync('contracts/shots.json'));
const total=(shots.reduce((n,s)=>n+s.frames,0)+hold)/fps;
const t=shots.slice(1).map((_,i)=>shots.slice(0,i+1).reduce((n,s)=>n+s.frames,0)/fps);
function envelope(gain){
  const v=shots.map(s=>gain(s.cafe));
  // A raised cosine starts just before each dissolve. Equal cues stay constant.
  return v[0]+t.map((cut,i)=>{
    const delta=v[i+1]-v[i];
    return delta?'+('+delta.toFixed(6)+')*(0.5-0.5*cos(PI*clip((t-'+(cut-1.4)+')/2.8,0,1)))':'';
  }).join('');
}
const vol=fn=>"volume='"+envelope(fn)+"':eval=frame";
const filters=[
  '[0:a]asplit=2[air][glass]',
  '[air]'+vol(x=>1.83*(1-x))+'[a]',
  '[glass]lowpass=f=1750,'+vol(x=>.94*x)+'[b]',
  '[1:a]asplit=2[table][out]',
  '[table]'+vol(x=>.91*x*x)+'[c]',
  '[out]lowpass=f=1230,'+vol(x=>.062+.36*x*(1-x))+'[d]',
  '[2:a]pan=stereo|c0=0.94*c0|c1=c0,'+vol(x=>1.88-1.45*x)+'[e]',
  '[a][b][c][d][e]amix=inputs=5:normalize=0:duration=longest,atrim=duration='+total+
    ',afade=t=in:d=1.1,afade=t=out:st='+(total-3.8)+':d=3.8,alimiter=limit=0.77:level=false:latency=1[master]'
];
execFileSync('ffmpeg',['-hide_banner','-v','error','-y',...['rain','cafe','traffic'].flatMap(k=>['-i','sound/'+k+'.flac']),
  '-filter_complex',filters.join(';'),'-map','[master]','-ar','48000','-ac','2','-sample_fmt','s16','-c:a','flac','sound/mix.flac'],{stdio:'inherit',timeout:90000,windowsHide:true});
console.log('Stereo mix:',total,'seconds');
