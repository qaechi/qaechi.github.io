---
title: 모듈 구성
og_title: qaechi 모듈 구성 — 파서, 계약, 싱크, 배치
description: qaechi의 모든 모듈, 라이브러리인지 서버인지, 어디서 실행되는지, 기능별로 어떤 모듈이 필요한지.
---

# 모듈 구성

qaechi는 작은 모듈로 구성됩니다. **라이브러리**는 업무 애플리케이션에 의존성으로 추가하고, **서버**는 자체
서버에서 컨테이너나 서비스로 기동합니다. 필요한 기능에 맞는 모듈만 선택해 구성하면 됩니다.

<div class="qaechi-diagram" data-hint="좌우로 스크롤하여 전체 다이어그램 보기" markdown>

```mermaid
flowchart TB
  subgraph app["업무 애플리케이션 안 (라이브러리)"]
    lib["qaechi-parser<br/>라이브러리"]
    con["qaechi-contracts<br/>메시지 스키마"]
    sec["qaechi-security<br/>식별 번호 탐지"]
    ev["qaechi-eval<br/>추출 결과 채점"]
  end
  subgraph servers["자체 서버에서"]
    api["parser API"]
    w["parser worker"]
    sink["qaechi-sink"]
    bc["batch coordinator"]
  end
  subgraph infra["직접 운영하거나 구매하는 인프라"]
    k[("Kafka")]
    db[("PostgreSQL (pgvector),<br/>MySQL 또는 MongoDB")]
    s3[("객체 저장소<br/>S3, SeaweedFS")]
    obs["VictoriaMetrics, Tempo,<br/>Grafana"]
  end
  con -. "같은 메시지" .- api
  sec -. "번호 가리기" .- lib
  ev -. "채점" .- lib
  api --> k --> w
  w --> db
  k --> sink --> db
  bc -- "실행" --> k
  web["웹 페이지<br/>(인트라넷, 공지)"] -- "크롤링" --> bc
  bc -- "저장한 페이지" --> s3
  s3 -. "원본" .-> w
  sink -- "Parquet" --> s3
  api & w & sink & bc -. "지표, trace" .-> obs
```

</div>

## 라이브러리와 서버 { #libraries-and-servers }

