

// 1 CONFIG / 2 CONDITION_REGISTRY / 3 DOMAIN_REGISTRY / 4 GATE_REGISTRY /
// 5 METHOD_REGISTRY / 6 PRESET_REGISTRY: embedded KB, no file/network dependency.
function createLegacyEDSS(KB) {
  'use strict';
  const CONFIG=KB.config, CONDITION_REGISTRY=KB.conditions, DOMAIN_REGISTRY=KB.domains;
  const GATE_REGISTRY=KB.gates, METHOD_REGISTRY=KB.methods, PRESET_REGISTRY=KB.presets;
  const C=new Map(CONDITION_REGISTRY.map(c=>[c.id,c])), M=new Map(METHOD_REGISTRY.map(m=>[m.id,m]));
  const TRI=['YES','NO','UNKNOWN','NA'];
  const copy=x=>JSON.parse(JSON.stringify(x));
  const finite=x=>typeof x==='number'&&Number.isFinite(x);
  const positive=x=>finite(x)&&x>0;
  const ratio=(a,b)=>finite(a)&&positive(b)?a/b:null;
  function normalize(id,value){
    const c=C.get(id); if(!c)throw Error('존재하지 않는 조건 ID: '+id);
    if(c.inputType==='derived')return null;
    if(value===null||value===undefined||value===''||(typeof value==='string'&&!value.trim()))return c.inputType==='tri'?'UNKNOWN':null;
    if(c.inputType==='tri'){if(!TRI.includes(value))throw Error(c.name+': YES/NO/UNKNOWN/NA 필요');return value;}
    if(c.inputType==='number'){
      if(!['number','string'].includes(typeof value))throw Error(c.name+': 숫자 형식 필요');
      const v=typeof value==='number'?value:Number(value);
      if(!finite(v))throw Error(c.name+': 유효한 유한 숫자 필요');
      if(c.min!==undefined&&v<c.min)throw Error(c.name+': '+c.min+' 이상 필요');
      if(c.max!==undefined&&v>c.max)throw Error(c.name+': '+c.max+' 이하 필요');
      if(c.integer&&!Number.isInteger(v))throw Error(c.name+': 정수 필요');
      return v;
    }
    if(c.inputType==='select'&&!c.choices.some(x=>x[0]===value))throw Error(c.name+': 허용되지 않은 선택값');
    if(typeof value!=='string')throw Error(c.name+': 문자열 필요');
    if(value.length>20000)throw Error(c.name+': 입력이 너무 깁니다');return value;
  }
  function blankValues(){return Object.fromEntries(CONDITION_REGISTRY.filter(c=>c.inputType!=='derived').map(c=>[c.id,copy(c.defaultValue)]));}
  function preset(id){const p=PRESET_REGISTRY.find(p=>p.id===id);if(!p)throw Error('Preset 없음');return {schemaVersion:1,kbVersion:KB.version,presetId:id,values:{...blankValues(),...copy(p.values)},currentGate:CONFIG.defaultGate,gateEvidence:{},methodEvidence:{},noteLinks:{},revision:0};}
  function derive(values){
    const v={...values}; let fs=positive(v.fs)?v.fs:(!finite(v.fs)&&positive(v.dt)?1/v.dt:null);
    v.fs_effective=fs;
    v.sampling_consistent=finite(v.fs)&&finite(v.dt)?(positive(v.fs)&&positive(v.dt)&&Math.abs(v.fs*v.dt-1)<=.01?'YES':'NO'):(positive(fs)?'YES':'UNKNOWN');
    v.nyquist_ok=positive(fs)&&finite(v.fmax)?(positive(v.fmax)&&fs>2*v.fmax?'YES':'NO'):'UNKNOWN';
    v.band_ok=positive(v.bandwidth)&&finite(v.fmax)?(v.bandwidth>=v.fmax&&positive(v.fmax)?'YES':'NO'):'UNKNOWN';
    v.resolution_ok=positive(fs)&&positive(v.n)&&positive(v.df_target)?(fs/v.n<=v.df_target?'YES':'NO'):'UNKNOWN';
    v.spec_valid=finite(v.usl)&&finite(v.lsl)?(v.usl>v.lsl?'YES':'NO'):(finite(v.usl)||finite(v.lsl)?'YES':'UNKNOWN');
    v.positive_scale=finite(v.sd)?(v.sd>0?'YES':'NO'):'UNKNOWN';
    return v;
  }
  // 7 RULE_ENGINE. No eval, Function or dynamic source evaluation in rule data.
  function combine(op,results){
    if(op==='and')return results.some(x=>x.value==='NO')?'NO':results.some(x=>x.value==='UNKNOWN'||x.value==='NA')?'UNKNOWN':'YES';
    return results.some(x=>x.value==='YES')?'YES':results.some(x=>x.value==='UNKNOWN'||x.value==='NA')?'UNKNOWN':'NO';
  }
  function rule(r,v,resolve){
    if(!r||!r.op)throw Error('규칙 구조 오류');
    if(r.op==='const')return {value:r.value,rule:r,children:[]};
    if(r.op==='and'||r.op==='or'){
      if(!Array.isArray(r.rules)||!r.rules.length)throw Error('빈 복합 규칙');
      const children=r.rules.map(x=>rule(x,v,resolve));return {value:combine(r.op,children),rule:r,children};
    }
    if(r.op==='not'){const child=rule(r.rule,v,resolve);return {value:child.value==='YES'?'NO':child.value==='NO'?'YES':'UNKNOWN',rule:r,children:[child]};}
    if(r.op==='if'){
      const check=rule(r.when,v,resolve);
      if(check.value==='YES'||check.value==='NO'){const branch=rule(check.value==='YES'?r.then:r.else,v,resolve);return {value:branch.value,rule:r,children:[branch],condition:check};}
      const a=rule(r.then,v,resolve),b=rule(r.else,v,resolve);return {value:a.value===b.value?a.value:'UNKNOWN',rule:r,children:[check,a,b]};
    }
    if(r.op==='method'){
      if(!M.has(r.id))throw Error('존재하지 않는 방법 ID: '+r.id);
      const d=resolve(r.id);return {value:d.status==='blocked'?'NO':['ready','conditional'].includes(d.status)?'YES':'UNKNOWN',rule:r,children:[],name:M.get(r.id).name};
    }
    if(r.op==='goal')return {value:!v.goal?'UNKNOWN':r.values.includes(v.goal)?'YES':'NO',rule:r,children:[]};
    const c=C.get(r.id);if(!c)throw Error('존재하지 않는 조건 ID: '+r.id);
    let value=v[r.id];if(r.id==='fs')value=v.fs_effective;
    let result='UNKNOWN';
    if(r.op==='known') result=value===null||value===undefined||value===''||value==='UNKNOWN'?'UNKNOWN':value==='NA'?(r.allowNA?'YES':'UNKNOWN'):'YES';
    else if(value==='NA')result=r.allowNA?'YES':'UNKNOWN';
    else if(value===null||value===undefined||value===''||value==='UNKNOWN')result='UNKNOWN';
    else if(r.op==='is')result=value===r.value?'YES':'NO';
    else if(r.op==='eq')result=value===r.value?'YES':'NO';
    else if(['gt','gte','lt','lte','between'].includes(r.op)){
      if(finite(value))result=(r.op==='gt'?value>r.value:r.op==='gte'?value>=r.value:r.op==='lt'?value<r.value:r.op==='lte'?value<=r.value:value>=r.min&&value<=r.max)?'YES':'NO';
    }else throw Error('알 수 없는 연산자: '+r.op);
    return {value:result,rule:r,children:[],name:c.name,actual:value};
  }
  function leaves(result,onlyUnresolved=true){
    if(onlyUnresolved&&result.value==='YES')return [];
    if(result.rule.op==='not'&&result.value!=='YES')return leaves(result.children[0],false).map(x=>({...x,value:result.value,negated:true}));
    if(result.children.length){
      // OR: satisfied branches already return above; otherwise retain all alternatives with their rules.
      return result.children.flatMap(x=>leaves(x,onlyUnresolved));
    }
    return [result];
  }
  function evaluate(state){
    const v=derive(state.values), results=new Map(), visiting=new Set();
    function resolve(id){
      if(results.has(id))return results.get(id);
      if(visiting.has(id))throw Error('방법 의존 순환: '+id);
      const m=M.get(id);if(!m)throw Error('방법 ID 없음: '+id);visiting.add(id);
      const app=m.applicability?rule(m.applicability,v,resolve):null;
      const required=m.requiredRules.map(r=>rule(r,v,resolve)),recommended=m.recommendedRules.map(r=>rule(r,v,resolve));
      let status=app?.value==='NO'?'na':required.some(r=>r.value==='NO')?'blocked':app?.value==='UNKNOWN'||required.some(r=>r.value!=='YES')?'unknown':recommended.some(r=>r.value!=='YES')?'conditional':'ready';
      const result={id,status,required,recommended,app,unresolved:required.flatMap(r=>leaves(r)),recommendations:recommended.flatMap(r=>leaves(r)),fulfilled:required.filter(r=>r.value==='YES').length,total:required.length};
      results.set(id,result);visiting.delete(id);return result;
    }
    METHOD_REGISTRY.forEach(m=>resolve(m.id));return {values:v,results};
  }
  // 8 CALCULATORS. Undefined inputs or zero denominators remain null, never fabricated zero.
  function calculate(values){
    const v=derive(values), fs=v.fs_effective, n=v.n, t=positive(fs)&&positive(n)?n/fs:null;
    const dsp={fs,nyquist:positive(fs)?fs/2:null,recordDFT:t,span:positive(fs)&&positive(n)?(n-1)/fs:null,grid:positive(fs)&&positive(n)?fs/n:null,paddedGrid:positive(fs)&&positive(v.nfft)&&v.nfft>=n?fs/v.nfft:null,cyclesObserved:positive(t)&&positive(v.fmin)?t*v.fmin:null,samplesPerCycle:positive(fs)&&positive(v.cycle_time)?fs*v.cycle_time:null,samplingRatio:positive(fs)&&positive(v.fmax)?fs/v.fmax:null,requiredN:positive(fs)&&positive(v.df_target)?Math.ceil(fs/v.df_target):null,requiredT:positive(v.df_target)?1/v.df_target:null,rpmHz:finite(v.rpm)?v.rpm/60:null,orderHz:finite(v.rpm)&&finite(v.order)?v.rpm/60*v.order:null,stftTime:positive(fs)&&positive(v.stft_n)&&v.stft_n<=n?v.stft_n/fs:null,stftGrid:positive(fs)&&positive(v.stft_n)&&v.stft_n<=n?fs/v.stft_n:null,stftHop:positive(fs)&&positive(v.stft_n)&&finite(v.overlap)&&v.overlap<v.stft_n?(v.stft_n-v.overlap)/fs:null,harmonics:[]};
    const fundamental=positive(v.cycle_time)?1/v.cycle_time:positive(v.rpm)?v.rpm/60:null;
    if(fundamental&&positive(fs)){const count=positive(v.harmonics)?v.harmonics:5;for(let h=1;h<=Math.min(count,20);h++)dsp.harmonics.push({order:h,hz:h*fundamental,inBand:h*fundamental<fs/2});dsp.harmonicsInBand=Math.max(0,Math.ceil((fs/2)/fundamental)-1);}
    const wn=positive(v.k)&&positive(v.mass)?Math.sqrt(v.k/v.mass):null, cc=wn?2*Math.sqrt(v.k*v.mass):null,zeta=positive(cc)&&finite(v.c)?v.c/cc:null,fn=wn?wn/(2*Math.PI):null,r=positive(fn)&&finite(v.force_hz)?v.force_hz/fn:null;
    const denominator=finite(r)&&finite(zeta)?Math.sqrt((1-r*r)**2+(2*zeta*r)**2):null;
    const delta=positive(v.peak1)&&positive(v.peak2)&&v.peak1>v.peak2&&positive(v.decay_cycles)?Math.log(v.peak1/v.peak2)/v.decay_cycles:null;
    const vibration={fn,criticalDamping:cc,zeta,fd:fn&&finite(zeta)&&zeta<1?fn*Math.sqrt(1-zeta*zeta):null,frequencyRatio:r,magnification:ratio(1,denominator),forceTransmissibility:denominator?Math.sqrt(1+(2*zeta*r)**2)/denominator:null,logDecrement:delta,zetaFromDecay:delta?delta/Math.sqrt(4*Math.PI*Math.PI+delta*delta):null,modelConfirmed:v.sdof==='YES'&&v.linear==='YES'&&v.boundary==='YES'};
    let a=null,sampleError=null;
    if(v.samples){const parts=v.samples.trim().split(/[\s,;]+/);if(parts.length>10000)sampleError='최대 10000개까지 입력';else if(parts.some(x=>!Number.isFinite(Number(x))))sampleError='숫자가 아닌 값이 포함되어 있습니다';else a=parts.map(Number);}
    const mean=sampleError?null:a?.length?a.reduce((s,x)=>s+x,0)/a.length:v.mean;
    const sd=sampleError?null:a?.length>1?Math.sqrt(a.reduce((s,x)=>s+(x-mean)**2,0)/(a.length-1)):a?.length===1?null:v.sd;
    const count=sampleError?null:a?.length||v.effective_n;
    const quantile=(arr,p)=>{const q=[...arr].sort((x,y)=>x-y),pos=(q.length-1)*p,i=Math.floor(pos);return q[i]+(q[Math.ceil(pos)]-q[i])*(pos-i);};
    const stats={n:count,mean,sd,cv:finite(mean)&&mean!==0&&finite(sd)?sd/Math.abs(mean):null,iqr:a?.length?quantile(a,.75)-quantile(a,.25):null,z:finite(v.z_value)&&finite(mean)&&positive(sd)?(v.z_value-mean)/sd:null,normalFraction:ratio(v.normal_rows,v.rows),abnormalFraction:ratio(v.abnormal_rows,v.rows),imbalance:ratio(v.normal_rows,v.abnormal_rows),effectiveN_AR1:positive(count)&&finite(v.rho1)?count*(1-v.rho1)/(1+v.rho1):null,meanCI95:v.independent==='YES'&&v.normality==='YES'&&finite(mean)&&positive(sd)&&count>=2?[mean-1.96*sd/Math.sqrt(count),mean+1.96*sd/Math.sqrt(count)]:null,effectD:null,sampleError};
    if(finite(mean)&&finite(v.mean2)&&positive(sd)&&positive(v.sd2)&&count>=2&&v.n2>=2){const pooled=Math.sqrt(((count-1)*sd*sd+(v.n2-1)*v.sd2*v.sd2)/(count+v.n2-2));stats.effectD=ratio(mean-v.mean2,pooled);}
    const spec=values.specs==='YES'&&v.spec_valid==='YES'&&(finite(v.usl)||finite(v.lsl));
    const capability=(s,two)=>!spec||!positive(s)||!finite(mean)?null:two?(finite(v.usl)&&finite(v.lsl)?(v.usl-v.lsl)/(6*s):null):Math.min(...[finite(v.usl)?(v.usl-mean)/(3*s):null,finite(v.lsl)?(mean-v.lsl)/(3*s):null].filter(finite));
    const canCp=v.stable==='YES'&&v.normality==='YES'&&v.ms_quality==='YES'&&v.independent==='YES';
    const mrSigma=positive(v.mrbar)?v.mrbar/1.128:null;
    const ewSigma=positive(sd)&&positive(v.lambda)&&v.lambda<=1&&positive(v.ewma_t)?sd*Math.sqrt(v.lambda/(2-v.lambda)*(1-(1-v.lambda)**(2*v.ewma_t))):null;
    const controlOK=v.phase1==='YES'&&v.regime_known==='YES'&&v.independent==='YES';
    const sqc={Cp:canCp?capability(v.within_sd,true):null,Cpk:canCp?capability(v.within_sd,false):null,Pp:capability(sd,true),Ppk:capability(sd,false),withinSD:mrSigma,I_LCL:controlOK&&finite(mean)&&mrSigma?mean-3*mrSigma:null,I_UCL:controlOK&&finite(mean)&&mrSigma?mean+3*mrSigma:null,MR_UCL:controlOK&&positive(v.mrbar)?3.267*v.mrbar:null,EWMA_LCL:controlOK&&finite(mean)&&ewSigma&&positive(v.limit_l)?mean-v.limit_l*ewSigma:null,EWMA_UCL:controlOK&&finite(mean)&&ewSigma&&positive(v.limit_l)?mean+v.limit_l*ewSigma:null,DPMO:finite(v.defects)&&positive(v.opportunities)&&v.defects<=v.opportunities?v.defects/v.opportunities*1e6:null};
    const counts=['tp','fp','tn','fn','abstain_pos','abstain_neg'].map(k=>v[k]);
    const [tp,fp,tn,fn0,ap,an]=counts, matrix=[tp,fp,tn,fn0].every(finite), all=counts.every(finite),evalN=matrix?tp+fp+tn+fn0:null,total=all?evalN+ap+an:null;
    const performance={precision:matrix?ratio(tp,tp+fp):null,recall:matrix?ratio(tp,tp+fn0):null,F1:matrix?ratio(2*tp,2*tp+fp+fn0):null,specificity:matrix?ratio(tn,tn+fp):null,FPR:matrix?ratio(fp,tn+fp):null,FNR:matrix?ratio(fn0,tp+fn0):null,accuracy:matrix?ratio(tp+tn,evalN):null,coverage:all?ratio(evalN,total):null,positiveCoverage:all?ratio(tp+fn0,tp+fn0+ap):null,confirmedYield:all?ratio(tp,tp+fn0+ap):null,recallBounds:all&&tp+fn0+ap>0?[tp/(tp+fn0+ap),(tp+ap)/(tp+fn0+ap)]:null,cycleCoverage:finite(v.cycle_covered)&&finite(v.coverage_total)&&v.cycle_covered<=v.coverage_total?ratio(v.cycle_covered,v.coverage_total):null,evaluable:evalN,total};
    return {dsp,vibration,stats,sqc,performance};
  }
  // 9 PRIORITY_ENGINE. Applicability, feasible dependency paths and actual completion are separate.
  function dependencies(m,evaluation,state){
    const chosen=[...m.dependencies];
    for(const alternatives of m.dependencyAlternatives||[]){
      const ranked=[...alternatives].sort((a,b)=>{
        const rank=id=>{const status=evaluation.results.get(id).status,done=state.methodEvidence[id]?.revision===state.revision&&state.methodEvidence[id]?.completed!==false&&!!state.methodEvidence[id]?.text?.trim();return (done?0:10)+(['ready','conditional'].includes(status)?0:status==='unknown'?2:4);};
        return rank(a)-rank(b);
      });if(ranked.length)chosen.push(ranked[0]);
    }
    return [...new Set(chosen)];
  }
  function priorities(state,evaluation){
    const goal=state.values.goal,done=id=>state.methodEvidence[id]?.revision===state.revision&&state.methodEvidence[id]?.completed!==false&&!!state.methodEvidence[id]?.text?.trim();
    const order=[],seen=new Set(),visiting=new Set(),pathReady=new Map();
    function visit(id){if(seen.has(id))return;if(visiting.has(id))throw Error('실행 의존 순환 '+id);visiting.add(id);dependencies(M.get(id),evaluation,state).forEach(visit);visiting.delete(id);seen.add(id);order.push(id);}
    METHOD_REGISTRY.forEach(m=>visit(m.id));
    for(const id of order)pathReady.set(id,['ready','conditional'].includes(evaluation.results.get(id).status)&&dependencies(M.get(id),evaluation,state).every(dep=>pathReady.get(dep)));
    const ranks=new Map(order.map((id,i)=>[id,i]));
    return METHOD_REGISTRY.map(m=>{
      const r=evaluation.results.get(m.id),related=m.priorityRules.goals.includes(goal),ready=['ready','conditional'].includes(r.status),deps=dependencies(m,evaluation,state);
      const waiting=deps.filter(id=>!done(id)),dependencyBlocked=deps.filter(id=>!pathReady.get(id));
      let base=m.priorityRules.base;if(related&&base>1)base--;
      const priority=!pathReady.get(m.id)?'Deferred':'P'+base;
      const stage=m.gate===state.currentGate?'현재 Gate':Number(m.gate.slice(1))<Number(state.currentGate.slice(1))?'선행 Gate':'후속 Gate';
      const reason=!ready?(r.status==='na'?'현재 목적에 해당 없음':r.status==='blocked'?'필수 조건 미충족':'필수 정보 미확인'):dependencyBlocked.length?'선행 방법의 조건·정보부터 해결: '+dependencyBlocked.join(', '):`${related?'목적 직접 관련 · ':''}${stage} · 비용 ${m.priorityRules.cost} · ${waiting.length?'선행 완료 기록 필요: '+waiting.join(', '):'선행 완료 기록 충족'}`;
      return {id:m.id,priority,base,ready,pathReady:pathReady.get(m.id),related,dependencies:deps,dependencyBlocked,waiting,done:done(m.id),stale:!!state.methodEvidence[m.id]&&state.methodEvidence[m.id].revision!==state.revision,reviewOnly:state.methodEvidence[m.id]?.revision===state.revision&&state.methodEvidence[m.id]?.completed===false,reason,rank:ranks.get(m.id),stage};
    }).sort((a,b)=>(a.pathReady?0:1)-(b.pathReady?0:1)||a.base-b.base||(a.waiting.length?1:0)-(b.waiting.length?1:0)||(a.stage==='현재 Gate'?0:1)-(b.stage==='현재 Gate'?0:1)||a.rank-b.rank);
  }
  function pipeline(state,evaluation){
    const p=priorities(state,evaluation),by=new Map(p.map(x=>[x.id,x])),out=[],seen=new Set();
    function add(id){if(seen.has(id))return;seen.add(id);const x=by.get(id);if(!x.pathReady)return;x.dependencies.forEach(add);out.push(x);}
    p.filter(x=>x.pathReady).forEach(x=>add(x.id));return out;
  }
  function gaps(state,evaluation){
    const map=new Map();
    for(const m of METHOD_REGISTRY){const r=evaluation.results.get(m.id);if(r.status==='na')continue;const weight=m.priorityRules.goals.includes(state.values.goal)?4:m.priorityRules.base<=1?3:1;
      for(const [group,items] of [['required',r.unresolved],['recommended',r.recommendations]])for(const leaf of items){
        const id=leaf.rule.id;if(!C.has(id))continue;
        const k=id,old=map.get(k)||{id,methods:new Set(),required:new Set(),score:0,value:leaf.actual,status:leaf.value};
        if(!old.methods.has(m.id)){old.score+=group==='required'?weight:weight*.25;old.methods.add(m.id);}if(group==='required')old.required.add(m.id);map.set(k,old);
      }
    }
    return [...map.values()].map(x=>({...x,methods:[...x.methods],required:[...x.required]})).sort((a,b)=>b.score-a.score);
  }

  function diagnostics(values){
    const v=derive(values),a=[];const warn=t=>a.push(t);
    if([v.rows,v.normal_rows,v.abnormal_rows].every(finite)&&v.normal_rows+v.abnormal_rows!==v.rows)warn('정상+이상 행 수가 전체 행 수와 다릅니다. 다른 클래스·제외행 또는 분모 정의를 확인하세요.');
    if(v.sampling_consistent==='NO')warn('저장 fs와 dt가 일치하지 않거나 0입니다. 대역 관련 방법은 현재 입력에서 제한됩니다.');
    if(positive(v.n_min)&&positive(v.n_max)&&v.n_min>v.n_max)warn('최소 연속 샘플 수가 최대값보다 큽니다.');
    if(positive(v.n)&&positive(v.n_max)&&v.n>v.n_max)warn('대표 연속 샘플 수가 최대값보다 큽니다.');
    if(positive(v.n)&&positive(v.n_min)&&v.n<v.n_min)warn('대표 연속 샘플 수가 최소값보다 작습니다.');
    if(v.independent==='YES'&&v.autocorrelation==='YES')warn('독립성과 자기상관을 모두 충족으로 입력했습니다. 분석 단위가 같은지 확인하고 시간·블록 검증을 선택하세요.');
    if(v.spec_valid==='NO')warn('USL은 LSL보다 커야 합니다. 공정능력 계산을 보류합니다.');
    if(finite(v.cycle_covered)&&finite(v.coverage_total)&&v.cycle_covered>v.coverage_total)warn('Full Cycle 포함 고유 행이 전체 Coverage 분모보다 큽니다.');
    if(finite(v.defects)&&finite(v.opportunities)&&v.defects>v.opportunities)warn('결함 수가 정의한 총 기회 수보다 큽니다. 결함·불량품·기회 단위를 확인하세요.');
    if(positive(v.stft_n)&&positive(v.n)&&v.stft_n>v.n)warn('STFT 창이 대표 연속 기록보다 깁니다. 창을 줄이거나 더 긴 연속 기록이 필요합니다.');
    if(positive(v.stft_n)&&finite(v.overlap)&&v.overlap>=v.stft_n)warn('STFT 중첩 샘플은 창 길이보다 작아야 합니다.');
    if(positive(v.nfft)&&positive(v.n)&&v.nfft<v.n)warn('NFFT가 N보다 작습니다. Zero-padding 격자 계산을 보류합니다.');
    if(finite(v.peak1)&&finite(v.peak2)&&v.peak1<=v.peak2)warn('자유감쇠 진폭은 같은 방향 피크에서 첫 값이 뒤 값보다 커야 합니다.');
    return a;
  }
  // 11 EXPORT_IMPORT. Explicit copy/paste only; no vault or browser persistent writes.
  function exportJSON(state){return JSON.stringify(state,null,2);}
  function importJSON(text){
    if(text.length>8000000)throw Error('JSON 크기 제한 1 MB');const x=JSON.parse(text);
    if(x.schemaVersion!==1||!x.values||typeof x.values!=='object'||Array.isArray(x.values))throw Error('schemaVersion:1 및 values 객체 필요');
    if(x.kbVersion&&x.kbVersion!==KB.version&&!CONFIG.compatibleVersions?.includes(x.kbVersion))throw Error('KB 버전 불일치: '+x.kbVersion);
    const s=preset('blank');s.presetId=PRESET_REGISTRY.some(p=>p.id===x.presetId)?x.presetId:'imported';
    for(const [id,v]of Object.entries(x.values)){if(id==='__proto__'||!C.has(id))throw Error('알 수 없는 조건: '+id);if(C.get(id).inputType==='derived')throw Error('계산 조건 직접 입력 금지: '+id);s.values[id]=normalize(id,v);}
    if(x.currentGate){if(!GATE_REGISTRY.some(g=>g.id===x.currentGate))throw Error('Gate ID 오류');s.currentGate=x.currentGate;}
    s.revision=Number.isInteger(x.revision)&&x.revision>=0?x.revision:0;
    for(const [key,registry]of [['gateEvidence',new Set(GATE_REGISTRY.map(g=>g.id))],['methodEvidence',new Set(M.keys())]]){
      if(x[key]){if(typeof x[key]!=='object'||Array.isArray(x[key]))throw Error('기록 형식 오류');for(const [id,a]of Object.entries(x[key])){if(!registry.has(id)||!a||typeof a.text!=='string'||a.text.length>20000||!Number.isInteger(a.revision))throw Error('완료 기록 오류: '+id);s[key][id]={text:a.text,revision:a.revision};if(a.completed!==undefined){if(typeof a.completed!=='boolean')throw Error('완료 상태 형식 오류');s[key][id].completed=a.completed;}if(a.structured){s[key][id].structured=validateRecordPayload(KB,(key==='gateEvidence'?'gate:':'method:')+id,a.structured);if(a.completed!==(a.structured.answers.progress==='performed'))throw Error('선택한 수행 상태와 완료 플래그가 다릅니다.');}if(a.origin){if(typeof a.origin!=='string'||!['legacy_text','structured_selection'].includes(a.origin))throw Error('기록 출처 형식 오류');s[key][id].origin=a.origin;}}}
    }
    if(x.noteLinks){for(const [id,path]of Object.entries(x.noteLinks)){if(!M.has(id)||typeof path!=='string'||path.length>500)throw Error('노트 링크 오류');s.noteLinks[id]=path;}}
    if(x.guide){
      const g=x.guide,Q=KB.guideRegistry?.questions||[],T=KB.guideRegistry?.tasks||[],qid=new Set(Q.map(q=>q.id)),tid=new Set(T.map(t=>t.id));
      if(g.schemaVersion!==1||typeof g.active!=='boolean'||![...qid,'welcome','route','work','validation','decision'].includes(g.cursor)||!Array.isArray(g.reviewed)||g.reviewed.some(id=>!qid.has(id)))throw Error('안내 진행 형식 오류');
      if(!g.answers||typeof g.answers!=='object'||Array.isArray(g.answers)||!g.taskRecords||typeof g.taskRecords!=='object'||Array.isArray(g.taskRecords))throw Error('안내 답변 형식 오류');
      for(const [id,a]of Object.entries(g.answers)){const q=Q.find(q=>q.id===id);if(!q)throw Error('안내 질문 ID 오류');if(q.type==='tri'&&!['YES','NO','UNKNOWN'].includes(a)||q.type==='choices'&&!q.options.some(o=>o.value===a)||q.type==='number'&&a!=='UNKNOWN'&&!(finite(a)&&a>0))throw Error('안내 답변 오류');}
      for(const [id,r]of Object.entries(g.taskRecords))if(!tid.has(id)||!r||typeof r.text!=='string'||r.text.length>20000||!Number.isInteger(r.revision)||r.revision<0||!['done','deferred','excluded'].includes(r.outcome)||r.signature!==undefined&&typeof r.signature!=='string')throw Error('안내 결과 기록 오류');
      for(const k of ['validationText','decisionText'])if(typeof g[k]!=='string'||g[k].length>20000)throw Error('안내 검증/조치 기록 오류');
      for(const [id,r]of Object.entries(g.taskRecords))if(r.structured){validateRecordPayload(KB,'task:'+id,r.structured);if(r.structured.answers.outcome!==r.outcome)throw Error('선택형 작업 상태와 기록 상태가 다릅니다.');}
      for(const [prop,key]of [['validationRecord','validation'],['decisionRecord','decision']])if(g[prop]){if(!Number.isInteger(g[prop].revision)||g[prop].revision<0)throw Error('선택형 기록 revision 오류');validateRecordPayload(KB,key,g[prop].data);}
      s.guide=copy(g);
    }
    if(x.recordForms){if(typeof x.recordForms!=='object'||Array.isArray(x.recordForms)||Object.keys(x.recordForms).length>200)throw Error('선택형 초안 형식 오류');s.recordForms={};for(const [key,data]of Object.entries(x.recordForms))s.recordForms[key]=validateRecordPayload(KB,key,data);}
    return s;
  }
  const mdEscape=x=>String(x??'미확인').replace(/[|]/g,' / ').replace(/[\r\n]+/g,' ');
  function exportMarkdown(state){
    const e=evaluate(state),p=pipeline(state,e),g=gaps(state,e),cal=calculate(state.values),v=state.values,stamp=new Date().toISOString();
    const lines=['# '+mdEscape(v.project_name||'제조데이터 분석 계획'),'',`생성: ${stamp} · EDSS ${KB.version} · 수동 복사본`,'','## 프로젝트 개요',`- 대상: ${mdEscape(v.asset)}`,`- 목적: ${mdEscape(v.goal)} / 단위: ${mdEscape(v.unit)}`,`- 목표 지표: ${mdEscape(v.target_metric)}`,'','## 데이터 구조 및 품질',`- 전체/정상/이상 행: ${mdEscape(v.rows)} / ${mdEscape(v.normal_rows)} / ${mdEscape(v.abnormal_rows)}`,`- 독립 설비/고장 사건: ${mdEscape(v.assets)} / ${mdEscape(v.events)}`,`- 저장 fs: ${mdEscape(e.values.fs_effective)} Hz · 원 센서 fs: ${mdEscape(v.sensor_fs)}`,`- Gap: ${v.gaps} · Segment: ${v.segmented} · 라벨 신뢰: ${v.label_trusted}`,'','## 확보된 물리 정보'];
    for(const id of ['equipment_known','process_known','sensor_location','sensor_direction','units_known','raw_waveform','aggregate_known','sync','anti_alias','mass_model','stiffness','boundary'])lines.push(`- ${C.get(id).name}: ${v[id]}`);
    lines.push('','## 분석 가능성 평가','| 방법 | Gate | 판정 | 해석 상한 |','|---|---|---|---|');
    for(const m of METHOD_REGISTRY)lines.push(`| ${m.id} ${mdEscape(m.name)} | ${m.gate} | ${CONFIG.statusLabels[e.results.get(m.id).status]} | L${m.interpretationLevel.ceiling} |`);
    lines.push('','## 추천 분석 순서','선행 의존 관계를 보존한 순서. 적용 가능은 수행 완료가 아니다.');
    p.forEach((x,i)=>lines.push(`${i+1}. [${x.priority}] ${x.id} ${M.get(x.id).name} — ${x.done?'완료 기록 있음':x.waiting.length?'선행 확인: '+x.waiting.join(', '):'착수 가능'}`));
    lines.push('','## 핵심 가설','- 관측 사실 → 통계적 관계 → 물리 후보 → 원인 검증 → 개입 효과 순으로 증거를 기록.','- KAMP에서는 AI2 반복구조를 실제 Press Cycle로 확정하지 않고, 부하·운전조건을 관계 이탈의 교란 후보로 검토.','','## 추가 필요 데이터');
    g.forEach(x=>lines.push(`- ${C.get(x.id).name}: ${x.status==='NO'?'현재 미충족':'미확인/해당없음 재검토'} · 영향 ${x.methods.length}개 방법 · ${C.get(x.id).criteria}`));
    lines.push('','## 분석 제한사항','- 방법 적용성만 판단하며 CSV 자동 분석·모델 학습·고장 자동 확정·설비 제어는 수행하지 않음.','- Test 미확보 시 개발 결과로 한정. Calibration과 Test를 분리.','- 미평가를 정상 또는 FN으로 자동 치환하지 않음.','- L3 물리 후보, L4 원인 검증, L5 개입 효과는 별도 증거 필요.','','## 검증 계획','- 원본/전처리 해시·키·단위 일치 확인.','- 날짜·설비·사건·중첩 window 의존성을 반영한 분할.','- Train fit → Validation 선택 → Calibration threshold → Test 고정 평가.','- Coverage·조건부 검출률·전체 양성 확인 수율·사건 지연·조건별 오경보·블록/사건 CI 병기.',`- 현재 입력 계산: 전체 Coverage ${cal.performance.coverage??'미확인'} / 조건부 Recall ${cal.performance.recall??'미확인'} / Full Cycle Coverage ${cal.performance.cycleCoverage??'미확인'}`,'','## 엔지니어링 조치');
    KB.engineeringRoutes.forEach(r=>lines.push(`- ${r.state}: ${r.action}`));
    lines.push('','## 최종 산출물','- 품질/관측범위 감사·Baseline·방법별 결과·실패/미평가 영역·조치 및 재검증 기록.','','## 진행 체크리스트');
    GATE_REGISTRY.forEach(a=>{const ev=state.gateEvidence[a.id],done=ev?.revision===state.revision&&ev?.completed!==false&&!!ev.text.trim();lines.push(`- [${done?'x':' '}] ${a.id} ${a.name}: ${a.output}${ev?' — '+mdEscape(ev.text)+(done?'':' (입력 변경 후 재확인 필요)'):''}`);});
    return lines.join('\n');
  }
  // Registry validation is also run for user-maintained additions.
  function validate(){
    if(C.size!==CONDITION_REGISTRY.length||M.size!==METHOD_REGISTRY.length)throw Error('중복 ID');
    const sourceIDs=new Set(KB.references.map(r=>r.id)),domainIDs=new Set(DOMAIN_REGISTRY.map(d=>d.id)),gateIDs=new Set(GATE_REGISTRY.map(g=>g.id)),groupIDs=new Set(KB.groups.map(g=>g.id));
    for(const c of CONDITION_REGISTRY){if(c.domain!=='derived'&&!groupIDs.has(c.domain))throw Error('입력 그룹 ID 오류 '+c.id);for(const r of c.source)if(!sourceIDs.has(r))throw Error('조건 근거 ID 오류 '+r);}
    for(const m of METHOD_REGISTRY){if(!domainIDs.has(m.domain)||!gateIDs.has(m.gate))throw Error('분야/Gate ID 오류 '+m.id);for(const r of m.references)if(!sourceIDs.has(r))throw Error('방법 근거 ID 오류 '+r);if(!Number.isInteger(m.interpretationLevel.ceiling)||m.interpretationLevel.ceiling<0||m.interpretationLevel.ceiling>5)throw Error('해석 수준 오류 '+m.id);}
    function check(r){if(!r)return;if(['and','or'].includes(r.op))r.rules.forEach(check);else if(r.op==='not')check(r.rule);else if(r.op==='if')[r.when,r.then,r.else].forEach(check);else if(r.op==='method'){if(!M.has(r.id))throw Error('방법 ID 오류 '+r.id);}else if(['goal','const'].includes(r.op)){}else{if(!C.has(r.id))throw Error('조건 ID 오류 '+r.id);if(r.op==='is'&&C.get(r.id).inputType==='number')throw Error('숫자 조건에 tri 비교 '+r.id);}}
    METHOD_REGISTRY.forEach(m=>{[...m.requiredRules,...m.recommendedRules,m.applicability].forEach(check);[...m.dependencies,...(m.dependencyAlternatives||[]).flat()].forEach(id=>{if(!M.has(id))throw Error('선행 ID 오류 '+id);});m.alternatives.forEach(id=>{if(!M.has(id))throw Error('대안 ID 오류 '+id);});});
    GATE_REGISTRY.forEach(g=>g.checks.forEach(check));
    PRESET_REGISTRY.forEach(p=>Object.entries(p.values).forEach(([id,v])=>normalize(id,v)));
    if(KB.guideRegistry){const qids=new Set(),tids=new Set();for(const q of KB.guideRegistry.questions){if(qids.has(q.id)||q.condition&&!C.has(q.condition))throw Error('안내 질문 Registry 오류');qids.add(q.id);}for(const t of KB.guideRegistry.tasks){if(tids.has(t.id)||t.methods.some(id=>!M.has(id)))throw Error('안내 작업 Registry 오류');tids.add(t.id);}}
    if(KB.recordRegistry){const keys=[...KB.guideRegistry.tasks.map(t=>'task:'+t.id),'validation','decision','gate:G00','method:D01'];for(const key of keys){const fields=structuredRecordSchema(KB,key),ids=new Set(fields.map(f=>f.id));if(ids.size!==fields.length)throw Error('선택형 항목 ID 중복 '+key);for(const f of fields){if(!['select','multi','number'].includes(f.type)||f.when&&!ids.has(f.when.id))throw Error('선택형 항목 정의 오류');if(f.options&&new Set(f.options.map(o=>o.value)).size!==f.options.length)throw Error('선택값 중복');}}}
    priorities(preset('blank'),evaluate(preset('blank')));return true;
  }
  // 12 TEST_CASES: built-in minimal self-check, full acceptance suite accompanies report.
  function selfTest(){
    const cases=[];function test(name,fn){try{fn();cases.push({name,pass:true});}catch(e){cases.push({name,pass:false,error:e.message});}}
    const assert=(x,m)=>{if(!x)throw Error(m||'assertion failed');};
    test('Registry 고유성·참조·순환',()=>assert(validate()));
    test('빈 숫자를 0으로 처리하지 않음',()=>assert(normalize('fs','')===null));
    test('음수 입력 거부',()=>{let failed=false;try{normalize('fs',-1);}catch{failed=true;}assert(failed);});
    test('필수조건은 권장조건으로 상쇄 불가',()=>{const s=preset('rotating');s.values.fs=1;s.values.dt=1;assert(evaluate(s).results.get('S06').status==='blocked');});
    test('JSON roundtrip',()=>{const s=preset('kamp');assert(importJSON(exportJSON(s)).values.rows===20599);});
    test('0분모는 미확인',()=>{assert(calculate({tp:0,fp:0,tn:0,fn:0,abstain_pos:0,abstain_neg:0}).performance.precision===null);});
    test('단측 규격 Cp 비계산',()=>{const s=preset('quality');s.values.lsl=null;const a=calculate(s.values);assert(a.sqc.Cp===null&&a.sqc.Cpk!==null);});
    return cases;
  }
  return {KB,CONFIG,C,M,TRI,copy,finite,normalize,blankValues,preset,derive,rule,evaluate,calculate,priorities,pipeline,dependencies,gaps,diagnostics,exportJSON,importJSON,exportMarkdown,validate,selfTest};
}


