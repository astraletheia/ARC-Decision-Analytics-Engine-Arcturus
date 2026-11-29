function mountEDSS(E,host,appContext){
  'use strict';
  const {KB,CONFIG,C,M}=E;
  const G=createGuidedFlow(E),S=createStructuredRecords(E,G);let recordErrors={},guideDraft='',guideDraftTask=null,guideOutcome='done',guideErrors={};
  const doc=host.ownerDocument, instance='edss-'+Math.random().toString(36).slice(2,10);
  const root=doc.createElement('div');root.id=instance;root.className='edss-widget';host.replaceChildren(root);
  // These controls belong to the widget, not Obsidian Markdown task editing. Keep native defaults.
  root.addEventListener('click',event=>event.stopPropagation());
  root.addEventListener('change',event=>event.stopPropagation());
  root.addEventListener('keydown',event=>{if(event.target?.type==='checkbox')event.stopPropagation();});
  let state=E.preset(CONFIG.defaultPreset),filters={q:'',status:'all',domain:'all',priority:'all',sort:'priority',page:0,scope:'all',gate:'all',purpose:'all',kamp:'all',relevance:'all'},selected=null,errors={};
  const node=(tag,text,cls,parent)=>{const e=doc.createElement(tag);if(text!==undefined&&text!==null)e.textContent=text;if(cls)e.className=cls;if(parent)parent.append(e);return e;};
  const button=(parent,text,fn,cls='')=>{const b=node('button',text,cls,parent);b.type='button';b.addEventListener('click',fn);return b;};
  const small=(p,t)=>node('div',t,'edss-small',p);
  const fmt=(x,d=3)=>typeof x==='number'&&Number.isFinite(x)?x.toLocaleString('ko-KR',{maximumFractionDigits:d}):'—';
  const pct=x=>typeof x==='number'&&Number.isFinite(x)?(100*x).toFixed(1)+'%':'—';
  const statusText=s=>CONFIG.statusLabels[s]||s;
  const triText={YES:'충족',NO:'미충족',UNKNOWN:'미확인',NA:'해당 없음'};
  const style=node('style');style.textContent=String.raw`
.EDSS{--ed-bg:var(--background-primary,#fff);--ed-secondary:var(--background-secondary,#f5f5f5);--ed-fg:var(--text-normal,#202124);--ed-muted:var(--text-muted,#6b7280);--ed-line:var(--background-modifier-border,#d5d8dc);--ed-green:#37825d;--ed-amber:#b88724;--ed-gray:#858b95;--ed-red:#b95757;color:var(--ed-fg);font-family:var(--font-interface,system-ui,sans-serif);font-size:14px;line-height:1.6;max-width:1500px;margin:auto;contain:style;overflow-anchor:none;}
.EDSS *{box-sizing:border-box}.EDSS h2,.EDSS h3,.EDSS h4{margin:0!important;padding:0!important;font-family:inherit;line-height:1.5}.EDSS h2{font-size:24px;letter-spacing:-.04em}.EDSS h3{font-size:16px}.EDSS h4{font-size:14px}.EDSS p{margin:8px 0}.EDSS .edss-eyebrow{font-size:10px;letter-spacing:.18em;color:var(--ed-muted);font-weight:700}.EDSS .edss-top{padding:20px 0 16px;border-bottom:2px solid var(--ed-fg)}.EDSS .edss-flex{display:flex;align-items:center;gap:8px;flex-wrap:wrap}.EDSS .edss-between{justify-content:space-between}.EDSS .edss-small{font-size:11px;color:var(--ed-muted);line-height:1.6;overflow-wrap:anywhere}.EDSS .edss-panel{padding:16px;border:1px solid var(--ed-line);border-radius:9px;background:var(--ed-bg);margin:12px 0}.EDSS .edss-grid{display:grid;grid-template-columns:repeat(3,minmax(0,1fr));gap:12px}.EDSS .edss-grid-2{display:grid;grid-template-columns:repeat(2,minmax(0,1fr));gap:12px}.EDSS .edss-metrics{display:grid;grid-template-columns:repeat(5,minmax(0,1fr));gap:8px;margin:16px 0}.EDSS .edss-metric{padding:12px;border:1px solid var(--ed-line);border-radius:8px}.EDSS .edss-number{font-size:25px;font-weight:650;letter-spacing:-.04em;line-height:1.4}.EDSS .edss-badge{display:inline-block;white-space:nowrap;padding:2px 7px;border:1px solid currentColor;border-radius:5px;font-size:10px;line-height:1.6}.EDSS .edss-ready{color:var(--ed-green)}.EDSS .edss-conditional{color:var(--ed-amber)}.EDSS .edss-unknown,.EDSS .edss-na{color:var(--ed-gray)}.EDSS .edss-blocked{color:var(--ed-red)}.EDSS button{font-family:inherit;cursor:pointer;border:1px solid var(--ed-line);border-radius:5px;padding:5px 10px;height:auto;white-space:normal;background:var(--ed-secondary);color:var(--ed-fg);box-shadow:none;line-height:1.5;font-size:12px}.EDSS button:hover{border-color:var(--ed-muted)}.EDSS button.edss-active{background:var(--ed-fg);color:var(--ed-bg)}.EDSS button:focus-visible,.EDSS input:focus-visible,.EDSS select:focus-visible,.EDSS textarea:focus-visible{outline:2px solid var(--ed-muted);outline-offset:2px}.EDSS input,.EDSS select,.EDSS textarea{font-family:inherit;color:var(--ed-fg);background:var(--ed-bg);border:1px solid var(--ed-line);border-radius:5px;max-width:100%;padding:6px 8px;font-size:12px;height:auto;box-shadow:none}.EDSS input[type=number]{width:130px}.EDSS input[type=text]{width:100%}.EDSS textarea{width:100%;min-height:80px;resize:vertical}.EDSS .edss-inputrow{display:grid;grid-template-columns:minmax(160px,1fr) minmax(130px,180px);gap:16px;align-items:start;padding:10px 0;border-bottom:1px solid var(--ed-line)}.EDSS .edss-inputrow:last-child{border:0}.EDSS label{font-size:12px;font-weight:550}.EDSS summary{cursor:pointer;list-style-position:inside;font-size:13px;font-weight:600}.EDSS details.edss-panel{padding:12px 16px}.EDSS details[open]>summary{margin-bottom:10px}.EDSS .edss-inputs{max-height:600px;overflow:auto;padding-right:8px}.EDSS .edss-gates{display:grid;grid-template-columns:repeat(5,minmax(0,1fr));gap:6px;margin-top:12px}.EDSS .edss-gate{padding:9px;text-align:left;min-height:62px;font-size:11px;border-radius:5px;display:block;width:100%}.EDSS .edss-gate strong{display:block}.EDSS .edss-current{border:2px solid var(--ed-fg)!important}.EDSS .edss-bar{height:7px;background:var(--ed-secondary);border-radius:5px;display:flex;overflow:hidden;margin:6px 0}.EDSS .edss-bar span{display:block;height:100%;min-width:0}.EDSS .edss-tablewrap{overflow:auto;max-height:630px;margin-top:12px;border:1px solid var(--ed-line);border-radius:6px}.EDSS table{width:100%;border-collapse:collapse;margin:0!important;font-size:12px;table-layout:auto;line-height:1.5}.EDSS th{background:var(--ed-secondary);position:sticky;top:0;z-index:1;white-space:nowrap}.EDSS th,.EDSS td{padding:10px!important;border:0!important;border-bottom:1px solid var(--ed-line)!important;text-align:left;vertical-align:top}.EDSS td.edss-method{min-width:210px;max-width:420px}.EDSS td.edss-method button{background:none;padding:0;border:0;text-align:left;font-weight:600;font-size:12px}.EDSS tr.edss-selected{background:var(--ed-secondary)}.EDSS .edss-count{font-size:10px;color:var(--ed-muted)}.EDSS .edss-list{padding:0;margin:10px 0;list-style:none}.EDSS .edss-list li{padding:8px 0;border-bottom:1px solid var(--ed-line);font-size:12px;overflow-wrap:anywhere}.EDSS .edss-list li:last-child{border:0}.EDSS .edss-list a{color:inherit}.EDSS .edss-detail{border-left:3px solid var(--ed-fg)}.EDSS .edss-detail .edss-grid-2{gap:24px}.EDSS .edss-rule{padding:6px 8px;border-left:2px solid currentColor;margin:6px 0;font-size:12px;overflow-wrap:anywhere}.EDSS .edss-value{font-variant-numeric:tabular-nums;text-align:right;white-space:nowrap}.EDSS .edss-flash{min-height:22px;font-size:12px;padding-top:6px}.EDSS .edss-banner{padding:10px 12px;background:var(--ed-secondary);border-radius:5px;margin:10px 0;font-size:12px;overflow-wrap:anywhere}.EDSS .edss-chips{display:flex;gap:5px;flex-wrap:wrap}.EDSS svg{display:block;width:100%;height:auto;max-height:100px}.EDSS .edss-sr{position:absolute;width:1px;height:1px;padding:0;overflow:hidden;clip:rect(0,0,0,0);white-space:nowrap}.EDSS a{overflow-wrap:anywhere}.EDSS .edss-footer{padding:16px 0;border-top:1px solid var(--ed-line);font-size:11px;color:var(--ed-muted)}.EDSS .edss-textarea-code{font-family:var(--font-monospace,monospace);font-size:11px;min-height:160px}.EDSS .edss-error{color:var(--ed-red);font-size:11px;overflow-wrap:anywhere}.EDSS .edss-empty{padding:24px;text-align:center;color:var(--ed-muted)}
@media(max-width:800px){.EDSS .edss-grid,.EDSS .edss-grid-2{grid-template-columns:1fr}.EDSS .edss-metrics{grid-template-columns:repeat(3,minmax(0,1fr))}.EDSS .edss-gates{grid-template-columns:repeat(3,minmax(0,1fr))}.EDSS h2{font-size:21px}.EDSS .edss-inputrow{grid-template-columns:minmax(120px,1fr) minmax(100px,130px);gap:10px}.EDSS input[type=number]{width:100%}}
.EDSS .edss-guide{border:1.5px solid var(--ed-fg);padding:22px}.EDSS .edss-guide-title{font-size:21px;margin:18px 0 8px!important}.EDSS .edss-guide-choices{display:grid;grid-template-columns:repeat(2,minmax(0,1fr));gap:10px;margin:14px 0}.EDSS button.edss-guide-choice{display:block;text-align:left;min-height:86px;padding:15px;background:var(--ed-bg);border-radius:7px}.EDSS button.edss-guide-choice strong{display:block;font-size:14px;margin-bottom:5px}.EDSS button.edss-guide-choice-selected,.EDSS button.edss-guide-choice-primary{border:2px solid var(--ed-fg);background:var(--ed-secondary)}.EDSS .edss-guide-map{display:grid;grid-template-columns:repeat(3,minmax(0,1fr));gap:5px;margin:16px 0 20px}.EDSS .edss-guide-step{display:flex;align-items:center;text-align:left;gap:8px;padding:8px;border:1px solid var(--ed-line);border-radius:5px;min-height:40px}.EDSS .edss-guide-step b{font-size:13px}.EDSS button.edss-guide-step:disabled{opacity:.5;cursor:default}.EDSS .edss-guide-current{border:2px solid var(--ed-fg);background:var(--ed-secondary)}.EDSS .edss-guide-past{color:var(--ed-muted)}.EDSS .edss-guide-explain{border-left:3px solid var(--ed-fg);padding:10px 13px;margin:15px 0;background:var(--ed-secondary);font-size:13px}.EDSS .edss-guide-explain strong{font-size:13px}.EDSS .edss-guide-actions{padding-left:24px;margin:18px 0}.EDSS .edss-guide-actions li{padding:6px 0;font-size:14px;line-height:1.7}.EDSS .edss-guide-more{border-top:1px solid var(--ed-line);padding:12px 0;margin:10px 0}.EDSS .edss-guide-work-progress{display:flex;gap:5px;flex-wrap:wrap;margin:10px 0}.EDSS .edss-guide-work-item{border:1px solid var(--ed-line);padding:4px 7px;border-radius:5px;font-size:10px;color:var(--ed-muted)}.EDSS .edss-guide-work-current{border:2px solid var(--ed-fg);color:var(--ed-fg)}.EDSS .edss-guide-history{padding:10px 0;border-bottom:1px solid var(--ed-line);font-size:12px}.EDSS .edss-guide svg.edss-guide-svg{max-height:none;margin:14px 0}.EDSS .edss-guide textarea{min-height:110px;margin:12px 0}.EDSS .edss-guide .edss-eyebrow{overflow-wrap:anywhere}.EDSS [hidden]{display:none!important}
@media(max-width:600px){.EDSS .edss-guide{padding:14px}.EDSS .edss-guide-choices{grid-template-columns:1fr}.EDSS .edss-guide-title{font-size:18px}.EDSS .edss-guide-map{grid-template-columns:repeat(3,minmax(0,1fr))}.EDSS .edss-guide-step{gap:4px;padding:5px}.EDSS .edss-guide-step .edss-small{font-size:10px}}
.EDSS .edss-record-form{border:1px solid var(--ed-line);border-radius:8px;padding:14px;margin:15px 0}.EDSS .edss-record-fields{display:grid;grid-template-columns:repeat(2,minmax(0,1fr));gap:12px;margin:14px 0}.EDSS .edss-record-field{padding:9px;border:1px solid var(--ed-line);border-radius:5px;min-width:0}.EDSS .edss-record-title{display:block;margin-bottom:5px}.EDSS .edss-record-field select{width:100%;margin-top:6px;min-height:36px}.EDSS .edss-record-checks{display:grid;grid-template-columns:1fr;gap:5px;margin-top:8px}.EDSS .edss-record-check{display:flex;align-items:flex-start;gap:7px;font-weight:400;cursor:pointer;font-size:12px}.EDSS .edss-record-check input[type=checkbox]{appearance:auto!important;-webkit-appearance:checkbox!important;width:16px!important;height:16px!important;min-width:16px;flex:0 0 16px;margin:3px 0 0;opacity:1!important;accent-color:var(--ed-fg)}.EDSS .edss-choice-checkbox::before,.EDSS .edss-choice-checkbox::after{content:none!important}.EDSS .edss-record-checked{background:var(--ed-secondary);outline:1px solid var(--ed-line);border-radius:4px}.EDSS .edss-choice-state{margin-left:auto;white-space:nowrap;font-size:10px;color:var(--ed-green)}.EDSS .edss-record-preview{background:var(--ed-secondary);border-left:3px solid var(--ed-fg);padding:12px;margin-top:12px}.EDSS .edss-record-preview pre,.EDSS .edss-record-old{white-space:pre-wrap;overflow-wrap:anywhere;font:12px/1.7 var(--font-interface,system-ui);padding:0;margin:7px 0;background:transparent;border:none}.EDSS .edss-record-errors{margin:8px 0}.EDSS .edss-record-form textarea{min-height:70px}.EDSS .edss-record-old{max-height:250px;overflow:auto}
@media(max-width:650px){.EDSS .edss-record-fields{grid-template-columns:1fr}.EDSS .edss-record-form{padding:10px}}
@media(prefers-reduced-motion:reduce){.EDSS *{scroll-behavior:auto!important}}
`.replaceAll('.EDSS','#'+instance);root.append(style);
  const content=node('div',null,'',root);
  let v2View,scopePanel,decisionPanel;
  let guideBox,expertBox,planText,topMetrics,notice,gateBox,gateDetail,summaryBox,tableBox,detailBox,gapsBox,limitBox,domainBox,calcBox,engineeringBox,planBox,flash,inputControls;
  let evaluation,priorities,priorityMap;
  function message(text,error=false){flash.textContent=text;flash.className='edss-flash'+(error?' edss-error':'');}
  function box(parent,title,sub){const p=node('section',null,'edss-panel',parent);node('h3',title,'',p);if(sub)small(p,sub);return p;}
  function badge(p,s){return node('span',statusText(s),'edss-badge edss-'+s,p);}
  function select(parent,id,choices,value,fn){const s=node('select',null,'',parent);s.setAttribute('aria-label',id);for(const [v,t]of choices){const o=node('option',t,'',s);o.value=v;}s.value=value;s.addEventListener('change',()=>fn(s.value));return s;}
  function field(parent,c){
    const row=node('div',null,'edss-inputrow',parent),left=node('div',null,'',row);const label=node('label',c.name+(c.unit?' ['+c.unit+']':''),'',left);const id=instance+'-'+c.id;label.htmlFor=id;
    small(left,c.criteria);if(c.description)small(left,'예: '+c.description);
    const right=node('div',null,'',row);let input;
    function change(value){const previous=E.values(state)[c.id];try{E.scope.set(state,c.id,value,{level:state.editorLevel||'project',methodId:state.editorMethodId||'S06'});if(state.editorLevel!=='method'&&E.values(state)[c.id]!==previous)G.externalChange(state,c.id);delete errors[c.id];err.textContent='';state.revision++;filters.page=0;refresh();}catch(e){errors[c.id]=e.message;err.textContent=e.message;E.scope.set(state,c.id,null,{level:state.editorLevel||'project',methodId:state.editorMethodId||'S06'});if(state.editorLevel!=='method')G.externalChange(state,c.id);state.revision++;refresh();}}
    if(c.inputType==='tri')input=select(right,c.name,Object.entries(triText).map(([a,b])=>[a,b]),E.values(state)[c.id],change);
    else if(c.inputType==='select')input=select(right,c.name,[['','미확인'],...c.choices],E.values(state)[c.id]||'',change);
    else {input=node('input',null,'',right);input.type=c.inputType==='number'?'number':'text';input.value=E.values(state)[c.id]??'';if(c.inputType==='number'){input.step=c.integer?'1':'any';if(c.min!==undefined)input.min=c.min;if(c.max!==undefined)input.max=c.max;}input.addEventListener('change',()=>change(input.value));}
    input.id=id;const err=node('div',null,'edss-error',right);if(errors[c.id])err.textContent=errors[c.id];
    inputControls[c.id]=input;
  }
  function build(){
    content.replaceChildren();inputControls={};selected=null;recordErrors={};guideDraft='';guideDraftTask=null;guideOutcome='done';
    const top=node('div',null,'edss-top',content);node('div','ALT / ENGINEERING DECISION SYSTEM','edss-eyebrow',top);
    const line=node('div',null,'edss-flex edss-between',top);node('h2','제조데이터 의사결정','',line);small(line,'질문 → 경로 → 현재 작업 · v'+KB.version);
    small(top,'질문에 답하며 현재 할 일 하나씩 · 근거·판단·현재 작업 · 전체 방법과 조건은 전문가 보기');
    scopePanel=node('details',null,'edss-panel',content);scopePanel.setAttribute('data-edss-view-key','v2:scope');decisionPanel=node('section',null,'edss-panel',content);guideBox=node('section',null,'edss-panel edss-guide',content);expertBox=node('details',null,'edss-panel',content);node('summary','전문가 보기 · 전체 조건·180개 항목·계산기','',expertBox);const legacy=node('div',null,'',expertBox);
    const controls=node('div',null,'edss-flex',legacy);const presetChoices=KB.presets.map(p=>[p.id,p.name]);if(state.presetId==='imported')presetChoices.unshift(['imported','불러온 JSON 설정']);select(controls,'프로젝트 Preset',presetChoices,state.presetId,id=>{if(id==='imported')return;state=E.preset(id);filters={q:'',status:'all',domain:'all',priority:'all',sort:'priority',page:0,scope:'all',gate:'all',purpose:'all',kamp:'all',relevance:'all'};errors={};build();});
    button(controls,'빈 프로젝트로 초기화',()=>{state=E.preset('blank');filters={...filters,q:'',status:'all',domain:'all',priority:'all',page:0,scope:'all',gate:'all',purpose:'all',kamp:'all',relevance:'all'};errors={};build();});
    button(controls,'현재 계획 보기',()=>{planText.value=G.ensure(state).active?G.exportPlan(state):E.exportMarkdown(state);planBox.open=true;});
    notice=node('div',null,'edss-banner',legacy);flash=node('div',null,'edss-flash',content);flash.setAttribute('role','status');flash.setAttribute('aria-live','polite');topMetrics=node('div',null,'edss-metrics',legacy);
    summaryBox=box(legacy,'지금 할 일','적용성은 입력 조건에 대한 판단입니다. 아래 순서는 선행 관계를 고려하며 실제 분석은 별도로 수행합니다.');
    const input= node('details',null,'edss-panel',legacy);node('summary','조건 입력 · 선택한 계층과 범위에 반영','',input);
    const search=node('input',null,'',input);search.type='text';search.placeholder='조건 이름·ID·예시 검색';search.setAttribute('aria-label','공통 조건 검색');
    const list=node('div',null,'edss-inputs',input);const groupDetails=[];
    KB.groups.filter(g=>!g.id.startsWith('calc_')).forEach(g=>{
      const d=node('details',null,'edss-panel',list);node('summary',g.name,'',d);const rows=[];
      KB.conditions.filter(c=>c.domain===g.id).forEach(c=>{field(d,c);rows.push({el:d.lastElementChild,c});});groupDetails.push({d,rows});
    });
    search.addEventListener('input',()=>{const q=search.value.toLowerCase();groupDetails.forEach(({d,rows})=>{let count=0;rows.forEach(({el,c})=>{el.hidden=!!q&&!JSON.stringify(c).toLowerCase().includes(q);if(!el.hidden)count++;});d.hidden=!count;if(q)d.open=!!count;});});
    const gatePanel=box(legacy,'Gate 진행 현황','입력 준비도와 실제 완료 기록을 구분합니다. 완료하려면 검토한 산출물·근거를 직접 기록하세요.');gateBox=node('div',null,'edss-gates',gatePanel);gateDetail=node('div',null,'',gatePanel);
    const master=box(legacy,'Master Decision Table','방법 이름을 누르면 전제·근거·대안·Python 구현 방향을 확인할 수 있습니다.');
    const f=node('div',null,'edss-flex',master);const q=node('input',null,'',f);q.type='text';q.placeholder='방법·근거·ID 검색';q.setAttribute('aria-label','방법 검색');q.style.maxWidth='260px';q.value=filters.q;
    q.addEventListener('input',()=>{filters.q=q.value;filters.page=0;renderTable();});
    select(f,'적용성 필터',[['all','전체 판정'],...Object.entries(CONFIG.statusLabels)],filters.status,v=>{filters.status=v;filters.page=0;renderTable();});
    select(f,'도메인 필터',[['all','전체 분야'],...KB.domains.map(d=>[d.id,d.name])],filters.domain,v=>{filters.domain=v;filters.page=0;renderTable();});
    select(f,'우선순위 필터',[['all','전체 우선순위'],['P0','P0 선행'],['P1','P1 핵심'],['P2','P2 보조'],['P3','P3 심화'],['Deferred','보류']],filters.priority,v=>{filters.priority=v;filters.page=0;renderTable();});
    select(f,'정렬',[['priority','우선순위 순'],['gate','Gate 순'],['name','이름 순'],['status','판정 순'],['pipeline','분석 의존 순서']],filters.sort,v=>{filters.sort=v;renderTable();});
    select(f,'착수 범위',[['all','모든 방법'],['now','현재 착수 가능'],['waiting','선행 기록 대기']],filters.scope,v=>{filters.scope=v;filters.page=0;renderTable();});
    const advanced=node('details',null,'',master);node('summary','상세 필터 · Gate / 목적 / KAMP / 현재 프로젝트 연관','',advanced);const af=node('div',null,'edss-flex',advanced);
    select(af,'Gate 필터',[['all','전체 Gate'],...KB.gates.map(g=>[g.id,g.id+' '+g.name])],filters.gate,v=>{filters.gate=v;filters.page=0;renderTable();});
    select(af,'분석 목적 필터',[['all','전체 목적'],...C.get('goal').choices],filters.purpose,v=>{filters.purpose=v;filters.page=0;renderTable();});
    select(af,'KAMP 구현 여부',[['all','KAMP 전체'],['existing','기존 KAMP 구현 확인'],['candidate','KAMP 추가 검토 후보']],filters.kamp,v=>{filters.kamp=v;filters.page=0;renderTable();});
    select(af,'프로젝트 연관 필터',[['all','모든 목적 연관'],['related','현재 목적 연관 태그']],filters.relevance,v=>{filters.relevance=v;filters.page=0;renderTable();});
    tableBox=node('div',null,'',master);detailBox=node('div',null,'',legacy);
    const bottom=node('div',null,'edss-grid-2',legacy);gapsBox=box(bottom,'추가 필요 정보','영향 방법 수와 목적 관련성을 합산한 조사 우선순위. 통계적 확률 점수는 아닙니다.');limitBox=box(bottom,'해석상의 한계','L0 존재 → L1 현상 → L2 통계 관계 → L3 물리 후보 → L4 원인 검증 → L5 개입 효과');
    domainBox=box(legacy,'분야별 적용성','초록 적용 가능 · 주황 조건부 · 회색 미확인·해당 없음 · 빨강 필수 미충족. 아래 그래프는 공통 입력의 규칙 판정 분포입니다.');
    const cal=node('details',null,'edss-panel',legacy);node('summary','연동 계산기 · DSP / 진동 / 통계 / SQC / 검출 성능','',cal);
    small(cal,'계산은 현재 범위의 입력 요약값에 적용됩니다. 성능 계산기의 수동 혼동행렬은 방법별 결과 수치와 별도입니다. 서로 다른 모델·분모를 섞지 마세요. 공란·0 분모는 —로 표시합니다.');
    const cg=node('div',null,'edss-grid-2',cal);
    KB.groups.filter(g=>g.id.startsWith('calc_')).forEach(g=>{const d=node('details',null,'edss-panel',cg);node('summary',g.name,'',d);KB.conditions.filter(c=>c.domain===g.id).forEach(c=>field(d,c));});
    calcBox=node('div',null,'',cal);engineeringBox=box(legacy,'판정에서 점검·조치로','모델 경보에서 확인할 증거와 다음 조치를 연결합니다. 자동 설비 제어는 없습니다.');
    planBox=node('details',null,'edss-panel',content);node('summary','결과 내보내기 · 설정 불러오기','',planBox);small(planBox,'입력·진행 기록은 메모리에만 있습니다. 페이지 새로고침·Streamlit 재실행 시 초기화될 수 있으므로 필요한 때 직접 복사해 저장하세요.');
    const exportButtons=node('div',null,'edss-flex',planBox);button(exportButtons,'분석 계획 Markdown 생성',()=>{planText.value=G.ensure(state).active?G.exportPlan(state):E.exportMarkdown(state);message('분석 계획을 생성했습니다. 복사하거나 직접 선택해 저장할 수 있습니다.');});button(exportButtons,'설정 JSON 생성',()=>{planText.value=E.exportJSON(state);message('현재 입력과 완료 기록을 JSON으로 생성했습니다.');});button(exportButtons,'텍스트 복사',async()=>{if(!planText.value){message('먼저 Markdown 또는 JSON을 생성하세요.',true);return;}try{await doc.defaultView.navigator.clipboard.writeText(planText.value);message('복사했습니다. 저장할 노트에 직접 붙여넣으세요.');}catch{planText.focus();planText.select();message('자동 복사가 허용되지 않았습니다. 선택된 텍스트를 Ctrl+C로 복사하세요.');}});
    button(exportButtons,'JSON 붙여넣기 적용',()=>{try{const next=E.importJSON(planText.value);state=next;errors={};build();planBox.open=true;message('JSON을 불러왔습니다.');}catch(e){message('불러오기 실패: '+e.message,true);}});
    button(exportButtons,'내부 자가 점검',()=>{const t=E.selfTest();planText.value=t.map(x=>(x.pass?'PASS':'FAIL')+' · '+x.name+(x.error?' · '+x.error:'')).join('\n');message(`${t.filter(x=>x.pass).length}/${t.length}개 자가 점검 통과`);});
    planText=node('textarea',null,'edss-textarea-code',planBox);planText.setAttribute('aria-label','Markdown 또는 설정 JSON');planText.placeholder='설정 JSON을 여기에 붙여넣거나, 생성 버튼으로 현재 결과를 표시하세요.';

    const foot=node('div',null,'edss-footer',content);foot.textContent='실행 가능성 ≠ 분석 완료 ≠ 검증된 고장 원인.  '+KB.methods.filter(m=>m.maturity==='추가 검토').length+'개 방법군은 상세 설계 추가 검토 표시.  파일·Properties·Vault 자동 저장 없음.';
    refresh();
  }
  // Preserve the host pane as well as document scrolling; Obsidian scrolls an ancestor pane.
  function preserveView(update){
    const containers=[];const add=e=>{if(e&&!containers.some(x=>x.el===e)&&typeof e.scrollTop==='number')containers.push({el:e,top:e.scrollTop,left:e.scrollLeft||0});};
    for(let p=host;p;p=p.parentElement)add(p);add(doc.scrollingElement);
    root.querySelectorAll('div').forEach(e=>{if(e.scrollTop||e.scrollLeft)add(e);});
    const details=new Map();root.querySelectorAll('details').forEach((e,i)=>details.set(e.getAttribute('data-edss-view-key')||('detail-'+i+':'+e.querySelectorAll('summary')[0]?.textContent),e.open));
    const active=doc.activeElement,focus=active&&root.contains?.(active)&&['INPUT','SELECT','TEXTAREA'].includes(active.tagName)?{id:active.id,label:active.getAttribute('aria-label')}:null;
    const result=update();
    root.querySelectorAll('details').forEach((e,i)=>{const key=e.getAttribute('data-edss-view-key')||('detail-'+i+':'+e.querySelectorAll('summary')[0]?.textContent);if(details.has(key))e.open=details.get(key);});
    if(focus&&doc.activeElement!==active){const next=['input','select','textarea'].flatMap(t=>Array.from(root.querySelectorAll(t))).find(e=>focus.id?e.id===focus.id:e.getAttribute('aria-label')===focus.label);next?.focus({preventScroll:true});}
    for(const x of containers){x.el.scrollTop=x.top;x.el.scrollLeft=x.left;}
    return result;
  }

  function refresh(){preserveView(renderAll);}
  function renderAll(){
    evaluation=E.evaluate(state);priorities=E.priorities(state,evaluation);priorityMap=new Map(priorities.map(x=>[x.id,x]));
    const preset=KB.presets.find(p=>p.id===state.presetId);
    notice.textContent=(preset?.notice||'수동 JSON 설정을 불러왔습니다.')+(Object.keys(errors).length?' · 잘못된 입력은 미확인으로 처리됩니다.':'');
    topMetrics.replaceChildren();const counts=Object.fromEntries(Object.keys(CONFIG.statusLabels).map(s=>[s,[...evaluation.results.values()].filter(x=>x.status===s).length]));
    Object.entries(CONFIG.statusLabels).forEach(([s,label])=>{const b=node('div',null,'edss-metric',topMetrics);node('div',fmt(counts[s],0),'edss-number edss-'+s,b);small(b,label);});
    v2View.contextPanel(scopePanel);v2View.decisions(decisionPanel,evaluation);renderGuide();renderSummary();renderGates();renderTable();renderGaps();renderLimits();renderDomains();renderCalculators();renderEngineering();if(selected)renderDetail(selected);for(const[id,input]of Object.entries(inputControls||{})){const vals=E.values(state,state.editorLevel==='method'?(state.editorMethodId||'S06'):null);if(doc.activeElement!==input)input.value=vals[id]??'';}
  }
  // Keep native inputs mounted while editing: label activation, focus and scroll must survive a choice.
  function recordForm(parent,key,manualLabel,previousText=''){
    const schema=structuredRecordSchema(KB,key),wrap=node('section',null,'edss-record-form',parent),rows=new Map(),controls=new Map();
    wrap.setAttribute('data-record-key',key);
    const top=node('div',null,'edss-flex edss-between',wrap);node('h4','선택해서 기록하기','',top);small(top,'필수 서술 없음 · 선택한 내용으로 문장을 만듭니다.');
    function clearFormErrors(){for(const id of Object.keys(recordErrors))if(id.startsWith(key+':'))delete recordErrors[id];}
    function loadPreset(id){applyRecordPreset(id,false);clearFormErrors();syncForm();preview();}
    const shortcuts=node('div',null,'edss-flex',wrap);
    button(shortcuts,'이 선택 초안 초기화',()=>{state.recordForms[key]=S.empty(key);clearFormErrors();syncForm();preview();});
    if(key.startsWith('result:')){button(shortcuts,'사용자 확인 결과로 기록 준비',()=>{S.set(state,key,'source_kind','user_report');S.set(state,key,'usability','usable');syncForm();preview();});button(shortcuts,'현재 연결한 자료 출처 사용',()=>{const d=state.scopes.datasets[state.scopes.active.dataset];if(!d.file){message('분석 범위에서 자료 파일을 연결하거나 사용자 확인 결과를 선택하세요.',true);return;}S.set(state,key,'source_kind','file_reference');S.set(state,key,'source_ref',d.file.name+' / '+d.version);syncForm();preview();});}
    if(key.startsWith('task:'))button(shortcuts,'조건 미확인 · 보류로 기록 준비',()=>{S.set(state,key,'outcome','deferred');S.set(state,key,'reasons',['unknown']);syncForm();preview();});
    if(key==='validation')button(shortcuts,'평가 자료 미확보 · 보류 항목 채우기',()=>loadPreset('validation_pending'));
    if(key==='decision')button(shortcuts,'추가 자료 요청안으로 시작',()=>loadPreset('decision_collect'));
    if(state.presetId==='kamp'&&['task:baseline','task:partial'].includes(key))button(shortcuts,'KAMP 감사 참고값 선택해서 불러오기',()=>{try{S.useKampReference(state,key);clearFormErrors();syncForm();if(numeric)numeric.open=true;preview();}catch(e){message(e.message,true);}});
    const fields=node('div',null,'edss-record-fields',wrap),numberFields=schema.filter(f=>f.section==='numbers');
    let numeric=null;
    if(numberFields.length){numeric=node('details',null,'edss-guide-more',wrap);numeric.setAttribute('data-edss-view-key',key+':numbers');node('summary','확인된 수치가 있으면 입력 · 빈칸은 미확인','',numeric);numeric.open=numberFields.some(f=>S.draft(state,key).answers[f.id]!==null&&S.draft(state,key).answers[f.id]!==undefined);}
    function checkedStyle(label,input,mark,checked){input.checked=checked;label.className='edss-record-check'+(checked?' edss-record-checked':'');mark.hidden=!checked;}
    for(const f of schema){
      const row=node('div',null,'edss-record-field',f.section==='numbers'?numeric:fields),title=node(f.type==='multi'?'div':'label',f.label+(f.unit?' ['+f.unit+']':''),'edss-record-title',row),id=instance+'-rec-'+key.replaceAll(':','-')+'-'+f.id;
      rows.set(f.id,row);if(f.type!=='multi')title.htmlFor=id;if(f.help)small(row,f.help);
      if(f.type==='multi'){
        const group=node('div',null,'edss-record-checks',row);group.setAttribute('role','group');group.setAttribute('aria-label',f.label);const list=[];
        for(const o of f.options){const l=node('label',null,'edss-record-check',group),input=node('input',null,'edss-choice-checkbox',l);input.type='checkbox';input.id=id+'-'+o.value;l.htmlFor=input.id;input.setAttribute('aria-label','선택형 · '+key+' · '+f.id+' · '+o.value);node('span',o.label,'',l);const mark=node('span','선택됨','edss-choice-state',l);mark.setAttribute('aria-hidden','true');
          input.addEventListener('change',()=>{try{S.toggle(state,key,f.id,o.value,input.checked);syncForm();preview();}catch(e){syncForm();message(e.message,true);}});list.push({label:l,input,mark,value:o.value});
        }controls.set(f.id,{type:'multi',list});
      }else if(f.type==='text'){
        const input=node('input',null,'',row);input.type='text';input.id=id;input.maxLength=f.maxLength||2000;input.setAttribute('aria-label','선택형 · '+key+' · '+f.id);controls.set(f.id,{type:'text',input});input.addEventListener('input',()=>{try{S.set(state,key,f.id,input.value);preview();}catch(e){message(e.message,true);}});
      }else if(f.type==='number'){
        const input=node('input',null,'',row);input.type='number';input.id=id;input.step=f.integer?'1':'any';if(f.min!==undefined)input.min=f.min;if(f.max!==undefined)input.max=f.max;input.setAttribute('aria-label','선택형 · '+key+' · '+f.id);
        const error=node('div',null,'edss-error',row);controls.set(f.id,{type:'number',input,error});input.addEventListener('change',()=>{try{S.set(state,key,f.id,input.value);delete recordErrors[key+':'+f.id];syncForm();preview();}catch(e){recordErrors[key+':'+f.id]=e.message;error.textContent=e.message;preview();}});
      }else{
        const input=select(row,f.ariaLabel||('선택형 · '+key+' · '+f.id),[['','선택하세요'],...f.options.map(o=>[o.value,o.label])],'',v=>{try{S.set(state,key,f.id,v||null);if(f.id==='outcome')guideOutcome=v||'done';syncForm();preview();}catch(e){message(e.message,true);}});input.id=id;controls.set(f.id,{type:'select',input});
      }
    }
    const extra=node('details',null,'edss-guide-more',wrap);extra.setAttribute('data-edss-view-key',key+':extra');node('summary','기타·선택 메모 / 이전 서술 기록','',extra);
    const manualLine=node('label',null,'edss-record-check',extra),manualMode=node('input',null,'edss-choice-checkbox',manualLine);manualMode.type='checkbox';if(key.startsWith('result:'))manualLine.hidden=true;manualMode.id=instance+'-manual-'+key.replaceAll(':','-');manualLine.htmlFor=manualMode.id;manualMode.setAttribute('aria-label','직접 기록 사용 · '+key);node('span','선택지로 표현하기 어려워 직접 서술 기록을 사용','',manualLine);const manualMark=node('span','선택됨','edss-choice-state',manualLine);manualMark.setAttribute('aria-hidden','true');
    manualMode.addEventListener('change',()=>{const d=E.copy(S.draft(state,key));d.manualMode=manualMode.checked;state.recordForms[key]=validateRecordPayload(KB,key,d);syncForm();preview();});
    small(extra,key.startsWith('result:')?'메모는 비워도 됩니다. 결과 조건·숫자·출처를 선택해 기록하세요.':'메모는 비워도 됩니다. 직접 서술 모드를 켠 경우에만 선택 항목 대신 기존 방식의 기록을 사용할 수 있습니다.');
    const note=node('textarea',null,'',extra);note.setAttribute('aria-label',manualLabel);note.placeholder='선택 메모 · 비워도 됩니다';note.maxLength=KB.recordRegistry.limits.maxNote;
    note.addEventListener('input',()=>{const d=E.copy(S.draft(state,key));d.note=note.value;try{state.recordForms[key]=validateRecordPayload(KB,key,d);if(key.startsWith('task:'))guideDraft=note.value;if(key==='validation'&&d.manualMode)G.ensure(state).validationText=note.value;if(key==='decision'&&d.manualMode)G.ensure(state).decisionText=note.value;preview();}catch(e){message(e.message,true);}});
    if(previousText){const old=node('details',null,'',extra);node('summary','이미 저장된 이전 기록 보기','',old);node('pre',previousText,'edss-record-old',old);}
    const previewArea=node('div',null,'edss-record-preview',wrap),errorList=node('div',null,'edss-record-errors',wrap);
    function syncForm(){preserveView(()=>{
      const d=S.draft(state,key);
      for(const f of schema){rows.get(f.id).hidden=!S.visible(f,d);const c=controls.get(f.id);if(c.type==='multi'){for(const x of c.list)checkedStyle(x.label,x.input,x.mark,(d.answers[f.id]||[]).includes(x.value));}else if(c.type==='number'){if(!recordErrors[key+':'+f.id])c.input.value=d.answers[f.id]??'';c.error.textContent=recordErrors[key+':'+f.id]||'';}else c.input.value=d.answers[f.id]||'';}
      if(numeric)numeric.hidden=!numberFields.some(f=>S.visible(f,d));checkedStyle(manualLine,manualMode,manualMark,!!d.manualMode);if(note.value!==(d.note||''))note.value=d.note||'';
    });}
    function preview(){
      preserveView(()=>{previewArea.replaceChildren();errorList.replaceChildren();try{const p=S.summarize(state,key,S.draft(state,key));node('strong','자동으로 만들어질 기록','',previewArea);node('pre',p.text,'',previewArea);small(errorList,p.valid?'선택 항목을 채웠습니다. 아래 기록 버튼으로 확정하세요.':'아직 선택할 항목: '+p.errors.join(' / '));for(const id of Object.keys(recordErrors))if(id.startsWith(key+':'))node('div',recordErrors[id],'edss-error',errorList);}catch(e){node('div',e.message,'edss-error',errorList);}});
    }
    syncForm();preview();return {note,manualMode,hasNumericError:()=>Object.keys(recordErrors).some(x=>x.startsWith(key+':')&&schema.some(f=>x===key+':'+f.id&&S.visible(f,S.draft(state,key))))};
  }
  function applyRecordPreset(id,redraw=true){const p=KB.recordRegistry.formPresets[id];if(!p)return;const d=S.empty(p.key);d.answers=E.copy(p.answers);state.recordForms??={};state.recordForms[p.key]=validateRecordPayload(KB,p.key,d);if(redraw)refresh();}

  function syncGuideInputs(){for(const [id,el]of Object.entries(inputControls||{}))el.value=E.values(state)[id]??(C.get(id)?.inputType==='tri'?'UNKNOWN':'');}
  function guideMove(where){G.ensure(state).cursor=where;guideDraft='';guideOutcome='done';refresh();}
  function renderGuide(){
    guideBox.replaceChildren();const g=G.ensure(state),stage=G.stage(state);
    node('div','GUIDED DECISION / '+(E.values(state).project_name||'새 제조데이터 프로젝트'),'edss-eyebrow',guideBox);
    if(!g.active||g.cursor==='welcome'){
      node('h3','여기서 시작하세요','',guideBox);node('p','질문에 답하면 분석 경로를 정리하고, 지금 할 작업을 하나씩 안내합니다.','',guideBox);
      const choices=node('div',null,'edss-guide-choices',guideBox);
      const a=button(choices,'',()=>{state=G.start(E.preset('blank'));guideDraft='';guideOutcome='done';build();},'edss-guide-choice');node('strong','새 프로젝트 시작','',a);small(a,'목적·자료 형태부터 순서대로 확인합니다.');
      const b=button(choices,'',()=>{state=G.start(state);guideDraft='';guideOutcome='done';build();},'edss-guide-choice edss-guide-choice-primary');node('strong',state.presetId==='kamp'?'현재 KAMP 자료로 시작':'현재 설정으로 시작','',b);small(b,'확인된 초기값을 검토하며 다음 할 일을 정합니다.');
      small(guideBox,'모르는 질문은 “모르겠음”으로 답하세요. 필요한 확인 작업이 경로에 남습니다.');
      const flow=node('div',null,'edss-guide-map',guideBox);KB.guideRegistry.stages.forEach((name,i)=>{const c=node('div',null,'edss-guide-step',flow);node('b',String(i+1),'',c);small(c,name);});
      small(guideBox,'기존 설정 JSON은 아래 “결과 내보내기 · 설정 불러오기”에서 불러올 수 있습니다. 전체 조건·방법은 전문가 보기에서 확인합니다.');return;
    }
    const flow=node('div',null,'edss-guide-map',guideBox);KB.guideRegistry.stages.forEach((name,i)=>{
      const b=button(flow,'',()=>{
        if(i===0)guideMove('goal');else if(i===1)guideMove('kind');else if(i===2&&!G.unanswered(state))guideMove('route');else if(i===3&&!G.unanswered(state))guideMove('work');else if(i===4&&!G.currentTask(state))guideMove('validation');else if(i===5&&g.validationText.trim()&&!G.currentTask(state))guideMove('decision');
      },'edss-guide-step'+(i===stage?' edss-guide-current':i<stage?' edss-guide-past':''));
      node('b',String(i+1),'',b);small(b,name);b.disabled=i>stage;if(i===stage)b.setAttribute('aria-current','step');
    });
    const q=G.question(state);
    if(q){
      const qs=G.applicable(state),at=qs.findIndex(x=>x.id===q.id);small(guideBox,`질문 ${at+1} / ${qs.length} · 답에 따라 필요한 질문만 남습니다.`);
      node('h3',q.title,'edss-guide-title',guideBox);node('p',q.why,'',guideBox);
      if(q.type==='number'){
        const row=node('div',null,'edss-flex',guideBox),input=node('input',null,'',row);input.type='number';input.min='0';input.step='any';input.value=typeof G.readAnswer(state,q)==='number'?G.readAnswer(state,q):'';input.placeholder='예: 10';input.setAttribute('aria-label','안내 · 저장 주파수');small(row,'행/초 (Hz)');const err=node('div',null,'edss-error',guideBox);
        input.addEventListener('change',()=>{try{G.answer(state,q.id,input.value);delete guideErrors[q.id];syncGuideInputs();refresh();}catch(e){guideErrors[q.id]=e.message;err.textContent=e.message;guideNext.disabled=true;}});
        button(row,'저장 간격을 아직 모름',()=>{G.answer(state,q.id,'UNKNOWN');delete guideErrors[q.id];syncGuideInputs();refresh();});
        if(G.readAnswer(state,q)==='UNKNOWN')small(guideBox,'현재 답: 아직 모름 → 시간차 확인을 선행 작업으로 남깁니다.');
      }else{
        const chosen=G.readAnswer(state,q),options=node('div',null,'edss-guide-choices',guideBox);
        function option(o,parent){const b=button(parent,'',()=>{G.answer(state,q.id,o.value);delete guideErrors[q.id];syncGuideInputs();refresh();},'edss-guide-choice'+(o.value===chosen?' edss-guide-choice-selected':''));b.setAttribute('aria-pressed',o.value===chosen?'true':'false');node('strong',o.label,'',b);small(b,o.detail);}
        const main=q.id==='goal'?q.options.slice(0,3):q.id==='kind'?q.options.filter(o=>['sensor','quality','event','none'].includes(o.value)):q.options;
        main.forEach(o=>option(o,options));const more=q.options.filter(o=>!main.includes(o));if(more.length){const d=node('details',null,'edss-guide-more',guideBox);node('summary',q.id==='goal'?'다른 목적 / 데이터부터 이해하기':'다른 자료 형태 / 모르겠음','',d);const extra=node('div',null,'edss-guide-choices',d);more.forEach(o=>option(o,extra));if(more.some(o=>o.value===chosen))d.open=true;}
        const answer=q.options.find(o=>o.value===chosen);if(answer)small(guideBox,'선택: '+answer.label+' · 다음 버튼으로 이 답변을 확인하세요.');
      }
      const decision=node('div',null,'edss-guide-explain',guideBox);node('strong','이 답이 바꾸는 판단','',decision);small(decision,guideQuestionEffect(q.id));
      const actions=node('div',null,'edss-flex edss-between',guideBox);button(actions,'이전 질문',()=>{G.previous(state);refresh();});
      const guideNext=button(actions,at===qs.length-1?'답변 확인 · 분석 경로 보기':'답변 확인 · 다음 질문',()=>{try{G.advance(state);refresh();}catch(e){message(e.message,true);}},'edss-active');guideNext.disabled=!!guideErrors[q.id]||!G.canAdvance(state,q);
      return;
    }
    const needsQuestion=G.unanswered(state);
    if(needsQuestion){node('h3','변경된 목적·자료를 다시 확인하세요','edss-guide-title',guideBox);small(guideBox,'답변에 따라 필요한 질문이 바뀌었습니다. 미확인 질문만 이어서 확인합니다.');button(guideBox,'이어지는 질문 확인',()=>guideMove(needsQuestion),'edss-active');return;}
    if(['validation','decision'].includes(g.cursor)&&G.currentTask(state)){node('h3','입력 변경으로 다시 볼 작업이 있습니다','edss-guide-title',guideBox);small(guideBox,'관련 입력이 달라진 작업만 재확인 대상으로 표시했습니다.');button(guideBox,'재확인할 작업으로 이동',()=>guideMove('work'),'edss-active');return;}
    if(g.cursor==='decision'&&!g.validationText.trim()){node('h3','평가 범위를 먼저 기록하세요','',guideBox);button(guideBox,'검증 범위 확인',()=>guideMove('validation'),'edss-active');return;}
    const r=G.routes(state);
    if(g.cursor==='route'){
      node('h3','답변을 이 경로로 연결했습니다','edss-guide-title',guideBox);guideBranchSVG(guideBox,r);const selected=r.branches.find(b=>b.id===r.selected);
      const card=node('div',null,'edss-guide-explain',guideBox);node('strong',selected.title,'',card);node('p',r.reason,'',card);
      const findings=G.findings(state);if(findings.length){const ul=node('ul',null,'edss-list',guideBox);findings.slice(0,3).forEach(x=>{const li=node('li',null,'',ul);node('strong',x.title,'',li);small(li,x.why);small(li,'다음: '+x.next);});}
      small(guideBox,`이 경로에서는 ${G.tasks(state).length}개 작업을 하나씩 검토합니다. 방법 이름을 미리 고를 필요가 없습니다.`);
      const btns=node('div',null,'edss-flex edss-between',guideBox);button(btns,'답변 다시 보기',()=>guideMove(G.applicable(state)[0].id));button(btns,'첫 작업으로 진행',()=>guideMove('work'),'edss-active');guideHistory(guideBox);return;
    }
    if(g.cursor==='work'){
      const ts=G.tasks(state),task=G.currentTask(state),resolved=ts.filter(t=>G.resolved(state,t.id)).length;
      const progress=node('div',null,'edss-guide-work-progress',guideBox);for(const [i,t]of ts.entries()){const rec=g.taskRecords[t.id],status=G.resolved(state,t.id)?rec.outcome:'pending';const c=node('div',`${G.done(state,t.id)?'✓':status==='deferred'?'!':status==='excluded'?'—':i+1}. ${t.title}`,'edss-guide-work-item'+(task?.id===t.id?' edss-guide-work-current':'')+(status==='deferred'?' edss-conditional':''),progress);}
      small(guideBox,`작업 검토 ${resolved}/${ts.length} · “보류”는 분석 수행 완료와 구분해 남깁니다.`);
      if(!task){
        node('h3','이 경로의 작업 검토를 마쳤습니다','edss-guide-title',guideBox);const postponed=ts.filter(t=>g.taskRecords[t.id]?.outcome==='deferred');node('p',postponed.length?`보류 ${postponed.length}개는 수행 완료로 처리하지 않았습니다. 평가 범위와 추가 자료 계획을 정리하세요.`:'실제로 확인한 결과와 제외 범위를 기준으로 검증 단계로 넘어갑니다.','',guideBox);button(guideBox,'검증 단계로 진행',()=>guideMove('validation'),'edss-active');return;
      }
      if(guideDraftTask!==task.id){guideDraftTask=task.id;guideDraft='';guideOutcome='done';}
      const routeNow=node('div',null,'edss-banner',guideBox);small(routeNow,'현재 경로: '+r.branches.find(b=>b.id===r.selected).title+' · '+r.reason);
      node('div','지금 할 작업 '+(ts.findIndex(t=>t.id===task.id)+1),'edss-eyebrow',guideBox);node('h3',task.title,'edss-guide-title',guideBox);node('p',task.why,'',guideBox);
      const ol=node('ol',null,'edss-guide-actions',guideBox);task.actions.forEach(a=>node('li',a,'',ol));const output=node('div',null,'edss-guide-explain',guideBox);node('strong','이 작업의 산출물','',output);small(output,task.output);if(task.watch)small(output,task.watch);
      if(state.presetId==='kamp'&&['baseline','partial','cycle_check'].includes(task.id)){
        const note=node('div',null,'edss-banner',guideBox);small(note,'현재 첨부 파일의 KAMP 감사 참고값 · 설정 변경 후의 자동 재계산 결과가 아닙니다.');
        small(note,task.id==='baseline'?'RMS 기준: 이상 600행 = 검출 235 + 미검출 193 + 미평가 172.':task.id==='partial'?'Full Cycle 고유 행: 이상 126/600 = 21%. 나머지 474행은 별도 분석·미평가 경로.':'기준 이상 후보 8개의 매칭률은 Peak 설정에 따라 37.5–100%. 선택 표본 검출률과 구분.');
      }
      const refs=node('details',null,'edss-guide-more',guideBox);node('summary','관련 분석과 판단 근거 펼치기','',refs);small(refs,'작업 안내는 검토 순서입니다. 개별 방법의 필수 조건이 미확인·미충족이면 수행을 보류하고 해당 사유를 남기세요.');
      task.methods.forEach(id=>{const line=node('div',null,'edss-flex',refs);badge(line,evaluation.results.get(id).status);button(line,id+' '+M.get(id).name,()=>{expertBox.open=true;openDetail(id);});});
      if(task.id==='scope'){
        const unit=node('div',null,'edss-guide-explain',guideBox);node('strong','무엇을 한 번의 판정으로 셀까요?','',unit);const suggested=['quality','improve'].includes(E.values(state).goal)?[['lot','제품 Lot · 우선 검토'],['row','개별 제품 측정값']]:[['segment','수집 구간(Segment) · 우선 권장'],['cycle','경계를 검증한 반복동작(Cycle)'],['event','실제 고장 사건']];if(E.values(state).unit&&!suggested.some(o=>o[0]===E.values(state).unit))suggested.push(C.get('unit').choices.find(o=>o[0]===E.values(state).unit));select(unit,'안내 · 판정 단위',[['','아직 모름'],...suggested],E.values(state).unit||'',v=>{G.setFact(state,'unit',v||null);syncGuideInputs();refresh();});
      }
      const form=recordForm(guideBox,'task:'+task.id,'안내 · 현재 작업 근거',g.taskRecords[task.id]?.text||'');
      const outcome=node('div',null,'edss-flex',guideBox);
      button(outcome,'이 작업 기록 · 다음 작업',()=>{
        try{if(form.hasNumericError())throw Error('빨간 숫자 입력 오류를 먼저 수정하세요.');state=S.commitTask(state,task.id,form.note.value);guideDraft='';guideOutcome='done';syncGuideInputs();refresh();}catch(e){message(e.message,true);}
      },'edss-active');
      const nav=node('div',null,'edss-flex',guideBox);button(nav,'분석 경로 다시 보기',()=>guideMove('route'));small(nav,'분석 코드를 자동 실행하지 않습니다. 수행 결과 또는 보류 근거를 검토하는 흐름입니다.');return;
    }
    if(g.cursor==='validation'){
      if(G.currentTask(state)){node('h3','입력 변경으로 다시 볼 작업이 있습니다','',guideBox);small(guideBox,'관련 입력이 바뀌어 이전 작업 기록을 재확인 대상으로 표시했습니다.');button(guideBox,'재확인할 작업으로 이동',()=>guideMove('work'),'edss-active');return;}
      node('h3','결과를 어디까지 믿을 수 있는지 확인하세요','edss-guide-title',guideBox);
      const assessment=node('div',null,'edss-guide-explain',guideBox);node('strong',E.values(state).test_set==='YES'?'독립 평가 자료가 있다고 입력했습니다':'현재는 개발·탐색 평가 범위입니다','',assessment);small(assessment,E.values(state).test_set==='YES'?'실제로 선택·보정에 쓰지 않았는지, 같은 사건·중첩 창이 섞이지 않았는지 추가 확인하세요.':'새 날짜·사건 자료를 확보하기 전에는 최종 일반화 성능으로 보고하지 마세요.');
      const ol=node('ol',null,'edss-guide-actions',guideBox);['학습·선택·임계값 보정·최종 평가가 같은 자료를 돌려 쓴 것은 아닌지 확인합니다.','검출·미검출·판정 불가·OOD의 분모와 Coverage를 맞춥니다.','조건별 오경보·사건별 지연·경계 민감도·실패 사례를 확인합니다.'].forEach(t=>node('li',t,'',ol));
      const form=recordForm(guideBox,'validation','안내 · 검증 기록',g.validationText);
      const actions=node('div',null,'edss-flex',guideBox);button(actions,'작업 기록 다시 보기',()=>guideMove('work'));button(actions,'검증 범위 기록 · 조치 결정',()=>{try{if(form.hasNumericError())throw Error('숫자 입력 오류를 먼저 수정하세요.');state=S.commitValidation(state,form.note.value);syncGuideInputs();guideMove('decision');}catch(e){message(e.message,true);}},'edss-active');return;
    }
    if(g.cursor==='decision'){
      node('h3','다음 현장 행동을 정하세요','edss-guide-title',guideBox);node('p',E.values(state).cause_validated==='YES'?'원인 검증 근거와 적용 조건을 확인하고 조치·재검증 계획을 남기세요.':'현재 근거로는 관측된 이상과 원인 후보를 구분해 점검 계획으로 연결하세요.','',guideBox);
      const form=recordForm(guideBox,'decision','안내 · 조치 계획',g.decisionText);
      const actions=node('div',null,'edss-flex',guideBox);button(actions,'검증 기록으로 돌아가기',()=>guideMove('validation'));button(actions,'선택한 조치 기록 · 계획 생성',()=>{try{state=S.commitDecision(state,form.note.value);planText.value=G.exportPlan(state);planBox.open=true;message('선택한 근거·대상·담당 역할·재평가 기준으로 조치 계획을 생성했습니다.');}catch(e){message(e.message,true);}},'edss-active');button(actions,'안내형 분석 계획 생성',()=>{planText.value=G.exportPlan(state);planBox.open=true;message('현재까지의 기록으로 계획 초안을 생성했습니다. 미기록 항목은 미기록으로 남깁니다.');});small(guideBox,'선택지로 채운 내용이 기록됩니다. 원본 확인·고장 원인·개입 효과의 자동 검증은 아닙니다.');guideHistory(guideBox);
    }
  }
  function guideQuestionEffect(id){return {
    goal:'선택한 목적에 필요한 질문과 작업만 남깁니다.',kind:'자료의 관측 단위에 맞게 시간 분석·품질 분석·자료 확보 경로를 나눕니다.',segment:'미확인·미충족이면 시간 단절 확인과 Segment 처리를 먼저 안내합니다.',raw:'미확인·처리된 신호이면 저장 패턴 분석을 유지하고 실제 고주파 진단을 제한합니다.',fs:'저장 간격과 Nyquist·기록길이의 기본 계산에 반영합니다. 모르면 간격 확인이 선행됩니다.',labels:'라벨의 존재와 실제 고장 평가 가능성을 분리합니다. 무라벨에서도 탐색·정상 기준 검토는 가능합니다.',cycle:'예이면 반복 후보 경계·형태·Partial Cycle을 검토합니다. 그 밖에는 Trend·구간 경로를 유지합니다.',specs:'규격이 없으면 Cp/Cpk 적용을 보류하고 분포·안정성 확인 및 규격 요청으로 이어갑니다.',fault:'고장 이력이 부족하면 원인 확정 대신 점검 후보·추가 증거 요청으로 제한합니다.',force:'EMA의 직접 입력 자료가 있는지 검토합니다. FEM/OMA의 다른 조건도 별도로 확인합니다.',test:'자료가 없거나 모르겠으면 개발 평가임을 표시하고 최종 Test 확보 계획을 남깁니다.'
  }[id]||'공통 조건과 다음 작업에 반영됩니다.';}
  function guideHistory(parent){const g=G.ensure(state),d=node('details',null,'edss-guide-more',parent);node('summary','왜 이 경로인지 · 질문과 답변 이력','',d);for(const q of G.applicable(state)){const a=G.readAnswer(state,q),label=q.options?.find(o=>o.value===a)?.label||triText[a]||fmtOrText(a);const row=node('div',null,'edss-guide-history',d);node('strong',q.title,'',row);small(row,label+(g.reviewed.includes(q.id)?' · 확인한 답변':' · 미확인'));button(row,'이 답변 수정',()=>guideMove(q.id));}}
  function guideBranchSVG(parent,r){
    const ns='http://www.w3.org/2000/svg',svg=doc.createElementNS(ns,'svg');svg.setAttribute('viewBox','0 0 600 160');svg.setAttribute('class','edss-guide-svg');svg.setAttribute('role','img');svg.setAttribute('aria-label','현재 선택된 분석 분기: '+r.branches.find(b=>b.id===r.selected).title);
    function el(tag,attrs,text){const n=doc.createElementNS(ns,tag);for(const [k,v]of Object.entries(attrs))n.setAttribute(k,String(v));if(text)n.textContent=text;svg.append(n);return n;}
    el('rect',{x:185,y:4,width:230,height:36,rx:6,fill:'var(--ed-secondary)',stroke:'var(--ed-line)'});el('text',{x:300,y:28,'text-anchor':'middle',fill:'var(--ed-fg)','font-size':14},'목적·자료·전제 확인');
    const shown=[r.branches.find(b=>b.id==='trend'),r.branches.find(b=>b.id==='cycle'),r.branches.find(b=>b.id===r.selected&&!['trend','cycle'].includes(r.selected))||r.branches.find(b=>b.id==='quality')];
    for(const [i,b]of shown.entries()){const x=15+i*200,active=r.selected===b.id;el('path',{d:`M300 40 V65 H${x+85} V88`,fill:'none',stroke:active?'var(--ed-fg)':'var(--ed-line)','stroke-width':active?2:1});el('rect',{x,y:88,width:170,height:52,rx:6,fill:active?'var(--ed-secondary)':'var(--ed-bg)',stroke:active?'var(--ed-fg)':'var(--ed-line)','stroke-width':active?2:1});el('text',{x:x+85,y:111,'text-anchor':'middle',fill:active?'var(--ed-fg)':'var(--ed-muted)','font-size':14},b.title);el('text',{x:x+85,y:129,'text-anchor':'middle',fill:'var(--ed-muted)','font-size':10},active?'선택된 경로':'현재 선택되지 않음');}
    parent.append(svg);
  }

  function renderSummary(){
    summaryBox.querySelectorAll('.edss-summary-output').forEach(x=>x.remove());const area=node('div',null,'edss-summary-output',summaryBox);
    const now=priorities.filter(x=>x.pathReady&&!x.waiting.length&&!x.done), next=now.slice(0,4);
    const ul=node('ul',null,'edss-list',area);if(!next.length)node('li','입력 조건을 확인하거나 선행 분석의 검토 근거를 완료 기록에 남기세요.','',ul);
    next.forEach(x=>{const li=node('li',null,'',ul);button(li,x.priority+' · '+M.get(x.id).name,()=>openDetail(x.id));small(li,M.get(x.id).purpose);});
    const ds=node('details',null,'',area);node('summary','추천 파이프라인 전체 보기 · 의존 순서','',ds);
    const list=node('ol',null,'',ds);E.pipeline(state,evaluation).forEach(x=>{const li=node('li',`${x.priority} · ${x.id} ${M.get(x.id).name}${x.done?' · 완료 기록 있음':x.waiting.length?' · 선행 기록 대기':''}`,'edss-small',list);});
    const diagnostics=E.diagnostics(E.values(state));if(diagnostics.length){const d=node('div',null,'edss-banner',area);node('strong','입력 간 불일치 확인','',d);diagnostics.forEach(t=>small(d,t));}
    const triCounts=Object.fromEntries(E.TRI.map(t=>[t,Object.values(E.values(state)).filter(v=>v===t).length]));small(area,'공통 조건 현황 · 충족 '+triCounts.YES+' / 미충족 '+triCounts.NO+' / 미확인 '+triCounts.UNKNOWN+' / 해당 없음 '+triCounts.NA);
    const coverage=E.calculate(E.values(state)).performance;const flex=node('div',null,'edss-flex',area);
    small(flex,`입력 기반 성능 · 전체 판정 Coverage ${pct(coverage.coverage)} · 판정 가능 양성 Recall ${pct(coverage.recall)} · 전체 양성 확인 수율 ${pct(coverage.confirmedYield)}`);
    small(area,`Full Cycle 고유 행 Coverage ${pct(coverage.cycleCoverage)} · 위 성능 혼동행렬과 다른 분석 범위일 수 있습니다. KAMP의 기본 행렬은 RMS 기준입니다.`);
  }
  function renderGates(){
    gateBox.replaceChildren();KB.gates.forEach(g=>{
      const ev=state.gateEvidence[g.id],done=ev?.revision===state.revision&&ev?.completed!==false&&!!ev.text.trim(),r=g.checks.map(r=>E.rule(r,evaluation.values,id=>evaluation.results.get(id))),can=r.every(x=>x.value==='YES');
      const b=button(gateBox,'',()=>{state.currentGate=g.id;refresh();},'edss-gate'+(state.currentGate===g.id?' edss-current':''));node('strong',g.id+' · '+g.name,'',b);small(b,done?'검토 기록 완료':ev?.completed===false?'계획·보류 기록':ev?'입력 변경 · 재확인':can?'입력 준비 · 검토 전':'입력·근거 확인 필요');
    });
    gateDetail.replaceChildren();const g=KB.gates.find(g=>g.id===state.currentGate);const pane=node('div',null,'edss-banner',gateDetail);node('strong',g.id+' · '+g.name,'',pane);
    small(pane,'진입: '+g.entry);small(pane,'완료 기준: '+g.completion);small(pane,'산출물: '+g.output);small(pane,'미충족 대응: '+g.onFailure);if(g.feedback.length)small(pane,'피드백: '+g.feedback.join(' / '));
    const ev=state.gateEvidence[g.id],form=recordForm(pane,'gate:'+g.id,'Gate 검토 근거',ev?.text||'');
    const ctrl=node('div',null,'edss-flex',pane);button(ctrl,'Gate 검토 상태 기록',()=>{try{const rec=S.expertRecord(state,'gate:'+g.id,form.note.value);E.attachRecordEvidence(state,'gate',g.id,rec,state.gateEvidence[g.id]||null);state.gateEvidence[g.id]=rec;refresh();}catch(e){message(e.message,true);}});button(ctrl,'완료 기록 해제',()=>{E.scope.log(state,{kind:'remove_gate_evidence',context:E.scope.resolve(state).context,id:g.id,before:state.gateEvidence[g.id]||null});delete state.gateEvidence[g.id];refresh();});
  }
  function renderTable(){
    tableBox.replaceChildren();let rows=priorities.filter(x=>{
      const m=M.get(x.id),r=evaluation.results.get(x.id),q=filters.q.trim().toLowerCase();
      return(!q||[m.id,m.name,m.englishName,m.purpose,m.principle,...m.limitations].join(' ').toLowerCase().includes(q))&&(filters.gate==='all'||m.gate===filters.gate)&&(filters.purpose==='all'||m.purposeTags.includes(filters.purpose))&&(filters.kamp==='all'||m.kampUsage.implementation===filters.kamp)&&(filters.relevance==='all'||m.purposeTags.includes(E.values(state).goal))&&(filters.status==='all'||r.status===filters.status)&&(filters.domain==='all'||m.domain===filters.domain)&&(filters.priority==='all'||x.priority===filters.priority)&&(filters.scope==='all'||filters.scope==='now'&&x.pathReady&&!x.waiting.length||filters.scope==='waiting'&&x.ready&&x.waiting.length);
    });
    if(filters.sort==='pipeline'){const ix=new Map(E.pipeline(state,evaluation).map((x,i)=>[x.id,i]));rows.sort((a,b)=>(ix.get(a.id)??9999)-(ix.get(b.id)??9999)||a.rank-b.rank);}
    if(filters.sort==='gate')rows.sort((a,b)=>M.get(a.id).gate.localeCompare(M.get(b.id).gate)||a.rank-b.rank);
    if(filters.sort==='name')rows.sort((a,b)=>M.get(a.id).name.localeCompare(M.get(b.id).name,'ko'));
    if(filters.sort==='status'){const rank=['ready','conditional','unknown','blocked','na'];rows.sort((a,b)=>rank.indexOf(evaluation.results.get(a.id).status)-rank.indexOf(evaluation.results.get(b.id).status));}
    filters.page=Math.min(filters.page,Math.max(0,Math.ceil(rows.length/CONFIG.pageSize)-1));const pageRows=rows.slice(filters.page*CONFIG.pageSize,(filters.page+1)*CONFIG.pageSize);
    const toolbar=node('div',null,'edss-flex edss-between',tableBox);small(toolbar,`표시 ${rows.length} / ${KB.methods.length}개 · 필수 충족률은 참고값이며 적용성을 대신하지 않습니다.`);
    const pages=node('div',null,'edss-flex',toolbar);const prev=button(pages,'이전',()=>{filters.page--;renderTable();});prev.disabled=filters.page<=0;small(pages,`${filters.page+1} / ${Math.max(1,Math.ceil(rows.length/CONFIG.pageSize))}`);const next=button(pages,'다음',()=>{filters.page++;renderTable();});next.disabled=(filters.page+1)*CONFIG.pageSize>=rows.length;
    const wrap=node('div',null,'edss-tablewrap',tableBox);const table=node('table',null,'',wrap);const head=node('thead',null,'',table);const h=node('tr',null,'',head);['방법 / 목적','분야 · Gate','적용성','우선순위 / 착수','필수 충족','부족한 조건·대안','해석 상한'].forEach(t=>node('th',t,'',h));const body=node('tbody',null,'',table);
    pageRows.forEach(x=>{
      const m=M.get(x.id),r=evaluation.results.get(x.id),row=node('tr',null,x.id===selected?'edss-selected':'',body);const td=node('td',null,'edss-method',row);small(td,m.id+(m.maturity==='추가 검토'?' · 추가 검토':''));button(td,m.name,()=>openDetail(m.id));small(td,m.purpose);
      const d=node('td',null,'',row);small(d,KB.domains.find(d=>d.id===m.domain).name);small(d,m.gate);
      const stateCell=node('td',null,'',row);badge(stateCell,r.status);if(r.target?.hz)small(stateCell,'목표 '+fmt(r.target.hz)+' Hz');if(m.familyChildren?.length)small(stateCell,'방법군 · 개별 항목 확인');
      const p=node('td',x.priority,'',row);small(p,x.done?'완료 기록':x.reviewOnly?'계획·보류 기록':x.stale?'입력 변경 · 재확인':!x.ready?'보류':x.dependencyBlocked.length?'선행 조건 보류':x.waiting.length?'선행: '+x.waiting.join(', '):'착수 가능');p.title=x.reason;
      node('td',`${r.fulfilled}/${r.total}`,'edss-value',row);const gap=node('td',null,'',row);const names=[...new Set(r.unresolved.map(x=>C.get(x.rule.id)?.name).filter(Boolean))];small(gap,names.slice(0,2).join(' / ')+(names.length>2?' 외 '+(names.length-2)+'개':'')||'필수 미충족 없음');const alternatives=E.alternatives(state,m.id,evaluation);small(gap,'대안: '+(alternatives.slice(0,2).map(a=>a.id+' '+statusText(a.status)).join(' / ')||'자료·가설 재검토'));if(x.resultReason)small(gap,x.resultReason);const l=node('td','L'+m.interpretationLevel.ceiling,'',row);small(l,'가능 상한');
    });
    if(!pageRows.length)node('div','해당하는 방법이 없습니다. 검색·필터를 조정하세요.','edss-empty',wrap);
  }
  function openDetail(id){expertBox.open=true;selected=id;renderDetail(id);renderTable();}
  function ruleLabel(r){
    const c=C.get(r.id),name=c?.name||M.get(r.id)?.name||r.id;
    if(r.op==='and'||r.op==='or')return '('+r.rules.map(ruleLabel).join(r.op==='and'?' AND ':' OR ')+')';
    if(r.op==='not')return 'NOT '+ruleLabel(r.rule);
    if(r.op==='if')return 'IF '+ruleLabel(r.when)+' → '+ruleLabel(r.then)+' / ELSE '+ruleLabel(r.else);
    if(r.op==='goal')return '목적: '+r.values.join(' / ');
    if(r.op==='const')return triText[r.value];
    return name+(r.op==='is'?' = '+triText[r.value]:r.op==='known'?' 확인':r.op==='method'?' 적용성 통과':r.op==='between'?` [${r.min}, ${r.max}]`:' '+({gt:'>',gte:'≥',lt:'<',lte:'≤',eq:'='}[r.op]||r.op)+' '+r.value);
  }
  function renderDetail(id){
    detailBox.replaceChildren();const m=M.get(id),r=evaluation.results.get(id),x=priorityMap.get(id);const p=node('section',null,'edss-panel edss-detail',detailBox);
    const line=node('div',null,'edss-flex edss-between',p);node('h3',m.id+' · '+m.name,'',line);button(line,'닫기',()=>{selected=null;detailBox.replaceChildren();renderTable();});const meta=node('div',null,'edss-flex',p);badge(meta,r.status);small(meta,m.gate+' · '+x.priority+' · '+m.maturity);
    node('p',m.purpose,'',p);const cols=node('div',null,'edss-grid-2',p),left=node('div',null,'',cols),right=node('div',null,'',cols);
    node('h4','원리·입력·적용 방법','',left);node('p',m.principle,'',left);small(left,'English: '+m.englishName+' · '+m.subdomain);small(left,'입력: '+(m.inputs.map(id=>C.get(id)?.name).join(', ')||'복합 전제의 상세 입력을 확인'));m.procedure.forEach((a,i)=>small(left,(i+1)+'. '+a));small(left,'산출물: '+m.outputs.join(' / '));small(left,'대상: '+m.analysisTarget);small(left,'Python: '+m.pythonDirection);
    node('h4','판정 근거','',right);small(right,'현재 입력에서는 '+(x.ready?'이 방법의 분석 수행을 검토할 수 있습니다.':'필수 제약·정보부터 확인해야 합니다.')+' 실제 수행·결론은 완료 기록과 증거로 구분하세요.');
    function draw(items,label){node('div',label,'edss-small',right);if(!items.length)small(right,'추가 조건 없음');for(const a of items){const d=node('div',null,'edss-rule edss-'+(a.value==='YES'?'ready':a.value==='NO'?'blocked':'unknown'),right);node('div',triText[a.value]+' · '+ruleLabel(a.rule),'',d);for(const leaf of flatten(a)){if(leaf.rule.id&&C.has(leaf.rule.id)){const c=C.get(leaf.rule.id);small(d,`${c.name}: ${triText[leaf.actual]||fmtOrText(leaf.actual)} · ${c.criteria}`);small(d,'기준 유형: '+c.evidenceLevel+' · 근거: '+c.source.join(', '));}}}}
    draw(r.required,'필수 조건');draw(r.recommended,'권장 조건');small(right,'우선순위 근거: '+x.reason);
    const lim=box(p,'해석·한계');small(lim,`가능 상한 L${m.interpretationLevel.ceiling}: ${KB.interpretationLevels[m.interpretationLevel.ceiling]}. 수행 전에는 결과가 존재하지 않습니다.`);m.limitations.forEach(t=>node('p',t,'',lim));small(lim,'잘못된 해석: '+m.wrongInterpretation);small(lim,'KAMP: '+m.kampExample);
    const deps=node('div',null,'edss-flex',p);small(deps,'선행:');if(!x.dependencies.length)small(deps,'없음');x.dependencies.forEach(id=>button(deps,id+' '+M.get(id).name,()=>openDetail(id)));if(m.dependencyAlternatives?.length)small(deps,'대체 선행 경로: '+m.dependencyAlternatives.map(a=>a.join(' OR ')).join('; '));small(deps,'대안:');if(!m.alternatives.length)small(deps,'조건·가설 재검토');m.alternatives.forEach(id=>button(deps,id+' '+M.get(id).name,()=>openDetail(id)));
    const links=node('div',null,'edss-flex',p);const path=state.noteLinks[id]||CONFIG.noteLinks[id]||m.knowledgeNote;
    button(links,'관련 노트 · '+path,()=>openNote(path));const edit=node('input',null,'',links);edit.type='text';edit.style.maxWidth='300px';edit.placeholder='연결할 기존 노트명 / 경로';edit.value=path;edit.setAttribute('aria-label','관련 노트 경로');button(links,'링크 경로 적용',()=>{state.noteLinks[id]=edit.value.trim();renderDetail(id);});
    const references=node('div',null,'',p);small(references,'참고 근거');for(const rid of m.references){const ref=KB.references.find(r=>r.id===rid);if(!ref)continue;const a=node('a',ref.title,'edss-small',references);a.style.display='block';if(ref.url.startsWith('https://')){a.href=ref.url;a.target='_blank';a.rel='noopener noreferrer';}else{a.href='#';a.addEventListener('click',ev=>{ev.preventDefault();openNote(ref.url.slice(6));});}small(references,ref.scope);}
    v2View.methodDetail(p,id,evaluation);const ev=state.methodEvidence[id],form=recordForm(p,'method:'+id,'방법 완료 근거',ev?.text||'');const act=node('div',null,'edss-flex',p);button(act,'방법 검토 상태 기록',()=>{try{const rec=S.expertRecord(state,'method:'+id,form.note.value);if(rec.completed!==false&&!x.ready){message('필수 조건을 충족하지 못해 수행 완료로 기록할 수 없습니다. 계획·보류 상태를 선택하세요.',true);return;}E.attachRecordEvidence(state,'method',id,rec,state.methodEvidence[id]||null);state.methodEvidence[id]=rec;refresh();}catch(e){message(e.message,true);}});button(act,'완료 기록 해제',()=>{E.scope.log(state,{kind:'remove_method_evidence',context:E.scope.resolve(state).context,id,before:state.methodEvidence[id]||null});delete state.methodEvidence[id];refresh();});small(p,'계획·보류 선택은 수행 완료가 아닙니다. 공통 입력 변경 시 관련 기록을 재확인하세요.');
  }
  function flatten(r){return r.children?.length?r.children.flatMap(flatten):[r];}
  function fmtOrText(v){return v===null||v===undefined?'미확인':typeof v==='number'?fmt(v):String(v);}
  function openNote(path){
    window.altOpenNote(path); message('Obsidian 연결 안내를 확인하세요. 기존 노트는 변경하지 않습니다.');
  }
  function renderGaps(){
    gapsBox.querySelectorAll('.edss-gap-output').forEach(x=>x.remove());const div=node('div',null,'edss-gap-output',gapsBox);const gs=E.gaps(state,evaluation);const ul=node('ul',null,'edss-list',div);
    gs.slice(0,8).forEach(x=>{const li=node('li',null,'',ul);node('strong',C.get(x.id).name,'',li);small(li,(x.status==='NO'?'미충족 · ':'미확인/해당없음 재검토 · ')+x.methods.length+'개 방법 · 필수 '+x.required.length+'개');small(li,C.get(x.id).description||C.get(x.id).criteria);});
    const ds=node('details',null,'',div);node('summary','전체 '+gs.length+'개 정보 보기','',ds);gs.forEach(x=>small(ds,C.get(x.id).name+' · 영향 '+x.methods.length+' · '+x.methods.join(', ')));
  }
  function renderLimits(){
    limitBox.querySelectorAll('.edss-limit-output').forEach(x=>x.remove());const div=node('div',null,'edss-limit-output',limitBox),v=E.values(state);const ul=node('ul',null,'edss-list',div);let list=['적용 가능 판정과 실제 수행 완료, 검증된 결론은 별도입니다.'];
    if(v.raw_waveform!=='YES')list.push('원시 파형 미확인/미제공: 저장 트렌드 주파수와 실제 기계진동 주파수를 구별하세요.');
    if(v.sensor_location!=='YES'||v.units_known!=='YES')list.push('센서 위치·단위가 미확인: 상부/하부·압력·힘·실제 에너지 결론을 제한합니다.');
    if(v.test_set!=='YES')list.push('독립 Test 미확보: 최종 일반화 검출 성능으로 보고할 수 없습니다.');
    if(v.enough_events!=='YES')list.push('독립 고장사건 충분성 미확인: 행 수가 많아도 고장 일반화 근거는 부족할 수 있습니다.');
    if(v.specs!=='YES')list.push('제품 규격이 미확보: Cp/Cpk에 관리한계를 대신 넣지 않습니다.');
    if(v.cause_validated!=='YES')list.push('물리 원인 미검증: 현재 패턴은 원인 후보와 추가 점검 설계에 사용합니다.');
    if(v.intervention_results!=='YES')list.push('개입 효과 미검증: 실제 개선이 확인되었다고 결론 내리지 않습니다.');
    if(v.online==='YES')list.push('온라인 목표: centered rolling·양방향 필터·완결 Cycle 대기 지연을 별도 평가하세요.');
    list.forEach(t=>node('li',t,'',ul));
  }
  function renderDomains(){
    domainBox.querySelectorAll('.edss-domain-output').forEach(x=>x.remove());const div=node('div',null,'edss-domain-output edss-grid',domainBox);
    for(const d of KB.domains){const ms=KB.methods.filter(m=>m.domain===d.id),b=node('div',null,'',div);small(b,d.name+' · '+ms.length+'개');const bar=node('div',null,'edss-bar',b);bar.setAttribute('role','img');const counts=[];for(const s of Object.keys(CONFIG.statusLabels)){const count=ms.filter(m=>evaluation.results.get(m.id).status===s).length;const span=node('span',null,'',bar);span.style.width=(100*count/ms.length)+'%';span.style.background='var(--ed-'+({ready:'green',conditional:'amber',unknown:'gray',blocked:'red',na:'gray'}[s])+')';span.title=statusText(s)+' '+count;counts.push(statusText(s)+' '+count);}bar.setAttribute('aria-label',counts.join(', '));small(b,counts.join(' / '));}
  }
  function renderCalculators(){
    calcBox.replaceChildren();const cal=E.calculate(E.values(state)),grid=node('div',null,'edss-grid-2',calcBox);
    const sections=[['DSP 계산',cal.dsp,{fs:'저장 fs (Hz)',nyquist:'Nyquist (Hz)',recordDFT:'DFT 길이 N/fs (s)',span:'첫~끝 시간 (N−1)/fs (s)',grid:'원 기록 DFT 격자 (Hz)',paddedGrid:'Zero-padding 격자 (Hz)',cyclesObserved:'fmin 관측 주기 수',samplesPerCycle:'주기당 원 샘플 수',samplingRatio:'fs/fmax',requiredN:'목표 격자에 필요한 N',requiredT:'목표 격자에 필요한 N/fs (s)',rpmHz:'회전속도 (Hz)',orderHz:'관심 Order (Hz)',stftTime:'STFT 창 시간 (s)',stftGrid:'STFT 창 격자 (Hz)',stftHop:'STFT hop 시간 (s)',harmonicsInBand:'Nyquist 미만 하모닉 수'}],['1자유도 모델 계산',cal.vibration,{fn:'비감쇠 fn (Hz)',criticalDamping:'임계감쇠계수',zeta:'감쇠비 ζ',fd:'감쇠 fd (Hz)',frequencyRatio:'가진 주파수비 r',magnification:'변위 동적 확대계수',forceTransmissibility:'전달력 / 가진력',logDecrement:'로그감쇠율 δ',zetaFromDecay:'자유감쇠 기반 ζ'}],['통계 계산',cal.stats,{n:'계산 표본 수',mean:'평균',sd:'표본 표준편차',cv:'변동계수 (평균 절댓값 기준)',iqr:'IQR',z:'Z-score',normalFraction:'정상 비율',abnormalFraction:'이상 비율',imbalance:'정상/이상 행 비',effectiveN_AR1:'AR(1) 근사 유효 n',meanCI95:'평균 95% 정규근사 CI',effectD:'표준화 평균차 Cohen d'}],['SQC 계산',cal.sqc,{Cp:'Cp (within SD)',Cpk:'Cpk / 단측 Cpu·Cpl',Pp:'Pp (전체 SD)',Ppk:'Ppk / 단측 Ppu·Ppl',withinSD:'MRbar/1.128 (MR 길이2)',I_LCL:'I LCL',I_UCL:'I UCL',MR_UCL:'MR UCL',EWMA_LCL:'EWMA 시점 LCL',EWMA_UCL:'EWMA 시점 UCL',DPMO:'DPMO'}],['판정 가능 데이터 성능',cal.performance,{precision:'Precision',recall:'Recall (판정 가능 양성)',F1:'F1',specificity:'Specificity',FPR:'FPR',FNR:'FNR',accuracy:'Accuracy',coverage:'전체 판정 Coverage',positiveCoverage:'양성 판정 Coverage',confirmedYield:'전체 양성 확인 수율',recallBounds:'전체 양성 검출률 가능 범위',cycleCoverage:'Full Cycle 고유 행 Coverage',evaluable:'판정 가능 n',total:'전체 n'}]];
    const frac=new Set(['normalFraction','abnormalFraction','precision','recall','F1','specificity','FPR','FNR','accuracy','coverage','positiveCoverage','confirmedYield','cycleCoverage']);
    for(const [title,obj,labels]of sections){const p=box(grid,title),t=node('table',null,'',p),body=node('tbody',null,'',t);for(const [k,label]of Object.entries(labels)){const tr=node('tr',null,'',body);node('td',label,'',tr);node('td',Array.isArray(obj[k])?obj[k].map(x=>k==='recallBounds'?pct(x):fmt(x)).join(' ~ '):frac.has(k)?pct(obj[k]):fmt(obj[k]),'edss-value',tr);}
      if(title.startsWith('DSP')){small(p,'Δf=fs/N은 DFT 격자입니다. 두 근접 성분을 구별하는 능력은 창·SNR·기록시간에 의존하며 Zero-padding으로 실제 정보가 늘지 않습니다.');frequencySVG(p,cal.dsp);if(cal.dsp.harmonics.length)small(p,'하모닉: '+cal.dsp.harmonics.map(h=>h.order+'× '+fmt(h.hz)+'Hz'+(h.inBand?'':' (범위 밖)')).join(' / '));}
      if(title.startsWith('1자유도'))small(p,cal.vibration.modelConfirmed?'1자유도·선형·경계조건을 충족으로 입력했습니다. 모델 수치·단위·동정의 실제 타당성은 별도 검증 필요.':'가정한 선형 1자유도 모델의 수치 계산입니다. 실제 설비 파라미터로 확정하지 마세요. δ 계산은 자유감쇠·같은 방향 피크·점성감쇠 가정입니다.');
      if(title.startsWith('통계'))small(p,'평균 CI는 독립·정규근사가 충족으로 입력된 경우의 1.96 정규근사입니다. 작은 표본은 t/정확·블록 CI 검토. AR(1) 유효 n은 정상·AR(1) 근사에서만 참고. '+(cal.stats.sampleError||''));
      if(title.startsWith('SQC'))small(p,'Cp/Cpk는 안정·정규·MSA·독립 충족과 within SD 필요. Pp/Ppk는 관측기간 기술치이며 불안정 공정의 미래 보증이 아닙니다. I/EWMA 한계는 Phase I·같은 상태·독립이 확인된 경우만 표시.');
      if(title.startsWith('판정')){small(p,'미평가 양성은 FN에 합치지 않습니다. 전체 양성 확인 수율=TP/(TP+FN+미평가 양성); 검출률 가능 범위는 미평가가 모두 음성/양성 판정일 극단입니다.');const b=node('div',null,'edss-bar',p);if(cal.performance.coverage!==null){const span=node('span',null,'',b);span.style.width=(100*cal.performance.coverage)+'%';span.style.background='var(--ed-gray)';}small(p,'막대: 전체 데이터 중 판정 가능한 비율 (입력값 기반)');}
    }
  }
  function frequencySVG(parent,d){
    if(d.nyquist===null)return;const ns='http://www.w3.org/2000/svg',svg=doc.createElementNS(ns,'svg');svg.setAttribute('viewBox','0 0 460 75');svg.setAttribute('role','img');svg.setAttribute('aria-label','저장 신호 Nyquist와 목표 주파수 비교');
    const max=Math.max(d.nyquist,E.values(state).fmax||0)*1.15,x=v=>30+v/max*400;
    function el(tag,attrs,text){const e=doc.createElementNS(ns,tag);for(const [k,v]of Object.entries(attrs))e.setAttribute(k,v);if(text)e.textContent=text;svg.append(e);}
    el('line',{x1:30,x2:430,y1:30,y2:30,stroke:'var(--ed-line)','stroke-width':6});el('line',{x1:30,x2:x(d.nyquist),y1:30,y2:30,stroke:'var(--ed-gray)','stroke-width':6});el('text',{x:30,y:56,fill:'var(--ed-muted)','font-size':10},'0');el('text',{x:x(d.nyquist),y:16,fill:'var(--ed-muted)','font-size':10,'text-anchor':'middle'},'Nyquist '+fmt(d.nyquist)+' Hz');
    if(E.values(state).fmax){el('circle',{cx:x(E.values(state).fmax),cy:30,r:5,fill:E.values(state).fmax<d.nyquist?'var(--ed-green)':'var(--ed-red)'});el('text',{x:x(E.values(state).fmax),y:62,fill:'var(--ed-fg)','font-size':10,'text-anchor':'middle'},'공통 참고 목표 '+fmt(E.values(state).fmax)+' Hz');}parent.append(svg);small(parent,'저장 데이터 기준. 원 센서 유효 대역·anti-aliasing·물리 해석 가능성과 별도입니다.');
  }
  function renderEngineering(){
    engineeringBox.querySelectorAll('.edss-engineering-output').forEach(x=>x.remove());const div=node('div',null,'edss-engineering-output',engineeringBox),wrap=node('div',null,'edss-tablewrap',div),t=node('table',null,'',wrap),head=node('thead',null,'',t),r=node('tr',null,'',head);['상태 분기','확인할 증거','다음 조치'].forEach(x=>node('th',x,'',r));const b=node('tbody',null,'',t);KB.engineeringRoutes.forEach(x=>{const r=node('tr',null,'',b);[x.state,x.evidence,x.action].forEach(s=>node('td',s,'',r));});
  }
  v2View=createV2View({E,doc,node,button,small,select,getState:()=>state,setState:s=>{state=s;},refresh,message,openDetail,recordForm});
  E.validate();build();
  return {getState:()=>E.copy(state),getEvaluation:()=>evaluation,setState:s=>{state=E.importJSON(E.exportJSON(s));build();},refresh,root,destroy:()=>root.remove()};
}


