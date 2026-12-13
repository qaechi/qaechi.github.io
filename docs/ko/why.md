---
title: 도입 효과
og_title: qaechi 도입 효과 — 근거가 붙는 AI 문서 추출
description: AI는 문서를 읽지만 무엇을 읽었는지 증명하지 못합니다. qaechi는 모든 값을 인용과 페이지와 함께 반환하고, 원문과 대조하며, 자체 인프라에서 실행됩니다.
---

# qaechi 도입 효과

## AI는 문서를 읽습니다. 하지만 무엇을 읽었는지 증명하지 못합니다.

추출은 데모는 쉽지만 운영 신뢰도를 확보하기는 어렵습니다. 모델이 합계, 날짜, 거래처명을 반환해도 결국
담당자가 PDF를 열어 검수해야 합니다. 검수가 빠지면 오류 값이 청구 시스템, 계약 시스템, RAG 답변으로
유입됩니다. **업무 데이터에서 "아마 맞을 것"은 충분하지 않습니다.**

qaechi는 반대로 설계했습니다. **근거 없는 값은 없습니다.**

## qaechi가 다른 점

<div class="grid cards" markdown>

-   **모든 값에 근거**

    ---

    모든 값이 원문 인용과 페이지와 함께 반환됩니다. 검수자는 문서 전체가 아니라 해당 한 줄만 확인하면 됩니다.

-   **원문 대조 검증**

    ---

    인용이 실제 원문에 있는지 qaechi가 대조합니다. 모델이 생성한 가짜 인용(할루시네이션)은 플래그로
    표시되고, 근거를 제시할 수 없는 값은 추정하지 않고 비워 둡니다.

-   **효율적인 설계**

    ---

    문서마다 qaechi가 가진 가장 효율적인 방식으로 읽으므로 비용은 낮고 결과는 일관됩니다. 어떤 방식이든
    모든 값에 근거 인용이 필수입니다.

-   **노트북부터 클러스터까지 API 하나**

    ---

    Python 라이브러리, HTTP 서비스, Kafka worker 풀 모두 요청 및 응답 스키마가 같습니다. 규모 확장은
    설정 변경으로 끝나며 재개발이 필요 없습니다.

-   **자체 인프라**

    ---

    운영 DB(PostgreSQL, Supabase, MySQL, MongoDB), 자체 클라우드나 데이터센터, 사내 모델을 포함한 자체 모델.
    Apache-2.0이라 특정 벤더에 묶이지 않습니다.

-   **측정할 수 있는 품질**

    ---

    대시보드로 처리량과 처리 속도뿐 아니라 **정확도**(근거가 검증된 값의 비율)를 모니터링합니다.
    모델이나 프롬프트 변경 후 정확도가 떨어지면 즉시 확인할 수 있습니다.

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
| 근거를 원문과 대조 | **지원** | 미지원 | 해당 없음 | 드묾 |
| 새 양식에 템플릿 없이 대응 | **가능** | 가능 | 불가: 양식마다 템플릿 | 학습이 필요한 경우 많음 |
| 정형 양식 처리 비용 | **낮음**, 양식별 최적화 | 문서마다 토큰 | 낮음 | 페이지당 요금 |
| 사내망(온프레미스) 운영 | **가능**, 사내 모델로 | 자체 호스팅 모델일 때만 | 가능 | 불가 |
| 운영 DB 적재 | **기본 제공** (sink) | 직접 구현 | 직접 구현 | 해당 서비스 API 경유 |
| 정확도 모니터링 | **기본 제공** (근거 대시보드) | 직접 구현 | 드묾 | 해당 서비스 콘솔 |
| 벤더 종속(lock-in) | **없음**, Apache-2.0 | 모델 벤더 | 템플릿 도구 | 높음 |

다른 방식이 나쁘다는 뜻은 아닙니다. 값 하나하나의 신뢰 근거를 제시하는 방식은 qaechi뿐이라는 뜻입니다.

## 운영 환경을 위한 설계

- **유실 및 중복 없는 처리.** 작업은 원자적으로 선점되고, 결과를 저장한 뒤에만 offset을 commit하며,
  처리할 수 없는 메시지는 사유와 함께 dead-letter 토픽으로 격리됩니다.
- **기존 시스템으로 자동 적재.** sink가 작업, 값, 페이지, 인용을 운영 DB에 upsert하거나 서명된
  webhook을 호출합니다.
- **공급망 보안.** 릴리스는 CI에서 빌드하고 서명합니다. 모든 컨테이너 이미지는 버전이 고정되고
  취약점 스캔을 거치며, 수정 가능한 HIGH, CRITICAL 취약점이 있으면 빌드가 실패합니다.
- **데이터 보호 기본 적용.** 문서 임시 사본은 작업마다 삭제하고, 문서 내용은 로그에 남지 않으며, API는 인터넷에
  노출하는 용도가 아닙니다.
- **End-to-end 추적.** OpenTelemetry trace 하나로 API에서 Kafka를 거쳐 모든 파이프라인 단계까지
  문서 처리 과정을 추적합니다.

## 기존 기술 스택과의 호환성

| | 연동 대상 |
|---|---|
| 언어 | Python 라이브러리, HTTP로 Java, Node.js, TypeScript 등, 모든 메시지의 JSON Schema |
| 메시징 | Apache Kafka, Amazon MSK 등 Kafka 호환 서비스 |
| 데이터베이스 | PostgreSQL, Supabase, Neon, Amazon RDS와 Aurora, MySQL, MariaDB, MongoDB, Atlas, DocumentDB |
| 저장소와 검색 | AWS S3와 S3 호환 저장소(SeaweedFS, Ceph, Cloudflare R2), DuckDB, Athena, Spark용 Parquet, RAG용 pgvector |
| 스케줄링 | Apache Airflow(샘플 DAG), cron 등 모든 스케줄러에서 batch CLI와 HTTP API로 연동 |
| 모델 | 로컬 모델(Ollama), OpenAI 호환 엔드포인트, Claude, Azure OpenAI. 판정에는 다른 모델을 쓸 수 있습니다 |
| 관측성 | OpenTelemetry: Grafana, Prometheus, VictoriaMetrics, Tempo, Elastic, Datadog 등 |
| 배포 | 현재 Docker Compose, 엔터프라이즈는 Helm과 오토스케일링을 갖춘 Kubernetes |

## 도입을 검토하고 계신가요?

<div class="qaechi-actions" markdown style="justify-content:flex-start">
[스택 선정](stacks.md){ .md-button .md-button--primary }
[qaechi-parser 체험하기](https://qaechi.github.io/qaechi-parser/latest/ko/){ .md-button }
[문의하기](enterprise.md){ .md-button }
</div>
