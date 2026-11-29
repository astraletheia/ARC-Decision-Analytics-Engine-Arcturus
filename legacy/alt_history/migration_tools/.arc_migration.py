from pathlib import Path
import hashlib, json, shutil

workspace=Path(__file__).resolve().parent
root=workspace/'ALT'
assert root.is_dir() and not (workspace/'ARC').exists(), 'Migration already applied or ambiguous roots'
history=root/'legacy/alt_history'
assert not history.exists()
history.mkdir(parents=True)
snapshot=history/'source_v2.2.5'
manifest={}
for source in list(root.rglob('*')):
    if not source.is_file(): continue
    rel=source.relative_to(root)
    if any(p in {'projects','archive','alt_history','__pycache__','.git','.pytest_cache'} for p in rel.parts): continue
    if source.suffix not in {'.py','.js','.cjs','.html','.md','.json','.toml','.txt'} and source.name not in {'VERSION','.gitignore'}: continue
    target=snapshot/rel; target.parent.mkdir(parents=True,exist_ok=True)
    shutil.copy2(source,target)
    manifest[rel.as_posix()]=hashlib.sha256(source.read_bytes()).hexdigest()
(snapshot/'manifest.json').write_text(json.dumps(manifest,indent=2,ensure_ascii=False),encoding='utf-8')
def move(source,target):
    source=source.resolve();target=target.resolve()
    assert source.is_relative_to(workspace) and target.is_relative_to(workspace)
    assert not target.exists(),target
    target.parent.mkdir(parents=True,exist_ok=True)
    shutil.move(str(source),str(target))
move(root/'archive',history/'archive')
move(root/'docs',history/'docs')
for name in ['Readme.md','CHANGELOG.md','ROADMAP.md']:
    move(root/name,history/'root_documents'/name)
for name in ['validate_v223.py','validate_kamp.py']:
    move(root/'tests'/name,history/'acceptance_scripts'/name)
move(root/'tools/reorganize_v225.py',history/'migration_tools/reorganize_v225.py')
source=Path(r'C:\Users\astra\Desktop\ALT_Project_Definition_v0.1.0.md')
(history/'sources').mkdir()
shutil.copy2(source,history/'sources'/source.name)
(root/'docs').mkdir()
# Rebrand only maintained sources. Historical evidence and registry bytes stay intact.
for folder in ['app','core','data_engine','engineering','machine_learning','analysis','tests','tools','legacy']:
    for path in (root/folder).rglob('*'):
        if not path.is_file() or 'alt_history' in path.parts or '__pycache__' in path.parts: continue
        if path.suffix not in {'.py','.js','.cjs','.html','.md'}: continue
        text=path.read_text(encoding='utf-8')
        text=text.replace('ALT','ARC').replace('altDashboard','arcDashboard').replace('altOpenNote','arcOpenNote').replace('altHost','arcHost').replace('altMessage','arcMessage').replace('alt_index_','arc_index_').replace('alt-toolbar','arc-toolbar').replace('alt-brand','arc-brand').replace('alt-message','arc-message').replace('alt-note','arc-note')
        text=text.replace("key='alt:'","key='arc:'")
        if path.name=='shell.html': text=text.replace('V2.0.0','__ARC_VERSION__').replace('ARC Decision System','ARC — Analysis Routing Core')
        if path.name=='builder.py': text=text.replace("replace('V2.0.0', 'V'+version())","replace('__ARC_VERSION__', 'v'+version())")
        if path.name=='dashboard.js': text=text.replace('ENGINEERING DECISION SYSTEM','ANALYSIS ROUTING CORE')
        if path.name=='dashboard.py':
            text=text.replace('ARC Engineering System','ARC — Analysis Routing Core')
            text=text.replace("'V'+version()+' · Engineering decision support · Development release'","'v'+version()+' · 아크투러스 · 분석 경로 결정 엔진 · 개발 중 (정식 릴리스 전)'")
            text=text.replace("'2.2.3'","'arc-0.1.0'").replace('V2.2.3 자동 역할 후보로 갱신','현재 기준의 자동 역할 후보로 갱신')
        if path.name=='dataset_registration.py': text=text.replace("'2.2.3'","'arc-0.1.0'")
        if path.name=='test_package_layout.py':
            text=text.replace("ROOT/'archive/","ROOT/'legacy/alt_history/archive/")
            text=text.replace("ROOT/record['target']","ROOT/'legacy/alt_history'/record['target']")
        if path.name=='test_preservation.py': text=text.replace("archive/v2.0.0/ARC.py","legacy/alt_history/archive/v2.0.0/ALT.py")
        if path.name=='test_package_layout.py': text=text.replace('v2.2.4/analysis','v2.2.4/analysis')
        if path.name=='validate_automatic_audit.py':
            text=text.replace("docs/KAMP_VALIDATION.json","legacy/alt_history/docs/KAMP_VALIDATION.json")
            text=text.replace("ROOT/'docs'/('VALIDATION_V'+version()+'.json')","ROOT/'docs/validation'/('v'+version()+'-baseline.json')")
        path.write_text(text,encoding='utf-8')
