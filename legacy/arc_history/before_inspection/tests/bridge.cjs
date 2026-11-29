const fs=require('fs'),vm=require('vm'),assert=require('assert');
const KB=JSON.parse(fs.readFileSync('knowledge/registry.json','utf8'));
const context={KB,console};vm.createContext(context);
vm.runInContext(fs.readFileSync('legacy/engine.js','utf8')+';globalThis.EDSS=createEDSS(KB);',context);
let state=context.EDSS.preset('kamp');
context.arcDashboard={getState:()=>context.EDSS.copy(state),setState:s=>{state=context.EDSS.importJSON(context.EDSS.exportJSON(s))}};
const input=JSON.parse(fs.readFileSync(process.argv[2],'utf8'));
const before=context.EDSS.evaluate(state).results.get('S06');
const beforeAll=context.EDSS.evaluate(state);
vm.runInContext(fs.readFileSync('legacy/audit_import.js','utf8').replace('__PROFILE__',JSON.stringify(input.profile)).replace('__CONDITIONS__',JSON.stringify(input.conditions)),context);
assert.strictEqual(context.ARC_AUDIT_APPLIED.values.rows,input.profile.row_count);
assert.strictEqual(context.ARC_AUDIT_APPLIED.values.fs,input.profile.stored_sampling_hz);
assert.strictEqual(context.ARC_AUDIT_APPLIED.values.sensor_fs,null);
assert.strictEqual(context.ARC_AUDIT_APPLIED.values.full_cycle,'UNKNOWN');
if(input.profile.data_structure && !input.profile.data_structure.time_based){
  assert.strictEqual(context.ARC_AUDIT_APPLIED.values.time_series,'NO');
  assert.strictEqual(context.ARC_AUDIT_APPLIED.values.unit,'row');
  const G=vm.runInContext('createGuidedFlow(EDSS)',context);
  assert(!G.tasks(state).some(t=>['segment','cycle_check','period_check'].includes(t.id)));
}
assert.notStrictEqual(state.scopes.active.dataset,'data0');
const after=context.EDSS.evaluate(state).results.get('S06');
assert.notStrictEqual(JSON.stringify(before.values),JSON.stringify(after.values));
const afterAll=context.EDSS.evaluate(state);
const changed=KB.methods.filter(m=>beforeAll.results.get(m.id).status!==afterAll.results.get(m.id).status).map(m=>m.id);
assert(changed.length>0,'Audit must change actual method decisions');
console.log(JSON.stringify({bridge:'PASS',changed,values:context.ARC_AUDIT_APPLIED.values.rows}));