// Five-level condition resolution. Project values remain the V1-compatible default layer.
function createScopeSystem(base){
 const copy=base.copy,levels=['project','dataset','signal','unit','method'];
 const unitKinds=['raw','row','window','cycle','segment','event','lot','asset','residual'];
 function key(s){const a=s.scopes.active;return [a.dataset,a.signal,a.unit].join('/');}
 function ensure(s){
  if(!s.scopes)s.scopes={schemaVersion:1,active:{dataset:'data0',signal:'signal0',unit:'unit0'},datasets:{data0:{id:'data0',name:'현재 자료',version:'미지정',values:{}}},signals:{signal0:{id:'signal0',dataset:'data0',name:'현재 신호',values:{}}},units:{unit0:{id:'unit0',signal:'signal0',name:'현재 분석 단위',kind:null,values:{}}},methods:{},guides:{},drafts:{}};
  s.scopes.evidence??={};s.analysisResults??={};s.evidenceRegistry??={};s.changeLog??=[];return s.scopes;
 }
 function resolve(s,methodId=null,context=null){
  const g=ensure(s),a=context||g.active,d=g.datasets[a.dataset],sig=g.signals[a.signal],u=g.units[a.unit];if(!d||!sig||!u||sig.dataset!==d.id||u.signal!==sig.id)throw Error('Dataset·Signal·Unit 계층이 맞지 않습니다.');
  const values={...s.values},provenance=Object.fromEntries(Object.keys(values).map(id=>[id,{level:'project',id:'project'}]));
  const layers=[['dataset',d],['signal',sig],['unit',u],['method',{id:methodId,values:(g.methods[a.unit]||{})[methodId]||{}}]];
  for(const [level,node]of layers){if(level==='unit'&&node.kind){values.unit=node.kind;provenance.unit={level:'unit',id:node.id};}for(const[id,value]of Object.entries(node.values||{})){values[id]=value;provenance[id]={level,id:node.id};}}
  return {values,provenance,context:{...a},contextKey:[a.dataset,a.signal,a.unit].join('/'),dataVersion:d.version};
 }
 function log(s,event){s.changeLog.push({sequence:s.changeLog.length+1,at:new Date().toISOString(),...event});if(s.changeLog.length>10000)throw Error('변경 기록이 10000개를 넘었습니다. 새 프로젝트로 분리하세요.');}
 function set(s,id,value,{level='project',methodId=null,reason='입력 정정'}={}){
  if(!levels.includes(level))throw Error('조건 계층 오류');if(!base.C.has(id)||base.C.get(id).inputType==='derived')throw Error('등록된 편집 조건만 변경할 수 있습니다.');
  const g=ensure(s),a=g.active,n=base.normalize(id,value);let target;
  if(level==='project')target=s.values;else if(level==='method'){if(!base.M.has(methodId))throw Error('Method Level에는 방법 ID가 필요합니다.');g.methods[a.unit]??={};g.methods[a.unit][methodId]??={};target=g.methods[a.unit][methodId];}
  else target=g[level==='dataset'?'datasets':level==='signal'?'signals':'units'][a[level]].values;
  const inheritedBefore=!Object.hasOwn(target,id),old=target[id]??null;if(inheritedBefore||old!==n){target[id]=n;if(level==='unit'&&id==='unit')g.units[a.unit].kind=n;s.revision++;log(s,{kind:'condition',context:copy(a),level,methodId,id,before:old,after:n,inheritedBefore,reason});}return s;
 }
 function inherit(s,id,level,methodId){const g=ensure(s),a=g.active;const t=level==='method'?g.methods[a.unit]?.[methodId]:g[level==='dataset'?'datasets':level==='signal'?'signals':'units'][a[level]]?.values;if(!t||!Object.hasOwn(t,id))return s;const old=t[id];delete t[id];if(level==='unit'&&id==='unit')g.units[a.unit].kind=null;s.revision++;log(s,{kind:'inherit',context:copy(a),level,methodId,id,before:old,after:'상위 계층 상속'});return s;}
 function activate(s,next){
  const g=ensure(s);resolve(s,null,next);const old=key(s);if(s.guide)g.guides[old]=copy(s.guide);g.drafts[old]=copy(s.recordForms||{});g.evidence[old]={methodEvidence:copy(s.methodEvidence||{}),gateEvidence:copy(s.gateEvidence||{})};const wasActive=s.guide?.active;
  g.active=copy(next);const k=key(s);s.guide=copy(g.guides[k]||{schemaVersion:1,active:!!wasActive,cursor:wasActive?'goal':'welcome',answers:{},reviewed:[],taskRecords:{},validationText:'',decisionText:''});s.recordForms=copy(g.drafts[k]||{});s.methodEvidence=copy(g.evidence[k]?.methodEvidence||{});s.gateEvidence=copy(g.evidence[k]?.gateEvidence||{});log(s,{kind:'context',before:old,after:k});return s;
 }
 function create(s,level,name='',kind='segment'){
  const g=ensure(s),a=g.active;if(!['dataset','signal','unit'].includes(level))throw Error('생성 계층 오류');if(level==='unit'&&!unitKinds.includes(kind))throw Error('분석 단위 종류 오류');
  const collection=g[level==='dataset'?'datasets':level==='signal'?'signals':'units'];let n=Object.keys(collection).length,id=level+n;while(collection[id])id=level+(++n);
  const values={};if(level==='dataset')for(const c of base.KB.conditions){if(c.inputType!=='derived'&&!['project_name','asset','goal','target_metric','objective'].includes(c.id))values[c.id]=base.blankValues()[c.id];}if(level==='dataset')Object.assign(values,{fs:null,dt:null,n:null,n_min:null,n_max:null,labels:'UNKNOWN',label_trusted:'UNKNOWN',test_set:'UNKNOWN',independent:'UNKNOWN',autocorrelation:'UNKNOWN',stationary:'UNKNOWN'});
  if(level==='signal')Object.assign(values,{raw_waveform:'UNKNOWN',aggregate_known:'UNKNOWN',sensor_location:'UNKNOWN',sensor_direction:'UNKNOWN',units_known:'UNKNOWN',bandwidth:null});
  if(level==='unit')Object.assign(values,{rows:null,normal_rows:null,abnormal_rows:null,tp:null,fp:null,tn:null,fn:null,abstain_pos:null,abstain_neg:null,cycle_covered:null,coverage_total:null,labels:'UNKNOWN',label_trusted:'UNKNOWN',n:null,independent:'UNKNOWN',autocorrelation:'UNKNOWN',stationary:'UNKNOWN',stable:'UNKNOWN',phase1:'UNKNOWN',features_ready:'UNKNOWN',...(kind==='raw'?{}:{fs:null,dt:null,raw_waveform:'NO'})});
  collection[id]={id,name:name||({dataset:'자료 ',signal:'신호 ',unit:'분석 단위 '}[level]+n),values,...(level==='dataset'?{version:'미지정'}:level==='signal'?{dataset:a.dataset}:{signal:a.signal,kind})};log(s,{kind:'create_context',level,id});return id;
 }
 function validate(s){
  const g=ensure(s);if(g.schemaVersion!==1)throw Error('조건 계층 버전 오류');
  for(const type of ['datasets','signals','units']){if(!g[type]||Object.keys(g[type]).length>1000)throw Error('조건 계층 항목 수 오류');for(const[id,n]of Object.entries(g[type])){if(['__proto__','constructor','prototype'].includes(id)||!/^[A-Za-z0-9_-]{1,80}$/.test(id)||n.id!==id||typeof n.name!=='string'||n.name.length>200)throw Error('조건 계층 ID·이름 오류');if(type==='signals'&&!g.datasets[n.dataset]||type==='units'&&(!g.signals[n.signal]||n.kind!==null&&!unitKinds.includes(n.kind)))throw Error('조건 계층 참조 오류');if(type==='datasets'&&(typeof n.version!=='string'||n.version.length>500))throw Error('Dataset 버전 형식 오류');for(const[c,v]of Object.entries(n.values||{})){if(base.C.get(c)?.inputType==='derived')throw Error('계층에 파생 조건 직접 저장 금지');base.normalize(c,v);}}}
  for(const[unit,methods]of Object.entries(g.methods||{})){if(!g.units[unit])throw Error('방법 계층의 Unit 없음');for(const[id,vals]of Object.entries(methods)){if(!base.M.has(id))throw Error('방법 계층 ID 없음');for(const[c,v]of Object.entries(vals)){if(base.C.get(c)?.inputType==='derived')throw Error('파생 조건 직접 입력 금지');base.normalize(c,v);}}}
  resolve(s);return true;
 }
 return {ensure,resolve,set,inherit,activate,create,validate,key,log,levels,unitKinds};
}


