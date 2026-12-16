import {spawnSync} from 'node:child_process';
import {resolve} from 'node:path';
import {fileURLToPath} from 'node:url';
export const blender=process.env.BLENDER || 'C:/Program Files/Blender Foundation/Blender 5.2/blender.exe';
export function execute(file,args,timeout=600000){
  const child=spawnSync(file,args,{stdio:'inherit',timeout,windowsHide:true});
  if(child.error || child.status!==0)throw child.error||new Error(file+' exit '+child.status);
}
if(process.argv[1] && resolve(process.argv[1])===fileURLToPath(import.meta.url)){
  const [mode,...rest]=process.argv.slice(2);
  if(!['fixture','preview','production'].includes(mode))throw Error('Specify fixture, preview T01..T03 or production');
  if(mode==='production' && rest.length && !rest.includes('--preview'))
    throw Error('A partial build must use --preview. Omit all arguments after production to publish a complete local edit.');
  execute(blender,['-b','--factory-startup','--python-exit-code','1','-P',resolve('kit/driver.py'),'--',mode,...rest],mode==='production'?5400000:450000);
  if(mode==='production'&&!rest.length) execute(process.execPath,['production/edit.mjs'],1200000);
}
