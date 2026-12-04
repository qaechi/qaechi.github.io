---
title: 설치 및 서버 구성
og_title: qaechi 설치 및 서버 구성 — 모듈 배치, 권장 사양, 지원 데이터베이스
description: qaechi를 위한 서버 준비, 모듈별 실행 위치, 스택별 최소 사양과 권장 사양, 지원하는 데이터베이스.
---

# 설치 및 서버 구성

## 서버 준비

| | 요구 사항 |
|---|---|
| **OS** | 64비트 Linux, x86_64 또는 arm64: Ubuntu 24.04 LTS, Debian 13, RHEL이나 Rocky 9 등. 개발용으로 macOS, Windows(WSL 2) |
| **컨테이너** | 서버 1대는 Docker Engine 27+와 Compose v2, 클러스터는 Kubernetes 1.30+ |
| **Python** | 3.11에서 3.13. 이미지 대신 패키지를 직접 설치할 때만 |
| **외부 통신** | 빌드할 때 PyPI와 Docker Hub, LLM을 쓰면 LLM 엔드포인트. 그 외에는 없음 |
| **저장 장치** | SSD. Kafka와 DB는 영구 볼륨 필요 |
| **시간** | 모든 서버에 NTP(trace와 Kafka 타임스탬프) |

포트는 따로 열지 않는 한 모두 내부망에만 둡니다.

| 포트 | 서비스 | 열어 줄 대상 |
|---|---|---|
| 3100 | parser API | 업무 애플리케이션만(loopback 또는 사설망). 인터넷에는 절대 열지 않음 |
| 3000 | Grafana | 운영자 |
| 9092 | Kafka | 내부만 |
| 5432, 3306, 27017 | PostgreSQL, MySQL, MongoDB | 내부만 |
| 6379 | Redis | 내부만 |
| 4318, 8428, 3200 | OTLP, VictoriaMetrics, Tempo | 내부만 |

## 모듈별 실행 위치

| 모듈 | 종류 | 설치 | 일반적인 위치 |
|---|---|---|---|
| qaechi-parser(라이브러리) | 라이브러리 | `pip install qaechi-parser` | Python 애플리케이션 안 |
| parser API | 서버 | qaechi-stack 이미지, 또는 `pip install "qaechi-parser[server,...]"` | 앱 네트워크, 게이트웨이 뒤 |
| parser worker | 서버 | 같은 이미지, 명령 `qaechi-parser worker` | CPU 노드. 복제본으로 확장 |
| qaechi-sink | 서버 | qaechi-stack 이미지, 또는 `pip install "qaechi-sink[kafka,...]"` | 운영 DB 근처 |
| Kafka | 인프라 | Apache Kafka 4.4(KRaft) 또는 Amazon MSK 같은 관리형 서비스 | 사설 서브넷 |
| 원본 문서 | 인프라 | 폴더, HTTP 객체 저장소, 또는 `qaechi-parser[s3]`로 AWS S3와 S3 호환 저장소(MinIO, Cloudflare R2) | API와 모든 worker가 읽을 수 있는 곳 |
| 작업 저장소 | 인프라 | PostgreSQL, MySQL, MongoDB. 직접 운영 또는 관리형 | 사설 서브넷 |
| 결과 캐시와 호출 한도 | 인프라 | Redis 7+ 또는 호환 서버(Valkey, Amazon ElastiCache). API와 모든 worker가 공유 | 사설 서브넷 |
| 관측성 | 인프라 | VictoriaMetrics, Tempo, Grafana(qaechi-stack 포함) 또는 기존 OTLP 백엔드 | 운영 네트워크 |

## 서버 사양

출발점입니다. 아주 큰 PDF는 worker당 메모리가 더 필요합니다. 실제 문서로 qaechi-stack의
`scripts/loadtest.py`를 돌려 확인하세요.

### 스택별

