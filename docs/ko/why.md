---
title: 도입 효과
og_title: qaechi 도입 효과 — 근거가 붙는 AI 문서 추출
description: AI는 문서를 읽지만 무엇을 읽었는지 증명하지 못합니다. qaechi는 모든 값을 인용과 페이지와 함께 반환하고, 원문과 대조하며, 자체 인프라에서 실행됩니다.
---

# qaechi 도입 효과

## AI는 문서를 읽습니다. 하지만 무엇을 읽었는지 증명하지 못합니다.

추출은 시연하기는 쉽고 믿기는 어렵습니다. 모델이 합계, 날짜, 거래처 이름을 반환하면 누군가는 여전히
PDF를 열어 확인해야 합니다. 아무도 확인하지 않으면 틀린 숫자가 청구서, 계약 시스템, RAG 답변으로
들어갑니다. **업무 데이터에서 "아마 맞을 것"은 충분하지 않습니다.**

qaechi는 반대로 설계했습니다. **근거 없는 값은 없습니다.**

## qaechi가 다른 점

<div class="grid cards" markdown>

-   **모든 값에 근거**

    ---

    모든 값이 원문 인용과 페이지와 함께 돌아옵니다. 검토자는 문서 전체가 아니라 한 줄만 확인합니다.

-   **믿지 않고 확인**

    ---

    인용이 정말 원문에 있는지 qaechi가 대조합니다. 모델이 지어낸 인용은 표시되고, 근거를 댈 수 없는
    값은 추측하지 않고 비워 둡니다.

-   **효율적인 설계**

    ---

    문서마다 qaechi가 가진 가장 효율적인 방법으로 읽으므로 비용은 낮고 결과는 일관됩니다. 어떤 값이든
    근거를 인용해야 합니다.

-   **노트북부터 클러스터까지 API 하나**

    ---

    Python 라이브러리, HTTP 서비스, Kafka worker 풀에서 요청과 결과의 형식이 같습니다. 키우는 일은
    설정 변경이지 재개발이 아닙니다.

-   **자체 인프라**

    ---

    운영 DB(PostgreSQL, Supabase, MySQL, MongoDB), 자체 클라우드나 데이터센터, 사내 모델을 포함한 자체 모델.
    Apache-2.0이라 특정 벤더에 묶이지 않습니다.

-   **측정할 수 있는 품질**

    ---

    대시보드는 얼마나 많이, 얼마나 빨리뿐 아니라 **얼마나 정확하게**, 즉 근거가 확인된 값의 비율을
    보여 줍니다. 모델이나 프롬프트를 바꾼 뒤 떨어지면 바로 보입니다.

</div>

## 설계로 보장하는 것

<div class="qaechi-facts" markdown>

<div markdown>
**모든 값**

인용과 페이지가 있거나, 비어 있음
</div>

<div markdown>
**모든 문서**

정형이든 비정형이든
</div>

<div markdown>
**API 1개**

라이브러리, Lite, Scale 공통
</div>

<div markdown>
**적재 대상 4종**

PostgreSQL, MySQL, MongoDB, webhook
</div>

<div markdown>
**Apache-2.0**

모든 모듈이 오픈소스
</div>

<div markdown>
**서명된 릴리스**

PyPI Trusted Publishing과 출처 증명
</div>

</div>

## qaechi와 흔한 방식 비교

| | **qaechi** | LLM에 직접 프롬프트 | OCR과 템플릿 | 클라우드 문서 AI 서비스 |
|---|---|---|---|---|
| 값마다 근거 | **인용과 페이지** | 없음 | 필드 위치 | 서비스마다 다름 |
| 근거를 원문과 대조 | **함** | 안 함 | 해당 없음 | 드묾 |
| 새 양식에 템플릿 없이 대응 | **가능** | 가능 | 불가: 양식마다 템플릿 | 학습이 필요한 경우 많음 |
| 이미 아는 양식의 비용 | **낮음**, 양식별 최적화 | 문서마다 토큰 | 낮음 | 페이지당 요금 |
| 사내 네트워크 안에서 실행 | **가능**, 사내 모델로 | 자체 호스팅 모델일 때만 | 가능 | 불가 |
| 결과를 운영 DB로 | **기본 제공** (sink) | 직접 구현 | 직접 구현 | 그 서비스의 API로 |
| 정확도 모니터링 | **기본 제공** (근거 대시보드) | 직접 구현 | 드묾 | 그 서비스의 콘솔에서 |
| 종속성 | **없음**, Apache-2.0 | 모델 벤더 | 템플릿 도구 | 높음 |

다른 방식이 나쁘다는 뜻이 아닙니다. 값 하나하나를 믿을 이유를 주는 것은 하나뿐이라는 뜻입니다.

## 운영을 위해 만들었습니다

- **잃지도, 중복되지도 않습니다.** 작업은 원자적으로 선점되고, 결과를 저장한 뒤에만 오프셋을 commit하며,
  읽을 수 없는 메시지는 사유와 함께 dead-letter 토픽으로 갑니다.
- **결과는 기존 시스템이 이미 보는 곳으로.** sink가 작업, 값, 페이지, 인용을 운영 DB에 upsert하거나 서명된
  webhook을 호출합니다.
- **안전한 공급망.** 릴리스는 CI에서 빌드하고 서명합니다. 모든 컨테이너 이미지는 버전이 고정되고
  스캔되며, 수정 가능한 HIGH, CRITICAL 취약점이 있으면 빌드가 실패합니다.
- **기본이 비공개.** 문서 임시 사본은 작업마다 지우고, 문서 내용은 로그에 남지 않으며, API는 인터넷에
  노출하는 용도가 아닙니다.
- **처음부터 끝까지 보입니다.** OpenTelemetry trace 하나가 API에서 Kafka를 거쳐 모든 파이프라인 단계까지
  문서를 따라갑니다.

## 기존 기술 스택과의 호환성

| | 함께 쓰는 것 |
|---|---|
| 언어 | Python 라이브러리, HTTP로 Java, Node.js, TypeScript 등, 모든 메시지의 JSON Schema |
| 메시징 | Apache Kafka, Amazon MSK 등 Kafka 호환 서비스 |
| 데이터베이스 | PostgreSQL, Supabase, Neon, Amazon RDS와 Aurora, MySQL, MariaDB, MongoDB, Atlas, DocumentDB |
| 저장소와 검색 | AWS S3와 S3 호환 저장소(SeaweedFS, Ceph, Cloudflare R2), DuckDB, Athena, Spark용 Parquet, RAG용 pgvector |
| 스케줄링 | Apache Airflow(샘플 DAG), cron 등 어떤 스크립트든 batch CLI와 HTTP API로 |
| 모델 | OpenAI 호환 엔드포인트라면 클라우드든 사내든 |
| 관측성 | OpenTelemetry: Grafana, Prometheus, VictoriaMetrics, Tempo, Elastic, Datadog 등 |
| 배포 | 지금은 Docker Compose, 엔터프라이즈는 Helm과 자동 확장을 갖춘 Kubernetes |

## 도입을 검토하고 계신가요?

<div class="qaechi-actions" markdown style="justify-content:flex-start">
[스택 선정](stacks.md){ .md-button .md-button--primary }
[qaechi-parser 체험하기](https://qaechi.github.io/qaechi-parser/latest/ko/){ .md-button }
[문의하기](enterprise.md){ .md-button }
</div>
