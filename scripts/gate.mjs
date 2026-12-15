import {execute} from './build.mjs';
import {readPlans} from './plans-check.mjs';
import {existsSync} from 'node:fs';
const start=Date.now();
delete process.env.GCG_RUN_ID;
delete process.env.GCG_RESULT;
execute(process.execPath,['scripts/plans-check.mjs','--unowned']);
const sentinels=['kit/__init__.py','scene/residences/__init__.py','scene/cafe/__init__.py','scene/street/__init__.py','sound/mix.mjs','delivery/Night Shift.mp4',null,'README.md'];
for(const p of readPlans()){
  const id=p.id.slice(0,3), path=sentinels[Number(id.slice(1))];
  if(p.status==='done'||(path && existsSync(path)))execute(process.execPath,['scripts/task.mjs',id]);
  else console.log(id,'pending implementation');
}
console.log('GATE PASS in '+((Date.now()-start)/1000).toFixed(1)+' s');