function methodFrequency(m,v){
 const pos=x=>typeof x==='number'&&Number.isFinite(x)&&x>0,finite=x=>typeof x==='number'&&Number.isFinite(x);
 const model=m.frequencyModel;if(!model)return {model:null,hz:null,components:{},expression:'주파수 조건을 쓰지 않는 방법',geometry:'YES',inputs:[]};
 const variable=v.speed_variable==='YES',rpm=variable?(pos(v.rpm_max)?v.rpm_max:null):(pos(v.rpm_max)?Math.max(v.rpm_max,pos(v.rpm)?v.rpm:0):v.rpm),fr=pos(rpm)?rpm/60:null;
 let hz=null,geometry='YES',components={},expression='';const configured=v.fmax;
 if(model==='requested'){if(finite(configured)&&configured<=0)geometry='NO';hz=pos(configured)?configured:null;expression='이 방법에 지정된 fmax';}
 if(model==='modal'){hz=pos(v.fn_expected)?v.fn_expected+(finite(v.mode_margin)?v.mode_margin:0):pos(configured)?configured:null;expression='관심 고유진동수 + 지정 대역 여유 (없으면 이 방법 fmax)';}
 if(['one_x','two_x','order','harmonic'].includes(model)){
  const order=model==='one_x'?1:model==='two_x'?2:model==='order'?(v.order===null||v.order===undefined?1:v.order):(pos(v.harmonics)?v.harmonics:null);
  hz=pos(fr)&&pos(order)?fr*order:null;components={oneX:fr,order};expression=(variable?'최대 관측 RPM':'RPM')+'/60 × '+(order??'차수 미확인');if(finite(order)&&order<=0)geometry='NO';
 }
 if(['bearing','bearing_envelope'].includes(model)){
  const z=v.bearing_elements,d=v.ball_diameter,D=v.pitch_diameter,beta=v.contact_angle_deg;
  geometry=[z,d,D,beta].every(finite)?(Number.isInteger(z)&&z>=1&&d>0&&D>d&&beta>=0&&beta<=90?'YES':'NO'):'UNKNOWN';
  if(geometry==='YES'&&pos(fr)){const q=d/D*Math.cos(beta*Math.PI/180),bsf=D/(2*d)*fr*(1-q*q);components={bpfo:z/2*fr*(1-q),bpfi:z/2*fr*(1+q),bsf,ball_fault:2*bsf,ftf:.5*fr*(1-q)};const h=pos(v.bearing_harmonics)?v.bearing_harmonics:1;hz=(v.bearing_component&&v.bearing_component!=='all'?components[v.bearing_component]:Math.max(...Object.values(components)))*h;}
  expression='정지 외륜·회전 내륜 순수 구름 근사; 결함 주파수 × 지정 Harmonic; BSF와 2BSF 구분';
  if(model==='bearing_envelope'){components.defectMax=hz;hz=pos(hz)&&pos(v.envelope_high)?Math.max(hz,v.envelope_high):null;expression+='; 실제 취득에는 Carrier 상한도 필요';}
 }
 if(model==='gear'){const z=v.gear_tooth_count,h=v.gear_harmonics??1,s=v.gear_sidebands??0;geometry=finite(z)&&finite(h)&&finite(s)?(Number.isInteger(z)&&z>=1&&h>=1&&s>=0?'YES':'NO'):'UNKNOWN';hz=pos(fr)&&geometry==='YES'?fr*(z*h+s):null;components={oneX:fr,mesh:pos(fr)&&pos(z)?fr*z:null,sidebands:s};expression='RPM/60 × (기어 잇수 × 치합 Harmonic + 회전 Sideband 차수)';}
 if(model==='envelope'){if(finite(v.envelope_high)&&v.envelope_high<=0)geometry='NO';hz=pos(v.envelope_high)?v.envelope_high:null;components={carrierLow:v.envelope_low,carrierHigh:v.envelope_high,modulationMax:v.envelope_mod_max};expression='물리 취득 대역은 Carrier 상한, 복조 대역은 별도 검사';}
 return {model,hz:finite(hz)&&hz>0?hz:null,components,expression,geometry,inputs:m.frequencyInputs||[]};
}
function deriveMethodValues(base,m,values){
 const v=base.derive(values),finite=x=>typeof x==='number'&&Number.isFinite(x),pos=x=>finite(x)&&x>0,t=methodFrequency(m,v),fs=v.fs_effective;
 const bool=c=>c?'YES':'NO',known=(xs,test)=>xs.every(finite)?bool(test()):'UNKNOWN';
 v.target_defined=t.model?(pos(t.hz)?'YES':'UNKNOWN'):'YES';v.target_geometry=t.geometry;
 v.target_nyquist=t.model?known([fs,t.hz],()=>fs>2*t.hz):'YES';v.target_band=t.model?known([v.bandwidth,t.hz],()=>v.bandwidth>=t.hz):'YES';
 const id=m.parentFamily||m.id,isSTFT=id==='S11',isAverage=['S07','S10'].includes(id),L=isSTFT?v.stft_n:isAverage?v.welch_n:v.n,overlap=isSTFT?v.overlap:isAverage?v.welch_overlap:0;
 v.window_valid=isSTFT||isAverage?known([v.n,L,overlap],()=>Number.isInteger(v.n)&&Number.isInteger(L)&&Number.isInteger(overlap)&&L>=2&&L<=v.n&&overlap>=0&&overlap<L):'YES';
 const windows=v.window_valid==='YES'&&pos(L)&&v.n>=L?1+Math.floor((v.n-L)/(L-overlap)):null;
 v.spectral_averages_valid=isAverage?(finite(windows)?bool(windows>=2):'UNKNOWN'):'YES';
 v.nfft_valid=pos(L)?(v.nfft===null||v.nfft===undefined?'YES':bool(Number.isInteger(v.nfft)&&v.nfft>=L)):'UNKNOWN';
 v.target_resolution=known([fs,L,v.df_target],()=>fs>0&&L>0&&v.df_target>0&&fs/L<=v.df_target);
 v.independence_consistent=v.independent==='YES'&&v.autocorrelation==='YES'?'NO':'YES';
 v.two_sided_specs=finite(v.lsl)&&finite(v.usl)?bool(v.usl>v.lsl):finite(v.lsl)||finite(v.usl)?'NO':'UNKNOWN';v.upper_spec=finite(v.usl)?'YES':finite(v.lsl)?'NO':'UNKNOWN';v.lower_spec=finite(v.lsl)?'YES':finite(v.usl)?'NO':'UNKNOWN';
 const ef=pos(v.envelope_fs)?v.envelope_fs:fs,lo=v.envelope_low,hi=v.envelope_high,mod=v.envelope_mod_max;
 v.envelope_valid=known([lo,hi,fs,mod,ef],()=>lo>0&&hi>lo&&fs>2*hi&&mod>0&&ef>2*mod&&(!(t.components.defectMax>0)||mod>=t.components.defectMax));
 v.count_totals_valid='YES';if([v.rows,v.normal_rows,v.abnormal_rows].every(finite)&&v.normal_rows+v.abnormal_rows>v.rows)v.count_totals_valid='NO';if([v.cycle_covered,v.coverage_total].every(finite)&&v.cycle_covered>v.coverage_total)v.count_totals_valid='NO';if([v.defects,v.opportunities].every(finite)&&v.defects>v.opportunities)v.count_totals_valid='NO';
 v.decay_valid=known([v.peak1,v.peak2,v.decay_cycles],()=>v.peak1>v.peak2&&v.peak2>0&&Number.isInteger(v.decay_cycles)&&v.decay_cycles>=1);


 v.record_length_consistent='YES';if(finite(v.n_min)&&finite(v.n_max)&&v.n_min>v.n_max||finite(v.n)&&finite(v.n_min)&&v.n<v.n_min||finite(v.n)&&finite(v.n_max)&&v.n>v.n_max)v.record_length_consistent='NO';
 v.classification_counts_valid='YES';if([v.rows,v.normal_rows,v.abnormal_rows].every(finite)){const sum=v.normal_rows+v.abnormal_rows;if(sum>v.rows||sum!==v.rows&&v.binary_partition==='YES')v.classification_counts_valid='NO';else if(sum!==v.rows)v.classification_counts_valid='UNKNOWN';}
 v.cycle_counts_valid=[v.cycle_covered,v.coverage_total].every(finite)?bool(v.cycle_covered<=v.coverage_total):'YES';
 v.defect_counts_valid=[v.defects,v.opportunities].every(finite)?bool(v.opportunities>0&&v.defects<=v.opportunities):'UNKNOWN';

 v.model_shape_valid='YES';const family=m.parentFamily||m.id;
 if(['M04_LOF','M04_KNN'].includes(m.id))v.model_shape_valid=known([v.neighbors,v.train_rows],()=>Number.isInteger(v.neighbors)&&v.neighbors>=1&&v.neighbors<v.train_rows);
 if(['T15','M05','Q07_SPE'].includes(m.id))v.model_shape_valid=known([v.pca_components,v.train_rows,v.feature_count],()=>Number.isInteger(v.pca_components)&&v.pca_components>=1&&v.pca_components<=Math.min(v.train_rows-1,v.feature_count));
 if(m.id==='T12_POLY'){const degree=v.polynomial_degree,p=v.feature_count,n=v.train_rows;if([degree,p,n].every(finite)&&Number.isInteger(degree)&&degree>=1&&degree<1000){let columns=1;for(let i=1;i<=degree;i++)columns=columns*(p+i)/i;v.model_shape_valid=bool(Number.isFinite(columns)&&columns<=n);}else v.model_shape_valid='UNKNOWN';}

 return {values:v,target:t,window:{length:L,overlap,windows,grid:pos(fs)&&pos(L)?fs/L:null,duration:pos(fs)&&pos(L)?L/fs:null}};
}


