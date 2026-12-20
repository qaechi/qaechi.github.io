---
title: 快速开始
og_title: qaechi 快速开始 — 一个发布标签加 .env 启动 Lite 技术栈
description: 取一个发布标签，填好 .env，qaechi Lite 技术栈就启动了。从下载到第一个带引用和页码的结果，再到展示依据质量的仪表盘，共 7 步。
---

# 快速开始

<p class="qaechi-motto">取一个发布标签，填好 <code>.env</code>，<mark>整个技术栈就启动了</mark>。</p>

```bash
git clone --branch 2026.12.13 https://github.com/qaechi/qaechi-stack && cd qaechi-stack
cp .env.example .env     # 只需替换两个 change-me
docker compose --env-file versions.env --env-file .env -f stacks/lite/docker-compose.yml up -d --build --wait
```

这就是全部。下面的步骤逐行说明，并带你看到第一个结果。

**Lite** 技术栈是在一台机器上运行的一个解析服务和一个仪表盘，适合试用 qaechi、做 PoC 或小团队使用，
每天可处理数千份文档。按本页操作，你会读取第一份文档，并看到每个值都带着**读取它的原文引用和页码**返回。

| | 步骤 |
|---|---|
| 0 | [检查机器](#before) |
| 1 | [下载](#download) |
| 2 | [设置两个密码](#configure) |
| 3 | [启动](#run) |
| 4 | [确认运行正常](#check) |
| 5 | [读取第一份文档](#first-document) |
| 6 | [打开仪表盘](#dashboard) |

## 0. 检查机器 { #before }

| | 需要 |
|---|---|
| 操作系统 | Linux（x86_64、arm64）、macOS，或使用 WSL2 的 Windows |
| Docker | Docker Engine 27 或更高版本，以及 Compose v2（`docker compose version` 能运行） |
| 工具 | `git`、`curl` 和 `python3`（用于检查脚本） |
| 配置 | 2 vCPU、4 GB 内存、20 GB 可用磁盘（4 vCPU、8 GB 更宽裕） |

### 尚未安装 Docker 时 { #install-docker }

先确认是否已经安装：

```bash
docker --version && docker compose version
```

两条命令都输出版本号，就可以进入第 1 步。如果出现 `command not found`，请在下面的标签页中选择操作系统并安装。

=== "Linux"

    使用 Docker 官方安装脚本，会一并安装 Docker Engine 和 Compose v2。

    ```bash
    curl -fsSL https://get.docker.com | sudo sh
    sudo usermod -aG docker $USER     # 不用 sudo 即可运行 docker
    newgrp docker                     # 或注销后重新登录
    sudo apt-get install -y git curl python3     # Rocky Linux：sudo dnf install -y git curl python3
    ```

    生产服务器建议改用发行版的软件包仓库安装：[安装 Docker Engine](https://docs.docker.com/engine/install/)。

=== "macOS"

    安装 [Docker Desktop](https://docs.docker.com/desktop/)（已包含 Compose v2），并启动一次，让菜单栏出现 Docker 图标。使用 Homebrew 时：

    ```bash
    brew install --cask docker
    xcode-select --install            # 缺少 git、python3 时
    ```

=== "Windows"

    以管理员身份打开 PowerShell，安装 WSL2（默认 Ubuntu）并重启电脑：

    ```powershell
    wsl --install
    ```

    接着安装 [Docker Desktop](https://docs.docker.com/desktop/)，在 **Settings → Resources → WSL integration** 中启用 Ubuntu。之后本页的所有命令都在 Ubuntu（WSL）终端中运行。仓库也要克隆到 WSL 内而不是 Windows 文件夹，这样脚本才能保持 Linux 换行符。在 Ubuntu 中：

    ```bash
    sudo apt-get install -y git curl python3
    ```

!!! note "Docker Desktop 许可"
    达到一定规模的企业（员工 250 人以上或年收入超过 1000 万美元）在工作中使用 Docker Desktop 需要付费订阅。Linux 上的 Docker Engine 是免费的。

## 1. 下载 { #download }

```bash
git clone --branch 2026.12.13 https://github.com/qaechi/qaechi-stack
cd qaechi-stack
```

`2026.12.13` 是一个发布版本，即一组经过共同测试的版本组合。使用标签获取，就能得到与测试时完全相同的内容。

## 2. 设置两个密码 { #configure }

```bash
cp .env.example .env
```

用任意编辑器打开 `.env`，替换开头的两个 `change-me`：

| 设置 | 含义 |
|---|---|
| `QAECHI_INTERNAL_TOKEN` | 应用每次请求时发送的密钥。请设为足够长的随机值，例如 `openssl rand -hex 24` 的输出 |
| `GRAFANA_ADMIN_PASSWORD` | 仪表盘的密码（用户 `admin`） |

其他保持不变即可。本页不需要模型 API 密钥。

## 3. 启动 { #run }

```bash
docker compose --env-file versions.env --env-file .env -f stacks/lite/docker-compose.yml up -d --build --wait
```

第一次启动会构建镜像，需要稍等片刻。命令返回、所有容器显示为 `Healthy` 或 `Started` 即完成。

## 4. 确认运行正常 { #check }

```bash
scripts/smoke.sh
```

脚本会读取示例文档五次，并检查指标、链路追踪和仪表盘。最后出现下面这行即为成功：

```text
== smoke OK
```

## 5. 读取第一份文档 { #first-document }

技术栈从 `qaechi-stack` 的 `documents/` 文件夹读取文件，里面已经有一份示例账本。把它作为作业发送，再读取结果：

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

返回结果的一部分：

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

每个值都附有**凭据（依据）**：`quote` 是读取该值的原文，`page` 是它所在的位置。`groundedness: yes`
表示依据已与文档核对。

!!! note "用自己的文档试试"
    把文件复制到 `documents/`，并把文件名作为 `source` 发送。像示例这样的 Excel、CSV 账本无需模型即可读取。
    合同、发票、演示文稿等 PDF 由模型读取：设置[免费本地模型](#local-model)，或在 `.env` 中加入密钥（`OPENAI_API_KEY`，或任何 OpenAI 兼容服务，
    参见[模型选型](models.md)），再次运行第 3 步的命令，然后指定需要的字段：

    ```json
    {"documentId":"c-1","source":"contract.pdf","docType":"contract",
     "fields":[{"name":"party","kind":"text"},{"name":"fee","kind":"integer"}]}
    ```

    没有模型时，结果以 `"stub": true` 和空值返回，绝不会填入猜测的值。

## 6. 打开仪表盘 { #dashboard }

打开 <http://127.0.0.1:3000>，用 `admin` 和第 2 步的密码登录。首先打开的是 **Qaechi: parser overview**
仪表盘。值得关注的三个数字：

| 面板 | 说明 |
|---|---|
| Jobs in range、Success rate | 读取了多少，其中成功了多少 |
| Job p95 | 一份文档需要多长时间 |
| Values with verified evidence | 带有在文档中确实找到的引用的值所占比例 |

## 用免费本地模型开始 { #local-model }

用 Ollama 在本地运行开放模型，读取合同、发票、演示文稿没有 token 费用，文档也不会离开你的机器。如果在
你的文档上漏掉了值，再换成付费模型（[模型选型第 4 步](models.md#step-4)）。

=== "本机上的 Ollama"

    适用于 Mac、Windows 电脑，或已经装好 Ollama 的服务器。从 [ollama.com/download](https://ollama.com/download)
    安装 Ollama，然后下载模型：

    ```bash
    ollama pull qwen3.8:27b      # 约 18 GB，适合 24 GB GPU（或统一）内存
    ```

    在 `.env` 中加入：

    ```bash
    QAECHI_LLM_PROVIDER=ollama
    QAECHI_OLLAMA_URL=http://host.docker.internal:11434
    ```

    在 Linux 上，请用 `OLLAMA_HOST=0.0.0.0:11434` 启动 Ollama，让容器能够连接，并用防火墙阻止外部访问
    11434 端口。

=== "技术栈内的 Ollama"

    适用于 Linux 服务器。技术栈会一起启动 Ollama 容器，并在首次启动时下载模型（`qwen3.8:27b` 约 18 GB）。
    在 `.env` 中加入：

    ```bash
    COMPOSE_PROFILES=ollama
    QAECHI_LLM_PROVIDER=ollama
    QAECHI_LLM_MODEL=qwen3.8:27b
    ```

    有 NVIDIA GPU 时（需要 NVIDIA Container Toolkit），在第 3 步启动命令的技术栈文件后加上
    `-f stacks/ollama-gpu.yml`。只用 CPU 时，适合 `gemma4:e4b` 这样的小模型。

再次运行第 3 步的启动命令，在发送第一份文档前检查模型：

```bash
docker compose --env-file versions.env --env-file .env -f stacks/lite/docker-compose.yml exec parser qaechi-parser doctor
```

第一行像下面这样显示 `ok` 即可：

```text
LLM        ok    ollama  qwen3.8:27b  256K context, thinking off
```

`doctor` 不发送提示词，只检查服务器和模型，有问题时会给出修复方法。之后像上面“用自己的文档试试”那样发送
合同即可。按 GPU 内存、Mac、CPU 选择模型，参见[模型选型](models.md#step-2)。

## 在应用中使用

应用只需要 HTTP：发送 `POST /jobs`，再像第 5 步那样读取结果。Python、Node.js、TypeScript 和 Java 的示例在
[qaechi-examples](https://github.com/qaechi/qaechi-examples)，请求和结果的格式见
[API 参考](https://qaechi.github.io/qaechi-parser/latest/api/)。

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

??? info "在服务器上运行"
    解析服务（3100）和 Grafana（3000）有意只监听 `127.0.0.1`：API 信任所有持有令牌的调用方，不能暴露在
    互联网上。从笔记本电脑通过 SSH 访问：

    ```bash
    ssh -L 3000:127.0.0.1:3000 -L 3100:127.0.0.1:3100 you@your-server
    ```

    Lite 把结果保存在内存中，需要的结果请保存到你的应用里。

## 常用命令

都在 `qaechi-stack` 文件夹中运行。为了让命令更短，先设置：

```bash
LITE="docker compose --env-file versions.env --env-file .env -f stacks/lite/docker-compose.yml"
```

| 要做的事 | 命令 |
|---|---|
| 停止 | `$LITE stop` |
| 重新启动 | `$LITE up -d --wait` |
| 查看解析服务日志 | `$LITE logs -f parser` |
| 升级到新版本 | `git fetch --tags && git checkout <新标签>`，然后 `$LITE up -d --build --wait` |
| 删除全部内容（含数据） | `$LITE down -v` |

## 遇到问题时

| 现象 | 处理 |
|---|---|
| `/var/run/docker.sock` 出现 `permission denied` | 当前用户还不在 `docker` 组中。运行 `sudo usermod -aG docker $USER` 后重新登录 |
| `Cannot connect to the Docker daemon` | Docker 没有运行。启动 Docker Desktop（macOS、Windows），或运行 `sudo systemctl start docker`（Linux） |
| `port is already allocated` | 其他程序占用了 3000 或 3100 端口。停止它，或修改 `stacks/lite/docker-compose.yml` 中左侧的端口号 |
| `401 unauthorized` | 发送的令牌与 `.env` 中的不同。用第 5 步的 `TOKEN=` 那行重新读取 |
| 作业 `failed`，`source_not_found` | 文件不在 `documents/` 中，或 `source` 中的名称不一致 |
| `"stub": true` | 没有为这类文档配置模型。参见[用免费本地模型开始](#local-model)或上面的“用自己的文档试试” |
| Windows 上出现 `bad interpreter` 或 `\r` 错误 | 脚本被下载成了 Windows 换行符。请在 WSL 内重新克隆 |

仍然无法解决？请在 [GitHub Discussions](https://github.com/qaechi/qaechi-parser/discussions) 提问。

## Lite 不够用时

当多个系统全天发送文档、需要导入整个文档归档，或希望结果自动写入业务数据库时，同样的 API 可以在更大的技术栈上
直接使用，应用代码无需改动。

<div class="qaechi-actions" markdown style="justify-content:flex-start">
[比较技术栈](stacks.md){ .md-button }
[咨询引入](enterprise.md){ .md-button }
</div>
