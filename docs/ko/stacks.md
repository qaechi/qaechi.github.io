---
title: 스택 고르기
description: Python 라이브러리부터 worker 풀이 있는 Kafka 스택까지, 어떤 Qaechi 모듈을 띄울지와 엔터프라이즈 도입 문의 시점.
---

# 스택 고르기

지금 필요한 가장 작은 스택을 고르세요. 모든 스택이 같은 API와 같은 메시지([qaechi-contracts](modules.md#contracts))를
쓰므로, 위 단계로 옮겨도 애플리케이션 코드는 바뀌지 않습니다.

| | Library | Lite | Scale | Batch | Enterprise |
|---|---|---|---|---|---|
| **대상** | Python 앱 하나 | 팀, PoC, 사내 도구 | 여러 시스템, 상시 대용량 | 대량 일괄 또는 야간 적재 | 핵심 업무 흐름 |
| **처리량** | 몇 건씩 | 하루 수천 건까지 | 하루 수만 건 이상 | 실행당 수십만 건 | 제한 없음 |
| **띄우는 것** | 없음 | 파서 서비스 1개와 대시보드 | API, worker, Kafka, DB, sink | coordinator, worker, Kafka, 저장소 | Scale에 outbox, CDC, Kubernetes |
| **서버** | 내 앱의 서버 | 작은 서버 1대 | 큰 서버 1대 또는 여러 대 | 여러 대, 실행 동안만 | 내 플랫폼 |
| **상태** | 사용 가능 | 사용 가능 | 사용 가능 | 예정 | [문의](enterprise.md) |

## 최소 사양 { #requirements }

| | Library | Lite | Scale, 서버 1대 | Scale, 운영 |
|---|---|---|---|---|
| **OS** | Linux, macOS, Windows | 64비트 Linux, x86_64 또는 arm64: Ubuntu 22.04+, Debian 12+, RHEL이나 Rocky 9+ (개발용으로 macOS, WSL 2의 Windows) | Lite와 같음 | 같음, 또는 Kubernetes 1.30+ |
| **Python** | 3.11 이상 (3.11, 3.12, 3.13에서 테스트) | 필요 없음: 이미지에 Python 3.13 포함 | 필요 없음 | 필요 없음 |
| **컨테이너** | 없음 | Docker Engine 27+와 Compose v2 | Docker Engine 27+와 Compose v2 | Docker 또는 Kubernetes 1.30+ |
| **CPU** | 1 vCPU | 2 vCPU (권장 4) | 4 vCPU (권장 8) | 구성 요소별, [설치와 서버](deploy.md#by-component-production) 참고 |
| **메모리** | 1 GB | 4 GB (권장 8) | 8 GB (권장 16) | 구성 요소별 |
| **디스크** | 여유 1 GB | SSD 20 GB (권장 50) | SSD 50 GB (권장 100) | 구성 요소별, SSD |
| **네트워크** | LLM 경로를 쓸 때만 LLM 엔드포인트 | 빌드할 때 PyPI와 Docker Hub 추가 | Lite와 같음 | 같음, 관리형 Kafka와 DB를 쓰면 그 주소 |

파서 경로 기준의 출발점입니다. 큰 PDF는 worker당 메모리가 더 필요합니다. 내 문서로
[qaechi-stack](https://github.com/qaechi/qaechi-stack/blob/main/README.ko.md)의 `scripts/loadtest.py`를 돌려
확인하세요. 포트, 배치, 운영 사양: [설치와 서버](deploy.md).

## Library { #library }

**이럴 때:** Python 애플리케이션 하나가 직접 문서를 파싱하고 결과를 기다립니다.

<div class="qaechi-diagram" data-hint="옆으로 밀어 전체 그림 보기" markdown>

```mermaid
flowchart LR
  app["내 Python 앱"] -- "qp.parse(file)" --> lib["qaechi-parser<br/>(내 프로세스 안)"]
  lib --> res["인용과 페이지가<br/>붙은 값"]
  res --> app
```

</div>

1. `pip install "qaechi-parser[parse]"` (LLM 추출은 `llm` 추가).
2. `qaechi.parser.parse_file(path, doc_type)`을 호출하면 `Extraction`이 돌아옵니다.
3. 원하는 곳에 저장합니다.

따로 띄울 것이 없습니다. 다른 언어나 서비스가 써야 하거나, 처리량과 품질을 대시보드로 보고 싶으면
Lite로 옮기세요.

## Lite { #lite }

**이럴 때:** 여러 앱이나 작은 팀이 HTTP로 문서를 보내고, 파서가 무엇을 하는지 보고 싶습니다.

<div class="qaechi-diagram" data-hint="옆으로 밀어 전체 그림 보기" markdown>

```mermaid
flowchart LR
  subgraph yours["내 쪽"]
    app["어떤 언어의 앱이든"]
  end
  subgraph lite["Lite 스택, 서버 1대"]
    api["qaechi-parser<br/>HTTP 서비스"]
    obs["지표, trace,<br/>Grafana 대시보드"]
  end
  app -- "1. POST /jobs" --> api
  api -- "2. 즉시 jobId" --> app
  app -- "3. GET /jobs/{id}, /results/{id}" --> api
  api -. "지표와 trace" .-> obs
```

</div>

1. 앱이 작업을 보내면 작업 ID를 바로 받고, 파싱은 백그라운드에서 진행됩니다.
2. 작업 상태를 확인한 뒤 결과를 읽습니다. 모든 값에 인용과 페이지가 붙어 있습니다.
3. 대시보드에서 분당 작업 수, p95, 근거가 확인된 값의 비율을 봅니다.

**실행:** [qaechi-stack](https://github.com/qaechi/qaechi-stack/blob/main/README.ko.md)의 `stacks/lite`. 결과는
기본으로 메모리에 있고, `QAECHI_DATABASE_URL`을 설정하면 PostgreSQL, MySQL, MongoDB에 보관합니다.

## Scale { #scale }

**이럴 때:** 여러 시스템에서 하루 종일 문서가 들어오고, 프로세스 하나로는 따라가지 못하거나, 결과가
polling 없이 내 DB에 들어와야 합니다.

<div class="qaechi-diagram" data-hint="옆으로 밀어 전체 그림 보기" markdown>

```mermaid
flowchart LR
  app["내 앱들"]
  db[("내 데이터베이스<br/>PostgreSQL, Supabase,<br/>MySQL, MongoDB<br/>또는 webhook")]
  subgraph scale["Scale 스택"]
    api["parser API"]
    jobs[("Kafka<br/>작업")]
    w["worker x N"]
    results[("Kafka<br/>결과")]
    sink["qaechi-sink"]
  end
  app -- "1. POST /jobs" --> api
  api -- "2. 발행" --> jobs
  jobs --> w
  w -- "3. 결과 이벤트" --> results
  results --> sink
  sink -- "4. 값과 근거" --> db
```

</div>

1. 앱은 전과 같이 작업을 보냅니다. API가 작업을 저장하고 Kafka에 발행합니다.
2. worker 프로세스들이 병렬로 파싱합니다. 더 빠르게 하려면 복제본을 늘립니다.
3. 끝난 작업마다 결과 이벤트가 나갑니다. 어떤 서비스든 구독할 수 있습니다.
4. **qaechi-sink**가 값, 페이지, 인용을 내 DB에 쓰거나 webhook을 호출합니다.
5. 내 앱은 평소 데이터를 읽던 곳에서 결과를 읽습니다.

다시 전달된 메시지는 건너뛰고, 처리 중 죽은 작업은 정해진 횟수만큼 재시도하며, 읽을 수 없는 메시지는
dead-letter 토픽으로 보냅니다. 자세한 내용: [동작 방식](how-it-works.md#scale).

**실행:** [qaechi-stack](https://github.com/qaechi/qaechi-stack/blob/main/README.ko.md)의 `stacks/scale`.
운영 환경에서는 관리형 Kafka(예: Amazon MSK)와 관리형 DB에 연결하세요.

## Batch <span class="badge badge--plan">예정</span> { #batch }

**이럴 때:** 큰 문서 묶음을 한 번에, 또는 매일 밤 적재합니다. 예: RAG 색인 구축.

<div class="qaechi-diagram" data-hint="옆으로 밀어 전체 그림 보기" markdown>

```mermaid
flowchart LR
  m["매니페스트<br/>(파일 10만 개)"] --> c["batch coordinator"]
  c -- "분할" --> jobs[("Kafka 작업")]
  jobs --> w["worker x N<br/>(실행 동안 확장)"]
  w --> results[("결과")]
  results --> c
  results --> sink["sink"] --> out[("Parquet, pgvector,<br/>내 DB")]
  c --> rep["진행률과<br/>최종 리포트"]
```

</div>

Scale과 같은 worker와 sink에, 매니페스트를 나누고 진행률을 추적하며 리포트를 쓰는 coordinator를
더합니다. C단계에서 제공합니다.

## Enterprise { #enterprise }

**이럴 때:** 파싱 요청이 업무 트랜잭션(주문, 청구, 계약)의 일부라서 절대 사라지면 안 되거나, 데이터가
내 네트워크를 벗어나면 안 됩니다.

<div class="qaechi-diagram" data-hint="옆으로 밀어 전체 그림 보기" markdown>

```mermaid
flowchart LR
  subgraph svc["내 서비스, 트랜잭션 하나"]
    biz["업무 행<br/>(주문, 청구)"]
    out["outbox 행<br/>(파싱 요청)"]
  end
  svc --> cdc["CDC relay<br/>(Eventuate, Debezium)"]
  cdc --> jobs[("Kafka 작업")]
  jobs --> w["worker x N"]
  w --> results[("결과")]
  results --> sink["sink"] --> back[("내 DB")]
```

</div>

업무 변경과 파싱 요청이 함께 commit되고, CDC가 요청을 발행합니다. 이중 쓰기가 없으니 사라지는 요청도
없습니다. 사내 LLM, 큐 적체에 따라 자동 확장되는 Kubernetes, ELK를 더합니다. [문의하기](enterprise.md).

