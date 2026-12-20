---
title: 바로 시작하기
og_title: qaechi 바로 시작하기 — 릴리스 태그와 .env로 Lite 스택 기동
description: 릴리스 태그 하나를 받아서 .env만 채우면 qaechi Lite 스택 전체가 기동됩니다. 사양 확인부터 저장소 복제, 기동, 첫 문서 파싱, 대시보드 접속까지 따라 하는 런북.
---

# 바로 시작하기

<p class="qaechi-motto">릴리스 태그 하나를 받아서 <code>.env</code>만 채우면, <mark>전체가 기동됩니다</mark>.</p>

```bash
git clone --branch 2026.12.13 https://github.com/qaechi/qaechi-stack && cd qaechi-stack
cp .env.example .env     # change-me 두 개만 변경
docker compose --env-file versions.env --env-file .env -f stacks/lite/docker-compose.yml up -d --build --wait
```

이것이 전부입니다. 아래에서 각 단계를 하나씩 설명하고, 첫 파싱 결과까지 함께 확인합니다.

**Lite**는 서버 한 대에 파서 서비스 하나와 대시보드만 올리는 가장 가벼운 구성입니다. qaechi 첫 도입,
PoC, 소규모 팀 운영에 적합합니다. 이 런북을 마치면 문서를 직접 파싱해 보고, 모든 값이 **원문 인용과
페이지**와 함께 반환되는 것을 확인할 수 있습니다.

