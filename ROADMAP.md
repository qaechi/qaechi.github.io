# qaechi 로드맵

사이트(qaechi.github.io)에는 싣지 않는 작업 계획입니다. 이 파일은 `docs/` 밖에 있어 사이트 빌드에 포함되지 않습니다.
단계별 상세 설계는 foundation 폴더의 `PLAN.md`(0~B), `BATCH-PLAN.md`(C), `BLOG-PLAN.md`(블로그)에 있습니다.

마지막 확인: 2026-12-03

## 단계

| 단계 | 내용 | 상태 |
|---|---|---|
| 0. 정식 배포 | qaechi-parser PyPI 배포와 서명된 출처 증명 | 완료 (parser 2.0) |
| A. 관측성 | OpenTelemetry 지표와 trace, Grafana가 포함된 Lite 스택 | 완료 (parser 2.1) |
| B. 확장 | Kafka 큐 모드와 worker, PostgreSQL/MySQL/MongoDB 저장소, contracts, sink, 부하 테스트, Redis 결과 캐시와 공유 LLM 호출 한도 | 완료 (parser 2.4, stack Redis PR #6) |
| C. 배치 | 배치 coordinator, 진행률과 리포트, S3 소스, Parquet와 pgvector 출력, Airflow 예제 | 예정 (설계 확정, 구현 전) |
| D. 엔터프라이즈 | Spring Boot와 Python용 transactional outbox, CDC, Kibana, Helm과 KEDA, Maven Central | 예정 |

진행 중인 작업은 없습니다. 열린 PR도 없습니다(2026-12-03 기준, 모든 qaechi 저장소).

## 다음 순서: 단계 C

같은 묶음 안의 작업은 파일이 겹치지 않아 동시에 진행할 수 있습니다. 다음 묶음은 앞 묶음의 PyPI 배포 뒤에 시작합니다.

### 묶음 1: 지금 시작 가능

| 순서 | 작업 | 저장소 | 결과 |
|---|---|---|---|
| 1-1 | C1 `runId`, `errorCode`, `Topics.BATCH_JOBS`, 스키마 재생성 | qaechi-contracts | contracts 1.1.0 |
| 1-2 | C2 S3 소스 `[s3]`, MinIO 통합 테스트 | qaechi-parser | (2.5.0에 포함) |
| 1-3 | C11 묶어 쓰기 `Target.flush`/`batched` | qaechi-sink | (1.1.0에 포함) |
| 1-4 | C4 저장소 뼈대 | qaechi-batch (신규) | |

직접 하실 일: GitHub `qaechi/qaechi-batch` 저장소 생성, PyPI pending publisher(`qaechi-batch`), environment `pypi`와 `PYPI_PUBLISH`, GHCR `batch` 패키지 권한.

### 묶음 2

| 순서 | 작업 | 선행 | 결과 |
|---|---|---|---|
| 2-1 | C3 결과 이벤트에 `runId`, `errorCode` | contracts 1.1.0 | parser 2.5.0 |
| 2-2 | C12 Parquet 대상 | 1-3, contracts 1.1.0 | sink 1.1.0 |
| 2-3 | C5 모델, manifest 읽기, `validate` | 1-4 | |
| 2-4 | C6 PostgreSQL 스키마, 실행 생성, 발행 루프 | 2-3 | |

### 묶음 3

| 순서 | 작업 | 선행 | 결과 |
|---|---|---|---|
| 3-1 | C7 결과 수신, 타임아웃, 재시도, 제어 | 2-4 | |
| 3-2 | C8 HTTP API, `BatchClient`, CLI | 3-1 | |
| 3-3 | C9 리포트, 증분 실행 | 3-2 | |
| 3-4 | C10 지표, Dockerfile, 배포 | 3-3 | batch 0.1.0, `ghcr.io/qaechi/batch:0.1.0` |
| 3-5 | C13 + C14 sink 지표, pgvector 대상 | 2-2 | sink 1.2.0 |

### 묶음 4: 통합

| 순서 | 작업 | 선행 | 결과 |
|---|---|---|---|
| 4-1 | C15 Postgres(pgvector), MinIO, `versions.env` | parser 2.5.0, sink 1.2.0 | |
| 4-2 | C16 `stacks/batch`, `batch-smoke.sh`, CI | 4-1, batch 0.1.0 | |
| 4-3 | C17 배치 대시보드, README | 4-2 | stack CalVer 릴리스 |
| 4-4 | C18 Airflow 예제 | 4-3 | qaechi-examples |
| 4-5 | C19 사이트 Batch 페이지, 호환표, `/schemas/v1/` | 4-3 | qaechi.github.io |

## 그다음: 단계 D

설계 문서가 아직 없습니다. 단계 C가 끝나면 outbox starter, CDC, Kibana, Helm/KEDA, Maven BOM과 첫 Maven Central 배포 순으로 설계합니다.

## 상시 작업

- 블로그: 격주 1편(영어) + 한국어판. 문체는 `BLOG-STYLE.md`.
- 보안: 스택 이미지 주간 재스캔. Grafana 13.3.2의 OpenFGA CVE 예외는 2026-12-31에 만료되므로 그 전에 다시 확인합니다.
