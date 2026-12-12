---
title: qaechi Foundation
og_title: qaechi — 근거 검증형 문서 추출 엔진
description: 근거가 붙는 문서 추출 오픈소스. 추출한 모든 값이 원문 인용과 페이지와 함께 반환됩니다. 라이브러리로 시작해 재개발 없이 Kafka 스택까지 확장할 수 있습니다.
hide: [navigation, toc]
---

<div class="qaechi-hero" markdown>

<img class="qaechi-mark" src="../assets/brand/qaechi-avatar.svg" alt="qaechi 로고">

# qaechi

<p class="qaechi-say">"캐치"라고 읽습니다</p>

<p class="qaechi-tagline" lang="ko">값을 캐치하고, <mark>영수증(근거)</mark>까지 챙깁니다.</p>

<p lang="ko">AI가 추출한 값마다 영수증(근거)이 붙습니다. 엔진이 원문과 대조하고 평가 모델이 근거를 한 번 더 검증하므로, 확인이 필요할 때는 표시된 페이지만 열어 보시면 됩니다.</p>

<div class="qaechi-actions" markdown>
[:material-rocket-launch: 바로 시작하기 (Lite)](start.md){ .md-button .md-button--primary }
[스택 선정](stacks.md){ .md-button }
[qaechi-parser 문서](https://qaechi.github.io/qaechi-parser/latest/ko/){ .md-button }
</div>

<p class="qaechi-start-note">릴리스 태그 하나를 받아서 <code>.env</code>만 채우면, 전체가 기동됩니다.</p>

<div class="qaechi-links" markdown>
[:fontawesome-brands-github:](https://github.com/qaechi "GitHub"){ aria-label="GitHub" }
[:fontawesome-brands-python:](https://pypi.org/project/qaechi-parser/ "PyPI"){ aria-label="PyPI" }
[:simple-apachemaven:](https://central.sonatype.com/namespace/io.github.qaechi "Maven Central"){ aria-label="Maven Central" }
[:fontawesome-brands-instagram:](https://www.instagram.com/legacyadaptor/ "Instagram @legacyadaptor"){ aria-label="Instagram @legacyadaptor" }
[:fontawesome-brands-threads:](https://www.threads.com/@legacyadaptor "Threads @legacyadaptor"){ aria-label="Threads @legacyadaptor" }
</div>

</div>

## 도입 효과

AI는 문서를 읽을 수 있지만, 어디서 읽었는지는 보여 주지 못합니다. qaechi는 **모든 값을 원문 인용과
페이지와 함께** 반환하고, 그 인용이 실제로 문서에 있는지 확인하며, 근거가 없으면 추측하지 않고 비워 둡니다.

- **모든 값에 근거**, 원문과 대조해 확인
- **정형이든 비정형이든** 하나의 엔진, 하나의 결과 형식
- Python 라이브러리부터 Kafka worker 풀까지 **API 하나**
- **자체 인프라**: 운영 DB, 자체 클라우드, 자체 모델, Apache-2.0

[도입 효과 자세히 보기](why.md)

<!-- overview:start -->
<!-- Written by tools/make_overview.py: edit CARDS there. -->
<div class="qaechi-overview" data-label="qaechi 스택">
<img src="../assets/concept/qaechi-stack-library-ko.svg" alt="qaechi Library: 업무 앱이 qaechi-parser를 Python 라이브러리로 불러오고, 추출한 모든 값이 근거 검증을 거쳐 검증된 값만 RAG 인덱스와 업무 DB에 적재됩니다" width="1090" height="680" loading="lazy" data-name="Library" data-tag="Python 라이브러리">
<img class="is-default" src="../assets/concept/qaechi-stack-lite-ko.svg" alt="qaechi Lite: 서버 1대에 parser API와 대시보드가 추가되어 업무 앱이 API로 추출을 요청합니다" width="1090" height="680" loading="lazy" data-name="Lite" data-tag="서버 1대 운영">
<img src="../assets/concept/qaechi-stack-scale-ko.svg" alt="qaechi Scale: Kafka, parser workers, qaechi-sink가 추가되어 대용량을 상시 처리하고, sink가 업무 DB와 RAG 인덱스에 적재합니다" width="1090" height="680" loading="lazy" data-name="Scale" data-tag="대규모 상시 처리">
<img src="../assets/concept/qaechi-stack-batch-ko.svg" alt="qaechi Batch: qaechi-batch가 문서 보관소 전체나 크롤링한 웹 페이지를 Kafka로 발행하고 실행마다 리포트를 생성하며, qaechi-sink는 Parquet 데이터 레이크에도 적재합니다" width="1090" height="680" loading="lazy" data-name="Batch" data-tag="문서 아카이브 일괄 처리">
<img src="../assets/concept/qaechi-stack-enterprise-ko.svg" alt="qaechi Enterprise: 업무 트랜잭션과 함께 commit된 파싱 요청이 CDC relay를 거쳐 유실 없이 Kafka로 전달되고, Kubernetes에서 자동 확장되는 parser workers가 사내 LLM을 사용합니다. 세부 설정은 표시하지 않습니다" width="1090" height="680" loading="lazy" data-name="Enterprise" data-tag="트랜잭션 연계 대규모 처리">
</div>
<!-- overview:end -->

## 재개발 없는 단계적 확장

모든 스택이 같은 API와 메시지 스키마를 사용하므로, 상위 스택으로의 확장은 설정 변경만으로 끝나며 재개발이 필요 없습니다.

<div class="qaechi-stack-table qaechi-keep-words" markdown>

| 스택 | 적용 대상 | 구성 요소 |
|---|---|---|
| [Library](stacks.md#library) | 단일 Python 애플리케이션 | 없음: `pip install qaechi-parser` |
| [Lite](stacks.md#lite) | 팀 단위, 일 수천 건 규모 | 소형 서버 1대에 파서 서비스와 대시보드 |
| [Scale](stacks.md#scale) | 여러 시스템, 상시 대용량 | API, worker, Kafka, 운영 DB, sink |
| [Batch](stacks.md#batch) | 문서 아카이브 일괄 처리(일회성 또는 야간 배치) | Scale에 batch coordinator와 객체 저장소 |
| [Enterprise](enterprise.md) | 핵심 업무 프로세스, 규제 대상 데이터 | Scale에 무손실 업무 연계, 사내 LLM, Kubernetes |

</div>

스택별 최소 사양(CPU, 메모리, 디스크, OS, Python 버전): [스택 선정](stacks.md#requirements).

## 문서 처리 흐름

<div class="qaechi-diagram" data-hint="좌우로 스크롤하여 전체 다이어그램 보기" markdown>

```mermaid
flowchart LR
  A["업무 애플리케이션<br/>문서 요청"] --> B["qaechi-parser<br/>파싱 및 추출"]
  B --> C["값마다<br/>인용과 페이지"]
  C --> D{"검수 또는<br/>승인"}
  D --> E["운영 DB,<br/>ERP, RAG 색인"]
```

</div>

파서는 **추출 결과를 제안**하고, 최종 결정은 업무 애플리케이션이 합니다. 근거가 없는 값은 추정하지 않고
빈 값으로 반환합니다. [아키텍처](how-it-works.md)

## 프로젝트

| 저장소 | 역할 |
|---|---|
| [qaechi-parser](https://github.com/qaechi/qaechi-parser) | 추출 엔진: 라이브러리, CLI, HTTP 서비스, Kafka worker. PDF, PPTX, XLSX, DOCX, HWPX(한글), HTML, CSV를 읽고, OCR을 켜면 스캔 문서와 이미지도 읽습니다. 값마다 `quote`와 `page`를 함께 반환. [문서](https://qaechi.github.io/qaechi-parser/latest/ko/), [PyPI](https://pypi.org/project/qaechi-parser/) |
| [qaechi-stack](https://github.com/qaechi/qaechi-stack/blob/main/README.ko.md) | 즉시 배포 가능한 Lite, Scale 스택. Kafka, pgvector 확장을 포함한 PostgreSQL, Redis, Grafana, 선택형 SeaweedFS 데이터 레이크, 보안 스캔, 부하 테스트. 릴리스마다 검증된 버전 조합을 고정 |
| [qaechi-sink](https://github.com/qaechi/qaechi-sink/blob/main/README.ko.md) | 완료된 작업의 값과 근거를 PostgreSQL, Supabase, MySQL, MongoDB, webhook, S3의 Parquet 파일로 적재. RAG용 근거 벡터를 pgvector에 적재하고 OpenTelemetry 지표를 노출, [PyPI](https://pypi.org/project/qaechi-sink/) |
| [qaechi-batch](https://github.com/qaechi/qaechi-batch/blob/main/README.ko.md) | 문서 아카이브 일괄 추출: 실행(run)별 처리율 제어, 재시도, 리포트를 담당하는 coordinator와, 스크립트나 Airflow에서 실행을 트리거하는 클라이언트와 CLI, 웹 페이지를 크롤링해 실행으로 넘기는 크롤러, [PyPI](https://pypi.org/project/qaechi-batch/), [Batch 스택](stacks.md#batch) |
| [qaechi-contracts](https://github.com/qaechi/qaechi-contracts/blob/main/README.ko.md) | 모든 모듈이 공유하는 메시지와 API 스키마(Python 모델, JSON Schema) |
| [qaechi-java](https://github.com/qaechi/qaechi-java) | Java 17 이상용 라이브러리: 계약 레코드, 파서 HTTP 클라이언트, 트랜잭셔널 아웃박스와 각각의 Spring Boot 스타터. BOM 하나로 버전을 맞춤, [Maven Central](https://central.sonatype.com/namespace/io.github.qaechi) |
| [qaechi-outbox](https://github.com/qaechi/qaechi-outbox) | 업무 데이터 변경과 파싱 요청을 하나의 트랜잭션으로 저장(PostgreSQL, MySQL)해 Kafka로 가는 도중 요청이 사라지지 않게 함. Java 아웃박스와 같은 테이블을 사용, [PyPI](https://pypi.org/project/qaechi-outbox/) |
| [qaechi-examples](https://github.com/qaechi/qaechi-examples/blob/main/README.ko.md) | Python, Node.js, TypeScript, Java 샘플 애플리케이션과 qaechi-batch를 스케줄 실행하는 Airflow DAG(사이트 크롤링 DAG 포함) |

## 문의처

- 질문과 제안: [GitHub Discussions](https://github.com/qaechi/qaechi-parser/discussions)
- 버그 리포트와 기능 요청: [Issues](https://github.com/qaechi/qaechi-parser/issues/new/choose)
- 보안 취약점: [비공개 제보](https://github.com/qaechi/qaechi-parser/security/advisories/new)
- 짧은 영상과 새 글: [Instagram](https://www.instagram.com/legacyadaptor/), [Threads](https://www.threads.com/@legacyadaptor) (@legacyadaptor)
- 엔터프라이즈 도입 문의: [ceo.cntsoft@gmail.com](mailto:ceo.cntsoft@gmail.com?subject=qaechi%20enterprise)

