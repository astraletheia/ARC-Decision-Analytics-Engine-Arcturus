from core.registry_loader import load_registry
def conditions(p):
    if p.get('result_status')=='stale': raise ValueError('Stale audit cannot be reused by the decision engine')
    c={'rows':p['row_count'],'labels':'YES' if p['label_column'] else 'UNKNOWN','label_trusted':'UNKNOWN','timestamps':'YES' if p['timestamp_column'] else 'NO','gaps':'UNKNOWN' if p['gaps_exist'] is None else 'YES' if p['gaps_exist'] else 'NO','segmented':'YES' if p['segment_count'] else 'UNKNOWN','fs':p['stored_sampling_hz'],'sensor_fs':None,'sampling_consistent':'UNKNOWN' if p['sampling_consistent'] is None else 'YES' if p['sampling_consistent'] else 'NO','n':p['median_segment_samples'],'n_max':p['max_segment_samples'],'data_present':'YES','numeric':'YES' if p['signal_columns'] else 'NO','time_series':'YES' if p['timestamp_column'] else 'NO','missing_checked':'YES' if p.get('columns') and all('missing_count' in column for column in p['columns']) else 'UNKNOWN'}
    registry={x['id']:x for x in load_registry()['conditions']}
    structure=p.get('data_structure',{})
    if structure:
        c['time_series']='YES' if structure.get('time_based') and p['timestamp_column'] else 'NO' if structure.get('time_status')=='not_applicable' else 'UNKNOWN'
        c['unit']='raw' if structure.get('time_based') else 'row'
        if not structure.get('time_based'):
            c.update(fs=None,sensor_fs=None,n=p['row_count'],n_max=None)
    label=p.get('label_audit',{})
    if label.get('label_trusted'):
        c.update(label_trusted='YES',normal_rows=label['normal_rows'],abnormal_rows=label['abnormal_rows'])
    interpretation=p.get('index_interpretation')
    if not structure and interpretation and interpretation.get('status')=='validated_mapping':
        kind=interpretation['spec']['record_kind']
        if kind in ['production_records','events']: c['time_series']='NO'
        elif kind=='unknown': c['time_series']='UNKNOWN'
    if p['audit_config'].get('project_goal'): c['goal']=p['audit_config']['project_goal']
    # Propagate only reviewed, non-conflicting facts shared by every analyzed signal.
    facts=[p.get('attribute_facts',{}).get(name,{}) for name in p.get('signal_columns',[])]
    if facts:
        frequencies={f.get('sensor_acquisition_hz') for f in facts}
        if len(frequencies)==1 and None not in frequencies: c['sensor_fs']=next(iter(frequencies))
        for attr,condition in [('sensor_location','sensor_location'),('measurement_direction','sensor_direction'),('unit','units_known')]:
            if all(f.get(attr) for f in facts): c[condition]='YES'
        for attr,condition in [('anti_aliasing','anti_alias'),('synchronization','sync')]:
            values={str(f.get(attr)).casefold() for f in facts}
            if values.issubset({'yes','true','confirmed'}): c[condition]='YES'
            elif values.issubset({'no','false'}): c[condition]='NO'
    return {k:v for k,v in c.items() if k in registry and registry[k]['inputType']!='derived'}
