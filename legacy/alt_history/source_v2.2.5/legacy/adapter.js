// Browser/Streamlit integration only; the original decision rules remain unchanged.
const EDSS = createEDSS(KB);
const $ = id => document.getElementById(id);
const msg = text => { $('altMessage').textContent = text; };
let altDashboard;
function downloadText(text, name, type){
  const url=URL.createObjectURL(new Blob([text],{type:type+';charset=utf-8'}));
  const a=document.createElement('a');a.href=url;a.download=name;document.body.append(a);a.click();a.remove();setTimeout(()=>URL.revokeObjectURL(url),1000);
}
function projectFile(ext){const state=altDashboard.getState();const name=String(EDSS.values(state).project_name||'ALT').replace(/[<>:"/\\|?*\x00-\x1f]/g,'_').slice(0,80);return `${name}_${new Date().toISOString().slice(0,10)}.${ext}`;}
function safely(fn){return async()=>{try{await fn();}catch(e){msg('오류: '+e.message);}};}
window.altOpenNote = path => {
  $('notePath').textContent=String(path);$('notePanel').hidden=false;
  const update=()=>{const vault=$('vaultName').value.trim();const clean=String(path).trim();$('noteLink').removeAttribute('href');if(vault&&clean)$('noteLink').href='obsidian://open?vault='+encodeURIComponent(vault)+'&file='+encodeURIComponent(clean);};
  $('vaultName').oninput=update;update();$('notePanel').scrollIntoView({block:'nearest'});
};
$('closeNote').onclick=()=>{$('notePanel').hidden=true;};
try {
  altDashboard=mountEDSS(EDSS,$('altHost'),null);
  $('save').onclick=safely(()=>{downloadText(EDSS.exportJSON(altDashboard.getState()),projectFile('json'),'application/json');msg('설정 JSON 다운로드 요청 완료. 파일을 보관하세요.');});
  $('report').onclick=safely(()=>{downloadText(EDSS.exportMarkdown(altDashboard.getState()),projectFile('md'),'text/markdown');msg('전체 판단 보고서 다운로드 요청 완료.');});
  $('load').onclick=()=>$('loadFile').click();
  $('loadFile').onchange=safely(async()=>{const f=$('loadFile').files[0];try{if(!f)return;if(f.size>KB.config.maxJSONBytes)throw Error('설정 파일 크기 제한 초과');const next=EDSS.importJSON(await f.text());altDashboard.setState(next);msg('설정 JSON을 불러왔습니다: '+f.name);}finally{$('loadFile').value='';}});
  $('test').onclick=safely(()=>{const t=EDSS.selfTest();msg(t.filter(x=>x.pass).length+'/'+t.length+'개 통과\n'+t.map(x=>(x.pass?'PASS':'FAIL')+' · '+x.name+(x.error?' · '+x.error:'')).join('\n'));});
  $('theme').onclick=()=>{const el=document.documentElement;el.dataset.theme=el.dataset.theme==='dark'?'light':'dark';};
} catch(e){$('fatal').textContent='ALT 초기화 실패: '+e.message;throw e;}