entry=(root/'ALT.py').read_text(encoding='utf-8').replace('ALT','ARC')
(root/'ARC.py').write_text(entry,encoding='utf-8')
# The exact predecessor entry is preserved in the source snapshot.
(root/'ALT.py').unlink()
(root/'VERSION').write_text('0.1.0\n',encoding='utf-8')
(root/'docs/validation').mkdir()
definition=source.read_text(encoding='utf-8-sig').replace('ALTAIR (ALT)','ARC (아크투러스) — Analysis Routing Core').replace('ALT','ARC')
definition=definition.replace('# Project ARC — 문제 정의 및 v0.1.0 개발 계획','# ARC — Analysis Routing Core: 프로젝트 정의 및 v0.1.0 개발 계획',1)
definition=definition.replace('Engineering Analysis Accelerator','Analysis Routing Core')
definition=definition.replace('## 0. 개발 계보 재정립','> 문서 상태: 개발 목표·제약의 기준서. 구현 완료 보고서가 아니다. 명칭은 사용자 요청에 따라 ARC(아크투러스), Analysis Routing Core, 분석 경로 결정 엔진으로 통일했다. 선행 자산의 실제 상태는 [STATUS.md](STATUS.md), 검증은 [VALIDATION.md](VALIDATION.md)를 따른다. 원문은 legacy/alt_history/sources에 수정 없이 보존한다. 외부 논문·대회 일정은 이 작업에서 독립 검증하지 않았다.\n\n## 0. 개발 계보 재정립')
(root/'docs/PROJECT_DEFINITION.md').write_text(definition,encoding='utf-8')
(history/'README.md').write_text('''# 선행 ALT 개발 이력 (읽기 전용 근거)

ARC v0.1.0 이전의 V1/V2 계보는 모두 레거시다. 현재 제품 버전이나 릴리스 완료 증거로 해석하지 않는다.

| 경로 | 보존 내용 |
|---|---|
| source_v2.2.5/ | 재명명 직전 소스·설정·문서 전체 사본 및 SHA-256 manifest |
| archive/ | 원본 v2.0.0, 이전 리팩터링 사본, 이관·편집기 복구 기록 |
| docs/, root_documents/ | 이전 로드맵·체인지로그·검증·개발 문서 |
| sources/ | 사용자가 제공한 프로젝트 정의 원문 (수정 없음) |
| acceptance_scripts/, migration_tools/ | 과거 버전 전용 검증 및 일회성 이관 스크립트 |

과거 파일의 ALT 명칭과 버전은 출처 보존을 위해 유지한다. 이 폴더는 현재 코드의 검색·실행·자동 테스트 대상이 아니다. 실제 데이터와 과거 프로젝트 결과는 projects/ 및 외부 데이터 위치에 그대로 보존한다. 기존 Git 이력·태그는 변경하지 않았다.
''',encoding='utf-8')
move(root,workspace/'ARC')
print('Renamed ALT -> ARC; predecessor files preserved:',len(manifest))