// UI additions reuse the existing widget, records and single Master Table.
function createV2View(h){
 const {E,doc,node,button,small,select,getState,setState,refresh,message,openDetail,recordForm}=h;
 const status=s=>E.CONFIG.statusLabels[s]||s;
 function contextPanel(parent){
  const s=getState(),g=E.scope.ensure(s),a=g.active;parent.replaceChildren();node('summary','분석 범위·조건 계층 · '+E.scope.resolve(s).contextKey,'',parent);
  small(parent,'공통 기본값 → Dataset → Signal → Analysis Unit → Method 순으로 명시한 값만 덮어씁니다. 빈칸/미확인도 명시한 값이며, 상속 해제 버튼과 다릅니다.');
  const row=node('div',null,'edss-grid',parent);
  select(row,'V2 · Dataset',Object.values(g.datasets).map(x=>[x.id,x.name]),a.dataset,id=>{const signal=Object.values(g.signals).find(x=>x.dataset===id),unit=signal&&Object.values(g.units).find(x=>x.signal===signal.id);if(!signal||!unit){message('새 Dataset 아래 Signal과 Unit을 먼저 생성하세요.',true);return;}E.scope.activate(s,{dataset:id,signal:signal.id,unit:unit.id});refresh();});
  select(row,'V2 · Signal',Object.values(g.signals).filter(x=>x.dataset===a.dataset).map(x=>[x.id,x.name]),a.signal,id=>{const u=Object.values(g.units).find(x=>x.signal===id);if(!u){message('Signal의 Unit을 생성하세요.',true);return;}E.scope.activate(s,{...a,signal:id,unit:u.id});refresh();});
  select(row,'V2 · Analysis Unit',Object.values(g.units).filter(x=>x.signal===a.signal).map(x=>[x.id,x.name+' · '+(x.kind||E.values(s).unit||'미지정')]),a.unit,id=>{E.scope.activate(s,{...a,unit:id});refresh();});
  const controls=node('div',null,'edss-flex',parent);select(controls,'V2 · 입력 계층',[['project','Project 기본값'],['dataset','Dataset'],['signal','Signal'],['unit','Analysis Unit'],['method','Method']],s.editorLevel||'project',v=>{s.editorLevel=v;refresh();});
  select(controls,'V2 · Method 입력 대상',E.KB.methods.map(m=>[m.id,m.id+' '+m.name]),s.editorMethodId||'S06',v=>{s.editorMethodId=v;refresh();});small(parent,'아래 전문가 공통 조건 입력은 선택한 계층에 저장됩니다. Method 계층은 선택한 방법의 설정만 바꿉니다.');
  const edit=node('div',null,'edss-flex',parent);select(edit,'V2 · 상속할 조건',E.KB.conditions.filter(c=>c.inputType!=='derived').map(c=>[c.id,c.name]),s.inheritCondition||'fs',v=>{s.inheritCondition=v;});button(edit,'선택 조건을 상위 계층에서 상속',()=>{try{if((s.editorLevel||'project')==='project')throw Error('Project는 기본 계층입니다. Dataset·Signal·Unit·Method를 선택하세요.');E.scope.inherit(s,s.inheritCondition||'fs',s.editorLevel,s.editorMethodId||'S06');refresh();}catch(e){message(e.message,true);}});
  const make=node('div',null,'edss-flex',parent);select(make,'V2 · 새 Unit 종류',E.scope.unitKinds.map(x=>[x,x]),s.newUnitKind||'segment',v=>{s.newUnitKind=v;});
  button(make,'Dataset 생성',()=>{const d=E.scope.create(s,'dataset');const old=E.copy(g.active);g.active.dataset=d;const sig=E.scope.create(s,'signal');g.active.signal=sig;const u=E.scope.create(s,'unit','원시 관측','raw');g.active=old;E.scope.activate(s,{dataset:d,signal:sig,unit:u});s.editorLevel='dataset';refresh();});
  button(make,'Signal 생성',()=>{const sig=E.scope.create(s,'signal'),old=E.copy(g.active);g.active.signal=sig;const u=E.scope.create(s,'unit','원시 관측','raw');g.active=old;E.scope.activate(s,{...old,signal:sig,unit:u});s.editorLevel='signal';refresh();});
  button(make,'Analysis Unit 생성',()=>{const u=E.scope.create(s,'unit','',s.newUnitKind||'segment');E.scope.activate(s,{...a,unit:u});s.editorLevel='unit';refresh();});
  const source=node('div',null,'edss-flex',parent);small(source,'현재 자료 버전: '+g.datasets[a.dataset].version);const file=node('input',null,'',source);file.type='file';file.setAttribute('aria-label','V2 · 현재 Dataset 파일 연결');
  file.addEventListener('change',async()=>{const f=file.files?.[0];if(!f)return;try{const bytes=await f.arrayBuffer(),crypto=doc.defaultView.crypto;let version='metadata:'+f.name+':'+f.size+':'+f.lastModified;if(crypto?.subtle){const hash=await crypto.subtle.digest('SHA-256',bytes);version='sha256:'+Array.from(new Uint8Array(hash)).map(b=>b.toString(16).padStart(2,'0')).join('');}const d=g.datasets[a.dataset],old=d.version;d.version=version;d.file={name:f.name,size:f.size,lastModified:f.lastModified};s.revision++;E.scope.log(s,{kind:'data_version',id:d.id,before:old,after:version});refresh();message('파일 참조를 연결했습니다. 데이터 자동 분석·업로드·Vault 저장은 하지 않았습니다.');}catch(e){message('파일 연결 실패: '+e.message,true);}});
  const claims={};for(const r of E.results.active(s)){if(r.stale||r.applicabilityAtRecord==='blocked'||!['usable','limited'].includes(r.data.answers.usability))continue;for(const c of E.KB.resultRegistry[r.methodId].outputConditions)(claims[c]??=[]).push(r);}
  const choices=Object.entries(claims).filter(([c,records])=>records.length>1);if(choices.length){const box=node('details',null,'edss-guide-more',parent);box.setAttribute('data-edss-view-key','v2:sources');node('summary','복수 결과의 판단 출처 선택','',box);small(box,'같은 조건의 결과가 다르면 자동 확정하지 않습니다. 현재 Unit 전체 또는 선택한 Method에 쓸 결과를 고르세요. Method 조건을 직접 지정하면 그 값이 우선합니다.');const method=s.editorLevel==='method'?(s.editorMethodId||'S06'):'*',key=E.scope.resolve(s).contextKey+'|'+method;for(const[c,records]of choices)select(box,'판단 출처 · '+E.C.get(c).name,[['','복수 결과 함께 검토'],...records.map(r=>[r.id,r.methodId+' v'+r.version+' · '+r.sourceId])],s.resultBindings?.[key]?.[c]||'',value=>{s.resultBindings??={};s.resultBindings[key]??={};const before=s.resultBindings[key][c]||null;if(value)s.resultBindings[key][c]=value;else delete s.resultBindings[key][c];s.revision++;E.scope.log(s,{kind:'result_source_selection',context:E.scope.resolve(s).context,methodId:method,id:c,before,after:value||null});refresh();});}
  const history=node('details',null,'edss-guide-more',parent);history.setAttribute('data-edss-view-key','v2:history');node('summary','최근 변경·근거 연결 이력 '+s.changeLog.length+'건','',history);s.changeLog.slice(-12).reverse().forEach(x=>small(history,x.sequence+' · '+x.at+' · '+x.kind+' · '+(x.id||x.methodId||'')+' · '+(x.reason||'')));
 }
 function decisions(parent,e){
  const s=getState(),d=E.results.decisions(s,e);parent.replaceChildren();node('h3','현재 판단과 다음 행동','',parent);small(parent,d.status+' · '+E.scope.resolve(s).contextKey);
  const cards=node('div',null,'edss-grid-2',parent);const c=(title,text)=>{const x=node('div',null,'edss-guide-explain',cards);node('strong',title,'',x);small(x,text);return x;};
  c('현재 판단',d.conclusion);c('주요 근거',d.records.length?d.records.filter(x=>!x.stale).map(x=>x.methodId+' → '+x.sourceId).slice(0,4).join(' / ')||'현재 범위의 결과 재확인 필요':'아직 방법별 분석 결과 미연결 · 안내형 기록도 검토합니다.');c('판단의 제약',d.issues.slice(0,2).map(x=>x.title).join(' / ')||'출처 연결과 결과 사용 가능성을 먼저 확인하세요.');const next=c('다음 작업 하나',d.actions[0]?.title||'방법 상세에서 관측한 분석 결과를 연결하세요.');
  for(const m of d.actions[0]?.methods.slice(0,3)||[])button(next,m.id+' · '+status(m.status),()=>openDetail(m.id));
  const details=node('details',null,'edss-guide-more',parent);details.setAttribute('data-edss-view-key','v2:decisions');node('summary','판단 이유·수정 작업·근거 자세히','',details);
  for(const issue of d.issues){const row=node('div',null,'edss-rule '+(issue.severity==='blocking'?'edss-blocked':'edss-conditional'),details);node('strong',issue.title,'',row);small(row,issue.reason);small(row,'근거: '+issue.sourceIds.join(', '));const task=issue.id==='features_repair'?'baseline':issue.id==='guide_fit_all'?'validation':issue.id==='scope_compare'?'baseline':null;if(task)button(row,'이 안내 기록 수정',()=>{E.reopenGuideRecord(s,task);refresh();});}
  for(const a of d.actions){const row=node('div',null,'edss-guide-history',details);node('strong',a.priority+' · '+a.title,'',row);small(row,a.reason);small(row,'근거: '+(a.sourceIds.join(', ')||'현재 구조화 기록'));for(const m of a.methods)button(row,m.id+' '+status(m.status),()=>openDetail(m.id));}
  d.limits.forEach(x=>small(details,x));
 }
 function methodDetail(parent,id,e){
  const s=getState(),m=E.M.get(id),r=e.results.get(id),target=node('div',null,'edss-guide-explain',parent);node('strong','이 방법에 적용한 범위·주파수·창','',target);small(target,r.contextKey+' · '+r.target.expression);small(target,'목표 '+(r.target.hz??'미확인')+' Hz / fs '+(r.values.fs_effective??'미확인')+' Hz / Nyquist '+(r.values.fs_effective?r.values.fs_effective/2:'미확인')+' Hz');
  if(r.target.components&&Object.keys(r.target.components).length)small(target,Object.entries(r.target.components).map(([k,v])=>k+': '+(typeof v==='number'?v.toFixed(4):v??'미확인')).join(' / '));if(r.window.length)small(target,'Window '+r.window.length+' / Overlap '+r.window.overlap+' / 실제 창 '+(r.window.windows??'미확인')+' / 격자 '+(r.window.grid??'미확인'));
  if(m.familyChildren?.length){small(target,'이 행은 방법군입니다. 전제·산출물이 다른 개별 항목을 따로 확인하세요.');for(const x of r.family)button(target,x.id+' '+status(x.status),()=>openDetail(x.id));}
  const proof=node('details',null,'edss-guide-more',parent);proof.setAttribute('data-edss-view-key','method:'+id+':criteria');node('summary','조건별 구체 기준·검증·출처·입력 계층','',proof);
  for(const cid of m.conditionDependencies){const c=E.C.get(cid);if(!c)continue;const g=c.verificationGuide,row=node('div',null,'edss-guide-history',proof);node('strong',c.name+' · '+String(r.values[cid]??'미확인'),' ',row);small(row,'적용 계층: '+(r.provenance[cid]?.level||'계산됨'));if(g){for(const[label,key]of [['관찰 조건','condition'],['판단 기준','criterion'],['필요 자료','requiredData'],['검증','verification'],['Python','python'],['예시','example'],['미충족 대응','onFailure'],['근거 성격','nature']])small(row,label+': '+g[key]);small(row,'출처 ID: '+g.sourceIds.join(', '));}}
  const guide=node('details',null,'edss-guide-more',parent);guide.setAttribute('data-edss-view-key','method:'+id+':execution');node('summary','실제 분석 실행 가이드','',guide);for(const[label,key]of [['목적','purpose'],['입력','inputs'],['분석 단위','unit'],['Python','python'],['전처리','preprocessing'],['파라미터 선정','parameters'],['필수 시각화','visualizations'],['판정 기준','decision'],['다음 분기','next'],['검증','validation'],['한계','limitations']]){const v=m.executionGuide?.[key];small(guide,label+': '+(Array.isArray(v)?v.join(' / '):v||'등록된 방법 설명 참조'));}
  const alternatives=node('details',null,'edss-guide-more',parent);alternatives.setAttribute('data-edss-view-key','method:'+id+':alternatives');node('summary','미충족 원인별 대체 경로 · 적용 조건 재검사','',alternatives);const list=E.alternatives(s,id,e);if(!list.length)small(alternatives,'현재 등록된 직접 대안이 없습니다. 목적·추가 자료·측정 조건부터 검토합니다.');for(const a of list){const row=node('div',null,'edss-guide-history',alternatives);button(row,a.id+' · '+status(a.status),()=>openDetail(a.id));small(row,a.reason+' / '+(a.usable?'현재 전제에서 검토 가능':'대안도 전제·선행 정보 보완 필요'));}
  const results=node('details',null,'edss-guide-more',parent);results.setAttribute('data-edss-view-key','method:'+id+':results');node('summary','분석 결과 입력 · 근거 연결 · 다음 작업 갱신','',results);small(results,'현재 범위 '+r.contextKey+'의 결과를 기록합니다. 입력은 분석 수행이나 원본 검증을 대신하지 않습니다.');
  const old=E.results.active(s).find(x=>x.methodId===id),key='result:'+id;
  if(old&&!s.recordForms?.[key]){s.recordForms??={};s.recordForms[key]=E.copy(old.data);}
  const form=recordForm(results,key,'V2 · 결과 선택 메모',old?.text||'');
  button(results,'이 분석 결과 기록 · 판단 갱신',()=>{try{if(form.hasNumericError())throw Error('숫자 오류를 먼저 수정하세요.');const data=s.recordForms[key],next=E.recordAnalysis(s,id,data);setState(next);refresh();message('결과·출처를 연결하고 다음 작업과 우선순위를 갱신했습니다.');}catch(e){message(e.message,true);}},'edss-active');
  if(old)small(results,'기록 v'+old.version+' · '+old.sourceId+' · '+(old.stale?'입력 변경 후 재확인 필요':old.data.answers.usability));
 }
 return {contextPanel,decisions,methodDetail};
}


