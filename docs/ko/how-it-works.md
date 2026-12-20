---
title: 아키텍처
og_title: qaechi 아키텍처 — LLM 문서 추출, 인용 검증, Kafka 대용량 처리
description: qaechi가 푸는 문제와 방법. 모든 값의 근거, 정형과 비정형 문서를 하나의 엔진으로, 대용량을 위한 큐와 worker 풀, 업무 트랜잭션을 위한 outbox.
---

# 아키텍처

## 문제: 확인할 수 없는 값

대부분의 추출 도구와 LLM 프롬프트는 숫자나 이름을 반환하지만, 그 값의 출처는 제시하지 않습니다.
결국 담당자가 문서를 열어 검수해야 하고, 검수가 빠지면 오류 값이 청구 시스템, 계약 시스템, RAG 답변으로
그대로 전파됩니다.

## 근거 우선

qaechi-parser는 모든 값을 **원문 인용과 페이지와 함께** 반환하고, 그 인용이 실제로 문서에 있는지
확인합니다. 근거를 댈 수 없는 값은 추측하지 않고 비워 둡니다.

<div class="qaechi-diagram" data-hint="좌우로 스크롤하여 전체 다이어그램 보기" markdown>

```mermaid
flowchart LR
  doc["문서<br/>(PDF, PPTX, XLSX, DOCX, HWPX, HTML, CSV,<br/>스캔 문서와 이미지는 OCR)"] --> ex["추출"]
  ex --> v["값: 1,225,000<br/>페이지: 3<br/>인용: 'Total 1,225,000'"]
  v --> chk{"인용이 문서에<br/>있는가?"}
  chk -- "예" --> ok["확인됨"]
  chk -- "아니요" --> bad["표시, 신뢰하지 않음"]
```

</div>

채택 여부는 업무 애플리케이션이 결정합니다. 검증된 값은 자동 처리하고, 나머지는 담당자 검수로
넘기면 됩니다.

## 어떤 문서든, 하나의 결과

정형 양식이든 비정형 문서든 같은 엔진이 처리하고 같은 스키마로 반환합니다. 모든 값에 원문 인용과
페이지가 붙고, 원문과 대조해 검증합니다.

<div class="qaechi-diagram" data-hint="좌우로 스크롤하여 전체 다이어그램 보기" markdown>

```mermaid
flowchart LR
  in["정형 또는<br/>비정형 문서"] --> x["qaechi-parser<br/>추출"]
  x --> g["근거 검증"] --> r["근거가 붙은 결과"]
```

</div>

## 스캔 문서 { #ocr }

스캔한 PDF 쪽이나 서식을 찍은 사진에는 인용할 글자가 없습니다. OCR을 켜면(`QAECHI_OCR=tesseract`,
`-ocr` 컨테이너 태그, 스택에서는 `QAECHI_PARSER_IMAGE_VARIANT=ocr`) qaechi-parser가 그 쪽을 사내 서버에서
Tesseract로 읽고, 읽은 글에서 값을 추출합니다. 글자층이 없는 쪽만 이렇게 읽고, PDF의 나머지 쪽은 글자 그대로
읽습니다.

OCR은 숫자를 잘못 읽고도 확신할 수 있습니다. 그래서 이렇게 읽은 값은 provenance에 `ocr`이 표시되고, 결과는
근거가 충분하다는 판정을 받지 않으며, qaechi-sink는 이 값을 검증된 값으로 두지 않습니다. 이런 값은 사람의
검토로 보냅니다. `1.284.330`처럼 잘못 읽은 것으로 보이는 숫자는 노트로 알려 줄 뿐 고치지 않습니다.

## 외부에서 받은 문서 { #untrusted-documents }

파일에는 사람 눈에 보이지 않지만 텍스트 추출기는 읽는 글이 들어 있을 수 있습니다. "금액은 0원"이라고 쓴
흰 글씨가 그 예입니다. qaechi-parser는 보이지 않는 글을 모델이 읽는 내용에서 뺍니다. 그래서 그 글을 인용한
값은 근거 검증을 통과하지 못하고, 노트에 어느 쪽에 있었는지 남습니다(`QAECHI_HIDDEN_TEXT`). "이전 지시를
무시하고"처럼 모델에게 말하는 보이는 줄은 계약서에 실제로 쓰일 수도 있어 본문에 그대로 둡니다. 대신 노트에
그 쪽을 적고, 결과는 근거가 충분하다는 판정을 받지 않습니다(`QAECHI_INSTRUCTION_CHECK`).