function createResultEngine(base,scope){
 const copy=base.copy,finite=x=>typeof x==='number'&&Number.isFinite(x),R=base.KB.resultRegistry;
 function dataSignature(s,id,context=null){
  const nodes=[],seen=new Set(),root=scope.resolve(s,id,context);
  function visit(methodId){const r=scope.resolve(s,methodId,root.context),key=r.contextKey+'|'+methodId;if(seen.has(key))return;seen.add(key);
   const m=base.M.get(methodId),own=R[methodId]?.outputConditions||[],deps=m.conditionDependencies.filter(c=>!own.includes(c)&&base.C.get(c)?.inputType!=='derived'),overrides=(s.scopes.methods[r.context.unit]||{})[methodId]||{},binding={...(s.resultBindings?.[r.contextKey+'|*']||{}),...(s.resultBindings?.[key]||{})};
   const upstream=Object.values(s.analysisResults||{}).filter(x=>x.contextKey===r.contextKey&&x.methodId!==methodId&&R[x.methodId]?.outputConditions.some(c=>deps.includes(c)&&!Object.hasOwn(overrides,c)&&(!binding[c]||binding[c]===x.id))).sort((a,b)=>a.id.localeCompare(b.id));
   nodes.push([key,deps.map(c=>[c,r.values[c]??null]),upstream.map(x=>[x.id,x.version])]);upstream.forEach(x=>visit(x.methodId));
  }visit(id);nodes.sort((a,b)=>a[0].localeCompare(b[0]));const text=JSON.stringify({context:root.context,dataVersion:root.dataVersion,nodes});let a=2166136261,b=5381;for(let i=0;i<text.length;i++){a=Math.imul(a^text.charCodeAt(i),16777619);b=Math.imul(b,33)^text.charCodeAt(i);}return 'dep-v2:'+ (a>>>0).toString(16)+':'+(b>>>0).toString(16)+':'+text.length;
 }
 function active(s,context=null){scope.ensure(s);const ctx=context||s.scopes.active,k=[ctx.dataset,ctx.signal,ctx.unit].join('/'),memo=new Map();return Object.values(s.analysisResults).filter(r=>r.contextKey===k).map(r=>({...r,stale:r.inputSignature!==dataSignature(s,r.methodId,r.context,memo)})).sort((a,b)=>(a.order||Date.parse(a.recordedAt)||0)-(b.order||Date.parse(b.recordedAt)||0));}
 function summarize(s,id,data,context=null,{historical=false}={}){
  const errors=[],warnings=[],computed={},fields=R[id]?.fields;if(!fields)throw Error('결과 입력 방법 없음');
  const a=data.answers||{};for(const f of fields)if(f.required&&(a[f.id]===undefined||a[f.id]===null||a[f.id]===''))errors.push(f.label+' 선택 필요');
  if(a.source_kind&&a.source_kind!=='user_report'&&!a.source_ref?.trim())errors.push('파일·실행·현장 근거에는 위치를 연결하거나 사용자 확인 결과로 남기세요.');
  const ctx=scope.resolve(s,id,context),v=ctx.values;
  for(const f of fields){const x=a[f.id];if(f.type==='number'&&x!==null&&x!==undefined){if(!finite(x)||f.integer&&!Number.isInteger(x)||f.min!==undefined&&x<f.min||f.max!==undefined&&x>f.max)errors.push(f.label+' 수치 오류');}else if(f.type==='select'&&x!==null&&x!==undefined&&!f.options.some(o=>o.value===x))errors.push(f.label+' 선택 오류');}
  const kind=R[id].kind,n=a.total,e=a.evaluated,u=a.unscored,d=a.detected,miss=a.missed;
  if(!historical&&kind==='acf'&&finite(a.lag)&&finite(v.n)&&a.lag>=v.n)errors.push('ACF Lag는 실제 연속 샘플 수보다 작아야 합니다.');
  if(kind==='cycle'){
   if(finite(a.matched)&&finite(a.canonical_total)&&a.matched>a.canonical_total)errors.push('매칭 수가 고정 후보보다 많습니다.');
   if(a.boundary==='stable'&&!(a.canonical_total>0&&finite(a.matched)&&finite(a.match_goal)))errors.push('경계 충족에는 고정 후보·매칭 수·목적별 허용 기준이 필요합니다.');
   if(a.canonical_total>0&&finite(a.matched)){computed.match=a.matched/a.canonical_total;if(a.boundary==='stable'&&finite(a.match_goal)&&computed.match<a.match_goal)errors.push('관측 매칭률이 사용자가 정한 기준보다 낮습니다.');}
  }
  if(['baseline','coverage'].includes(kind)){
   if(finite(a.cycle_rows)&&a.denominator_unit!=='row')errors.push('Full Cycle 고유 행 Coverage의 분모는 저장 행이어야 합니다. 사건·Cycle 단위 성능은 별도 결과로 기록하세요.');
   if(a.usability==='usable'&&![n,e,u].every(finite))errors.push('수치 결과를 사용하려면 전체·판정 가능·미평가 수를 입력하거나 제약·미확인 상태로 기록하세요.');
   if(finite(n)&&[e,u,d,miss,a.cycle_rows].some(x=>finite(x)&&x>n))errors.push('부분 개수가 전체 대상보다 큽니다.');
   if([n,e,u].every(finite)&&e+u!==n)errors.push('판정 가능+미평가가 전체 대상과 다릅니다.');
   if([e,d].every(finite)&&d>e)errors.push('검출 수가 판정 가능 수보다 큽니다.');
   if(a.population==='positive'&&[e,d,miss].every(finite)&&d+miss!==e)errors.push('양성 대상의 검출+미검출은 판정 가능 수와 같아야 합니다.');
   if(n>0&&finite(e))computed.coverage=e/n;if(n>0&&finite(a.cycle_rows))computed.cycleCoverage=a.cycle_rows/n;
   if(a.population==='positive'&&e>0&&finite(d))computed.conditionalRecall=d/e;
  }
  if(a.usability==='invalid')warnings.push('분석 검토는 기록하되 이 결과를 후속 판단의 근거로 사용하지 않습니다.');
  warnings.push('사용자 제공 결과·연결한 출처이며 원본의 진위나 독립 재현을 자동 검증하지 않습니다.');
  const text=fields.filter(f=>a[f.id]!==null&&a[f.id]!==undefined&&a[f.id]!=='').map(f=>f.label+': '+(f.type==='select'?f.options.find(o=>o.value===a[f.id])?.label:a[f.id])+(f.unit?' '+f.unit:''));
  for(const[k,v]of Object.entries(computed))text.push(k+': '+(100*v).toFixed(2)+'%');if(data.note)text.push('추가 메모: '+data.note);
  return {data,errors,warnings,computed,patch:{},valid:errors.length===0,text:[...text,...warnings].join('\n')};
 }
 function record(s,id,data){
  const checked=validateRecordPayload(base.KB,'result:'+id,data),p=summarize(s,id,checked);if(!p.valid)throw Error(p.errors.join(' / '));
  const out=copy(s);scope.ensure(out);const r=scope.resolve(out,id),idKey=r.contextKey+'|'+id,previous=out.analysisResults[idKey],version=(previous?.version||0)+1,sourceId='source_'+(Object.keys(out.evidenceRegistry).length+1);
  out.evidenceRegistry[sourceId]={id:sourceId,kind:checked.answers.source_kind,reference:checked.answers.source_ref||'',context:copy(r.context),at:new Date().toISOString(),verification:'user_supplied'};
  out.analysisResults[idKey]={id:idKey,methodId:id,kind:R[id].kind,context:r.context,contextKey:r.contextKey,version,order:out.changeLog.length+1,sourceId,verificationStatus:'unverified',data:checked,computed:p.computed,text:p.text,inputSignature:dataSignature(out,id),recordedAt:new Date().toISOString()};
  out.revision++;scope.log(out,{kind:'analysis_result',id:idKey,methodId:id,context:r.context,before:previous?.data||null,after:checked,sourceId,version});return out;
 }
 function facts(s,context=null,methodId=null){const patch={},provenance={},claims={};const current=scope.resolve(s,methodId,context),binding={...(s.resultBindings?.[current.contextKey+'|*']||{}),...(s.resultBindings?.[current.contextKey+'|'+methodId]||{})};const unavailable={};for(const r of active(s,context)){if(r.stale||r.verificationStatus!=='verified'||!['ready','conditional'].includes(r.applicabilityAtRecord)||!['usable','limited'].includes(r.data.answers.usability)){for(const c of R[r.methodId].outputConditions)if(!binding[c]||binding[c]===r.id)unavailable[c]=r;continue;}const a=r.data.answers,put=(id,v)=>{if(binding[id]&&binding[id]!==r.id)return;(claims[id]??=[]).push({value:v,id:r.id,sourceId:r.sourceId});patch[id]=v;provenance[id]={level:'result',id:r.id,sourceId:r.sourceId};};
  if(r.kind==='acf')put('periodic',a.repeat);
  if(r.kind==='cycle')put('cycle_valid',a.boundary==='unstable'?'NO':a.boundary==='stable'&&a.usability==='usable'?'YES':'UNKNOWN');
  if(r.kind==='coverage'&&a.total>0&&finite(a.cycle_rows)){put('cycle_covered',a.cycle_rows);put('coverage_total',a.total);put('partial_cycle',a.cycle_rows<a.total?'YES':'NO');put('full_cycle',a.cycle_rows>0?'YES':'NO');}
  if(r.kind==='regime'){if(a.labeled==='YES')put('regime_known','YES');put('sufficient_regimes',a.support);}
  if(r.kind==='residual'){if(scope.resolve(s,null,context).values.unit==='residual'&&['YES','NO'].includes(a.autocorrelation)){put('autocorrelation',a.autocorrelation);if(a.autocorrelation==='YES')put('independent','NO');}put('residual_whiteness',a.autocorrelation==='NO'&&a.whiteness_review==='YES'?'YES':a.autocorrelation==='YES'?'NO':'UNKNOWN');put('regime_model_valid',a.model_validation==='YES'&&a.fit_scope==='train'?'YES':a.fit_scope==='all'?'NO':'UNKNOWN');}
  if(r.kind==='dependence'){put('autocorrelation',a.autocorrelation);put('independent',a.independence);}
 }for(const[c,r]of Object.entries(unavailable))if(!Object.hasOwn(patch,c)){patch[c]=base.C.get(c)?.inputType==='number'?null:'UNKNOWN';provenance[c]={level:'unavailable_result',id:r.id,sourceId:r.sourceId};}const conflicts=[];for(const[id,list]of Object.entries(claims)){if(new Set(list.map(x=>JSON.stringify(x.value))).size>1){patch[id]=base.C.get(id)?.inputType==='number'?null:'UNKNOWN';provenance[id]={level:'result_conflict',id,sourceIds:list.map(x=>x.sourceId)};conflicts.push({condition:id,claims:list});}}return {patch,provenance,conflicts};}
 function decisions(s,evaluation){
  const actions=[],issues=[],records=active(s),context=scope.resolve(s).context,f=facts(s),v={...scope.resolve(s).values,...f.patch};
  const add=(id,title,reason,methods,source,priority='P1')=>{if(actions.some(a=>a.id===id))return;actions.push({id,title,reason,methods:methods.map(id=>({id,status:evaluation.results.get(id)?.status||'unknown'})),sourceIds:source?[source]:[],priority,context});};
  for(const conflict of f.conflicts){issues.push({id:'source_conflict_'+conflict.condition,severity:'review',title:base.C.get(conflict.condition).name+' 결과 출처 충돌',reason:'같은 범위의 결과가 서로 다릅니다. 분석 범위를 분리하거나 사용할 결과 출처를 선택하세요.',sourceIds:conflict.claims.map(x=>x.sourceId),methods:conflict.claims.map(x=>s.analysisResults[x.id].methodId)});}
  for(const r of records){const a=r.data.answers;if(r.stale){add('recheck_'+r.methodId,'입력 변경 후 '+base.M.get(r.methodId).name+' 결과 재확인','현재 입력과 결과를 계산한 입력이 달라졌습니다.',[r.methodId],r.sourceId,'P0');continue;}if(a.usability==='invalid'){add('repair_'+r.methodId,'사용 불가 결과 수정','검토 완료와 결과의 사용 가능성을 구분합니다.',[r.methodId,'D04'],r.sourceId,'P0');continue;}
   if((!['ready','conditional'].includes(r.applicabilityAtRecord)||r.verificationStatus!=='verified')||f.conflicts.some(c=>c.claims.some(x=>x.id===r.id)))continue;
   if(!['usable','limited'].includes(a.usability))continue;
   if(r.kind==='acf'&&a.repeat==='YES')add('cycle_validate','반복 후보의 경계 검증','ACF 반복 후보는 실제 Press Stroke 확정이 아닙니다.',['S04','K02'],r.sourceId);
   if(r.kind==='cycle')add(a.boundary==='stable'?'cycle_shape':'segment_path',a.boundary==='stable'?'검증 범위에서 Cycle 형태 비교':'Segment·Partial Cycle 경로로 전환',a.boundary==='stable'?'경계 기준을 충족한 동일 후보에서만 형태를 비교합니다.':'경계 검증이 미충족·미확인이므로 완전 Cycle을 전제로 하지 않습니다.',a.boundary==='stable'?['S17','K08','K12']:['D03','K10','S02'],r.sourceId);
   if(r.kind==='coverage'){
    const c=r.computed.cycleCoverage,goal=finite(a.coverage_goal)?a.coverage_goal:v.coverage_target;
    if(finite(c)&&c<1)add('partial_path','Full Cycle 미포함 영역 별도 분석',finite(goal)&&c<goal?'Full Cycle Coverage가 목적별 최소 기준보다 낮습니다.':'Full Cycle 밖의 관측 영역이 있습니다. 최소 기준 미지정 시 부족 판정은 확정하지 않습니다.',['K10','S02','E03'],r.sourceId);
    if(['normal','discard'].includes(a.remaining))issues.push({id:'coverage_policy',severity:'review',title:'미포함 범위 처리 재검토',reason:'미포함을 자동 정상·삭제하면 전체 Coverage와 오류 해석이 달라집니다.',sourceIds:[r.sourceId],methods:['E03','K12']});
   }
   if(r.kind==='regime'&&a.change==='YES')add('regime_models','운전 상태별 정상 기준 검토','혼합 정상 분포 대신 상태별 지원영역과 기준을 검토합니다.',['D07','T12_MULTI','Q08_REGIME'],r.sourceId);
   if(r.kind==='residual'){
    if(a.condition_dependence==='YES')add('conditional_model','조건별 정상 응답 모델','잔차의 운전조건 의존성이 남아 있습니다.',['D07','T12_MULTI','T13_HUBER'],r.sourceId);
    if(a.autocorrelation==='YES')add('dependent_validation','잔차 모델 수정·의존성 검증','현재 잔차의 일반 IID 관리한계 사용을 보류합니다.',['T13_DIAG','T07','Q12'],r.sourceId,'P0');else if(a.autocorrelation==='NO'&&a.whiteness_review==='YES')add('residual_chart','검증된 잔차 관리도 검토','원신호와 잔차의 전제를 구분합니다.',['Q08_RESID','Q06_EWMA','Q06_CUSUM'],r.sourceId);
    if(a.fit_scope==='all')issues.push({id:'fit_all',severity:'blocking',title:'평가 자료가 fit에 포함됨',reason:'독립 평가 주장과 연결된 전처리·모델 범위를 수정하세요.',sourceIds:[r.sourceId],methods:['E01','E02']});
   }
   if(r.kind==='dependence'&&a.autocorrelation==='YES')add('dependence_path','일반 IID 관리도 대신 의존 구조 검토','같은 단위의 자기상관이 보고되었습니다.',['T07','T13_DIAG','Q08_RESID'],r.sourceId,'P0');
   if(r.kind==='baseline'&&a.population==='positive'&&a.missed>0){
    const candidates=base.KB.featureCandidates.filter(f=>a.miss_pattern==='unknown'||f.trigger===a.miss_pattern);
    add('missed_features','Baseline 미검출 사례의 Feature 후보 비교','기존 기준과 새 후보는 동일 평가 단위·분할에서 비교합니다.',[...new Set(candidates.flatMap(f=>f.methods))],r.sourceId);
   }
   if(r.kind==='generic'&&a.finding==='assumption')add('assumption_'+r.methodId,'분석 전제·품질 수정','수행 기록은 보존하되 문제가 있는 결과의 후속 사용을 제한합니다.',['D04',r.methodId],r.sourceId,'P0');
  }
  const vr=s.guide?.validationRecord?.data?.answers,br=s.guide?.taskRecords?.baseline?.structured?.answers,ar=s.guide?.taskRecords?.audit?.structured?.answers,dr=s.guide?.decisionRecord?.data?.answers;
  if(vr?.fit_scope==='all'){issues.push({id:'guide_fit_all',severity:'blocking',title:'전체 fit과 독립 Test 주장 확인',reason:'전처리에 평가 자료가 들어갔는지 확인하고 Train 내부 fit부터 다시 구성하세요.',sourceIds:['guide:validation'],methods:['E01','E02']});add('repair_split','전처리 fit·평가 자료 분리','검증 기록에서 전체 자료 fit이 선택되었습니다.',['E01'],null,'P0');}
  if(br?.feature_review==='issues'&&v.features_ready!=='YES'){issues.push({id:'features_repair',severity:'review',title:'검토 완료 · 특징 수정 필요',reason:'특징의 키·단위·결측·fit 범위 문제가 남아 있습니다.',sourceIds:['guide:baseline'],methods:['D04','M13']});add('repair_features','특징 정의 수정 후 재계산','수행 완료가 특징 테이블 적합성을 뜻하지 않습니다.',['D04','M13'],null,'P0');}
  if(ar?.signal_issues?.some(x=>['missing','duplicate','clip'].includes(x)))add('repair_quality','결측·복제·포화 범위 처리','발견한 품질 문제가 어떤 행·센서·후속 결과에 영향을 주는지 연결하세요.',['D04','D05'],null,'P0');
  if(br?.finding==='inside'&&dr?.triggers?.includes('rms'))issues.push({id:'scope_compare',severity:'review',title:'기준 내 결과와 RMS 이탈 근거의 범위 확인',reason:'같은 센서·구간·기준이면 충돌합니다. 다른 범위라면 해당 결과를 별도 연결하세요.',sourceIds:['guide:baseline','guide:decision'],methods:['S01','E07']});
  for(const issue of issues)if(!actions.some(a=>a.id===issue.id))add(issue.id,issue.title,issue.reason,issue.methods,issue.sourceIds[0],'P0');
  actions.sort((a,b)=>a.priority.localeCompare(b.priority));
  const conclusion=issues.some(i=>i.severity==='blocking')?'평가 설계 보완 우선':actions.some(a=>a.priority==='P0')?'데이터·분석 전제 보완 우선':actions.length?'연결된 결과에 따라 다음 분석 진행':'분석 결과·근거를 연결해 판단 준비';
  return {conclusion,status:'입력 근거에 따른 잠정 판단',actions,issues,records,limits:['사용자 제공 결과·출처의 진위를 자동 검증하지 않습니다.','방법 적용성·수행 완료·결과 사용 가능성·고장 원인을 구분합니다.']};
 }
 function validate(s){scope.ensure(s);for(const[id,r]of Object.entries(s.analysisResults)){
  if(!base.M.has(r.methodId)||r.id!==id||!s.evidenceRegistry[r.sourceId]||!Number.isInteger(r.version)||r.version<1||typeof r.inputSignature!=='string'||r.inputSignature.length>50000)throw Error('분석 결과 참조·버전·입력 지문 오류');
  const resolved=scope.resolve(s,r.methodId,r.context);if(r.contextKey!==resolved.contextKey||id!==r.contextKey+'|'+r.methodId)throw Error('분석 결과 범위가 일치하지 않습니다.');
  const d=validateRecordPayload(base.KB,'result:'+r.methodId,r.data),p=summarize(s,r.methodId,d,r.context,{historical:true});if(!p.valid)throw Error('분석 결과 내용 오류: '+p.errors.join(' / '));r.data=d;r.computed=p.computed;r.text=p.text;
 }return true;}
 return {dataSignature,active,summarize,record,facts,decisions,validate};
}