| 스택 | 최소 | 권장 | 비고 |
|---|---|---|---|
| Library | 1 vCPU, 1 GB RAM | 2 vCPU, 2 GB | 업무 애플리케이션의 자원 안에서 |
| Lite(서버 1대) | 2 vCPU, 4 GB RAM, SSD 20 GB | 4 vCPU, 8 GB, 50 GB | 파서, VictoriaMetrics, Tempo, Grafana |
| Scale(서버 1대) | 4 vCPU, 8 GB RAM, SSD 50 GB | 8 vCPU, 16 GB, 100 GB | Compose 하나로 전부. PoC와 중간 규모 |
| Scale(운영) | 아래 표 | | 여러 서버나 클러스터로 분리 |

### 구성 요소별, 운영 환경 { #by-component-production }

| 구성 요소 | 인스턴스당 | 개수 |
|---|---|---|
| parser API | 1 vCPU, 1 GB | 2개 이상, 로드밸런서 뒤 |
| worker 프로세스 | 1 vCPU, 1에서 2 GB | 필요한 만큼, 작업 토픽 파티션 수까지 |
| qaechi-sink | 0.5 vCPU, 512 MB | 1에서 2 |
| Kafka 브로커 | 2 vCPU, 8 GB, SSD 100 GB | 3(또는 관리형 서비스) |
| 데이터베이스 | 2 vCPU, 8 GB, SSD 50 GB | 주 1개와 대기 1개(또는 관리형 서비스) |
| Redis | 1 vCPU, 2 GB | 1(또는 관리형 서비스) |
| 관측성 | 2 vCPU, 4 GB, SSD 50 GB | 1 |

## 데이터베이스

URL 스킴으로 고릅니다. 같은 DB를 parser의 작업 저장소(`QAECHI_DATABASE_URL`)와 sink의 적재
대상(`QAECHI_SINK_TARGET`)에 모두 쓸 수 있습니다.

| 데이터베이스 | URL | 작업 저장소 | sink 대상 |
|---|---|---|---|
| PostgreSQL 14+, Amazon RDS, Aurora PostgreSQL, Neon, Cloud SQL | `postgresql://user:pass@host:5432/db` | 지원 | 지원 |
| Supabase | 대시보드의 연결 문자열에 `?sslmode=require`(직접 연결, pooler 모두) | 지원 | 지원 |
| MySQL 8.4+, MariaDB 11+, Aurora MySQL | `mysql://user:pass@host:3306/db`(관리형은 `?ssl=true`) | 지원 | 지원 |
| MongoDB 7+, MongoDB Atlas, Amazon DocumentDB | `mongodb://...` 또는 `mongodb+srv://...` | 지원 | 지원 |
| HTTPS로 받는 업무 애플리케이션 | `https://my-app/hooks/qaechi`(HMAC 서명) | | 지원 |
| 그 밖의 DB | 작은 `Store` 또는 `Target` 인터페이스 구현 | 플러그인 | 플러그인 |

## 스택 실행

```bash
git clone https://github.com/qaechi/qaechi-stack && cd qaechi-stack
cp .env.example .env        # 비밀번호와 내부 토큰 설정
docker compose --env-file versions.env --env-file .env -f stacks/scale/docker-compose.yml up -d --build --wait
scripts/smoke.sh scale
```

## 보안 점검

- parser API를 인터넷에 열지 마세요. 내부 토큰을 가진 호출자를 믿으므로, 앞에 자체 인증을 두세요.
- 비밀번호와 토큰은 이미지나 Git이 아니라 비밀 관리 도구에 두세요.
- qaechi-stack의 모든 이미지는 정확한 버전으로 고정되고 CI에서 스캔됩니다. 보안 업데이트가 담긴
  qaechi-stack 릴리스가 나오면 다시 빌드하세요.
- Supabase에서는 sink 테이블을 API로 노출하기 전에 Row Level Security를 켜세요.
- 문서에는 개인 정보가 있을 수 있습니다. 파서는 작업마다 임시 사본을 지우고, 로그에 문서 내용을 남기지
  않습니다.

