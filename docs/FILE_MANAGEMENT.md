# ARC 파일 관리

현재 실행은 ARC/ARC.py다. 루트에는 실행점·설정·핵심 문서만 유지한다. 기능은 core, data_engine, engineering, machine_learning, knowledge, app에 구분한다. 상세 경계는 [구조](ARCHITECTURE.md)를 따른다.

과거 V1/V2 문서·체인지로그·소스·이관 기록은 legacy/alt_history/에 보존한다. source_v2.2.5/manifest.json의 SHA-256으로 재정립 직전 사본을 검증한다. 레거시 파일의 이름·버전·경로 문자열은 출처 보존을 위해 수정하지 않는다. 과거 전용 스크립트는 현재 실행용이 아니다.

현재 검증 결과는 docs/validation/에 저장한다. 과거 검증 결과는 legacy/alt_history/docs/, 사용자 프로젝트와 이전 실행 결과는 projects/에 보존한다. 제조 원본·비밀정보는 공개 저장소에 포함하지 않는다. knowledge/registry.json과 source_info.json의 출처를 보존한다.

일회성 재정립 스크립트는 legacy/alt_history/migration_tools/에만 보관하고 재실행하지 않는다. 편집기 저장 충돌은 현재 파일과 편집본을 비교·백업 후 해결하며 사용자 변경을 덮어쓰지 않는다.

이번 Inspection 개발 직전 ARC 사본 73개와 요청 원문은 legacy/arc_history/before_inspection/에 manifest와 함께 보존했다. 이는 현재 실행 코드가 아니다. 현재 Schema는 docs/attribute_profile.schema.json, 새 실데이터/런타임 결과는 docs/validation/inspection-*.json이다.

프로젝트 저장 파일에는 Working 데이터 및 Undo 사본·속성·이력이 포함된다. 별도 Raw CSV 보관과 구분하며 projects/는 기존 .gitignore 대상으로 유지한다. 테스트용 runtime fixture는 projects/validation/에 있으며 사용자 데이터에 적용하지 않는다.
