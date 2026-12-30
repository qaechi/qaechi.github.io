---
title: 설치 및 서버 구성
og_title: qaechi 설치 및 서버 구성 — 모듈 배치, 권장 사양, 지원 데이터베이스
description: qaechi를 위한 서버 준비, 모듈별 실행 위치, 스택별 최소 사양과 권장 사양, 지원하는 데이터베이스.
---

# 설치 및 서버 구성

<p class="qaechi-motto">릴리스 태그로 버전을 고정하고, 비밀값은 Git 밖에, <mark>API는 내부망에만</mark> 둡니다.</p>

## 서버 준비

| | 요구 사항 |
|---|---|
| **OS** | 64비트 Linux, x86_64 또는 arm64: Ubuntu 24.04 LTS, Debian 13, RHEL이나 Rocky 9 등. 개발용으로 macOS, Windows(WSL 2) |
| **컨테이너** | 서버 1대는 Docker Engine 27+와 Compose v2, 클러스터는 Kubernetes 1.30+ |
| **Python** | 3.11에서 3.13. 이미지 대신 패키지를 직접 설치할 때만 |
| **외부 통신** | 빌드할 때 PyPI와 Docker Hub, 유료 LLM을 쓰면 그 엔드포인트, 로컬 모델을 처음 받을 때 한 번 Ollama 모델 저장소. 그 외에는 없음 |
| **저장 장치** | SSD. Kafka와 DB는 영구 볼륨 필요 |
| **시간** | 모든 서버에 NTP(trace와 Kafka 타임스탬프) |

별도로 개방하지 않는 한 모든 포트는 내부망에만 바인딩합니다.

| 포트 | 서비스 | 접근 허용 대상 |
|---|---|---|
| 3100 | parser API | 업무 애플리케이션만(loopback 또는 사설망). 인터넷 노출 금지 |
| 3000 | Grafana | 운영자 |
| 9092 | Kafka | 내부만 |
| 5432, 3306, 27017 | PostgreSQL, MySQL, MongoDB | 내부만 |
| 6379 | Redis | 내부만 |
| 4318, 8428, 3200 | OTLP, VictoriaMetrics, Tempo | 내부만 |
| 3200 (호스트) | batch coordinator API | 운영자와 Airflow 같은 스케줄러만(loopback 또는 사설망). qaechi-stack에서 Tempo의 3200은 스택 내부 네트워크에만 있음 |
| 8333 | 객체 저장소의 S3 API(SeaweedFS, `lake` profile) | 내부만 |

## 모듈별 실행 위치

| 모듈 | 종류 | 설치 | 일반적인 위치 |
|---|---|---|---|
| qaechi-parser(라이브러리) | 라이브러리 | `pip install qaechi-parser` | Python 애플리케이션 안 |
| parser API | 서버 | qaechi-stack 이미지, 또는 `pip install "qaechi-parser[server,...]"` | 애플리케이션 네트워크, API 게이트웨이 뒤 |
| parser worker | 서버 | 같은 이미지, 명령 `qaechi-parser worker` | CPU 노드. 레플리카로 수평 확장 |
| qaechi-sink | 서버 | qaechi-stack 이미지, 또는 `pip install "qaechi-sink[kafka,...]"` | 운영 DB 근처 |
| Kafka | 인프라 | Apache Kafka 4.4(KRaft) 또는 Amazon MSK 같은 관리형 서비스 | 사설 서브넷 |
| 원본 문서 | 인프라 | 폴더, HTTP 객체 저장소, 또는 `qaechi-parser[s3]`로 AWS S3와 S3 호환 저장소(SeaweedFS, Ceph, Cloudflare R2) | API와 모든 worker가 읽을 수 있는 곳 |
| 작업 저장소 | 인프라 | PostgreSQL, MySQL, MongoDB. 직접 운영 또는 관리형 | 사설 서브넷 |
| 결과 캐시와 호출 한도 | 인프라 | Redis 7+ 또는 호환 서버(Valkey, Amazon ElastiCache). API와 모든 worker가 공유 | 사설 서브넷 |
| 관측성 | 인프라 | VictoriaMetrics, Tempo, Grafana(qaechi-stack 포함) 또는 기존 OTLP 백엔드 | 운영 네트워크 |
| batch coordinator | 서버 | qaechi-stack 이미지, 또는 `pip install "qaechi-batch[server,s3,otel]"` | Kafka와 DB 근처, 배포당 하나 |
| 객체 저장소 | 인프라 | AWS S3 또는 S3 호환 저장소. qaechi-stack의 `lake` profile은 SeaweedFS 사용 | worker, coordinator, sink가 읽을 수 있는 곳 |