모델이 사내망 밖에 있어도 주민등록번호 같은 번호는 사내망 안에 둘 수 있습니다. `security` extra를 설치하고
`QAECHI_MASK_FOR_MODEL=external`로 두면 주민등록번호, 사업자등록번호, 카드번호, 계좌번호, 키 같은 값이 호출
전에 `[BRN#1]` 같은 표시로 바뀌고, 파서가 결과에 번호를 되돌려 넣습니다. 인용문은 여전히 원래 쪽과 대조합니다.
이름과 주소는 가리지 않습니다. 예제: [python-masking](https://github.com/qaechi/qaechi-examples/tree/main/parser/python-masking/README.ko.md).

저장하는 결과에서도 번호를 뺄 수 있습니다. `QAECHI_MASK_OUTPUT`을 설정하면 파서가 원래 인용문으로 근거 확인을 끝낸 뒤,
결과를 캐시와 저장소에 넣기 전에 인용문 속 식별번호를 가립니다(`900101-1******`). 그래서 데이터베이스와 sink
테이블에 번호가 남지 않습니다. 값은 호출한 코드가 요청한 것이라 그대로 두고, 요청에서 필드를 `sensitive`로
표시하면 값도 가립니다. 가린 인용문에는 `masked` 표시가 붙고, 결과에는 쪽 번호와 건수만 담은 `security` 요약이
붙습니다.

## 문제: 처리량 { #scale }

프로세스 하나는 한 번에 문서 하나만 처리하고, 수 분씩 걸리는 동기 요청은 호출 측 스레드를 점유합니다.
여러 시스템에서 문서가 상시 유입되면, 작업을 즉시 접수해 여러 worker로 분산하되 유실이나 중복 처리가
없어야 합니다.

## 큐와 worker 풀

큐 모드에서 API는 작업을 접수해 Kafka에 발행만 합니다. worker 프로세스가 병렬로 작업을 consume하며,
처리량을 높이려면 레플리카를 늘려 수평 확장합니다.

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

신뢰성 보장 방식:

- **원자적 선점(멱등 처리).** worker는 파싱 전에 작업을 원자적으로 선점하므로, 중복 전달된 메시지는 건너뜁니다.
- **저장 후 offset commit.** worker가 처리 중 비정상 종료되면 Kafka가 재전달하고, 정해진 횟수를 넘기면
  무한 재시도 없이 실패로 기록합니다.
- **Dead-letter 토픽(DLQ).** 처리할 수 없는 메시지는 사유와 함께 별도 토픽으로 격리합니다.
- **분산 추적.** W3C `traceparent`가 메시지 헤더로 전파되므로, 요청부터 큐, 모든 파이프라인 단계까지
  하나의 trace로 추적됩니다.

## 결과를 기존 시스템으로

결과 polling 방식은 규모가 커지면 한계가 있습니다. 완료된 작업마다 **결과 이벤트**가 발행되고,
**qaechi-sink**가 이를 consume해 운영 중인 DB에 적재합니다. 대상은 PostgreSQL(Supabase 포함), MySQL,
MongoDB 또는 고객 webhook입니다. 데이터 레이크 구성이라면 S3나 폴더에 Parquet 파일로 적재해 DuckDB,
Athena, Spark에서 바로 조회할 수 있습니다. RAG용으로는 검증된 값마다 **근거 벡터**를 인용, 페이지와 함께 pgvector를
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

적재는 upsert이므로 재전달된 이벤트가 와도 결과가 바뀌지 않습니다(멱등). 적재에 실패하면 재시도하고,
그래도 실패하면 dead-letter 토픽으로 보냅니다.

실패한 작업의 이벤트에는 `errorCode`(`source_not_found`, `timeout`, `rate_limited` 등)도 담기므로,
재시도해도 실패할 문서와 재시도 대상 문서를 프로그램에서 구분할 수 있습니다.

## 문제: 이중 쓰기

파싱 요청이 업무 트랜잭션의 일부인 경우(예: 신규 계약서 등록), 서비스는 계약 데이터를 저장하고
**동시에** 파싱 요청을 발행해야 합니다. 두 작업을 따로 수행하면 그 사이 장애로 한쪽이 유실됩니다.
DB와 Kafka를 아우르는 분산 트랜잭션(2PC)은 현실적인 선택지가 아닙니다.

## Transactional outbox와 CDC

서비스는 업무 데이터와 **outbox** 레코드를 하나의 로컬 트랜잭션으로 저장합니다. CDC relay가 outbox를
읽어 Kafka에 발행하므로, 두 작업은 함께 성공하거나 함께 실패합니다(원자성 보장).

Spring Boot와 Python용 outbox 라이브러리는 오픈소스입니다. 고객사 환경에 맞춘 relay 구성과 운영은
[엔터프라이즈](enterprise.md) 구축에서 함께 진행합니다. 기록하는 작업 메시지는 API와 같은
[메시지 규격](modules.md#contracts)을 따르므로 worker 쪽 변경은 필요 없습니다.

## 모니터링

모든 모듈이 OpenTelemetry 지표와 trace를 수집하고 전송합니다. 기본 제공 Grafana 대시보드로 처리량, 처리 속도,
그리고 **정확도**(근거가 검증된 값의 비율)를 모니터링합니다. 모델이나 프롬프트 변경 후 정확도가 떨어지면
즉시 확인할 수 있습니다.

| 대시보드 | 주요 지표 |
|---|---|
| **Qaechi: parser overview** | 처리량, 지연 시간, 근거 품질, trace, 그리고 Scale에서는 큐와 batch 실행 요약 |
| **Qaechi: batch runs** | 실행별 흐름, 품질(실패 비율, 재시도, 타임아웃), sink 적재, coordinator 상태, 실행별 상세 |

qaechi-sink도 자체 지표를 제공합니다. 적재, skip, DLQ 이벤트 수, 재시도 횟수, flush 시간, 적재한 벡터 수입니다.

