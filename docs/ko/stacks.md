---
title: 스택 선정
og_title: qaechi 스택 선정 — 문서 처리 규모별 구성과 서버 사양
description: 처리 규모와 운영 환경에 맞는 qaechi 스택 선정 기준. 스택별 최소 사양, 필요한 모듈과 서버 배치, 엔터프라이즈 도입 시점.
---

# 스택 선정

<p class="qaechi-motto">모든 스택이 같은 API를 씁니다. 코드는 그대로, <mark>규모만 바뀝니다</mark>.</p>

현재 요구 사항을 충족하는 가장 작은 스택으로 시작하십시오. 모든 스택이 같은 API와 같은 메시지 규격
([qaechi-contracts](modules.md#contracts))을 사용하므로, 상위 스택으로 전환해도 애플리케이션 코드는 변경되지 않습니다.

## 스택 비교 및 최소 사양 { #requirements }

<div class="qaechi-matrix" markdown="0">
<table>
<thead>
<tr><th>구분</th><th><a href="#library">Library</a></th><th><a href="#lite">Lite</a></th><th><a href="#scale">Scale</a></th><th><a href="#batch">Batch</a></th><th><a href="#enterprise">Enterprise</a></th></tr>
</thead>
<tbody>
<tr class="qaechi-matrix__group"><th colspan="6">개요</th></tr>
<tr><th>적용 대상</th><td>단일 Python<br>애플리케이션</td><td>팀 단위 업무,<br>PoC, 사내 도구</td><td>다수 시스템 연계,<br>상시 대용량 처리</td><td>대량 일괄 처리,<br>야간 적재</td><td>핵심 업무 프로세스</td></tr>
<tr><th>처리 규모</th><td>건별 처리</td><td>일 수천 건</td><td>일 수만 건 이상</td><td>실행당 수십만 건</td><td>제한 없음</td></tr>
<tr><th>구성 요소</th><td>없음 (라이브러리)</td><td>파서 서비스 1개,<br>모니터링 대시보드</td><td>API, worker, Kafka,<br>DB, Redis, sink</td><td>coordinator, worker,<br>Kafka, 저장소</td><td>Scale 구성 + outbox,<br>CDC, Kubernetes</td></tr>
<tr><th>서버 구성</th><td>기존 애플리케이션<br>서버</td><td>소형 서버 1대</td><td>대형 서버 1대 또는<br>역할별 다중 서버</td><td>다중 서버<br>(실행 시간 동안만)</td><td>고객사 플랫폼</td></tr>
<tr class="qaechi-matrix__group"><th colspan="6">최소 사양 <span class="qaechi-matrix__note">(괄호는 권장)</span></th></tr>
<tr><th>OS</th><td>Linux, macOS, Windows</td><td>64비트 Linux<br>(x86_64, arm64)<br>Ubuntu 22.04+,<br>Debian 12+, Rocky 9+</td><td>Lite와 동일</td><td>Scale과 동일</td><td>Scale과 동일</td></tr>
<tr><th>Python</th><td>3.11 이상<br>(3.11 ~ 3.13 검증)</td><td>불필요<br>(이미지에 3.13 포함)</td><td>불필요</td><td>불필요</td><td>불필요</td></tr>
<tr><th>컨테이너</th><td>불필요</td><td>Docker Engine 27+,<br>Compose v2</td><td>단일 서버: Compose v2<br>운영: Kubernetes 1.30+</td><td>Docker 또는<br>Kubernetes 1.30+</td><td>Kubernetes 1.30+</td></tr>
<tr><th>CPU</th><td>1 vCPU (2)</td><td>2 vCPU (4)</td><td>단일 서버: 4 vCPU (8)<br>운영: <a href="#scale-placement">구성 요소별</a></td><td>구성 요소별</td><td>구성 요소별</td></tr>
<tr><th>메모리</th><td>1 GB (2)</td><td>4 GB (8)</td><td>단일 서버: 8 GB (16)<br>운영: 구성 요소별</td><td>구성 요소별</td><td>구성 요소별</td></tr>
<tr><th>디스크</th><td>여유 공간 1 GB</td><td>SSD 20 GB (50)</td><td>단일 서버: SSD 50 GB<br>(100), 운영: 구성 요소별</td><td>SSD, 객체 저장소</td><td>SSD, 영구 볼륨</td></tr>
<tr><th>네트워크</th><td>LLM 엔드포인트<br>(선택)</td><td>+ 빌드 시 PyPI,<br>Docker Hub</td><td>Lite와 동일,<br>관리형 Kafka, DB 주소</td><td>Scale과 동일</td><td>폐쇄망 구성 가능<br>(이미지 미러)</td></tr>
</tbody>
</table>
</div>

출발점입니다. 대용량 PDF는 worker당 메모리가 더 필요하므로, 실제 문서로
[qaechi-stack](https://github.com/qaechi/qaechi-stack/blob/main/README.ko.md)의 `scripts/loadtest.py`를 실행해
용량을 산정하십시오. 포트, 보안, 구성 요소별 운영 사양은 [설치 및 서버 구성](deploy.md)을 참고하십시오.

## 스택별 필요 모듈과 설치 위치 { #modules-by-stack }

각 칸은 해당 모듈을 **어느 서버에 설치하는지**를 나타냅니다. `-`는 해당 스택에서 사용하지 않는 모듈입니다.

<div class="qaechi-matrix" markdown="0">
<table>
<thead>
<tr><th>모듈</th><th>Library</th><th>Lite</th><th>Scale</th><th>Batch</th><th>Enterprise</th></tr>
</thead>
<tbody>
<tr><th>qaechi-parser 라이브러리<span class="qaechi-matrix__kind">라이브러리</span></th><td>애플리케이션 서버<br>(프로세스 내장)</td><td>-</td><td>-</td><td>-</td><td>-</td></tr>
<tr><th>parser API<span class="qaechi-matrix__kind">서버</span></th><td>-</td><td>파서 서버</td><td>API 서버 2대 이상<br>(로드밸런서 연동)</td><td>API 서버</td><td>Kubernetes 파드</td></tr>
<tr><th>parser worker<span class="qaechi-matrix__kind">서버</span></th><td>-</td><td>API에 내장<br>(백그라운드 처리)</td><td>worker 노드 N대</td><td>worker 노드<br>(실행 중 확장)</td><td>Kubernetes 파드<br>(KEDA 자동 확장)</td></tr>
<tr><th>qaechi-sink<span class="qaechi-matrix__kind">서버</span></th><td>-</td><td>-</td><td>DB 인접 서버</td><td>DB 인접 서버</td><td>Kubernetes 파드</td></tr>
<tr><th>qaechi-contracts<span class="qaechi-matrix__kind">라이브러리</span></th><td>-</td><td>선택<br>(호출 애플리케이션)</td><td>작업 발행 서비스</td><td>작업 발행 서비스</td><td>업무 서비스</td></tr>
<tr><th>Kafka<span class="qaechi-matrix__kind">인프라</span></th><td>-</td><td>-</td><td>메시징 서버 3대<br>또는 관리형(MSK)</td><td>Scale과 공유</td><td>관리형 Kafka</td></tr>
<tr><th>작업 저장소 DB<span class="qaechi-matrix__kind">인프라</span></th><td>-</td><td>선택: 파서 서버<br>또는 관리형 DB</td><td>DB 서버<br>(Primary 1대 + Standby 1대)</td><td>Scale과 공유</td><td>관리형 DB</td></tr>
<tr><th>Redis<span class="qaechi-matrix__kind">인프라: 결과 캐시,<br>공유 호출 한도</span></th><td>-</td><td>-</td><td>Redis 서버 1대<br>또는 관리형(ElastiCache)</td><td>Scale과 공유</td><td>관리형 Redis</td></tr>
<tr><th>관측성 스택<span class="qaechi-matrix__kind">인프라: VictoriaMetrics,<br>Tempo, Grafana</span></th><td>-</td><td>파서 서버</td><td>운영 모니터링 서버</td><td>운영 모니터링 서버</td><td>ELK 또는<br>고객사 관측성 플랫폼</td></tr>
<tr><th>batch coordinator<span class="qaechi-matrix__kind">서버</span></th><td>-</td><td>-</td><td>API 옆<br>(선택)</td><td>상시 실행<br>서비스 1개</td><td>-</td></tr>
<tr><th>객체 저장소<span class="qaechi-matrix__kind">인프라: S3,<br>SeaweedFS (<code>lake</code>)</span></th><td>-</td><td>선택<br>(원본 문서)</td><td>선택: 원본 문서,<br>Parquet 결과</td><td>원본 문서, 매니페스트,<br>리포트, Parquet</td><td>고객 객체 저장소</td></tr>
<tr><th>outbox, CDC relay<span class="qaechi-matrix__kind">라이브러리, 서버</span></th><td>-</td><td>-</td><td>-</td><td>-</td><td>업무 서비스 서버,<br>CDC 서버</td></tr>
</tbody>
</table>
</div>

모듈별 설치 명령과 확장 방법은 [모듈 구성](modules.md)을 참고하십시오.

## 스택별 상세 { #stack-details }

=== "Library"

    <span id="library"></span>

    **권장 환경:** 단일 Python 애플리케이션이 문서를 직접 파싱하고 결과를 동기식으로 받습니다.

    <div class="qaechi-diagram" data-hint="좌우로 스크롤하여 전체 다이어그램 보기" markdown>

    ```mermaid
    flowchart LR
      app["업무 애플리케이션<br/>(Python)"] -- "parse_file(path)" --> lib["qaechi-parser<br/>(동일 프로세스)"]
      lib --> res["인용과 페이지가<br/>포함된 값"]
      res --> app
    ```

    </div>

    1. `pip install "qaechi-parser[parse]"`로 설치합니다. LLM 추출이 필요하면 `llm` extra를 추가합니다.
    2. `qaechi.parser.parse_file(path, doc_type)`을 호출하면 `Extraction` 객체가 반환됩니다.
    3. 결과를 업무 시스템의 저장소에 기록합니다.

    <span id="library-placement"></span>**서버 배치**

    | 서버 | 설치 모듈 | 비고 |
    |---|---|---|
    | 기존 애플리케이션 서버 | 업무 애플리케이션 + `qaechi-parser[parse]` | 별도 서버 불필요. 애플리케이션 자원 안에서 동작 |
    | LLM 엔드포인트 (선택) | 클라우드 또는 사내 LLM | LLM 사용 시에만 필요 |

    다른 언어의 서비스에서 호출해야 하거나 처리량과 품질을 대시보드로 관리해야 한다면 Lite로 전환하십시오.

=== "Lite"

    <span id="lite"></span>

    **권장 환경:** 여러 애플리케이션 또는 소규모 팀이 HTTP로 문서를 전송하고, 처리 현황을 모니터링해야 합니다.

    <div class="qaechi-diagram" data-hint="좌우로 스크롤하여 전체 다이어그램 보기" markdown>

    ```mermaid
    flowchart LR
      subgraph yours["업무 시스템"]
        app["업무 애플리케이션<br/>(언어 무관)"]
      end
      subgraph lite["Lite 스택 (서버 1대)"]
        api["qaechi-parser<br/>HTTP 서비스"]
        obs["지표, trace,<br/>Grafana 대시보드"]
      end
      app -- "1. POST /jobs" --> api
      api -- "2. jobId 즉시 반환" --> app
      app -- "3. GET /jobs/{id}, /results/{id}" --> api
      api -. "지표와 trace" .-> obs
    ```

    </div>

    1. 애플리케이션이 작업을 등록하면 작업 ID를 즉시 받고, 파싱은 백그라운드에서 진행됩니다.
    2. 작업 상태를 조회한 뒤 결과를 가져옵니다. 모든 값에 인용과 페이지가 포함됩니다.
    3. 대시보드에서 분당 처리 건수, p95 지연 시간, 근거 확인 비율을 모니터링합니다.

    <span id="lite-placement"></span>**서버 배치**

    | 서버 | 설치 모듈 | 사양 |
    |---|---|---|
    | 파서 서버 (1대) | parser API (`qaechi-parser serve`), VictoriaMetrics, Tempo, Grafana | 2 vCPU, 4 GB, SSD 20 GB (권장 4 vCPU, 8 GB) |
    | DB (선택) | PostgreSQL, MySQL, MongoDB 중 하나 | 파서 서버에 함께 두거나 관리형 DB 사용 |
    | 업무 애플리케이션 서버 | 기존 애플리케이션 (HTTP 호출만) | 추가 설치 없음 |

    **구성 방법:** [바로 시작하기](start.md) 런북 절차대로 진행하시면 됩니다. [qaechi-stack](https://github.com/qaechi/qaechi-stack/blob/main/README.ko.md)의 `stacks/lite`.
    결과는 기본적으로 메모리에 보관되며, `QAECHI_DATABASE_URL`을 설정하면 PostgreSQL, MySQL, MongoDB에 영구 저장됩니다.

=== "Scale"

    <span id="scale"></span>

    **권장 환경:** 여러 시스템에서 문서가 상시 유입되어 단일 프로세스로는 처리량이 부족하거나, 결과를
    polling 없이 운영 DB에 자동 적재해야 합니다.

    <div class="qaechi-diagram" data-hint="좌우로 스크롤하여 전체 다이어그램 보기" markdown>

    ```mermaid
    flowchart TB
      subgraph intake["① 작업 접수"]
        direction LR
        app["업무 애플리케이션"] -- "POST /jobs" --> api["parser API"] -- "발행" --> jobs[("Kafka<br/>작업 토픽")]
      end
      subgraph proc["② 병렬 처리와 결과 적재"]
        direction LR
        w["parser worker × N"] -- "결과 이벤트" --> results[("Kafka<br/>결과 토픽")] --> sink["qaechi-sink"] -- "값과 근거" --> db[("운영 DB<br/>PostgreSQL (pgvector), Supabase,<br/>MySQL, MongoDB, webhook,<br/>S3의 Parquet")]
      end
      intake --> proc
    ```

    </div>

    1. 애플리케이션은 Lite와 동일하게 작업을 등록합니다. API가 작업을 저장하고 Kafka에 발행합니다.
    2. worker 프로세스가 병렬로 파싱합니다. 처리량은 레플리카 수로 조정합니다.
    3. 작업이 끝날 때마다 결과 이벤트가 발행되며, 다른 서비스도 구독할 수 있습니다.
    4. **qaechi-sink**가 값, 페이지, 인용을 운영 DB에 적재하거나, webhook을 호출하거나, S3에 Parquet 파일로 기록합니다. `vectors` extra를 활성화하면 검증된 값마다 근거 벡터를
       pgvector에 저장해, 검색 결과가 출처를 인용할 수 있습니다.
    5. 애플리케이션은 기존에 데이터를 조회하던 위치에서 결과를 조회합니다.

    중복 전달된 메시지는 멱등 처리로 건너뛰고, 처리 중 중단된 작업은 설정된 횟수만큼 재시도하며, 처리할 수 없는 메시지는
    dead-letter 토픽으로 보냅니다. 상세 내용: [아키텍처](how-it-works.md#scale).

    ??? info "서버 배치 (운영 환경)"

        <span id="scale-placement"></span>

        | 서버 역할 | 설치 모듈 | 인스턴스당 사양 | 수량 |
        |---|---|---|---|
        | API 서버 | parser API | 1 vCPU, 1 GB | 2대 이상(로드밸런서 연동) |
        | worker 노드 | parser worker (`qaechi-parser worker`) | 프로세스당 1 vCPU, 1~2 GB | 처리량에 따라 (작업 토픽 파티션 수 이내) |
        | 메시징 서버 | Kafka 4.4 (KRaft) | 2 vCPU, 8 GB, SSD 100 GB | 3대 또는 관리형(Amazon MSK) |
        | DB 서버 | PostgreSQL, MySQL, MongoDB (작업 저장소 + 적재 대상) | 2 vCPU, 8 GB, SSD 50 GB | Primary 1대 + Standby 1대 또는 관리형 |
        | 캐시 서버 | Redis 7+ 또는 호환 서버 (결과 캐시 + 공유 LLM 호출 한도) | 1 vCPU, 2 GB | 1대 또는 관리형(Amazon ElastiCache) |
        | 적재 서버 | qaechi-sink (DB와 같은 네트워크) | 0.5 vCPU, 512 MB | 1~2대 |
        | 모니터링 서버 | VictoriaMetrics, Tempo, Grafana | 2 vCPU, 4 GB, SSD 50 GB | 1대 |

    PoC나 중간 규모에서는 위 구성 전체를 서버 1대(4 vCPU, 8 GB, SSD 50 GB 이상)의 Compose 하나로 운영할 수 있습니다.

    **구성 방법:** [qaechi-stack](https://github.com/qaechi/qaechi-stack/blob/main/README.ko.md)의 `stacks/scale`.
    운영 환경에서는 관리형 Kafka(예: Amazon MSK), 관리형 DB, 관리형 Redis(예: Amazon ElastiCache) 사용을 권장합니다.

=== "Batch"

    <span id="batch"></span>

    **권장 환경:** 대량의 문서를 일괄 처리하거나 야간 배치로 적재합니다. 예: RAG 색인 구축.

    <div class="qaechi-diagram" data-hint="좌우로 스크롤하여 전체 다이어그램 보기" markdown>

    ```mermaid
    flowchart LR
      t["CLI, POST /runs<br/>또는 Airflow"] --> c
      m["매니페스트 또는 폴더<br/>(파일 10만 개, s3:// 또는 dir:)"] --> c["batch coordinator"]
      c -- "속도 조절, 재시도" --> jobs[("Kafka 작업")]
      jobs --> w["worker × N<br/>(실행 중 확장)"]
      w --> results[("결과")]
      results --> c
      results --> sink["sink"] --> out[("Parquet, pgvector,<br/>운영 DB")]
      c --> rep["진행률, Grafana,<br/>최종 리포트"]
    ```

    </div>

    Scale의 worker와 sink에, 매니페스트를 분할하고 진행률을 추적하며 리포트(JSON, CSV, HTML)를 작성하는 coordinator를
    추가합니다. coordinator는 HTTP API로 실행 요청을 받는 상주 서비스 1개(`qaechi-batch serve`, PyPI 0.2.0부터)이며,
    [qaechi-stack](https://github.com/qaechi/qaechi-stack)의 `stacks/scale`에 포함되어 있습니다. Batch 구성은 Scale 구성에 coordinator를 추가하고 실행 중에만
    worker를 스케일 아웃하는 형태입니다.

    실행 흐름:

    1. 매니페스트를 **제출**합니다. 문서 목록(JSONL, CSV) 또는 폴더(`s3://bucket/prefix/`,
       `dir:/path/`)와 run spec을 함께 전달합니다. run spec에는 기본 `docType`과 필드, 파일 패턴별 규칙,
       재시도 정책, 동시 처리(in-flight) 문서 수, `failThreshold`를 지정합니다. `incremental`을 활성화하면
       이전 실행에서 처리한 파일은 건너뜁니다(증분 처리).
    2. coordinator가 worker 처리 속도에 맞춰(백프레셔) 문서를 jobs 토픽에 **발행**하고, 실패는 오류
       코드별로 **재시도**합니다(시간 초과나 호출 제한은 재시도, 없거나 읽을 수 없는 파일은 재시도하지 않음).
    3. `qaechi-batch status <runId>`로 진행률, 처리 속도, 예상 잔여 시간을 조회하고 일시 중지, 재개, 취소할 수
       있으며, 실패한 문서만 `retry-failed`로 재처리합니다. Grafana의 **Qaechi: batch runs** 대시보드에서
       모든 실행의 처리 흐름, 품질, 적재 현황을 모니터링합니다.
    4. 실행은 `succeeded`로 끝나거나, 최종 실패 문서 비율이 `failThreshold`를 넘으면
       `completed_with_failures`로 끝납니다. **리포트**(JSON, CSV, HTML)에 모든 실패와 오류 코드가 남습니다.

    실행은 CLI, HTTP(`POST /runs`), Python의 `BatchClient`(`pip install qaechi-batch`, 클라이언트만
    설치)로 트리거합니다. 스케줄 실행은 [Airflow 예제](https://github.com/qaechi/qaechi-examples/tree/main/batch/airflow)에 deferrable operator와 야간 및 backfill
    DAG가 있습니다. qaechi-stack의 `lake` profile을 활성화하면 SeaweedFS 객체 저장소가 추가되어 원본,
    매니페스트, 리포트를 `s3://`에 두고 모든 결과를 Parquet으로 저장합니다.

    ??? info "서버 배치"

        <span id="batch-placement"></span>

        | 서버 역할 | 설치 모듈 | 비고 |
        |---|---|---|
        | coordinator | batch coordinator (`qaechi-batch serve`) | 상주 서비스 1개. 상태를 DB에 영속화하므로 재기동 후에도 실행을 이어서 진행 |
        | worker 노드 | parser worker | 실행 중에만 스케일 아웃 후 축소 |
        | 메시징, DB, 적재 서버 | Kafka, DB, qaechi-sink | Scale 구성과 공유 가능 |
        | 저장소 | S3 또는 S3 호환 객체 저장소(qaechi-stack은 SeaweedFS), Parquet, pgvector 확장 PostgreSQL | 원본 문서, 매니페스트, 리포트, 적재 결과 보관 |

=== "Enterprise"

    <span id="enterprise"></span>

    **권장 환경:** 파싱 요청이 업무 트랜잭션(주문, 청구, 계약)의 일부여서 유실이 허용되지 않거나, 데이터가
    사내 네트워크를 벗어날 수 없습니다.

    <div class="qaechi-diagram" data-hint="좌우로 스크롤하여 전체 다이어그램 보기" markdown>

    ```mermaid
    flowchart TB
      subgraph svc["① 업무 트랜잭션 (단일 commit)"]
        direction LR
        biz["업무 데이터<br/>(주문, 청구)"] ~~~ out["outbox 레코드<br/>(파싱 요청)"]
      end
      subgraph relay["② 요청 전달"]
        direction LR
        cdc["CDC relay<br/>(Eventuate, Debezium)"] --> jobs[("Kafka<br/>작업 토픽")]
      end
      subgraph proc["③ 처리와 적재"]
        direction LR
        w["parser worker × N"] --> results[("결과 토픽")] --> sink["qaechi-sink"] --> back[("운영 DB")]
      end
      svc --> relay --> proc
    ```

    </div>

    업무 데이터 변경과 파싱 요청이 하나의 트랜잭션으로 commit되고, CDC가 요청을 발행합니다. dual write가
    없으므로 요청이 유실되지 않습니다. 여기에 사내 LLM, 큐 적체량 기반 오토스케일링 Kubernetes, ELK를
    추가합니다. [도입 문의](enterprise.md)

    ??? info "서버 배치"

        <span id="enterprise-placement"></span>

        | 서버 역할 | 설치 모듈 | 비고 |
        |---|---|---|
        | 업무 서비스 서버 | 업무 애플리케이션 + qaechi-outbox | outbox 테이블은 업무 DB와 동일 트랜잭션으로 commit |
        | CDC 서버 | Eventuate 또는 Debezium | 업무 DB의 outbox를 Kafka로 전달 |
        | Kubernetes 클러스터 | parser API, parser worker (KEDA), qaechi-sink | Helm 차트 |
        | 메시징, DB | 관리형 Kafka, 관리형 DB | 고객사 클라우드 또는 데이터센터 |
        | 추론 서버 | 사내 LLM (GPU 또는 CPU) | 외부 호출 없이 운영 |
        | 모니터링 | ELK 또는 고객사 관측성 플랫폼 | OpenTelemetry로 연동 |
