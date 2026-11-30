---
title: 모듈 구성
description: Qaechi의 모든 모듈, 라이브러리인지 서버인지, 어디서 실행되는지, 기능별로 어떤 모듈이 필요한지.
---

# 모듈 구성

Qaechi는 작은 모듈의 묶음입니다. **라이브러리**는 업무 애플리케이션에 의존성으로 들어가고, **서버**는 내
서버에서 컨테이너나 서비스로 실행됩니다. 필요한 기능에 맞는 것만 고르세요.

<div class="qaechi-diagram" data-hint="좌우로 스크롤하여 전체 다이어그램 보기" markdown>

```mermaid
flowchart TB
  subgraph app["업무 애플리케이션 안 (라이브러리)"]
    lib["qaechi-parser<br/>라이브러리"]
    con["qaechi-contracts<br/>메시지 스키마"]
  end
  subgraph servers["자체 서버에서"]
    api["parser API"]
    w["parser worker"]
    sink["qaechi-sink"]
  end
  subgraph infra["직접 운영하거나 구매하는 인프라"]
    k[("Kafka")]
    db[("PostgreSQL, MySQL<br/>또는 MongoDB")]
    obs["VictoriaMetrics, Tempo,<br/>Grafana"]
  end
  con -. "같은 메시지" .- api
  api --> k --> w
  w --> db
  k --> sink --> db
  api & w & sink -. "지표, trace" .-> obs
```

</div>

## 라이브러리

| 모듈 | 설치 | 제공하는 것 |
|---|---|---|
| **qaechi-parser** | `pip install "qaechi-parser[parse]"` | 프로세스 안에서 파싱: `parse_file(path, doc_type)`이 인용과 페이지가 붙은 값을 돌려줌 |
| <a id="contracts"></a>**qaechi-contracts** | `pip install qaechi-contracts` | 메시지와 API 모델(Python), 어떤 언어든 쓸 수 있는 [JSON Schema](../schemas/v1/job-message.schema.json). 모듈 간 호환성의 기준 |
| qaechi-client <span class="badge badge--plan">예정</span> | PyPI, Maven, npm | HTTP와 Kafka를 같은 클라이언트로. 설정 하나로 Lite에서 Scale로 |
| qaechi-outbox <span class="badge badge--plan">예정</span> | Spring Boot starter, PyPI | 업무 변경과 파싱 요청을 하나의 트랜잭션으로 |

## 서버

| 모듈 | 명령 | 실행 위치 | 확장 방법 |
|---|---|---|---|
| **parser API** | `qaechi-parser serve` | 업무 애플리케이션 근처, 게이트웨이 뒤의 컨테이너나 서비스 | 로드밸런서 뒤 복제본(DB를 쓰면 상태 없음) |
| **parser worker** | `qaechi-parser worker --processes N` | CPU 노드의 컨테이너 | 복제본당 프로세스 수 x 복제본 수, 최대 토픽 파티션 수 |
| **qaechi-sink** | `qaechi-sink run` | 운영 DB 근처의 컨테이너 | 복제본(같은 consumer group) |
| batch coordinator <span class="badge badge--plan">예정</span> | `qaechi-batch serve` | 실행 동안의 컨테이너 | 실행당 하나 |

모두 연결해 둔 스택: [qaechi-stack](https://github.com/qaechi/qaechi-stack/blob/main/README.ko.md).

## qaechi-parser의 extras

| Extra | 추가되는 것 |
|---|---|
| *(없음)* | 엔진: CSV와 텍스트, 파서 플러그인 |
| `parse` | PDF, PPTX, XLSX, HTTP 소스 |
| `llm` | LLM 추출과 등급 판정(사내 모델을 포함한 OpenAI 호환 엔드포인트) |
| `server` | HTTP API |
| `otel` | OpenTelemetry 지표와 trace |
| `kafka` | 큐 모드: worker와 API의 발행 |
| `postgres`, `mysql`, `mongodb` | 공유 작업, 결과 저장소. 운영 중인 것 하나만 설치 |

## 기능별 필요한 모듈

| 하고 싶은 것 | 모듈 | 인프라 | 스택 |
|---|---|---|---|
| Python 애플리케이션 안에서 파일 파싱 | qaechi-parser `[parse]` | 없음 | Library |
| 어떤 문서든 LLM으로 근거와 함께 추출 | qaechi-parser `[llm]` | LLM 엔드포인트(클라우드 또는 사내) | 전부 |
| Java, Node.js 등에서 HTTP로 호출 | qaechi-parser `[server]` | 서버 1대 | Lite |
| 처리량, 지연, 근거 품질 보기 | `[otel]`과 대시보드 | VictoriaMetrics, Tempo, Grafana | Lite 이상 |
| 재시작해도 작업과 결과 유지 | `[postgres]`, `[mysql]`, `[mongodb]` 중 하나 | 운영 DB | Lite 이상 |
| 여러 worker로 대용량 처리 | `[kafka]`와 DB extra | Kafka, DB | Scale |
| 결과를 운영 DB나 앱으로 자동 전달 | qaechi-sink | Kafka, 운영 DB 또는 webhook | Scale |
| 다른 서비스나 언어에서 작업 발행 | qaechi-contracts(스키마) | Kafka | Scale |
| 업무 트랜잭션에 속한 요청을 절대 잃지 않기 | outbox와 CDC relay <span class="badge badge--plan">예정</span> | Kafka, CDC | Enterprise |
| 대량 문서를 한 번에 또는 매일 밤 적재 | batch coordinator <span class="badge badge--plan">예정</span> | Kafka, 객체 저장소 | Batch |
| 문서와 모델을 사내 네트워크 안에 두기 | `[llm]`과 사내 모델 | GPU 또는 CPU 추론 서버 | Enterprise |