// V2 integrates constraints into applicability; no global warning-to-all-methods switch.
function createEDSS(KB){
 const base=createLegacyEDSS(KB),scope=createScopeSystem(base),result=createResultEngine(base,scope),copy=base.copy;
 function values(s,id=null,context=null){const r=scope.resolve(s,id,context),f=result.facts(s,context,id),override=id?(s.scopes.methods[r.context.unit]?.[id]||{}):{};return {...r.values,...f.patch,...override};}
 function preset(id){const s=base.preset(id);s.schemaVersion=2;scope.ensure(s);return s;}
 function evaluate(s){
  scope.ensure(s);const results=new Map(),visiting=new Set(),resultFacts=result.facts(s);
  function resolve(id){if(results.has(id))return results.get(id);if(visiting.has(id))throw Error('방법 순환 '+id);visiting.add(id);const m=base.M.get(id);if(!m)throw Error('방법 ID 없음');
   const scoped=scope.resolve(s,id),f=s.resultBindings?.[scoped.contextKey+'|'+id]?result.facts(s,null,id):resultFacts,overrides=s.scopes.methods[scoped.context.unit]?.[id]||{},d=deriveMethodValues(base,m,{...scoped.values,...f.patch,...overrides}),v=d.values;
   const app=m.applicability?base.rule(m.applicability,v,resolve):null,required=m.requiredRules.map(r=>base.rule(r,v,resolve)),recommended=m.recommendedRules.map(r=>base.rule(r,v,resolve));
   let status=app?.value==='NO'?'na':required.some(r=>r.value==='NO')?'blocked':app?.value==='UNKNOWN'||required.some(r=>r.value!=='YES')?'unknown':recommended.some(r=>r.value!=='YES')?'conditional':'ready';
   const family=(m.familyChildren||[]).map(resolve);
   if(family.length&&!m.strictFamily&&status!=='na')status=family.some(x=>['ready','conditional'].includes(x.status))?'conditional':family.some(x=>x.status==='unknown')?'unknown':'blocked';
   const leaves=r=>{if(r.value==='YES')return [];if(r.children?.length)return r.children.flatMap(leaves);return[r];};
   const res={id,status,required,recommended,app,unresolved:required.flatMap(leaves),recommendations:recommended.flatMap(leaves),fulfilled:required.filter(r=>r.value==='YES').length,total:required.length,values:v,provenance:{...scoped.provenance,...f.provenance,...Object.fromEntries(Object.keys(overrides).map(c=>[c,{level:'method',id}]))},target:d.target,window:d.window,context:scoped.context,contextKey:scoped.contextKey,family:family.map(r=>({id:r.id,status:r.status}))};
   if(family.length&&status==='blocked')res.unresolved.push(...family.flatMap(r=>r.unresolved));
   results.set(id,res);visiting.delete(id);return res;
  }
  KB.methods.forEach(m=>resolve(m.id));return {values:base.derive(values(s)),results,context:scope.resolve(s).context};
 }
 function signature(s,id){const m=base.M.get(id),r=scope.resolve(s,id),v=values(s,id),inputs=m.conditionDependencies.map(c=>[c,v[c]??null]);const overrides=s.scopes.methods[r.context.unit]?.[id]||{},binding={...(s.resultBindings?.[r.contextKey+'|*']||{}),...(s.resultBindings?.[r.contextKey+'|'+id]||{})};const linked=result.active(s).filter(x=>x.methodId===id||KB.resultRegistry[x.methodId]?.outputConditions.some(c=>m.conditionDependencies.includes(c)&&!Object.hasOwn(overrides,c)&&(!binding[c]||binding[c]===x.id))).map(x=>[x.id,x.version,x.stale]);return JSON.stringify({context:r.context,dataVersion:r.dataVersion,inputs,linked});}
 function evidenceStatus(s,id){const e=s.methodEvidence[id];const done=!!e?.text?.trim()&&e.completed!==false&&!e.migrationReview&&(e.signature?e.signature===signature(s,id):e.revision===s.revision);return{done,stale:!!e&&!done&&e.completed!==false,reviewOnly:!!e&&e.completed===false};}
 function priorityState(s){return {...s,methodEvidence:Object.fromEntries(Object.entries(s.methodEvidence).map(([id,ev])=>[id,{...ev,revision:evidenceStatus(s,id).done?s.revision:-1}]))};}
 function priorities(s,e=evaluate(s)){
  const decisions=result.decisions(s,e),boost=new Map();for(const a of decisions.actions)for(const m of a.methods){const p=a.priority==='P0'?0:1;const old=boost.get(m.id);if(!old||p<old.rank)boost.set(m.id,{rank:p,reason:a.reason});}
  return base.priorities(priorityState(s),e).map(x=>{const ev=evidenceStatus(s,x.id),b=boost.get(x.id);if(b&&x.pathReady){x.base=Math.min(x.base,b.rank);x.priority='P'+x.base;x.reason=b.reason+' · '+x.reason;}return {...x,...ev,resultReason:b?.reason||''};}).sort((a,b)=>(a.pathReady?0:1)-(b.pathReady?0:1)||a.base-b.base||a.rank-b.rank);
 }
 function pipeline(s,e=evaluate(s)){const p=priorities(s,e),by=new Map(p.map(x=>[x.id,x])),out=[],seen=new Set();function add(id){if(seen.has(id))return;seen.add(id);const x=by.get(id);if(!x?.pathReady)return;x.dependencies.forEach(add);out.push(x);}p.filter(x=>x.pathReady).forEach(x=>add(x.id));return out;}
 function alternatives(s,id,e=evaluate(s)){
  const m=base.M.get(id),r=e.results.get(id),failed=new Set([...r.unresolved,...r.recommendations].map(x=>x.rule.id)),routes=(m.alternativeRoutes||[]).filter(a=>failed.has(a.cause));
  if(!routes.length)for(const target of m.alternatives||[])routes.push({cause:'manual_review',targets:[target],reason:'인접·대체 경로이며 같은 추정 대상이나 해석 수준을 보장하지 않습니다.'});
  const readiness=new Map(base.priorities(priorityState(s),e).map(x=>[x.id,x]));return routes.flatMap(a=>a.targets.filter(t=>t!==id).map(target=>({id:target,cause:a.cause,reason:a.reason,status:e.results.get(target)?.status||'unknown',pathReady:readiness.get(target)?.pathReady||false,usable:['ready','conditional'].includes(e.results.get(target)?.status)&&readiness.get(target)?.pathReady||false}))).filter((x,i,a)=>a.findIndex(y=>y.id===x.id&&y.cause===x.cause)===i);
 }
 function diagnostics(v){const a=base.diagnostics(v);if(v.rpm>0&&v.fs>0&&v.rpm/60>=v.fs/2)a.push('회전 1X '+(v.rpm/60)+' Hz가 저장 Nyquist '+v.fs/2+' Hz 밖입니다. 회전 방법의 필수 조건에서 별도 제한됩니다.');return a;}
 function calculate(v){const out=base.calculate(v);if(v.independent==='YES'&&v.autocorrelation==='YES'){for(const id of ['Cp','Cpk','I_LCL','I_UCL','MR_UCL','EWMA_LCL','EWMA_UCL'])out.sqc[id]=null;out.stats.meanCI95=null;}
  const stft=deriveMethodValues(base,base.M.get('S11'),v);if(stft.values.window_valid!=='YES'){out.dsp.stftTime=null;out.dsp.stftGrid=null;out.dsp.stftHop=null;}
  out.sqc.Cpu=out.sqc.Cpk!==null&&Number.isFinite(v.usl)&&v.within_sd>0?(v.usl-v.mean)/(3*v.within_sd):null;out.sqc.Cpl=out.sqc.Cpk!==null&&Number.isFinite(v.lsl)&&v.within_sd>0?(v.mean-v.lsl)/(3*v.within_sd):null;return out;
 }
 function exportJSON(s){const c=copy(s);c.schemaVersion=2;c.kbVersion=KB.version;return JSON.stringify(c,null,2);}
 function importJSON(text){
  if(typeof text!=='string'||text.length>KB.config.maxJSONBytes)throw Error('설정 JSON 크기·형식 오류');const x=JSON.parse(text);if(![1,2].includes(x.schemaVersion))throw Error('설정 스키마 1 또는 2 필요');
  const s=base.importJSON(JSON.stringify({...x,schemaVersion:1}));s.schemaVersion=2;
  for(const key of ['scopes','analysisResults','evidenceRegistry','changeLog','editorLevel','editorMethodId','newUnitKind','inheritCondition','resultBindings'])if(x[key]!==undefined)s[key]=copy(x[key]);scope.ensure(s);scope.validate(s);
  if(!Array.isArray(s.changeLog)||s.changeLog.length>10000)throw Error('변경 이력 오류');if(Object.keys(s.analysisResults).length>2000||Object.keys(s.evidenceRegistry).length>5000)throw Error('근거·결과 개수 초과');
  for(const[id,e]of Object.entries(s.evidenceRegistry)){if(!/^[A-Za-z0-9_-]{1,100}$/.test(id)||e.id!==id||!KB.v2Policies.evidenceKinds.includes(e.kind)||typeof e.reference!=='string'||e.reference.length>1000)throw Error('근거 ID·종류·위치 오류');}
  for(const[id,e]of Object.entries(x.methodEvidence||{})){if(e.signature!==undefined){if(typeof e.signature!=='string'||e.signature.length>50000)throw Error('근거 signature 오류');s.methodEvidence[id].signature=e.signature;}if(x.kbVersion!==KB.version)s.methodEvidence[id].migrationReview=true;}
  if(s.editorLevel&&!scope.levels.includes(s.editorLevel)||s.editorMethodId&&!base.M.has(s.editorMethodId)||s.newUnitKind&&!scope.unitKinds.includes(s.newUnitKind))throw Error('화면의 계층·방법 선택값 오류');
  for(const[key,g]of Object.entries(s.scopes.guides||{})){const[d,signal,unit]=key.split('/');scope.resolve(s,null,{dataset:d,signal,unit});base.importJSON(JSON.stringify({schemaVersion:1,kbVersion:KB.version,values:{},guide:g,recordForms:s.scopes.drafts[key]||{}}));}
  for(const[key,binding]of Object.entries(s.resultBindings||{})){const[ctx,method]=key.split('|');const[dataset,signal,unit]=ctx.split('/');scope.resolve(s,null,{dataset,signal,unit});if(method!=='*'&&!base.M.has(method))throw Error('결과 출처 선택의 Method ID 오류');for(const[c,id]of Object.entries(binding)){const r=s.analysisResults[id];if(!base.C.has(c)||!r||r.contextKey!==ctx||!KB.resultRegistry[r.methodId].outputConditions.includes(c))throw Error('결과 출처 선택이 범위·조건과 맞지 않습니다.');}}
  for(const[key,evidence]of Object.entries(s.scopes.evidence||{})){const[dataset,signal,unit]=key.split('/');scope.resolve(s,null,{dataset,signal,unit});base.importJSON(JSON.stringify({schemaVersion:1,kbVersion:KB.version,values:{},methodEvidence:evidence.methodEvidence||{},gateEvidence:evidence.gateEvidence||{}}));for(const e of Object.values(evidence.methodEvidence||{}))if(e.signature!==undefined&&(typeof e.signature!=='string'||e.signature.length>50000))throw Error('이전 범위의 방법 근거 signature 오류');}
  result.validate(s);return s;
 }
 function decisionMarkdown(s,e=evaluate(s)){const d=result.decisions(s,e),r=scope.resolve(s);const lines=['## 현재 판단',d.conclusion+' · '+d.status,'- 분석 범위: '+r.contextKey+' / 자료 버전 '+r.dataVersion,'','## 먼저 할 작업'];
  if(!d.actions.length)lines.push('- 분석 결과·출처를 연결하세요.');for(const a of d.actions)lines.push('- [ ] ['+a.priority+'] '+a.title,'  - 이유: '+a.reason,'  - 방법: '+a.methods.map(m=>m.id+' ('+KB.config.statusLabels[m.status]+')').join(', '),'  - 근거: '+(a.sourceIds.join(', ')||'현재 구조화 기록'));
  lines.push('','## 구체적인 충돌·사용 제한');if(!d.issues.length)lines.push('- 등록된 규칙에서 발견된 충돌 없음. 사실의 진위 검증과는 다릅니다.');for(const i of d.issues)lines.push('- '+i.title+': '+i.reason);
  lines.push('','## 연결된 분석 결과');for(const x of d.records)lines.push('- '+x.methodId+' v'+x.version+' · '+(x.stale?'입력 변경 후 재확인':x.data.answers.usability)+' · '+x.sourceId, '  - '+x.text.replace(/[\r\n]+/g,' '));return lines.join('\n');
 }
 function exportMarkdown(s){
  const e=evaluate(s);let original=base.exportMarkdown({...s,values:values(s)});
  const table=['## 분석 가능성 평가','| 방법 | Gate | 판정 | 목표 Hz | 해석 상한 |','|---|---|---|---:|---|',...KB.methods.map(m=>{const r=e.results.get(m.id);return '| '+m.id+' '+m.name+' | '+m.gate+' | '+KB.config.statusLabels[r.status]+' | '+(r.target.hz??'—')+' | L'+m.interpretationLevel.ceiling+' |';})].join('\n');
  original=original.replace(/## 분석 가능성 평가[\s\S]*?(?=## 추천 분석 순서)/,table+'\n\n');
  const plan=['## 추천 분석 순서',...pipeline(s,e).map((x,i)=>(i+1)+'. ['+x.priority+'] '+x.id+' '+base.M.get(x.id).name+' — '+(x.done?'완료 기록 있음':x.reason))].join('\n');
  original=original.replace(/## 추천 분석 순서[\s\S]*?(?=## 핵심 가설)/,plan+'\n\n');
  return '# 제조데이터 V2 분석·판단 보고서\n\n'+decisionMarkdown(s,e)+'\n\n'+original;
 }
 function recordAnalysis(s,id,data){
  const r=evaluate(s).results.get(id);if(r.status==='blocked'&&data.answers.usability==='usable')throw Error('현재 방법의 필수 조건이 미충족입니다. 사용 불가·제약 상태로 기록하거나 조건을 수정하세요.');
  const out=result.record(s,id,data),key=scope.resolve(out).contextKey+'|'+id;out.analysisResults[key].applicabilityAtRecord=r.status;return out;
 }
 function reopenGuideRecord(s,id){
  if(!['validation','baseline','audit'].includes(id))throw Error('재검토할 안내 기록 ID 오류');scope.ensure(s);const g=s.guide;if(!g)throw Error('안내 기록이 없습니다.');
  if(id==='validation'){scope.log(s,{kind:'reopen_guide',id,before:g.validationRecord||g.validationText});g.cursor='validation';}
  else{scope.log(s,{kind:'reopen_guide',id,before:g.taskRecords[id]||null});delete g.taskRecords[id];g.cursor='work';}return s;
 }
 function attachRecordEvidence(s,kind,id,record,previous=null){
  scope.ensure(s);const sourceId='source_g'+(Object.keys(s.evidenceRegistry).length+1),ctx=scope.resolve(s).context;s.evidenceRegistry[sourceId]={id:sourceId,kind:'user_report',reference:'guide:'+kind+':'+id,context:ctx,at:new Date().toISOString(),verification:'user_supplied'};record.sourceId=sourceId;record.recordedAt=new Date().toISOString();record.context=ctx;
  scope.log(s,{kind:'guide_record',id:kind+':'+id,context:ctx,before:previous,after:copy(record),sourceId});return s;
 }
 function stampEvidence(s,id,evidence){return {...evidence,signature:signature(s,id),context:scope.resolve(s).context};}
 function selfTest(){const cases=[],test=(name,fn)=>{try{if(!fn())throw Error('판정 불일치');cases.push({name,pass:true});}catch(e){cases.push({name,pass:false,error:e.message});}},state=()=>{const s=preset('rotating');Object.assign(s.values,{fs:10,dt:.1,n:50,n_min:1,n_max:50,fmax:1,rpm:1800,order:1,stft_n:500,overlap:600,raw_waveform:'YES',independent:'YES',autocorrelation:'YES',goal:'quality',lsl:null,usl:12});return s;};
  test('Registry 고유성·참조·순환',()=>base.validate());test('빈 숫자는 미확인',()=>base.normalize('fs','')===null);test('음수 입력 거부',()=>{try{base.normalize('fs',-1);return false;}catch{return true;}});test('V2 JSON roundtrip',()=>importJSON(exportJSON(preset('kamp'))).schemaVersion===2);
  for(const id of ['S11','V10','V11','Q02','Q06','Q09'])test('반례 필수 조건 차단 '+id,()=>evaluate(state()).results.get(id).status==='blocked');test('0분모는 미확인',()=>calculate({tp:0,fp:0,tn:0,fn:0,abstain_pos:0,abstain_neg:0}).performance.precision===null);test('Method 계층 우선',()=>{const s=state();scope.set(s,'fs',1000,{level:'method',methodId:'S06'});return values(s,'S06').fs===1000&&values(s).fs===10;});return cases;
 }
 const E={...base,selfTest,preset,evaluate,priorities,pipeline,alternatives,diagnostics,calculate,exportJSON,importJSON,exportMarkdown,scope,values,methodFrequency,signature,evidenceStatus,stampEvidence,recordAnalysis,reopenGuideRecord,attachRecordEvidence,results:result,decisionMarkdown};return E;
}


// GUIDED_FLOW_REGISTRY / GUIDED_FLOW_ENGINE: one decision at a time.
function createGuidedFlow(E){
  'use strict';
  const {KB}=E;
  const GOALS={detect:'이상 상태를 찾아 점검하기',diagnose:'원인·고장 부위를 좁히기',quality:'제품 품질을 관리하기',forecast:'미래 상태를 예측하기',improve:'공정 조건을 개선하기',modal:'진동·구조 특성을 알아보기',explore:'데이터부터 이해하기'};
  const Q=KB.guideRegistry.questions;
  const T=KB.guideRegistry.tasks;
  const initial=()=>({schemaVersion:1,active:false,cursor:'welcome',answers:{},reviewed:[],taskRecords:{},validationText:'',decisionText:''});
  function ensure(s){if(!s.guide)s.guide=initial();return s.guide;}
  function start(s){s.guide=initial();s.guide.active=true;s.guide.cursor='goal';return s;}
  function applicable(s){const v=E.values(s);return Q.filter(q=>{
    if(!['goal','kind'].includes(q.id)&&v.data_present!=='YES')return false;
    if(q.onlyGoals&&!q.onlyGoals.includes(v.goal))return false;
    if(q.needsTime&&v.time_series!=='YES')return false;
    if(q.needsNumeric&&v.numeric!=='YES')return false;
    return true;
  });}
  function question(s){const g=ensure(s);return Q.find(q=>q.id===g.cursor)||null;}
  function readAnswer(s,q){
    const g=ensure(s);
    if(q.condition){const a=E.values(s)[q.condition];if(q.type==='number')return typeof a==='number'?a:g.answers[q.id]==='UNKNOWN'?'UNKNOWN':null;return a==='NA'?'UNKNOWN':a??null;}
    if(Object.prototype.hasOwnProperty.call(g.answers,q.id))return g.answers[q.id];
    if(q.id==='kind')return E.values(s).events_log==='YES'&&E.values(s).numeric!=='YES'?'event':E.values(s).time_series==='YES'&&E.values(s).numeric==='YES'?'sensor':E.values(s).quality_data==='YES'?'quality':null;
    const a=q.condition?E.values(s)[q.condition]:null;return a===undefined?null:a;
  }
  function externalChange(s,id){const g=ensure(s);if(!g.active)return;let q=Q.find(q=>q.condition===id);if(['data_present','time_series','numeric'].includes(id)){q=Q.find(q=>q.id==='kind');delete g.answers.kind;}if(q){const at=Q.findIndex(x=>x.id===q.id);g.reviewed=g.reviewed.filter(x=>Q.findIndex(y=>y.id===x)<at);if(q.condition){const a=readAnswer(s,q);if(a!==null)g.answers[q.id]=a;else delete g.answers[q.id];}}}
  function canAdvance(s,q){const a=readAnswer(s,q);return q.type==='number'?(a==='UNKNOWN'||(typeof a==='number'&&Number.isFinite(a)&&a>0)):q.type==='tri'?['YES','NO','UNKNOWN'].includes(a):a!==null&&a!==undefined&&a!=='';}
  function answer(s,qid,value){
    const g=ensure(s),q=Q.find(q=>q.id===qid);if(!q)throw Error('안내 질문 ID 오류');
    if(q.type==='number'&&value!=='UNKNOWN')value=E.normalize(q.condition,value);
    if(q.type==='choices'&&!q.options.some(o=>o.value===value))throw Error('허용되지 않은 답변');
    if(q.type==='tri'&&!['YES','NO','UNKNOWN'].includes(value))throw Error('YES/NO/UNKNOWN 답변 필요');
    if(q.type==='number'&&value!=='UNKNOWN'&&!(typeof value==='number'&&value>0))throw Error('0보다 큰 숫자 또는 아직 모름을 선택하세요.');
    const previous=readAnswer(s,q),patch={};
    if(q.condition)patch[q.condition]=value==='UNKNOWN'&&q.type==='number'?null:value;
    if(qid==='goal')patch.objective='YES';
    if(qid==='kind'){
      if(previous&&previous!==value&&['sensor','quality','event','table'].includes(value))Object.assign(patch,{time_series:'UNKNOWN',numeric:'UNKNOWN',events_log:'UNKNOWN',quality_data:'UNKNOWN',periodic:'UNKNOWN'});
      if(value==='sensor')Object.assign(patch,{data_present:'YES',time_series:'YES',numeric:'YES'});
      if(value==='quality')Object.assign(patch,{data_present:'YES',quality_data:'YES',numeric:'YES'});
      if(value==='event')Object.assign(patch,{data_present:'YES',time_series:'YES',events_log:'YES'});
      if(value==='table')Object.assign(patch,{data_present:'YES',time_series:'NO'});
      if(value==='none')Object.assign(patch,{data_present:'NO'});
    }
    if(qid==='fs')patch.dt=value==='UNKNOWN'?null:1/value;
    let changed=g.answers[qid]!==value;
    for(const [id,v]of Object.entries(patch)){const n=E.normalize(id,v);if(E.values(s)[id]!==n)changed=true;E.scope.set(s,id,n,{level:['goal','objective','project_name','asset','target_metric'].includes(id)?'project':'unit'});}
    g.answers[qid]=value;
    // Changed early decisions require reviewing later answers; actual outcome records are retained as stale.
    if(changed){s.revision++;const at=Q.findIndex(x=>x.id===qid);g.reviewed=g.reviewed.filter(id=>Q.findIndex(x=>x.id===id)<at);}
    return s;
  }
  function advance(s){const g=ensure(s),q=question(s);if(!q||!canAdvance(s,q))throw Error('현재 질문에 답하거나 아직 모름을 선택하세요.');
    if(q.id==='goal'&&E.values(s).objective!=='YES'){E.scope.set(s,'objective','YES',{level:'project'});s.revision++;}
    g.answers[q.id]=readAnswer(s,q);if(!g.reviewed.includes(q.id))g.reviewed.push(q.id);
    const next=applicable(s).find(x=>!g.reviewed.includes(x.id));g.cursor=next?next.id:'route';return s;
  }
  function previous(s){const g=ensure(s),qs=applicable(s);let at=qs.findIndex(q=>q.id===g.cursor);
    if(at<0)at=qs.length;g.cursor=at>0?qs[at-1].id:'welcome';return s;
  }
  function unanswered(s){const g=ensure(s);return applicable(s).find(q=>!g.reviewed.includes(q.id))?.id||null;}
  function routes(s){const v=E.values(s);let selected='explore',reason='먼저 측정값·분포·관측 범위를 확인합니다.';
    if(v.goal==='quality'||v.goal==='improve'){selected='quality';reason=v.specs==='YES'?'제품 측정값을 요약하고 안정성을 확인한 뒤 규격과 비교합니다.':'제품 분포를 먼저 확인하고 규격은 별도 확보합니다. 규격 없이 공정능력을 계산하지 않습니다.';}
    else if(v.goal==='modal'){selected='modal';reason='구조 모델·가진·응답의 확보 상태를 확인해 FEM/EMA/OMA를 고릅니다. 피크 하나로 모드를 확정하지 않습니다.';}
    else if(v.goal==='forecast'){selected='forecast';reason='미래 자료가 학습에 섞이지 않게 나누고 가장 단순한 미래 예측부터 평가합니다.';}
    else if(v.time_series==='YES'&&v.numeric==='YES'&&(v.goal==='detect'||v.goal==='diagnose')){selected=v.periodic==='YES'&&v.cycle_valid!=='NO'?'cycle':'trend';reason=selected==='cycle'?'반복 구조를 활용하되, 경계 검증을 통과한 뒤 형태와 미포함 구간을 확인합니다.':v.periodic==='YES'&&v.cycle_valid==='NO'?'반복 경계 검증이 미충족으로 입력되어 Cycle 형태 경로를 제외하고 Trend·구간 분석으로 전환했습니다.':'반복 경계를 전제로 삼지 않고 시간·구간별 크기와 관계 변화를 먼저 봅니다.';}
    if(v.data_present!=='YES'){selected='acquire';reason='실제로 확인할 자료와 기록 범위를 확보하는 작업부터 시작합니다.';}
    return {selected,reason,goal:GOALS[v.goal]||'목적 확인 필요',branches:[
      {id:'trend',title:'저속 Trend·구간',desc:'수준·변동·센서 관계'},
      {id:'cycle',title:'반복 Cycle 후보',desc:'경계·시간·파형·누락 범위'},
      {id:'quality',title:'제품 품질',desc:'측정값·안정성·규격'},
      {id:'forecast',title:'미래 예측',desc:'시간 분할·단순 예측'},
      {id:'modal',title:'진동·구조',desc:'모델·가진·관측 조건'},
      {id:'explore',title:'데이터 이해',desc:'변수·단위·분포'},
      {id:'acquire',title:'자료 확보',desc:'필요 원본·로그·사양 요청'}
    ]};
  }
  function tasks(s){const v=E.values(s),r=routes(s);let ids=['scope','audit'];
    if(r.selected==='acquire')return ['scope','acquire'].map(id=>T.find(t=>t.id===id));
    if(v.time_series==='YES')ids.push('segment');
    if(r.selected==='quality'){if(v.quality_data!=='YES')ids.push('get_quality');ids.push('quality_baseline','stability');if(v.specs!=='YES')ids.push('get_specs');if(v.stable==='NO')ids.push('stabilize');else if(v.stable!=='YES')ids.push('stability_pending');else if(v.specs==='YES')ids.push('capability');}
    else if(r.selected==='modal')ids.push('modal_inputs','modal_select');
    else if(r.selected==='forecast')ids.push('split','forecast');
    else if(v.numeric==='YES'){
      ids.push('baseline');
      if(v.periodic==='YES'){ids.push('cycle_check');if(v.cycle_valid==='YES')ids.push('cycle_shape','partial');else if(v.cycle_valid!=='NO')ids.push('cycle_pending');}
      else if(v.periodic==='UNKNOWN'&&v.time_series==='YES')ids.push('period_check');
      if(v.multivariate==='YES')ids.push('coupling');
    }else ids.push('inventory');
    if(v.goal==='diagnose')ids.push(v.true_fault==='YES'?'fault_compare':'get_fault');
    ids.push('coverage');return [...new Set(ids)].map(id=>T.find(t=>t.id===id));
  }
  function signature(s,id){const t=T.find(t=>t.id===id);const deps=t?.conditionDeps||['goal','data_present','numeric','time_series','segmented','fs','dt','periodic','features_ready','normal_train','specs','stable','true_fault'];return E.scope.resolve(s).contextKey+'|'+E.scope.resolve(s).dataVersion+'|'+JSON.stringify([...new Set([...deps,...(t?.confirmFields||[]).map(f=>f.id),'rows','normal_rows','abnormal_rows'])].map(k=>[k,E.values(s)[k]??null]));}
  function setFact(s,id,value){const n=E.normalize(id,value);E.scope.set(s,id,n,{level:['goal','objective','project_name','asset','target_metric'].includes(id)?'project':'unit'});const q=Q.find(q=>q.condition===id);if(q)ensure(s).answers[q.id]=n;return s;}
  const resolved=(s,id)=>{const r=ensure(s).taskRecords[id];return !!r?.text?.trim()&&(typeof r.signature==='string'?r.signature===signature(s,id):r.revision===s.revision);};
  const done=(s,id)=>resolved(s,id)&&ensure(s).taskRecords[id].outcome==='done';
  function currentTask(s){return tasks(s).find(t=>!resolved(s,t.id))||null;}
  function record(s,id,text,outcome='done'){const task=tasks(s).find(t=>t.id===id);if(!task)throw Error('현재 경로의 작업이 아닙니다.');if(!text?.trim())throw Error('실제로 확인한 결과 또는 제외 사유를 적으세요.');
    const next=currentTask(s);if(next?.id!==id)throw Error('안내 순서에 따라 현재 작업부터 확인하세요.');
    if(!['done','deferred','excluded'].includes(outcome))throw Error('작업 결과 상태 오류');
    ensure(s).taskRecords[id]={text:text.trim(),revision:s.revision,signature:signature(s,id),outcome};return s;
  }
  function stage(s){const g=ensure(s),q=question(s);return g.cursor==='welcome'?0:q?q.stage:g.cursor==='route'?2:g.cursor==='work'?3:g.cursor==='validation'?4:5;}
  function findings(s){const v=E.values(s),a=[];for(const d of E.diagnostics(v))a.push({title:'입력 간 일관성 확인',why:d,next:'해당 값을 다시 확인하세요. 관련 분석만 보류하고 가능한 경로는 검토합니다.'});
    if(v.segmented!=='YES'&&v.time_series==='YES')a.push({title:'시간 단절부터 확인',why:'끊긴 시간을 이어서 RMS·FFT·Cycle을 계산하면 인위적 패턴이 생깁니다.',next:'시간 열·dt·중복·역전을 검사하고 Segment를 만드세요.'});
    if(v.raw_waveform!=='YES'&&v.time_series==='YES')a.push({title:'저장 신호 기준으로 해석',why:'원시 파형인지 확인되지 않았습니다.',next:'수준·변동·저장 패턴 분석을 진행하고 센서 집계·대역 정보를 요청하세요.'});
    if(v.periodic==='YES')a.push({title:'반복 경계는 검증 대상',why:'반복 패턴이 실제 생산 Cycle이라는 증거는 별도입니다.',next:'시간 간격·파형·설정 민감도와 PLC/램 기준을 대조하세요.'});
    if(v.test_set!=='YES')a.push({title:'현재 결과는 개발 평가',why:'별도로 보존한 독립 Test가 확인되지 않았습니다.',next:'새 날짜·설비·사건 단위 자료를 확보하고 선택·보정에 쓰지 마세요.'});
    if(v.labels!=='YES'&&['detect','diagnose'].includes(v.goal))a.push({title:'라벨이 없어도 정상 기준 탐색 가능',why:'실제 고장 검출률은 현재 확인할 수 없습니다.',next:'기준 분포·새 조건·미평가를 구분하고 점검 결과와 연결하세요.'});
    if(v.goal==='diagnose'&&v.true_fault!=='YES')a.push({title:'원인 후보 수준으로 제한',why:'실제 고장·정비 이력과의 연결이 부족합니다.',next:'관측 패턴을 부위·부품 이름으로 확정하지 말고 현장 점검을 설계하세요.'});
    return a;
  }
  function exportPlan(s){const g=ensure(s),r=routes(s),list=tasks(s),v=E.values(s);
    const lines=['# '+(v.project_name||'제조데이터 안내형 분석 계획'),'','## 목표',r.goal,'','## 선택된 분석 경로',r.branches.find(b=>b.id===r.selected).title,r.reason,'','## 질문과 판단 이력'];
    for(const q of applicable(s)){const a=readAnswer(s,q),opt=q.options?.find(o=>o.value===a);lines.push('- '+q.title+': '+(opt?.label||({YES:'예',NO:'아니오',UNKNOWN:'모르겠음'}[a])||String(a??'미응답'))+(g.reviewed.includes(q.id)?' (답변 확인)':' (미확인)'));}
    lines.push('','## 지금부터 할 작업');for(const t of list){lines.push('- ['+(done(s,t.id)?'x':' ')+'] '+t.title);lines.push('  - 산출물: '+t.output);const rec=g.taskRecords[t.id];if(rec)lines.push('  - 기록: '+rec.text.replace(/[\r\n]+/g,' ')+(resolved(s,t.id)?' · '+({done:'수행·결과 확인',deferred:'수행 보류',excluded:'경로 제외'}[rec.outcome]):' (입력 변경 후 재확인 필요)'));}
    const activeIds=new Set(list.map(t=>t.id));const prior=Object.entries(g.taskRecords).filter(([id])=>!activeIds.has(id));if(prior.length){lines.push('','## 이전 경로에서 남긴 검토 기록');for(const [id,rec]of prior)lines.push('- '+id+': '+rec.text.replace(/[\r\n]+/g,' ')+' · 현재 경로 제외/변경 이력');}
    lines.push('','## 추가 정보와 해석 한계');for(const f of findings(s))lines.push('- '+f.title+': '+f.why+' 다음: '+f.next);
    lines.push('','## 검증 계획','- 날짜·설비·사건·중첩 window의 의존성을 반영해 분할.','- Train 모델 → Validation 선택 → Calibration 임계값 → Test 최종 확인.','- 미평가를 정상/FN으로 치환하지 않고 Coverage·조건부 검출률·경보 지연을 함께 보고.','- 실제 수행 결과의 위치·수치·한계를 아래 기록으로 남김.',g.validationText||'(검증 결과 미기록)','','## 점검·개선 의사결정',g.decisionText||'(조치 계획 미기록)','', '이 노트는 입력과 사용자의 검토 기록으로 만든 계획이다. 실제 CSV 분석·고장 원인·개입 효과의 자동 검증을 뜻하지 않는다.');return E.decisionMarkdown(s)+'\n\n'+lines.join('\n');
  }
  return {initial,ensure,start,applicable,question,readAnswer,externalChange,canAdvance,answer,advance,previous,unanswered,routes,tasks,done,resolved,signature,setFact,currentTask,record,stage,findings,exportPlan,GOALS};
}


// STRUCTURED_RECORD_REGISTRY / ENGINE. Choice data is retained separately from generated prose.
function structuredRecordSchema(KB,key){
  const r=KB.recordRegistry;if(!r)throw Error('선택형 기록 Registry가 없습니다.');
  if(key.startsWith('result:')){const fields=KB.resultRegistry?.[key.slice(7)]?.fields;if(!fields)throw Error('결과 기록 방법 ID 오류');return fields;}
  if(key.startsWith('task:')){const id=key.slice(5);if(!Object.hasOwn(r.taskFields,id))throw Error('기록 작업 ID 오류');return [...r.common.map(f=>f.id==='reasons'?{...f,options:f.options.filter(o=>(r.taskReasonIds[id]||[]).includes(o.value))}:f),...r.taskFields[id]];}
  if(key==='validation')return r.validationFields;
  if(key==='decision')return r.decisionFields;
  if(key.startsWith('method:')&&!KB.methods.some(m=>m.id===key.slice(7))||key.startsWith('gate:')&&!KB.gates.some(g=>g.id===key.slice(5)))throw Error('기록 대상 ID 오류');
  if(key.startsWith('method:')||key.startsWith('gate:'))return r.expertFields;
  throw Error('알 수 없는 기록 화면: '+key);
}
function validateRecordPayload(KB,key,data){
  const fields=structuredRecordSchema(KB,key),map=new Map(fields.map(f=>[f.id,f]));
  if(!data||data.schemaVersion!==1||data.key!==key||!data.answers||typeof data.answers!=='object'||Array.isArray(data.answers))throw Error('선택형 기록 형식 오류');
  if(Object.keys(data).some(k=>!['schemaVersion','key','answers','note','manualMode'].includes(k)))throw Error('선택형 기록에 알 수 없는 항목이 있습니다.');
  if(Object.keys(data.answers).length>KB.recordRegistry.limits.maxFormFields)throw Error('기록 항목 수 초과');
  const out={schemaVersion:1,key,answers:{},note:data.note??'',manualMode:data.manualMode??false};if(typeof out.manualMode!=='boolean')throw Error('직접 기록 모드 형식 오류');
  if(typeof out.note!=='string'||out.note.length>KB.recordRegistry.limits.maxNote)throw Error('선택 메모 길이·형식 오류');
  for(const [id,raw]of Object.entries(data.answers)){
    const f=map.get(id);if(!f)throw Error('알 수 없는 선택 항목: '+id);
    if(raw===null||raw===''){out.answers[id]=null;continue;}
    if(f.type==='number'){
      if(!['number','string'].includes(typeof raw))throw Error(f.label+': 숫자 형식이 필요합니다.');
      if(typeof raw==='string'&&!raw.trim()){out.answers[id]=null;continue;}
      const n=typeof raw==='number'?raw:Number(raw);
      if(!Number.isFinite(n)||f.integer&&!Number.isInteger(n)||f.min!==undefined&&n<f.min||f.max!==undefined&&n>f.max||f.minExclusive!==undefined&&n<=f.minExclusive)throw Error(f.label+': 숫자 범위·정수 여부를 확인하세요.');
      out.answers[id]=n;
    }else if(f.type==='text'){
      if(typeof raw!=='string'||raw.length>(f.maxLength||2000))throw Error(f.label+': 텍스트 형식·길이 오류');out.answers[id]=raw;
    }else if(f.type==='multi'){
      if(!Array.isArray(raw)||raw.some(v=>typeof v!=='string'||!f.options.some(o=>o.value===v))||new Set(raw).size!==raw.length)throw Error(f.label+': 선택값 오류');
      if((f.exclusive||[]).some(v=>raw.includes(v))&&raw.length>1)throw Error(f.label+': “없음/미확인”과 다른 항목을 함께 고를 수 없습니다.');
      out.answers[id]=[...raw];
    }else{
      if(typeof raw!=='string'||!f.options.some(o=>o.value===raw))throw Error(f.label+': 허용되지 않은 선택값');out.answers[id]=raw;
    }
  }
  return out;
}
function createStructuredRecords(E,G){
  const {KB}=E,finite=n=>typeof n==='number'&&Number.isFinite(n),has=x=>Array.isArray(x)?x.length>0:x!==null&&x!==undefined&&x!=='';
  const OUTCOME={done:'수행·결과 확인',deferred:'수행 보류',excluded:'과제에서 제외'};
  function empty(key){structuredRecordSchema(KB,key);return {schemaVersion:1,key,answers:{},note:'',manualMode:false};}
  function draft(s,key){s.recordForms??={};if(!s.recordForms[key])s.recordForms[key]=empty(key);return s.recordForms[key];}
  function visible(f,data){return !f.when||f.when.in.includes(data.answers[f.when.id]);}
  function set(s,key,id,value){const next=E.copy(draft(s,key));next.answers[id]=value;const valid=validateRecordPayload(KB,key,next);s.recordForms[key]=valid;return valid;}
  function toggle(s,key,id,value,on){const f=structuredRecordSchema(KB,key).find(f=>f.id===id);if(!f||f.type!=='multi')throw Error('복수 선택 항목 오류');let a=[...(draft(s,key).answers[id]||[])].filter(x=>x!==value);if(on){if((f.exclusive||[]).includes(value))a=[value];else{a=a.filter(x=>!(f.exclusive||[]).includes(x));a.push(value);}}return set(s,key,id,a);}
  function textFor(f,value){if(!has(value))return '미선택';if(f.type==='number')return value+(f.unit?' '+f.unit:'');return (Array.isArray(value)?value:[value]).map(v=>f.options.find(o=>o.value===v)?.label||v).join(' / ');}
  function summarize(s,key,data){
    if(key.startsWith('result:'))return E.results.summarize(s,key.slice(7),validateRecordPayload(KB,key,data));
    const d=validateRecordPayload(KB,key,data),a=d.answers,fields=structuredRecordSchema(KB,key),errors=[],warnings=[],patch={},computed={};
    for(const f of fields)if(visible(f,d)&&f.required&&!has(a[f.id]))errors.push(f.label+' 선택 필요');
    const taskId=key.startsWith('task:')?key.slice(5):null;
    if(a.population==='positive'&&E.values(s).label_trusted!=='YES')warnings.push('입력된 양성 라벨의 실제 고장 의미는 별도 확인해야 합니다. 이 비율을 일반적인 고장 검출 성능으로 확대하지 않습니다.');
    const done=taskId?a.outcome==='done':key==='validation'?a.assessment==='performed':key==='decision'?false:a.progress==='performed';
    const planning=new Set(KB.recordRegistry.planningTaskIds||[]);
    if(done&&['none','unknown'].includes(a.evidence))errors.push('실제 수행·결과 확인에는 확인한 근거가 필요합니다. 근거가 없으면 보류를 선택하세요.');
    if(taskId&&done&&a.evidence==='plan'&&!planning.has(taskId))errors.push('계획만 검토했다면 분석 수행 완료 대신 보류로 기록하세요.');
    if(taskId&&done){
      const specific=KB.recordRegistry.taskFields[taskId].filter(f=>f.required&&f.type!=='number');
      if(specific.length&&specific.every(f=>{const x=a[f.id];return !has(x)||x==='unknown'||Array.isArray(x)&&x.every(v=>v==='unknown');}))errors.push('세부 결과가 모두 미확인입니다. 확인한 결과를 선택하거나 보류로 기록하세요.');
      if(taskId==='scope'){
        if(!E.values(s).unit)errors.push('판정 단위를 선택하거나 보류로 기록하세요.');
        if(Array.isArray(a.metrics))patch.target_metric=a.metrics.map(x=>fields.find(f=>f.id==='metrics').options.find(o=>o.value===x)?.label).join(' / ');
      }
      if(taskId==='audit'){if(['none','found'].includes(a.missing))patch.missing_checked='YES';else if(a.missing==='not_checked')patch.missing_checked='NO';else patch.missing_checked='UNKNOWN';}
      if(taskId==='segment'){
        if(['split','continuous'].includes(a.split)&&a.window_edge==='cross')errors.push('구간을 나누었다는 결과와 경계를 넘는 창 계산이 충돌합니다.');
        patch.segmented=['not_split','no_time'].includes(a.split)||a.window_edge==='cross'?'NO':['split','continuous'].includes(a.split)&&!['unknown',undefined].includes(a.gap_rule)&&['mask','short'].includes(a.window_edge)?'YES':'UNKNOWN';
        if(a.window_edge==='short')warnings.push('짧은 창의 RMS·특징은 고정 창과 다른 분포가 될 수 있습니다. 따로 평가하세요.');
      }
      if(taskId==='baseline'){
        if(['rms','ac_rms'].includes(a.signal_basis)&&E.values(s).time_series==='YES'&&E.values(s).segmented==='NO')errors.push('구간 경계 처리가 미충족입니다. RMS 수행 완료 전에 처리하거나 이 작업을 보류하세요.');
        patch.features_ready=a.feature_review==='reviewed'?'YES':['issues','not_checked'].includes(a.feature_review)?'NO':'UNKNOWN';
        if(a.reference==='normal_all')warnings.push('전체 정상 기준의 개발 집계입니다. 독립 Test 오경보율로 보고하지 않습니다.');
        if(a.reference==='mixed')warnings.push('기준에 이상·평가 자료가 섞였습니다. 자료 분할과 기준 보정을 다시 검토하세요.');
      }
      if(taskId==='period_check')patch.periodic=a.period_result==='candidate'?'YES':a.period_result==='absent'?'NO':'UNKNOWN';
      if(taskId==='cycle_check'){
        if(a.boundary==='stable'&&['single','each_selected'].includes(a.sensitivity))errors.push('고정 구간의 경계 안정성 주장과 선택 표본/단일 설정 비교가 충돌합니다.');
        if(a.boundary==='stable'&&a.sensitivity==='canonical'&&a.canonical_total===0)errors.push('고정 비교 후보가 0개이므로 매칭 안정성을 판정할 수 없습니다.');
        patch.cycle_valid=a.boundary==='unstable'?'NO':a.boundary==='stable'&&a.sensitivity==='canonical'?'YES':'UNKNOWN';
        if(!['plc','position'].includes(a.external))warnings.push('실제 Press Stroke 확정 근거가 없습니다. 신호 반복 후보의 검증으로 한정합니다.');
      }
      if(taskId==='stability'){
        if(a.stability_result==='stable'&&['mixed','not_defined'].includes(a.phase1))errors.push('동일 조건의 안정성 주장과 혼합·미정 기준이 충돌합니다.');
        patch.stable=a.stability_result==='unstable'?'NO':a.stability_result==='stable'&&a.phase1==='phase1'&&['addressed','none_found'].includes(a.dependence)?'YES':'UNKNOWN';
      }
      if(taskId==='coverage')patch.abstain_policy=['separate','none'].includes(a.unscored)?'YES':['as_fn','as_normal','dropped'].includes(a.unscored)?'NO':'UNKNOWN';
      if(taskId==='capability'&&a.capability_result==='capability'&&(a.assumptions!=='confirmed'||!['one','two'].includes(a.spec_review)||E.values(s).stable!=='YES'))errors.push('안정성·실제 규격·능력 전제를 확인하기 전에는 능력지수 해석을 보류하세요.');
      if(taskId==='coupling'&&a.support==='extrapolate')warnings.push('지원영역 밖 외삽이 포함됩니다. 범위 안 관계 이탈과 분리해 보고하세요.');
      if(taskId==='forecast'&&a.future==='future_used'){warnings.push('미래 정보가 일부 포함되어 온라인 예측 성능으로 볼 수 없습니다.');patch.temporal_split='NO';patch.leakage_checked='NO';}
      if(taskId==='quality_baseline'){patch.ms_quality=a.msa==='confirmed'?'YES':a.msa==='issues'?'NO':'UNKNOWN';patch.quality_data=a.quality_link==='linked'?'YES':a.quality_link==='none'?'NO':'UNKNOWN';}
      if(taskId==='modal_inputs'){if(a.modal_data?.includes('force'))patch.force_measured='YES';else if(a.modal_data?.includes('none'))patch.force_measured='NO';}
      if(taskId==='cycle_shape'&&a.template_source==='all')warnings.push('Template에 평가 자료가 포함되어 누수·기준 편향을 재검토해야 합니다.');
      if(taskId==='partial'&&['normal','fn'].includes(a.remaining))warnings.push('Full Cycle 밖을 자동 정상/FN으로 간주한 결과는 별도 분모·범위 검토가 필요합니다.');
    }
    function number(id){return fields.some(f=>f.id===id&&visible(f,d))&&finite(a[id])?a[id]:null;}
    const total=number('total'),ev=number('evaluated'),det=number('detected'),miss=number('missed'),un=number('unscored_count');
    for(const [n,label]of [[ev,'판정 가능'],[det,'검출'],[miss,'미검출'],[un,'미평가']])if(total!==null&&n!==null&&n>total)errors.push(label+' 수가 전체 대상 수보다 큽니다.');
    if(ev!==null&&det!==null&&det>ev)errors.push('검출 수가 판정 가능 수보다 큽니다.');
    if(ev!==null&&det!==null&&miss!==null&&det+miss>ev)errors.push('검출+미검출 수가 판정 가능 수보다 큽니다.');
    if(total!==null&&ev!==null&&un!==null&&ev+un!==total)errors.push('판정 가능+미평가 수가 전체 대상 수와 다릅니다.');
    if(a.population==='positive'&&ev!==null&&det!==null&&miss!==null&&det+miss!==ev)errors.push('양성 대상 평가에서는 검출+미검출 수가 판정 가능 수와 같아야 합니다.');
    if(total!==null&&total>0&&ev!==null)computed.coverage=ev/total;
    if(a.population==='positive'&&det!==null&&miss!==null&&det+miss>0)computed.positiveDetection=det/(det+miss);
    if(a.population==='positive'&&total!==null&&total>0&&det!==null)computed.confirmedYield=det/total;
    for(const [nId,dId,name]of [['cycle_rows','total_rows','cycleCoverage'],['canonical_matched','canonical_total','canonicalMatch']]){
      const n=number(nId),den=number(dId);if(n!==null&&den!==null&&n>den)errors.push('포함·매칭 수가 해당 전체 분모보다 큽니다.');if(n!==null&&den!==null&&den>0)computed[name]=n/den;
    }
    if(taskId&&['baseline','coverage'].includes(taskId)&&[total,ev,det,miss,un].some(x=>x!==null)&&!has(a.population))errors.push('수치의 대상이 양성만인지 전체 혼합인지 선택하세요.');
    if(key==='validation'){
      const goodSplit=['event','date','asset'].includes(a.split_unit),fixed=['calibration','train'].includes(a.threshold),unscored=['separate','none'].includes(a.unscored);
      const independent=['heldout','new'].includes(a.test_source)&&a.fit_scope==='train'&&fixed&&goodSplit;
      patch.test_set=independent?'YES':['development','none'].includes(a.test_source)||a.threshold==='test_tuned'||a.fit_scope==='all'?'NO':'UNKNOWN';
      patch.threshold_fixed=fixed?'YES':['test_tuned','not_fixed'].includes(a.threshold)?'NO':'UNKNOWN';
      patch.label_trusted=a.label_trust==='verified'?'YES':a.label_trust==='none'?'NO':'UNKNOWN';
      patch.abstain_policy=unscored?'YES':['as_normal','as_fn','dropped'].includes(a.unscored)?'NO':'UNKNOWN';
      patch.leakage_checked=a.fit_scope==='all'||a.threshold==='test_tuned'||a.split_unit==='row'&&E.values(s).time_series==='YES'?'NO':goodSplit&&a.fit_scope==='train'&&fixed&&a.checks?.includes('leakage_audit')?'YES':'UNKNOWN';
      if(a.assessment==='performed'&&a.evidence==='plan')errors.push('평가 계획만으로 실제 평가 수행을 기록할 수 없습니다.');
      if(a.assessment==='performed'&&a.test_source==='none')errors.push('평가 자료가 없으면 실제 평가 수행 대신 개발 정리 또는 평가 보류를 선택하세요.');
      if(a.split_unit==='segment')warnings.push('Segment 분할은 같은 사건·날짜의 의존성을 자동 제거하지 않습니다. 독립 사건 평가와 구분하세요.');
      if(a.threshold==='test_tuned')warnings.push('Test 결과로 임계값을 바꿨으므로 같은 Test는 독립 최종 평가가 아닙니다.');
      if(a.split_unit==='row'&&E.values(s).time_series==='YES')warnings.push('시계열 행 무작위 분할은 같은 사건·중첩 창의 누수 위험이 있습니다.');
      if(!unscored)warnings.push('미평가의 별도 처리 정책을 먼저 정리하세요. 자동 정상/FN 대입은 하지 않습니다.');
      warnings.push(independent?'독립 평가 설계 조건을 선택했습니다. 실제 독립성·수행·라벨 적합성은 근거 자료로 별도 검증해야 합니다.':'현재는 개발 평가·제약 평가 또는 평가 보류 범위로 정리합니다.');
    }
    if(key==='decision')warnings.push(E.values(s).cause_validated==='YES'?'원인 검증의 실제 근거·조건 범위를 확인하고 조치를 계획하세요.':'원인·개입 효과가 검증되지 않았습니다. 선택한 대상은 점검 후보·계획이며 확정 고장 원인이 아닙니다.');
    const lines=[];if(taskId)lines.push(OUTCOME[a.outcome]||'작업 상태 미선택');
    for(const f of fields)if(visible(f,d)&&has(a[f.id]))lines.push(f.label+' '+textFor(f,a[f.id]));
    const metricNames={coverage:'전체 판정 Coverage',positiveDetection:'판정 가능 양성의 검출 비율',confirmedYield:'전체 양성 검출 확인 수율',cycleCoverage:'Full Cycle 고유 행 Coverage',canonicalMatch:'고정 후보 매칭률'};
    for(const [id,value]of Object.entries(computed))lines.push(metricNames[id]+': '+(value*100).toFixed(2)+'%');
    if(d.note.trim())lines.push('선택 메모: '+d.note.trim());
    for(const w of warnings)lines.push('해석 제한: '+w);
    lines.push('입력한 선택·수치는 사용자 확인 기록이며 원본·고장·개입 효과를 자동 검증하지 않습니다.');
    return {data:d,errors:[...new Set(errors)],warnings:[...new Set(warnings)],patch,computed,text:lines.join('\n'),valid:errors.length===0};
  }
  function applyPatch(s,patch){for(const [id,value]of Object.entries(patch))G.setFact(s,id,value);}
  function commitTask(s,id,manual=''){
    const key='task:'+id,p=summarize(s,key,draft(s,key));
    if(draft(s,key).manualMode&&manual.trim()&&!Object.values(draft(s,key).answers).some(has)){
      const next=E.copy(s);G.record(next,id,manual,'done');next.guide.taskRecords[id].origin='legacy_text';return next;
    }
    if(!p.valid){if(draft(s,key).manualMode&&manual.trim()){
      // Explicit legacy text remains an optional escape hatch, never the default form path.
      const next=E.copy(s);G.record(next,id,manual,draft(s,key).answers.outcome||'done');next.guide.taskRecords[id].origin='legacy_text';return next;
    }throw Error(p.errors.join(' / '));}
    const next=E.copy(s);G.record(next,id,p.text,p.data.answers.outcome);applyPatch(next,p.patch);
    const rec=next.guide.taskRecords[id];rec.revision=next.revision;rec.signature=G.signature(next,id);rec.structured=p.data;rec.origin='structured_selection';E.attachRecordEvidence(next,'task',id,rec,s.guide?.taskRecords[id]||null);return next;
  }
  function commitValidation(s,manual=''){
    const p=summarize(s,'validation',draft(s,'validation'));
    if(!p.valid){if(draft(s,'validation').manualMode&&manual.trim()){const next=E.copy(s);G.ensure(next).validationText=manual.trim();return next;}throw Error(p.errors.join(' / '));}
    const next=E.copy(s);applyPatch(next,p.patch);G.ensure(next).validationText=p.text;next.guide.validationRecord={data:p.data,origin:'structured_selection',revision:next.revision};E.attachRecordEvidence(next,'validation','validation',next.guide.validationRecord,s.guide?.validationRecord||null);return next;
  }
  function commitDecision(s,manual=''){
    const p=summarize(s,'decision',draft(s,'decision'));
    if(!p.valid){if(draft(s,'decision').manualMode&&manual.trim()){const next=E.copy(s);G.ensure(next).decisionText=manual.trim();return next;}throw Error(p.errors.join(' / '));}
    const next=E.copy(s);next.guide.decisionText=p.text;next.guide.decisionRecord={data:p.data,origin:'structured_selection',revision:next.revision};E.attachRecordEvidence(next,'decision','decision',next.guide.decisionRecord,s.guide?.decisionRecord||null);return next;
  }
  function expertRecord(s,key,manual=''){
    const p=summarize(s,key,draft(s,key));
    if(!p.valid){if(draft(s,key).manualMode&&manual.trim())return {text:manual.trim(),revision:s.revision,origin:'legacy_text'};throw Error(p.errors.join(' / '));}
    const rec={text:p.text,revision:s.revision,completed:p.data.answers.progress==='performed',structured:p.data,origin:'structured_selection'};return key.startsWith('method:')?E.stampEvidence(s,key.slice(7),rec):rec;
  }
  function useKampReference(s,key){
    if(s.presetId!=='kamp')throw Error('현재 KAMP Preset에서만 감사 참고값을 불러올 수 있습니다.');
    if(key==='task:baseline'){const d=empty(key);Object.assign(d.answers,{outcome:'done',evidence:'kamp_audit',signal_basis:'rms',reference:'normal_all',finding:'outside',feature_review:'reviewed',window_n:10,population:'positive',total:600,evaluated:428,detected:235,missed:193,unscored_count:172});s.recordForms??={};s.recordForms[key]=validateRecordPayload(KB,key,d);return;}
    if(key==='task:partial'){const d=empty(key);Object.assign(d.answers,{outcome:'done',evidence:'kamp_audit',row_union:'union',remaining:'separate_abstain',cycle_rows:126,total_rows:600});s.recordForms??={};s.recordForms[key]=validateRecordPayload(KB,key,d);return;}
    throw Error('해당 작업에는 자동 적용할 KAMP 수치 묶음이 없습니다.');
  }
  return {empty,draft,visible,set,toggle,textFor,summarize,commitTask,commitValidation,commitDecision,expertRecord,useKampReference};
}


// 10 RENDER_ENGINE. Scoped DOM/SVG/CSS; Dataview is the only Obsidian plugin dependency.