| | 단계 |
|---|---|
| 0 | [사양 확인](#before) |
| 1 | [저장소 복제](#download) |
| 2 | [토큰/비밀번호 세팅](#configure) |
| 3 | [기동](#run) |
| 4 | [기동 확인 (스모크 테스트)](#check) |
| 5 | [첫 문서 파싱](#first-document) |
| 6 | [대시보드 접속](#dashboard) |

## 0. 사양 확인 { #before }

| 항목 | 요구 사양 |
|---|---|
| OS | Linux(x86_64, arm64), macOS, 또는 WSL2 환경의 Windows |
| Docker | Docker Engine 27 이상, Compose v2 (`docker compose version` 실행 가능) |
| 도구 | `git`, `curl`, `python3` (스모크 테스트 스크립트에서 사용) |
| 서버 | 2 vCPU, 메모리 4GB, 여유 디스크 20GB (권장 4 vCPU, 8GB) |

### Docker가 설치되어 있지 않은 경우 { #install-docker }

먼저 설치 여부를 확인합니다.

```bash
docker --version && docker compose version
```

두 명령 모두 버전이 출력되면 1단계로 넘어가시면 됩니다. `command not found`가 나오면 아래 탭에서 OS를 선택해 설치합니다.

=== "Linux"

    Docker 공식 설치 스크립트로 Docker Engine과 Compose v2가 함께 설치됩니다.

    ```bash
    curl -fsSL https://get.docker.com | sudo sh
    sudo usermod -aG docker $USER     # sudo 없이 docker 명령 사용
    newgrp docker                     # 또는 로그아웃 후 재로그인
    sudo apt-get install -y git curl python3     # Rocky Linux: sudo dnf install -y git curl python3
    ```

    운영 서버에서는 배포판별 패키지 저장소를 통한 설치를 권장합니다: [Docker Engine 설치 안내](https://docs.docker.com/engine/install/).

=== "macOS"

    [Docker Desktop](https://docs.docker.com/desktop/)을 설치하고(Compose v2 포함), 메뉴 막대에 Docker 아이콘이 보이도록 한 번 실행해 둡니다. Homebrew를 쓰는 경우:

    ```bash
    brew install --cask docker
    xcode-select --install            # git, python3가 없는 경우
    ```

=== "Windows"

    PowerShell을 관리자 권한으로 열어 WSL2(기본 Ubuntu)를 설치하고 PC를 재시작합니다.

    ```powershell
    wsl --install
    ```

    이어서 [Docker Desktop](https://docs.docker.com/desktop/)을 설치하고 **Settings → Resources → WSL integration**에서 Ubuntu를 활성화합니다. 이후 이 페이지의 모든 명령은 Ubuntu(WSL) 터미널에서 실행하시면 됩니다. 저장소도 Windows 폴더가 아닌 WSL 내부에 복제해야 스크립트의 줄바꿈(LF)이 유지됩니다. Ubuntu에서:

    ```bash
    sudo apt-get install -y git curl python3
    ```

!!! note "Docker Desktop 라이선스"
    Docker Desktop은 일정 규모 이상의 기업(직원 250명 이상 또는 연 매출 1,000만 달러 초과)이 업무용으로 쓰면 유료 구독이 필요합니다. Linux의 Docker Engine은 무료입니다.

## 1. 저장소 복제 { #download }

```bash
git clone --branch 2026.12.13 https://github.com/qaechi/qaechi-stack
cd qaechi-stack
```

`2026.12.13`은 릴리스 태그로, 함께 검증을 마친 버전 조합 하나를 가리킵니다. 태그로 복제하면 검증된
구성을 그대로 사용하게 됩니다.

## 2. 토큰/비밀번호 세팅 { #configure }

```bash
cp .env.example .env
```

`.env`를 열어 상단의 `change-me` 두 개만 변경하시면 됩니다.

| 환경 변수 | 설명 |
|---|---|
| `QAECHI_INTERNAL_TOKEN` | 애플리케이션이 요청마다 `X-Internal-Token` 헤더로 보내는 인증 토큰입니다. 충분히 길고 무작위한 값을 권장합니다(예: `openssl rand -hex 24`의 출력) |
| `GRAFANA_ADMIN_PASSWORD` | 대시보드 관리자 비밀번호입니다 (계정 `admin`) |

나머지 항목은 기본값 그대로 두셔도 됩니다. 이 단계까지는 모델 API 키가 필요 없습니다.

## 3. 기동 { #run }

```bash
docker compose --env-file versions.env --env-file .env -f stacks/lite/docker-compose.yml up -d --build --wait
```

최초 기동 시에는 이미지 빌드가 함께 진행됩니다. 명령이 정상 종료되고 모든 컨테이너가 `Healthy` 또는
`Started` 상태이면 기동이 완료된 것입니다.

## 4. 기동 확인 (스모크 테스트) { #check }

```bash
scripts/smoke.sh
```

샘플 문서 5건을 파싱한 뒤 지표, trace, 대시보드까지 한 번에 점검합니다. 마지막에 아래 메시지가 출력되면
정상입니다.

```text
== smoke OK
```

## 5. 첫 문서 파싱 { #first-document }

스택은 `qaechi-stack`의 `documents/` 디렉터리에서 파일을 읽습니다. 샘플 장부(`ledger.csv`)가 이미
들어 있으므로 바로 파싱 작업을 요청합니다.

```bash
TOKEN=$(grep '^QAECHI_INTERNAL_TOKEN=' .env | cut -d= -f2)
API=http://127.0.0.1:3100

JOB=$(curl -s -X POST $API/jobs -H "X-Internal-Token: $TOKEN" -H "Content-Type: application/json" \
  -d '{"documentId":"first","source":"ledger.csv","docType":"ledger","lines":true}' \
  | python3 -c 'import sys,json;print(json.load(sys.stdin)["jobId"])')

RESULT=$(curl -s $API/jobs/$JOB -H "X-Internal-Token: $TOKEN" \
  | python3 -c 'import sys,json;print(json.load(sys.stdin)["resultId"])')

curl -s $API/results/$RESULT -H "X-Internal-Token: $TOKEN" | python3 -m json.tool
```

응답 예시(일부)입니다.

```json
{
  "route": "parser",
  "lines": [
    {
      "label": "Design work",
      "amount": {
        "value": 1200000,
        "provenance": { "page": 1, "quote": "Design work | 1 | 1,200,000" }
      }
    }
  ],
  "total": {
    "value": 1225000,
    "provenance": { "page": 1, "quote": "Total |  | 1225000" }
  },
  "groundedness": "yes",
  "stub": false
}
```

모든 값에 **영수증(근거)**이 붙어 있습니다. `quote`는 값을 읽어 온 원문 그대로이고, `page`는 그 원문의
위치입니다. `groundedness: yes`는 근거를 원문과 대조해 검증을 마쳤다는 뜻입니다.

!!! note "내 문서로 테스트"
    파일을 `documents/`에 넣고 파일명을 `source`로 지정하시면 됩니다. 샘플과 같은 엑셀, CSV 장부는
    모델 없이 파싱합니다. 계약서, 청구서, 발표 자료 등 PDF는 모델이 읽습니다.
    [무료 로컬 모델](#local-model)을 설정하거나 `.env`에 키를 추가하고(`OPENAI_API_KEY`, 또는 OpenAI 호환 서비스. [모델 선정](models.md) 참고)
    3단계 기동 명령을 다시 실행한 뒤, 추출할 필드를 지정합니다.

    ```json
    {"documentId":"c-1","source":"contract.pdf","docType":"contract",
     "fields":[{"name":"party","kind":"text"},{"name":"fee","kind":"integer"}]}
    ```

    모델이 없으면 결과가 `"stub": true`와 빈 값으로 반환됩니다. 추정한 값으로 채우지 않습니다.

## 6. 대시보드 접속 { #dashboard }

<http://127.0.0.1:3000>에 접속해 `admin`과 2단계에서 설정한 비밀번호로 로그인합니다. **Qaechi: parser
overview** 대시보드가 첫 화면으로 열립니다. 우선 아래 세 지표를 확인하시면 됩니다.

| 패널 | 확인할 내용 |
|---|---|
| Jobs in range, Success rate | 처리 건수와 성공률 |
| Job p95 | 문서 1건당 처리 시간 (p95) |
| Values with verified evidence | 원문에서 인용이 확인된 값의 비율 |

## 무료 로컬 모델로 시작 { #local-model }

Ollama로 공개 모델을 로컬에서 돌리면 계약서, 청구서, 발표 자료를 토큰 비용 없이 읽고, 문서는 서버 밖으로
나가지 않습니다. 내 문서에서 값을 놓치면 유료 모델로 올립니다([모델 선정 4단계](models.md#step-4)).

=== "이 PC의 Ollama"

    Mac, Windows PC, 또는 Ollama가 이미 설치된 서버에 맞습니다. [ollama.com/download](https://ollama.com/download)에서
    Ollama를 설치하고 모델을 받습니다.

    ```bash
    ollama pull qwen3.8:27b      # 약 18GB, GPU(또는 통합) 메모리 24GB 기준
    ```

    `.env`에 추가합니다.

    ```bash
    QAECHI_LLM_PROVIDER=ollama
    QAECHI_OLLAMA_URL=http://host.docker.internal:11434
    ```

    Linux에서는 컨테이너가 접속할 수 있도록 Ollama를 `OLLAMA_HOST=0.0.0.0:11434`로 실행하고, 11434 포트는
    방화벽으로 외부에서 막습니다.

=== "스택 안의 Ollama"

    Linux 서버에 맞습니다. 스택이 Ollama 컨테이너를 함께 기동하고, 최초 기동 때 모델을 받습니다
    (`qwen3.8:27b`는 약 18GB). `.env`에 추가합니다.

    ```bash
    COMPOSE_PROFILES=ollama
    QAECHI_LLM_PROVIDER=ollama
    QAECHI_LLM_MODEL=qwen3.8:27b
    ```

    NVIDIA GPU가 있으면(NVIDIA Container Toolkit 필요) 3단계 기동 명령의 스택 파일 뒤에
    `-f stacks/ollama-gpu.yml`을 붙입니다. GPU 없이 CPU만 쓰면 `gemma4:e4b` 같은 작은 모델만 현실적입니다.

3단계 기동 명령을 다시 실행한 뒤, 첫 문서를 보내기 전에 모델 연결을 점검합니다.

```bash
docker compose --env-file versions.env --env-file .env -f stacks/lite/docker-compose.yml exec parser qaechi-parser doctor
```

첫 줄이 아래처럼 `ok`이면 준비가 끝난 것입니다.

```text
LLM        ok    ollama  qwen3.8:27b  256K context, thinking off
```

`doctor`는 프롬프트를 보내지 않고 서버와 모델만 확인하며, 문제가 있으면 고칠 내용을 알려 줍니다. 이후 위의
*내 문서로 테스트*처럼 계약서를 보내면 됩니다. GPU 메모리, Mac, CPU별 모델 선택은
[모델 선정](models.md#step-2)에 정리되어 있습니다.

## 애플리케이션 연동

애플리케이션에서는 HTTP 호출만 하면 됩니다. `POST /jobs`로 작업을 요청하고, 5단계처럼 결과를 조회합니다.
Python, Node.js, TypeScript, Java 예제는 [qaechi-examples](https://github.com/qaechi/qaechi-examples/blob/main/README.ko.md)에,
요청 및 응답 형식은 [API 문서](https://qaechi.github.io/qaechi-parser/latest/api/)에 정리되어 있습니다.

=== "curl"

    ```bash
    JOB=$(curl -s -X POST http://127.0.0.1:3100/jobs -H "X-Internal-Token: $TOKEN" \
      -H "Content-Type: application/json" \
      -d '{"documentId":"first","source":"ledger.csv","docType":"ledger","lines":true}' \
      | python3 -c 'import sys,json;print(json.load(sys.stdin)["jobId"])')
    curl -s http://127.0.0.1:3100/jobs/$JOB -H "X-Internal-Token: $TOKEN"        # status, resultId
    curl -s http://127.0.0.1:3100/results/<resultId> -H "X-Internal-Token: $TOKEN"
    ```

=== "Python"

    ```python
    import os, time, requests

    API = "http://127.0.0.1:3100"
    H = {"X-Internal-Token": os.environ["QAECHI_INTERNAL_TOKEN"]}

    job = requests.post(f"{API}/jobs", headers=H, json={
        "documentId": "first", "source": "ledger.csv", "docType": "ledger", "lines": True}).json()
    while job["status"] not in ("succeeded", "failed"):
        time.sleep(1)
        job = requests.get(f"{API}/jobs/{job['jobId']}", headers=H).json()

    result = requests.get(f"{API}/results/{job['resultId']}", headers=H).json()
    print(result["total"])   # value, quote, page
    ```

=== "Node.js"

    ```js
    // Node.js 18+ (built-in fetch), as an ES module
    const API = "http://127.0.0.1:3100";
    const headers = { "X-Internal-Token": process.env.QAECHI_INTERNAL_TOKEN, "Content-Type": "application/json" };
    const call = async (path, init) => (await fetch(API + path, { headers, ...init })).json();

    let job = await call("/jobs", { method: "POST", body: JSON.stringify(
      { documentId: "first", source: "ledger.csv", docType: "ledger", lines: true }) });
    while (!["succeeded", "failed"].includes(job.status)) {
      await new Promise((r) => setTimeout(r, 1000));
      job = await call(`/jobs/${job.jobId}`);
    }
    const result = await call(`/results/${job.resultId}`);
    console.log(result.total);   // value, quote, page
    ```

=== "Java"

    ```java
    // Java 17+ (java.net.http). Full Spring Boot client: qaechi-examples/parser/java-spring-boot
    var http = HttpClient.newHttpClient();
    var token = System.getenv("QAECHI_INTERNAL_TOKEN");
    var req = HttpRequest.newBuilder(URI.create("http://127.0.0.1:3100/jobs"))
        .header("X-Internal-Token", token)
        .header("Content-Type", "application/json")
        .POST(HttpRequest.BodyPublishers.ofString(
            "{\"documentId\":\"first\",\"source\":\"ledger.csv\",\"docType\":\"ledger\",\"lines\":true}"))
        .build();
    var job = http.send(req, HttpResponse.BodyHandlers.ofString()).body();
    // Read jobId with your JSON library, poll GET /jobs/{jobId} until "succeeded",
    // then GET /results/{resultId} with the same header.
    ```

??? info "서버에 배포할 때"
    파서(3100)와 Grafana(3000)는 의도적으로 `127.0.0.1`에만 바인딩되어 있습니다. API는 토큰만 일치하면
    모든 호출을 신뢰하므로 인터넷에 직접 노출하면 안 됩니다. 로컬 PC에서는 SSH 터널로 접속합니다.

    ```bash
    ssh -L 3000:127.0.0.1:3000 -L 3100:127.0.0.1:3100 you@your-server
    ```

    Lite는 결과를 메모리에만 보관합니다. 보존이 필요한 결과는 애플리케이션 쪽에 저장하시기 바랍니다.

## 운영 명령어

모든 명령은 `qaechi-stack` 디렉터리에서 실행합니다. 명령이 길어 먼저 별칭을 지정해 두면 편리합니다.

```bash
LITE="docker compose --env-file versions.env --env-file .env -f stacks/lite/docker-compose.yml"
```

| 작업 | 명령 |
|---|---|
| 중지 | `$LITE stop` |
| 재기동 | `$LITE up -d --wait` |
| 파서 로그 확인 | `$LITE logs -f parser` |
| 새 릴리스로 업그레이드 | `git fetch --tags && git checkout <새 태그>` 후 `$LITE up -d --build --wait` |
| 데이터 포함 전체 삭제 | `$LITE down -v` |

## 트러블슈팅

| 증상 | 조치 |
|---|---|
| `/var/run/docker.sock`의 `permission denied` | 사용자가 아직 `docker` 그룹에 없습니다. `sudo usermod -aG docker $USER` 실행 후 재로그인합니다 |
| `Cannot connect to the Docker daemon` | Docker가 실행 중이 아닙니다. Docker Desktop을 실행하거나(macOS, Windows) `sudo systemctl start docker`를 실행합니다(Linux) |
| `port is already allocated` | 3000 또는 3100 포트가 이미 사용 중입니다. 해당 프로세스를 종료하거나 `stacks/lite/docker-compose.yml`의 호스트 포트(왼쪽)를 변경합니다 |
| `401 unauthorized` | 전송한 토큰이 `.env` 값과 다릅니다. 5단계의 `TOKEN=` 줄로 다시 읽어 옵니다 |
| 작업이 `failed`, `source_not_found` | 파일이 `documents/`에 없거나 `source`의 파일명이 다릅니다 |
| `"stub": true` | 해당 문서 유형을 읽을 모델이 설정되지 않았습니다. [무료 로컬 모델로 시작](#local-model) 또는 위의 *내 문서로 테스트*를 참고합니다 |
| Windows에서 `bad interpreter` 또는 `\r` 오류 | 스크립트가 CRLF 줄바꿈으로 복제되었습니다. WSL 내부에서 다시 복제합니다 |

해결되지 않으면 [GitHub Discussions](https://github.com/qaechi/qaechi-parser/discussions)에 문의해 주시기 바랍니다.

## 상위 스택으로 확장

여러 시스템에서 문서가 상시 유입되거나, 문서 보관소 전체를 적재해야 하거나, 결과를 운영 DB에 자동으로
적재해야 할 때는 더 큰 스택으로 확장할 수 있습니다. API가 같으므로 애플리케이션 코드는 변경하지 않아도
됩니다.

<div class="qaechi-actions" markdown style="justify-content:flex-start">
[스택 비교](stacks.md){ .md-button }
[도입 문의](enterprise.md){ .md-button }
</div>
