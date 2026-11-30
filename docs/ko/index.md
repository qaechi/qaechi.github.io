---
title: Qaechi Foundation
description: 근거가 붙는 문서 추출 오픈소스. 추출한 모든 값이 원문의 인용과 페이지와 함께 돌아옵니다. 라이브러리로 시작해 앱을 다시 짜지 않고 Kafka 스택까지 키울 수 있습니다.
hide: [navigation, toc]
---

<div class="qaechi-hero" markdown>

<img class="qaechi-mark" src="../assets/brand/qaechi-avatar.svg" alt="">

# qaechi

<p class="qaechi-say">"캐치"라고 읽습니다</p>

==확인할 수 있는== 문서 추출 오픈소스. 모든 값이 원문의 인용과 페이지와 함께 돌아옵니다.

<div class="qaechi-actions" markdown>
[스택 고르기](stacks.md){ .md-button .md-button--primary }
[qaechi-parser 문서](https://qaechi.github.io/qaechi-parser/latest/ko/){ .md-button }
[:fontawesome-brands-github: GitHub](https://github.com/qaechi){ .md-button }
</div>

</div>

## 왜 Qaechi인가

AI는 문서를 읽을 수 있지만, 어디서 읽었는지는 보여 주지 못합니다. Qaechi는 **모든 값을 원문 인용과
페이지와 함께** 돌려주고, 그 인용이 실제로 문서에 있는지 확인하며, 근거가 없으면 추측하지 않고 비워 둡니다.

- **모든 값에 근거**, 원문과 대조해 확인
- 파서가 맞는 문서는 **토큰 0**, 나머지만 LLM
- Python 라이브러리부터 Kafka worker 풀까지 **API 하나**
- **내 인프라**: 내 DB, 내 클라우드, 내 모델, Apache-2.0

[왜 Qaechi인가](why.md)

## 작게 시작해서, 다시 짜지 않고 키우기

모든 스택이 같은 API와 같은 메시지를 쓰므로, 위 단계로 옮기는 일은 설정 변경이지 재개발이 아닙니다.

<div class="qaechi-stack-table qaechi-keep-words" markdown>

| 스택 | 대상 | 띄우는 것 |
|---|---|---|
| [Library](stacks.md#library) | Python 앱 하나 | 없음: `pip install qaechi-parser` |
| [Lite](stacks.md#lite) | 팀 단위, 하루 수천 건까지 | 작은 서버 1대에 파서 서비스와 대시보드 |
| [Scale](stacks.md#scale) | 여러 시스템, 상시 대용량 | API, worker, Kafka, 내 DB, sink |
| [Enterprise](enterprise.md) | 핵심 업무 흐름, 규제 데이터 | Scale에 outbox, CDC, 사내 LLM, Kubernetes |

</div>

스택별 최소 CPU, 메모리, 디스크, OS, Python 버전: [스택 고르기](stacks.md#requirements).

## 문서가 흘러가는 길

<div class="qaechi-diagram" data-hint="옆으로 밀어 전체 그림 보기" markdown>

```mermaid
flowchart LR
  A["내 앱이<br/>문서를 보냄"] --> B["qaechi-parser가<br/>읽고 추출"]
  B --> C["값마다<br/>인용과 페이지"]
  C --> D{"검토하거나<br/>승인"}
  D --> E["내 DB,<br/>ERP, RAG 색인"]
```

</div>

파서는 **제안**하고, 결정은 내 애플리케이션이 합니다. 근거가 없는 값은 추측하지 않고 비워서
돌려줍니다. [동작 방식](how-it-works.md)

## 프로젝트

| 저장소 | 역할 |
|---|---|
| [qaechi-parser](https://github.com/qaechi/qaechi-parser) | 추출 엔진: 라이브러리, CLI, HTTP 서비스, Kafka worker. [문서](https://qaechi.github.io/qaechi-parser/latest/ko/) |
| [qaechi-stack](https://github.com/qaechi/qaechi-stack/blob/main/README.ko.md) | 바로 띄우는 Lite, Scale 스택. Kafka, PostgreSQL, Grafana, 보안 스캔, 부하 테스트 |
| [qaechi-sink](https://github.com/qaechi/qaechi-sink/blob/main/README.ko.md) | 끝난 작업의 값과 근거를 PostgreSQL, Supabase, MySQL, MongoDB, webhook으로 적재 |
| [qaechi-contracts](https://github.com/qaechi/qaechi-contracts/blob/main/README.ko.md) | 모든 모듈이 쓰는 메시지와 API 스키마(Python 모델, JSON Schema) |
| [qaechi-examples](https://github.com/qaechi/qaechi-examples/blob/main/README.ko.md) | Python, Node.js, TypeScript, Java 샘플 앱 |

## 로드맵

| 단계 | 내용 | 상태 |
|---|---|---|
| 0. 정식 배포 | qaechi-parser PyPI 배포와 서명된 출처 증명 | 완료 (2.0) |
| A. 관측성 | OpenTelemetry 지표와 trace, Grafana가 포함된 Lite 스택 | 완료 (2.1) |
| B. 확장 | Kafka 큐 모드와 worker(2.2), PostgreSQL, MySQL, MongoDB 저장소, contracts, sink, 부하 테스트, 이어서 결과 캐시와 LLM 호출 한도 | **진행 중** |
| C. 배치 | 배치 coordinator, 진행률과 리포트, Parquet와 pgvector 출력 | 예정 |
| D. 엔터프라이즈 | Spring Boot, Python용 transactional outbox, CDC, Kibana, Helm, Maven Central | 예정 |

## 연락

- 질문과 아이디어: [GitHub Discussions](https://github.com/qaechi/qaechi-parser/discussions)
- 버그와 요청: [Issues](https://github.com/qaechi/qaechi-parser/issues/new/choose)
- 보안: [비공개 보고](https://github.com/qaechi/qaechi-parser/security/advisories/new)
- 엔터프라이즈 도입: [ceo.cntsoft@gmail.com](mailto:ceo.cntsoft@gmail.com?subject=Qaechi%20enterprise)

