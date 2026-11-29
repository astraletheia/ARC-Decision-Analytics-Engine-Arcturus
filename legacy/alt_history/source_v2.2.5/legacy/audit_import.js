// Explicit one-way import into a NEW dataset. Existing manual contexts remain intact.
globalThis.ALT_PROFILE=__PROFILE__;
globalThis.ALT_CONDITIONS=__CONDITIONS__;
{
const s=altDashboard.getState();
const d=EDSS.scope.create(s,'dataset',ALT_PROFILE.source_file);
const signal=EDSS.scope.create(s,'signal','Audit signal');
s.scopes.signals[signal].dataset=d;
const temporal=ALT_PROFILE.data_structure ? ALT_PROFILE.data_structure.time_based : !!ALT_PROFILE.timestamp_column;
const u=EDSS.scope.create(s,'unit',temporal?'Audit time segments':'Audit observation rows',temporal?'raw':'row');
s.scopes.units[u].signal=signal;
EDSS.scope.activate(s,{dataset:d,signal,unit:u});
s.scopes.datasets[d].version=ALT_PROFILE.source_sha256;
for(const [id,value] of Object.entries(ALT_CONDITIONS))EDSS.scope.set(s,id,value,{level:'unit',reason:'CSV audit '+ALT_PROFILE.source_sha256});
altDashboard.setState(s);
globalThis.ALT_AUDIT_APPLIED={dataset:d,values:EDSS.values(s),evaluation:EDSS.evaluate(s)};
}
