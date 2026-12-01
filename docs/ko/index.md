---
title: qaechi Foundation
og_title: qaechi — 근거 검증형 문서 추출 엔진
description: 근거가 붙는 문서 추출 오픈소스. 추출한 모든 값이 원문의 인용과 페이지와 함께 돌아옵니다. 라이브러리로 시작해 앱을 다시 짜지 않고 Kafka 스택까지 키울 수 있습니다.
hide: [navigation, toc]
---

<div class="qaechi-hero" markdown>

<img class="qaechi-mark" src="../assets/brand/qaechi-avatar.svg" alt="qaechi 로고">

# qaechi

<p class="qaechi-say">"캐치"라고 읽습니다</p>

==근거 검증형== 문서 추출 엔진, 오픈소스. 모든 값이 원문의 인용과 페이지와 함께 돌아옵니다.

<div class="qaechi-actions" markdown>
[스택 선정](stacks.md){ .md-button .md-button--primary }
[qaechi-parser 문서](https://qaechi.github.io/qaechi-parser/latest/ko/){ .md-button }
[:fontawesome-brands-python: PyPI](https://pypi.org/project/qaechi-parser/){ .md-button }
[:fontawesome-brands-github: GitHub](https://github.com/qaechi){ .md-button }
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

<div class="qaechi-overview">
<img src="../assets/concept/qaechi-overview-ko.svg" alt="qaechi 개요: 정형 문서와 비정형 문서를 qaechi-parser가 추출하고, 모든 값이 근거 검증을 거쳐 검증된 값만 RAG 인덱스와 업무 DB에 적재됩니다" width="1090" height="600" loading="lazy">
</div>

## 단계적 확장, 재개발 없이

모든 스택이 같은 API와 같은 메시지를 쓰므로, 위 단계로 옮기는 일은 설정 변경이지 재개발이 아닙니다.

<div class="qaechi-stack-table qaechi-keep-words" markdown>

| 스택 | 적용 대상 | 구성 요소 |
|---|---|---|
| [Library](stacks.md#library) | Python 앱 하나 | 없음: `pip install qaechi-parser` |
| [Lite](stacks.md#lite) | 팀 단위, 하루 수천 건까지 | 작은 서버 1대에 파서 서비스와 대시보드 |
| [Scale](stacks.md#scale) | 여러 시스템, 상시 대용량 | API, worker, Kafka, 운영 DB, sink |
| [Enterprise](enterprise.md) | 핵심 업무 흐름, 규제 데이터 | Scale에 outbox, CDC, 사내 LLM, Kubernetes |

</div>

스택별 최소 CPU, 메모리, 디스크, OS, Python 버전: [스택 선정](stacks.md#requirements).

## 문서 처리 흐름

<div class="qaechi-diagram" data-hint="좌우로 스크롤하여 전체 다이어그램 보기" markdown>

```mermaid
flowchart LR
  A["업무 애플리케이션이<br/>문서를 보냄"] --> B["qaechi-parser가<br/>읽고 추출"]
  B --> C["값마다<br/>인용과 페이지"]
  C --> D{"검토하거나<br/>승인"}
  D --> E["운영 DB,<br/>ERP, RAG 색인"]
```

</div>

파서는 **제안**하고, 결정은 업무 애플리케이션이 합니다. 근거가 없는 값은 추측하지 않고 비워서
반환합니다. [아키텍처](how-it-works.md)

## 프로젝트

| 저장소 | 역할 |
|---|---|
| [qaechi-parser](https://github.com/qaechi/qaechi-parser) | 추출 엔진: 라이브러리, CLI, HTTP 서비스, Kafka worker. [문서](https://qaechi.github.io/qaechi-parser/latest/ko/) · [PyPI](https://pypi.org/project/qaechi-parser/) |
| [qaechi-stack](https://github.com/qaechi/qaechi-stack/blob/main/README.ko.md) | 즉시 배포 가능한 Lite, Scale 스택. Kafka, PostgreSQL, Redis, Grafana, 보안 스캔, 부하 테스트 |
| [qaechi-sink](https://github.com/qaechi/qaechi-sink/blob/main/README.ko.md) | 끝난 작업의 값과 근거를 PostgreSQL, Supabase, MySQL, MongoDB, webhook으로 적재 |
| [qaechi-contracts](https://github.com/qaechi/qaechi-contracts/blob/main/README.ko.md) | 모든 모듈이 쓰는 메시지와 API 스키마(Python 모델, JSON Schema) |
| [qaechi-examples](https://github.com/qaechi/qaechi-examples/blob/main/README.ko.md) | Python, Node.js, TypeScript, Java 샘플 앱 |

## 로드맵

| 단계 | 내용 | 상태 |
|---|---|---|
| 0. 정식 배포 | qaechi-parser PyPI 배포와 서명된 출처 증명 | 완료 (2.0) |
| A. 관측성 | OpenTelemetry 지표와 trace, Grafana가 포함된 Lite 스택 | 완료 (2.1) |
| B. 확장 | Kafka 큐 모드와 worker, PostgreSQL, MySQL, MongoDB 저장소, contracts, sink, 부하 테스트, Redis 기반 결과 캐시와 공유 LLM 호출 한도 | 완료 (2.4) |
| C. 배치 | 배치 coordinator, 진행률과 리포트, Parquet와 pgvector 출력 | 다음 단계 |
| D. 엔터프라이즈 | Spring Boot, Python용 transactional outbox, CDC, Kibana, Helm, Maven Central | 다음 단계 |

## 문의처

- 질문과 아이디어: [GitHub Discussions](https://github.com/qaechi/qaechi-parser/discussions)
- 버그와 요청: [Issues](https://github.com/qaechi/qaechi-parser/issues/new/choose)
- 보안: [비공개 보고](https://github.com/qaechi/qaechi-parser/security/advisories/new)
- 엔터프라이즈 도입: [ceo.cntsoft@gmail.com](mailto:ceo.cntsoft@gmail.com?subject=qaechi%20enterprise)