## 서버 사양

산정 기준값입니다. 대용량 PDF는 worker당 메모리가 더 필요하고, OCR은 스캔한 쪽마다 CPU를 약 1초 더 씁니다. 실제 문서로 qaechi-stack의
`scripts/loadtest.py` 부하 테스트를 수행해 사이징하시기 바랍니다. `ollama` profile을 쓰면 모델이 쓸 메모리가
따로 필요합니다([모델 선정](models.md#step-2) 참고).

=== "스택별"

    | 스택 | 최소 | 권장 | 비고 |
    |---|---|---|---|
    | Library | 1 vCPU, 1 GB RAM | 2 vCPU, 2 GB | 업무 애플리케이션의 자원 안에서 |
    | Lite(서버 1대) | 2 vCPU, 4 GB RAM, SSD 20 GB | 4 vCPU, 8 GB, 50 GB | 파서, VictoriaMetrics, Tempo, Grafana |
    | Scale(서버 1대) | 4 vCPU, 8 GB RAM, SSD 50 GB | 8 vCPU, 16 GB, 100 GB | Compose 하나로 전체 구성. PoC와 중간 규모 |
    | Scale(운영) | 아래 표 | | 여러 서버나 클러스터로 분리 |

=== "구성 요소별, 운영 환경"

    <span id="by-component-production"></span>

    | 구성 요소 | 인스턴스당 | 개수 |
    |---|---|---|
    | parser API | 1 vCPU, 1 GB | 2개 이상(로드밸런서 연동) |
    | worker 프로세스 | 1 vCPU, 1에서 2 GB | 필요한 만큼(최대 작업 토픽 파티션 수) |
    | qaechi-sink | 0.5 vCPU, 512 MB | 1에서 2 |
    | Kafka 브로커 | 2 vCPU, 8 GB, SSD 100 GB | 3(또는 관리형 서비스) |
    | 데이터베이스 | 2 vCPU, 8 GB, SSD 50 GB | Primary 1개 + Standby 1개(또는 관리형 서비스) |
    | Redis | 1 vCPU, 2 GB | 1(또는 관리형 서비스) |
    | 관측성 | 2 vCPU, 4 GB, SSD 50 GB | 1 |

## 데이터베이스

접속 URL의 스킴으로 DB 종류를 지정합니다. 같은 DB를 parser의 작업 저장소(`QAECHI_DATABASE_URL`)와 sink의 적재
대상(`QAECHI_SINK_TARGET`)에 모두 쓸 수 있습니다.

| 데이터베이스 | URL | 작업 저장소 | sink 대상 |
|---|---|---|---|
| PostgreSQL 14+, Amazon RDS, Aurora PostgreSQL, Neon, Cloud SQL | `postgresql://user:pass@host:5432/db` | 지원 | 지원 |
| Supabase | 대시보드의 연결 문자열에 `?sslmode=require`(직접 연결, pooler 모두) | 지원 | 지원 |
| MySQL 8.4+, MariaDB 11+, Aurora MySQL | `mysql://user:pass@host:3306/db`(관리형은 `?ssl=true`) | 지원 | 지원 |
| MongoDB 7+, MongoDB Atlas, Amazon DocumentDB | `mongodb://...` 또는 `mongodb+srv://...` | 지원 | 지원 |
| 업무 애플리케이션 webhook(HTTPS) | `https://my-app/hooks/qaechi`(HMAC 서명) | | 지원 |
| 그 밖의 DB | `Store` 또는 `Target` 인터페이스 구현 | 플러그인 | 플러그인 |

**근거 벡터**(qaechi-sink `vectors`)에는 pgvector 0.8 이상이 설치된 PostgreSQL과 OpenAI 호환
임베딩 API가 필요합니다. sink는 검증된 값마다 인용문, 페이지와 함께 벡터 하나를 저장하므로 검색
결과가 출처를 제시할 수 있습니다. qaechi-stack의 PostgreSQL 이미지에는 pgvector가 들어 있습니다.

## 스택 실행

=== "Lite"

    ```bash
    git clone --branch 2026.12.15 https://github.com/qaechi/qaechi-stack && cd qaechi-stack
    cp .env.example .env        # QAECHI_INTERNAL_TOKEN, GRAFANA_ADMIN_PASSWORD
    docker compose --env-file versions.env --env-file .env -f stacks/lite/docker-compose.yml up -d --build --wait
    scripts/smoke.sh
    ```

    [바로 시작하기](start.md)에서 각 단계 설명과 첫 문서 파싱까지 안내합니다.

=== "Scale"

    ```bash
    git clone --branch 2026.12.15 https://github.com/qaechi/qaechi-stack && cd qaechi-stack
    cp .env.example .env        # 비밀번호와 내부 토큰 설정
    docker compose --env-file versions.env --env-file .env -f stacks/scale/docker-compose.yml up -d --build --wait
    scripts/smoke.sh scale
    ```

    추가 구성은 `.env`의 `COMPOSE_PROFILES`로 활성화합니다. `lake`는 SeaweedFS 객체 저장소를 추가하고 모든
    결과를 Parquet으로 저장하며, `vectors`는 pgvector에 근거 벡터를 저장합니다(임베딩 API 사전 설정 필요).
    `sample-site`는 웹 페이지 크롤링을 시험할 수 있도록 스택 네트워크 안에 작은 정적 사이트를 띄웁니다.
    batch coordinator는 Scale 스택에 포함되어 있습니다. 자세한 내용은 [Batch](stacks.md#batch)를 참고하시기 바랍니다.

    스캔한 PDF 쪽과 이미지를 읽으려면 `.env`에 `QAECHI_PARSER_IMAGE_VARIANT=ocr`을 설정하고 `--build`로 다시
    기동합니다. parser와 모든 worker에 Tesseract(한국어, 영어 데이터)가 들어갑니다(이미지 약 90 MB 증가).
    [스캔 문서](how-it-works.md#ocr)를 참고하시기 바랍니다.

### 무료 로컬 모델 (Ollama) { #ollama }

Lite와 Scale 모두 스택 안에서 모델을 함께 기동할 수 있습니다. 문서가 사내망 밖으로 나가지 않고, 토큰
비용도 없습니다. `.env`에 추가합니다.

```bash
COMPOSE_PROFILES=ollama          # 다른 profile과 함께: COMPOSE_PROFILES=lake,ollama
QAECHI_LLM_PROVIDER=ollama
QAECHI_LLM_MODEL=qwen3.8:27b     # GPU 메모리에 맞춰 선택, 모델 선정 참고
```

앞의 두 줄은 함께 넣어야 합니다. profile은 Ollama를 기동하고, `QAECHI_LLM_PROVIDER`는 파서(Scale에서는 모든
worker도)가 그 Ollama를 쓰게 합니다. 최초 기동 때 파서보다 먼저 모델을 `ollama-models` 볼륨에 받고
(`qwen3.8:27b`는 약 18GB), 이후 기동에서는 받아 둔 모델을 그대로 씁니다.

| 환경 | 설정 |
|---|---|
| NVIDIA GPU | 스택 파일 뒤에 `-f stacks/ollama-gpu.yml`을 붙입니다. 호스트에 NVIDIA Container Toolkit이 필요합니다 |
| CPU만 | 추가 설정은 없습니다. `gemma4:e4b` 같은 작은 모델만 현실적입니다 |
| Mac, 또는 호스트에 Ollama가 이미 있음 | Mac의 Docker Desktop은 컨테이너에 GPU를 넘기지 못합니다. 호스트에서 Ollama를 실행하고, profile은 끈 채 `QAECHI_OLLAMA_URL=http://host.docker.internal:11434`를 설정합니다 |

모델 연결은 `docker compose ... exec parser qaechi-parser doctor`로 점검합니다. `OLLAMA_NUM_PARALLEL`
(기본 `1`)은 Ollama 서버가 동시에 처리하는 요청 수이며, 모든 파서 프로세스와 worker가 나눠 씁니다.
메모리가 부족하면 `QAECHI_OLLAMA_MAX_CTX`를 낮춥니다. 대시보드의 **Model calls** 행에서 모델별 분당
토큰과 호출 시간을 확인할 수 있습니다. 모델 선택은 [모델 선정](models.md)을 참고합니다.

## 버전 { #versions }

qaechi-stack 릴리스 하나는 함께 검증을 마친 버전 조합입니다. 동일한 구성을 다시 기동하려면 해당 태그를
checkout하면 됩니다.

| qaechi-stack | qaechi-parser | qaechi-sink | qaechi-batch | qaechi-eval | qaechi-contracts | 스키마 | Java 모듈 | qaechi-outbox |
|---|---|---|---|---|---|---|---|---|
| [2026.12.15](https://github.com/qaechi/qaechi-stack/releases/tag/2026.12.15) | 2.16.6 | 1.7.0 | 0.6.1 | 0.1.0 | 1.4.0 | v1 | 1.3.0 | 1.0.2 |
| [2026.12.14](https://github.com/qaechi/qaechi-stack/releases/tag/2026.12.14) | 2.16.4 | 1.7.0 | 0.6.1 | – | 1.4.0 | v1 | 1.3.0 | 1.0.2 |
| [2026.12.13](https://github.com/qaechi/qaechi-stack/releases/tag/2026.12.13) | 2.16.3 | 1.7.0 | 0.6.1 | – | 1.4.0 | v1 | 1.3.0 | 1.0.2 |
| [2026.12.12](https://github.com/qaechi/qaechi-stack/releases/tag/2026.12.12) | 2.15.0 | 1.6.0 | 0.6.1 | – | 1.3.0 | v1 | 1.3.0 | 1.0.2 |
| [2026.12.11](https://github.com/qaechi/qaechi-stack/releases/tag/2026.12.11) | 2.15.0 | 1.6.0 | 0.6.1 | – | 1.3.0 | v1 | 1.2.0 | 1.0.2 |
| [2026.12.10](https://github.com/qaechi/qaechi-stack/releases/tag/2026.12.10) | 2.14.0 | 1.6.0 | 0.6.1 | – | 1.3.0 | v1 | 1.2.0 | 1.0.2 |
| [2026.12.9](https://github.com/qaechi/qaechi-stack/releases/tag/2026.12.9) | 2.14.0 | 1.6.0 | 0.6.1 | – | 1.3.0 | v1 | 1.2.0 | 1.0.2 |
| [2026.12.8](https://github.com/qaechi/qaechi-stack/releases/tag/2026.12.8) | 2.13.0 | 1.6.0 | 0.6.1 | – | 1.3.0 | v1 | 1.2.0 | 1.0.2 |
| [2026.12.7](https://github.com/qaechi/qaechi-stack/releases/tag/2026.12.7) | 2.12.1 | 1.6.0 | 0.6.1 | – | 1.3.0 | v1 | 1.2.0 | 1.0.2 |
| [2026.12.6](https://github.com/qaechi/qaechi-stack/releases/tag/2026.12.6) | 2.12.0 | 1.6.0 | 0.6.0 | – | 1.3.0 | v1 | 1.2.0 | 1.0.2 |
| [2026.12.5](https://github.com/qaechi/qaechi-stack/releases/tag/2026.12.5) | 2.11.1 | 1.6.0 | 0.5.0 | – | 1.3.0 | v1 | 1.2.0 | 1.0.2 |
| [2026.12.4](https://github.com/qaechi/qaechi-stack/releases/tag/2026.12.4) | 2.10.0 | 1.5.0 | 0.5.0 | – | 1.2.0 | v1 | 1.1.0 | 1.0.2 |
| [2026.12.3](https://github.com/qaechi/qaechi-stack/releases/tag/2026.12.3) | 2.9.0 | 1.5.0 | 0.4.0 | – | 1.2.0 | v1 | 1.1.0 | 1.0.2 |
| [2026.12.2](https://github.com/qaechi/qaechi-stack/releases/tag/2026.12.2) | 2.7.1 | 1.4.0 | 0.3.0 | – | 1.1.0 | v1 | 1.0.2 | 1.0.2 |
| [2026.12.1](https://github.com/qaechi/qaechi-stack/releases/tag/2026.12.1) | 2.6.2 | 1.3.0 | 0.2.0 | – | 1.1.0 | v1 | – | – |
| [2026.12.0](https://github.com/qaechi/qaechi-stack/releases/tag/2026.12.0) | 2.6.0 | 1.3.0 | 0.2.0 | – | 1.1.0 | v1 | – | – |

모듈은 qaechi-contracts의 메시지로만 통신하므로, 같은 스키마 버전 안에서는 릴리스가 달라도 함께
동작합니다. 새 qaechi-batch와 이전 parser를 함께 써도 동작하며, 결과의 실행 ID와 오류 코드 필드만
비어 있습니다. 패키지를 직접 설치할 때는 `qaechi-parser>=2.6,<3`처럼 버전 범위를 고정하시기 바랍니다.

Java 모듈(`io.github.qaechi`, BOM으로 한 버전)과 qaechi-outbox는 스택이 아니라 업무 앱에
포함됩니다. 해당 열은 그 스택 릴리스가 최신인 동안 나온 가장 새로운 버전이며, 1.x는 모두 스키마 v1을 따르므로 위의 모든
릴리스와 함께 동작합니다. 이 둘도 `qaechi-bom` 1.x, `qaechi-outbox>=1.0,<2`처럼 범위로 고정하시기
바랍니다.

어떤 언어에서든 작업을 발행하거나 결과를 읽을 때 쓰는 JSON Schema(v1):
[작업 요청](../schemas/v1/job-request.schema.json),
[작업 메시지](../schemas/v1/job-message.schema.json),
[결과 이벤트](../schemas/v1/result-event.schema.json),
[추출 결과](../schemas/v1/extraction.schema.json).

## 보안 점검

!!! warning "운영 전 필수 점검"

    - parser API를 인터넷에 노출하지 않습니다. 내부 토큰을 가진 호출자를 모두 신뢰하므로, 앞단에 자체 인증을 둡니다.
    - 비밀번호와 토큰은 이미지나 Git이 아닌 시크릿 관리 도구(Vault, AWS Secrets Manager 등)에 보관합니다.
    - qaechi-stack의 모든 이미지는 정확한 버전으로 고정되고 CI에서 스캔됩니다. 보안 업데이트가 담긴
      qaechi-stack 릴리스가 나오면 이미지를 재빌드합니다.
    - Supabase에서는 sink 테이블을 API로 노출하기 전에 Row Level Security(RLS)를 활성화합니다.
    - 문서에는 개인 정보가 있을 수 있습니다. 파서는 작업마다 임시 사본을 삭제하고, 로그에 문서 내용을 남기지
      않습니다.
    - 모델이 사내망 밖에 있으면 `QAECHI_MASK_FOR_MODEL=external`(parser의 `security` extra)을 설정해 주민등록번호
      같은 번호가 문서와 함께 나가지 않게 합니다. [외부에서 받은 문서](how-it-works.md#untrusted-documents)를 참고합니다.
