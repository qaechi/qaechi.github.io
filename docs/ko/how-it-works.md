---
title: 아키텍처
og_title: qaechi 아키텍처 — LLM 문서 추출, 인용 검증, Kafka 대용량 처리
description: qaechi가 푸는 문제와 방법. 모든 값의 근거, 정형과 비정형 문서를 하나의 엔진으로, 대용량을 위한 큐와 worker 풀, 업무 트랜잭션을 위한 outbox.
---

# 아키텍처

## 문제: 확인할 수 없는 값

대부분의 추출 도구와 LLM 프롬프트는 숫자나 이름을 돌려주지만, 어디서 왔는지는 보여 주지 않습니다.
누군가 문서를 열어 확인해야 하고, 아무도 확인하지 않으면 틀린 값이 청구서, 계약 시스템, RAG 답변으로
흘러갑니다.

## 근거 우선

qaechi-parser는 모든 값을 **원문 인용과 페이지와 함께** 반환하고, 그 인용이 실제로 문서에 있는지
확인합니다. 근거를 댈 수 없는 값은 추측하지 않고 비워 둡니다.

<div class="qaechi-diagram" data-hint="좌우로 스크롤하여 전체 다이어그램 보기" markdown>

```mermaid
flowchart LR
  doc["문서<br/>(PDF, PPTX, XLSX, CSV)"] --> ex["추출"]
  ex --> v["값: 1,225,000<br/>페이지: 3<br/>인용: 'Total 1,225,000'"]
  v --> chk{"인용이 문서에<br/>있는가?"}
  chk -- "예" --> ok["확인됨"]
  chk -- "아니요" --> bad["표시, 신뢰하지 않음"]
```

</div>

무엇을 받아들일지는 업무 애플리케이션이 정합니다. 확인된 값은 바로 흘려보내고, 나머지는 사람에게
넘기면 됩니다.

## 어떤 문서든, 하나의 결과

정해진 양식이든 자유 서술 문서든 같은 엔진으로 들어가 같은 형식으로 돌아옵니다. 모든 값에 원문 인용과
페이지가 붙고, 원문과 대조해 확인합니다.

<div class="qaechi-diagram" data-hint="좌우로 스크롤하여 전체 다이어그램 보기" markdown>

```mermaid
flowchart LR
  in["정형 또는<br/>비정형 문서"] --> x["qaechi-parser<br/>추출"]
  x --> g["근거 검증"] --> r["근거가 붙은 결과"]
```

</div>

## 문제: 처리량 { #scale }

프로세스 하나는 한 번에 문서 하나를 처리하고, 몇 분씩 응답을 기다리는 요청은 호출한 쪽을 묶어
둡니다. 여러 시스템에서 하루 종일 문서가 들어오면, 작업을 즉시 받아서 여러 worker에 나누되 하나도
잃거나 중복하지 않아야 합니다.

## 큐와 worker 풀

큐 모드에서 API는 작업을 받아 Kafka에 발행하기만 합니다. worker 프로세스들이 병렬로 작업을 가져가고,
더 빠르게 하려면 복제본을 늘립니다.

<div class="qaechi-diagram" data-hint="좌우로 스크롤하여 전체 다이어그램 보기" markdown>

```mermaid
sequenceDiagram
  participant App as 업무 애플리케이션
  participant API as parser API
  participant K as Kafka
  participant W as Worker
  participant DB as 작업 저장소
  App->>API: POST /jobs
  API->>DB: 작업 대기
  API->>K: 작업 메시지
  API-->>App: 202 jobId
  K->>W: 전달
  W->>DB: 선점(한 번만)
  W->>W: 근거와 함께 파싱
  W->>DB: 결과 저장
  W->>K: 결과 이벤트
  W->>K: 오프셋 commit
```

</div>

안전한 이유:

- **한 번만 선점.** worker는 파싱 전에 작업을 원자적으로 선점하므로, 두 번 전달된 메시지는 건너뜁니다.
- **저장한 뒤 commit.** worker가 작업 도중 죽으면 Kafka가 다시 전달하고, 몇 번 실패하면 무한 반복하지
  않고 실패로 기록합니다.
- **Dead-letter 토픽.** 아무도 읽을 수 없는 메시지는 사유와 함께 따로 둡니다.
- **trace 하나.** W3C `traceparent`가 메시지에 실려 가므로, 요청부터 큐, 모든 파이프라인 단계까지 trace
  하나로 보입니다.

