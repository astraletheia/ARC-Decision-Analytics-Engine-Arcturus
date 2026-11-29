// Explicit one-way import into a NEW dataset. Existing manual contexts remain intact.
globalThis.ARC_PROFILE=__PROFILE__;
globalThis.ARC_CONDITIONS=__CONDITIONS__;
{
const s=arcDashboard.getState();
const d=EDSS.scope.create(s,'dataset',ARC_PROFILE.source_file);
const signal=EDSS.scope.create(s,'signal','Audit signal');
s.scopes.signals[signal].dataset=d;
const temporal=ARC_PROFILE.data_structure ? ARC_PROFILE.data_structure.time_based : !!ARC_PROFILE.timestamp_column;
const u=EDSS.scope.create(s,'unit',temporal?'Audit time segments':'Audit observation rows',temporal?'raw':'row');
s.scopes.units[u].signal=signal;
EDSS.scope.activate(s,{dataset:d,signal,unit:u});
s.scopes.datasets[d].version=ARC_PROFILE.source_sha256;
for(const [id,value] of Object.entries(ARC_CONDITIONS))EDSS.scope.set(s,id,value,{level:'unit',reason:'CSV audit '+ARC_PROFILE.source_sha256});
arcDashboard.setState(s);
globalThis.ARC_AUDIT_APPLIED={dataset:d,values:EDSS.values(s),evaluation:EDSS.evaluate(s)};
}