=== "라이브러리"

    | 모듈 | 설치 | 제공 기능 |
    |---|---|---|
    | **qaechi-parser** | `pip install "qaechi-parser[parse]"` | 인프로세스 파싱: `parse_file(path, doc_type)`이 인용과 페이지가 붙은 값을 반환 |
    | <a id="contracts"></a>**qaechi-contracts** | `pip install qaechi-contracts`, Maven `io.github.qaechi:qaechi-contracts` | 메시지와 API 모델(Python, Java record), 언어 무관하게 쓰는 [JSON Schema](../schemas/v1/job-message.schema.json). 모듈 간 호환성의 기준 |
    | qaechi-client | Maven `io.github.qaechi:qaechi-client`, Spring Boot starter | parser HTTP API용 Java 클라이언트: 작업 제출, 완료 대기, 결과 조회 |
    | qaechi-outbox | `pip install qaechi-outbox`, Maven `io.github.qaechi:qaechi-outbox-spring-boot-starter` | 업무 데이터 변경과 파싱 요청을 하나의 트랜잭션으로 처리 |
    | qaechi-batch (클라이언트) | `pip install qaechi-batch` | Python, 스크립트, Airflow 태스크에서 배치 실행을 시작하고 모니터링: `BatchClient`와 `qaechi-batch` CLI. `[crawl]`을 설치하면 `qaechi-batch crawl`이 웹 페이지와 첨부 파일을 저장하고 manifest를 작성 |
    | qaechi-security | `pip install qaechi-security` | 한국어와 영어 문서에서 주민등록번호, 카드번호, 키 같은 값을 찾음. 저장 전에 가리거나, 모델 호출 전에 표시로 바꾼 뒤 답에서 되돌림. 의존성과 네트워크 호출 없음. parser의 `security` extra가 사용 |
    | qaechi-eval | `pip install "qaechi-eval[parse]"` | 내 문서의 추출 결과를 정답지와 비교해 채점하고, 모델이나 프롬프트를 바꾼 뒤 달라진 필드를 보여 줌. 값 하나씩 모델이 판정하는 기능은 실험 단계이며, 판정이 틀리는 비율을 `judge-check`로 측정. 명령을 한 번 실행하고 종료 |

    Java 모듈(Java 17 이상, [Maven Central](https://central.sonatype.com/namespace/io.github.qaechi))은 버전이 모두 같으므로 BOM `io.github.qaechi:qaechi-bom`을 가져와 버전을 맞추십시오. 사용법: [qaechi-java](https://github.com/qaechi/qaechi-java).

=== "서버"

    | 모듈 | 기동 명령 | 배치 위치 | 확장 방식 |
    |---|---|---|---|
    | **parser API** | `qaechi-parser serve` | 업무 애플리케이션 근처, API 게이트웨이 뒤의 컨테이너나 서비스 | 로드밸런서 뒤 레플리카 증설(DB 사용 시 stateless) |
    | **parser worker** | `qaechi-parser worker --processes N` | CPU 노드의 컨테이너 | 레플리카당 프로세스 수 x 레플리카 수(최대 토픽 파티션 수) |
    | **qaechi-sink** | `qaechi-sink run` | 운영 DB 근처의 컨테이너 | 레플리카 증설(같은 consumer group) |
    | **batch coordinator** | `qaechi-batch serve` | DB와 Kafka 근처의 컨테이너 | 배포당 1개, 여러 배치 실행이 공유 |

    모두 연결해 둔 스택: [qaechi-stack](https://github.com/qaechi/qaechi-stack/blob/main/README.ko.md).

## 설치 옵션 (extras) { #extras }

=== "qaechi-parser"

    | Extra | 추가 기능 |
    |---|---|
    | *(없음)* | 엔진: CSV와 텍스트, 플러그인 |
    | `parse` | PDF, PPTX, XLSX, DOCX, HWPX(한글), HTML과 MHTML, HTTP 소스 |
    | `html` | 웹 페이지의 본문 판별 향상(메뉴와 배너 제외) |
    | `llm` | LLM 추출과 등급 판정: 로컬 모델(Ollama), OpenAI 호환 엔드포인트, Claude, Azure OpenAI. 판정에는 다른 모델을 쓸 수 있습니다 |
    | `security` | 모델에 보내기 전에 주민등록번호 같은 번호를 표시로 바꾸고 결과에서 되돌림(`QAECHI_MASK_FOR_MODEL`). 저장하는 인용에서는 가림(`QAECHI_MASK_OUTPUT`). qaechi-security 사용 |
    | `server` | HTTP API |
    | `otel` | OpenTelemetry 지표와 trace |
    | `kafka` | 큐 모드: worker 기동과 API의 작업 발행 |
    | `postgres`, `mysql`, `mongodb` | 공유 작업 및 결과 저장소. 운영 중인 DB에 맞는 것 하나만 설치 |
    | `redis` | 모든 프로세스가 공유하는 결과 캐시와 LLM 호출 한도 |
    | `s3` | AWS S3나 S3 호환 저장소(SeaweedFS, Ceph, Cloudflare R2)의 원본 문서 읽기 |
    | `ocr` | 스캔한 PDF 쪽과 이미지 파일(PNG, JPEG, TIFF)을 Tesseract OCR로 읽기. Tesseract 프로그램 필요(`-ocr` 컨테이너 태그에 포함) |

    - `qaechi-parser doctor`는 프롬프트를 보내지 않고 모델 서버, 모델, 컨텍스트를 점검합니다. 모델 설정을 바꾼 뒤에 실행합니다.
    - retrieval용 임베딩은 `QAECHI_EMBEDDING_PROVIDER`(`openai` 또는 `ollama`)로 따로 정합니다. 채팅 모델이 로컬이면 임베딩도 로컬에 둘 수 있습니다.

=== "qaechi-sink"

    | Extra | 추가 기능 |
    |---|---|
    | `kafka` | Kafka 결과 이벤트 consume(sink 기동에 필수) |
    | `postgres`, `mysql`, `mongodb` | 해당 DB에 값과 근거 저장 |
    | `parquet` | 폴더나 S3에 Parquet 파일 저장, 날짜와 실행별 파티션 |
    | `vectors` | pgvector를 쓰는 PostgreSQL에 근거 벡터 저장, OpenAI 호환 임베딩 API 사용 |
    | `otel` | 지표: 적재, skip, DLQ 전송 건수, 재시도, flush 시간, 벡터 수 |

## 기능별 필요한 모듈

| 요구 기능 | 모듈 | 인프라 | 스택 |
|---|---|---|---|
| Python 애플리케이션 안에서 파일 파싱 | qaechi-parser `[parse]` | 없음 | Library |
| 모든 문서 유형을 LLM으로 근거와 함께 추출 | qaechi-parser `[llm]` | 로컬 모델(Ollama, 무료) 또는 유료 API | 전체 |
| Java, Node.js 등에서 HTTP로 호출 | qaechi-parser `[server]` | 서버 1대 | Lite |
| 처리량, 지연 시간, 근거 품질 모니터링 | `[otel]`과 대시보드 | VictoriaMetrics, Tempo, Grafana | Lite 이상 |
| 재기동 후에도 작업과 결과 유지(영속화) | `[postgres]`, `[mysql]`, `[mongodb]` 중 하나 | 운영 DB | Lite 이상 |
| 여러 worker로 대용량 처리 | `[kafka]`와 DB extra | Kafka, DB | Scale |
| 결과를 운영 DB나 애플리케이션에 자동 적재 | qaechi-sink | Kafka, 운영 DB, webhook 또는 오브젝트 스토리지(Parquet) | Scale, Batch |
| 다른 서비스나 언어에서 작업 발행 | qaechi-contracts(스키마) | Kafka | Scale |
| 업무 트랜잭션에 속한 요청의 무손실 처리 | outbox와 CDC relay | Kafka, CDC | Enterprise |
| 대량 문서를 한 번에 또는 매일 밤 적재 | batch coordinator | Kafka, 객체 저장소 | Batch |
| Airflow로 아카이브 배치 스케줄링 | qaechi-batch 클라이언트 | Batch 스택 | Batch |
| 웹 페이지(인트라넷, 위키, 공공 공지)에서 페이지 링크와 함께 추출 | qaechi-batch `[crawl]` | 객체 저장소 | Batch |
| 시맨틱 검색, 인용문과 페이지 제시 | qaechi-sink `[vectors]` | pgvector를 쓰는 PostgreSQL, 임베딩 API | Scale, Batch |
| 문서와 모델을 사내망 안에 두기 | `[llm]`과 Ollama 로컬 모델 | GPU, Mac 또는 CPU | 모두(스택은 `ollama` profile). 외부 통신이 차단된 폐쇄망은 Enterprise |
| 스캔 문서와 이미지를 읽고, OCR로 읽은 값은 검토로 보내기 | qaechi-parser `[ocr]`와 Tesseract | CPU, 쪽당 약 1초 | 모두(스택은 `QAECHI_PARSER_IMAGE_VARIANT=ocr`) |
| 주민등록번호 같은 번호를 빼고 클라우드 모델에 문서 보내기 | qaechi-parser `[llm,security]` | 없음 | 모두(`QAECHI_MASK_FOR_MODEL=external`) |
| 저장하는 결과와 sink 테이블에 식별번호 남기지 않기 | qaechi-parser `[security]` | 없음 | 모두(`QAECHI_MASK_OUTPUT`) |
| 저장하기 전에 내 텍스트의 번호를 찾거나 가리기 | qaechi-security | 없음 | Library |
| 내 문서로 정확도를 측정하고, 모델을 바꾸기 전에 두 결과를 비교 | qaechi-eval `[parse]` | 없음 또는 측정할 모델 | Library, Lite(`eval` 프로필). Scale과 Batch는 파서와 모델이 같으므로 Lite에서 측정 |