## 결과를 기존 시스템으로

결과를 polling하는 방식도 확장되지 않습니다. 끝난 작업마다 **결과 이벤트**가 발행되고,
**qaechi-sink**가 이를 이미 운영 중인 DB의 행으로 바꿉니다. PostgreSQL(Supabase 포함), MySQL, MongoDB,
또는 고객 webhook입니다. 데이터 레이크라면 S3나 폴더에 Parquet 파일로 써서 DuckDB, Athena, Spark에서
바로 읽게 할 수도 있습니다. RAG용으로는 검증된 값마다 **근거 벡터**를 인용, 페이지와 함께 pgvector를
쓰는 PostgreSQL에 저장하므로, 검색 결과마다 출처를 밝힐 수 있습니다.

<div class="qaechi-diagram" data-hint="좌우로 스크롤하여 전체 다이어그램 보기" markdown>

```mermaid
flowchart LR
  r[("결과 이벤트")] --> s["qaechi-sink"]
  s -- "GET /results/{id}" --> p["parser API"]
  s -- "upsert" --> db[("업무 테이블:<br/>extractions,<br/>extraction_values")]
  s -- "Parquet" --> lake[("데이터 레이크<br/>S3 또는 폴더")]
  s -- "검증된 값 임베딩" --> vec[("근거 벡터<br/>pgvector")]
  r --> other["다른 구독자:<br/>검색 색인, 알림"]
```

</div>

쓰기는 upsert라서 다시 전달된 이벤트는 아무것도 바꾸지 않습니다. 쓰기에 실패하면 재시도하고, 그래도
안 되면 dead-letter 토픽으로 보냅니다.

실패한 작업의 이벤트에는 `errorCode`(`source_not_found`, `timeout`, `rate_limited` 등)도 담기므로,
프로그램이 다시 해도 안 될 문서와 재시도할 만한 문서를 구분할 수 있습니다.

## 문제: 이중 쓰기

파싱 요청이 업무 변경에 속하는 경우, 예를 들어 새 계약서를 읽어야 할 때, 서비스는 계약을 저장하고
**동시에** 요청을 발행해야 합니다. 둘을 따로 하면 그 사이에 장애가 나서 하나를 잃습니다. DB와 Kafka에
걸친 분산 트랜잭션은 선택지가 아닙니다.

## Transactional outbox와 CDC

서비스는 업무 행과 **outbox** 행을 하나의 로컬 트랜잭션으로 씁니다. CDC relay가 outbox를 읽어 Kafka에
발행합니다. 둘 다 일어나거나, 둘 다 일어나지 않습니다.

<div class="qaechi-diagram" data-hint="좌우로 스크롤하여 전체 다이어그램 보기" markdown>

```mermaid
sequenceDiagram
  participant S as 업무 서비스
  participant DB as 운영 DB
  participant R as CDC relay
  participant K as Kafka
  S->>DB: BEGIN
  S->>DB: 계약 저장
  S->>DB: outbox 저장(파싱 요청)
  S->>DB: COMMIT
  R->>DB: 새 outbox 행 읽기
  R->>K: 작업 메시지 발행
```

</div>

Spring Boot와 Python용 outbox starter는 [엔터프라이즈](enterprise.md) 단계에 포함됩니다. 발행하는 작업
메시지는 API가 쓰는 것과 같은 [계약](modules.md#contracts)이라서 worker는 차이를 알 수 없습니다.

## 한눈에 보기

모든 모듈이 OpenTelemetry 지표와 trace를 내보냅니다. 함께 제공하는 Grafana 대시보드는 세 가지 질문에
답합니다. 얼마나 많이, 얼마나 빨리, 그리고 **얼마나 정확하게**, 즉 근거가 확인된 값의 비율입니다. 모델이나
프롬프트를 바꾼 뒤 비율이 떨어지면 바로 보입니다.

| 대시보드 | 보여 주는 것 |
|---|---|
| **Qaechi: parser overview** | 처리량, 지연 시간, 근거 품질, trace, 그리고 Scale에서는 큐와 batch 실행 요약 |
| **Qaechi: batch runs** | 실행별 흐름, 품질(실패 비율, 재시도, 타임아웃), sink 적재, coordinator 상태, 실행별 상세 |

qaechi-sink도 자체 지표를 내보냅니다. 쓴 이벤트, 건너뛴 이벤트, dead-letter 토픽으로 보낸 이벤트, 재시도,
flush 시간, 쓴 벡터 수입니다.

