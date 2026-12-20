---
title: Quick start
og_title: qaechi quick start — one release tag and a .env bring up the Lite stack
description: Get one release tag, fill in .env, and the qaechi Lite stack is up. Seven steps from download to your first value with its quote and page, and a dashboard that shows how well the evidence holds up.
---

# Quick start

<p class="qaechi-motto">Get one release tag, fill in <code>.env</code>, and <mark>the whole stack is up</mark>.</p>

```bash
git clone --branch 2026.12.13 https://github.com/qaechi/qaechi-stack && cd qaechi-stack
cp .env.example .env     # change the two change-me values
docker compose --env-file versions.env --env-file .env -f stacks/lite/docker-compose.yml up -d --build --wait
```

That is all of it. The steps below explain each line and show your first result.

The **Lite** stack is one parser service with a dashboard, on one machine. It is made for trying
qaechi, a proof of concept or a small team, up to a few thousand documents a day. At the end of this
page you will have read your first document and seen every value come back with **the quote and the
page it was read from**.

| | Step |
|---|---|
| 0 | [Check your machine](#before) |
| 1 | [Download](#download) |
| 2 | [Set two passwords](#configure) |
| 3 | [Start](#run) |
| 4 | [Check that it works](#check) |
| 5 | [Read your first document](#first-document) |
| 6 | [Open the dashboard](#dashboard) |

## 0. Check your machine { #before }

| | You need |
|---|---|
| OS | Linux (x86_64 or arm64), macOS, or Windows with WSL2 |
| Docker | Docker Engine 27 or later with Compose v2 (`docker compose version` works) |
| Tools | `git`, `curl` and `python3` (for the check script) |
| Size | 2 vCPU, 4 GB of memory, 20 GB of free disk (4 vCPU and 8 GB are more comfortable) |

### If Docker is not installed { #install-docker }

First check whether Docker is already there:

```bash
docker --version && docker compose version
```

If both print a version, go on to step 1. If you see `command not found`, pick your OS in the tabs below and install it.

=== "Linux"

    Docker's official install script sets up Docker Engine and Compose v2 together.

    ```bash
    curl -fsSL https://get.docker.com | sudo sh
    sudo usermod -aG docker $USER     # run docker without sudo
    newgrp docker                     # or sign out and in again
    sudo apt-get install -y git curl python3     # Rocky Linux: sudo dnf install -y git curl python3
    ```

    On production servers, install from your distribution's package repository instead: [Install Docker Engine](https://docs.docker.com/engine/install/).

=== "macOS"

    Install [Docker Desktop](https://docs.docker.com/desktop/) (Compose v2 is included) and start it once so the Docker icon shows in the menu bar. With Homebrew:

    ```bash
    brew install --cask docker
    xcode-select --install            # git and python3, if missing
    ```

=== "Windows"

    Open PowerShell as administrator, install WSL2 (Ubuntu by default) and restart the PC:

    ```powershell
    wsl --install
    ```

    Then install [Docker Desktop](https://docs.docker.com/desktop/), turn on your Ubuntu distribution under **Settings → Resources → WSL integration**, and run every command on this page in the Ubuntu (WSL) terminal. Clone inside WSL too, not into a Windows folder, so the scripts keep their Linux line endings. In Ubuntu:

    ```bash
    sudo apt-get install -y git curl python3
    ```

!!! note "Docker Desktop license"
    Docker Desktop needs a paid subscription for commercial use in larger companies (250 or more employees, or more than USD 10 million in annual revenue). Docker Engine on Linux is free.

## 1. Download { #download }

```bash
git clone --branch 2026.12.13 https://github.com/qaechi/qaechi-stack
cd qaechi-stack
```

`2026.12.13` is a release: one tested set of versions. Using the tag means you get exactly what was
tested.

## 2. Set two passwords { #configure }

```bash
cp .env.example .env
```

Open `.env` in any editor and replace the two `change-me` values at the top:

| Setting | What it is |
|---|---|
| `QAECHI_INTERNAL_TOKEN` | The key your apps send with every request. Make it long and random, for example the output of `openssl rand -hex 24` |
| `GRAFANA_ADMIN_PASSWORD` | Your password for the dashboard (user `admin`) |

Leave everything else as it is. You do not need a model API key for this page.

## 3. Start { #run }

```bash
docker compose --env-file versions.env --env-file .env -f stacks/lite/docker-compose.yml up -d --build --wait
```

The first start builds the images, so give it a moment. It is done when the command returns
and every container shows as `Healthy` or `Started`.

## 4. Check that it works { #check }

```bash
scripts/smoke.sh
```

The script reads a sample document five times and checks the metrics, traces and dashboard. It
ends with:

```text
== smoke OK
```

## 5. Read your first document { #first-document }

The stack reads files from the `documents/` folder of `qaechi-stack`. A sample ledger is already
there. Send it as a job, then read the result:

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

Part of what comes back:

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

Every value has its **receipt**: `quote` is the exact text it was read from and `page` is where to
find it. `groundedness: yes` means the evidence was checked against the document.

!!! note "Your own documents"
    Copy a file into `documents/` and send its file name as `source`. Spreadsheets and CSV ledgers
    like the sample are read without a model. Contracts, invoices, decks and other PDFs are read by a
    model: set up a [free local model](#local-model), or add your key to `.env`
    (`OPENAI_API_KEY`, or any OpenAI-compatible service, see [Choosing a model](models.md)). Run the
    command from step 3 again, and name the fields you want:

    ```json
    {"documentId":"c-1","source":"contract.pdf","docType":"contract",
     "fields":[{"name":"party","kind":"text"},{"name":"fee","kind":"integer"}]}
    ```

    Without a model the result comes back with `"stub": true` and empty values, never guesses.

## 6. Open the dashboard { #dashboard }

Open <http://127.0.0.1:3000> and sign in as `admin` with the password from step 2. The
**Qaechi: parser overview** dashboard opens first. Three numbers to watch:

| Panel | Tells you |
|---|---|
| Jobs in range, Success rate | How much was read, and how much of it worked |
| Job p95 | How long a document takes |
| Values with verified evidence | How many values came with a quote that was found in the document |

## Read contracts and PDFs with a free local model { #local-model }

A local model through Ollama reads contracts, invoices and decks at no cost per token, and documents
stay on your machine. If it misses values on your documents, move up to a paid model
([Choosing a model, step 4](models.md#step-4)).

=== "Ollama on this computer"

    For a Mac, a Windows PC, or a server where Ollama is already installed. Install Ollama from
    [ollama.com/download](https://ollama.com/download), then download a model:

    ```bash
    ollama pull qwen3.8:27b      # about 18 GB, for 24 GB of GPU or unified memory
    ```

    Add to `.env`:

    ```bash
    QAECHI_LLM_PROVIDER=ollama
    QAECHI_OLLAMA_URL=http://host.docker.internal:11434
    ```

    On Linux, start Ollama with `OLLAMA_HOST=0.0.0.0:11434` so the containers can reach it, and
    block port 11434 from outside with a firewall.

=== "Ollama inside the stack"

    For a Linux server. The stack starts an Ollama container too and downloads the model at the
    first start (about 18 GB for `qwen3.8:27b`). Add to `.env`:

    ```bash
    COMPOSE_PROFILES=ollama
    QAECHI_LLM_PROVIDER=ollama
    QAECHI_LLM_MODEL=qwen3.8:27b
    ```

    With an NVIDIA GPU (and the NVIDIA Container Toolkit), add `-f stacks/ollama-gpu.yml` after the
    stack file in the step 3 command. On a CPU alone, only small models such as `gemma4:e4b` are
    practical.

Run the command from step 3 again, then check the model before the first document:

```bash
docker compose --env-file versions.env --env-file .env -f stacks/lite/docker-compose.yml exec parser qaechi-parser doctor
```

The first line should say `ok`:

```text
LLM        ok    ollama  qwen3.8:27b  256K context, thinking off
```

`doctor` checks the server and the model without sending a prompt, and says what to fix. Then send
a contract as in *Your own documents* above. Which model fits which GPU, Mac or CPU:
[Choosing a model](models.md#step-2).

## Using it from your application

Your application only needs HTTP: send `POST /jobs`, then read the result as in step 5. Ready-made
samples in Python, Node.js, TypeScript and Java are in
[qaechi-examples](https://github.com/qaechi/qaechi-examples), and the request and result formats are
in the [API reference](https://qaechi.github.io/qaechi-parser/latest/api/).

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

??? info "Running it on a server"
    The parser (port 3100) and Grafana (port 3000) listen on `127.0.0.1` only, on purpose: the API
    trusts anyone with the token and must not face the internet. From your laptop, reach them
    through SSH:

    ```bash
    ssh -L 3000:127.0.0.1:3000 -L 3100:127.0.0.1:3100 you@your-server
    ```

    Lite keeps results in memory, so save what you need in your own application.

## Everyday commands

All from the `qaechi-stack` folder. To keep them short, set this first:

```bash
LITE="docker compose --env-file versions.env --env-file .env -f stacks/lite/docker-compose.yml"
```

| To | Run |
|---|---|
| Stop | `$LITE stop` |
| Start again | `$LITE up -d --wait` |
| See the parser's log | `$LITE logs -f parser` |
| Upgrade to a newer release | `git fetch --tags && git checkout <new tag>`, then `$LITE up -d --build --wait` |
| Remove everything, data included | `$LITE down -v` |

## If something goes wrong

| You see | Do this |
|---|---|
| `permission denied` on `/var/run/docker.sock` | Your user is not in the `docker` group yet. Run `sudo usermod -aG docker $USER`, then sign out and in again |
| `Cannot connect to the Docker daemon` | Docker is not running. Start Docker Desktop (macOS, Windows) or run `sudo systemctl start docker` (Linux) |
| `port is already allocated` | Something else uses port 3000 or 3100. Stop it, or change the left-hand port in `stacks/lite/docker-compose.yml` |
| `401 unauthorized` | The token you send is not the one in `.env`. Read it again with the `TOKEN=` line from step 5 |
| Job `failed` with `source_not_found` | The file is not in `documents/`, or the name in `source` is different |
| `"stub": true` | No model is set up for this kind of document. See [the free local model](#local-model) or *Your own documents* above |
| `bad interpreter` or `\r` errors on Windows | The scripts got Windows line endings. Clone again inside WSL |

Still stuck? Ask in [GitHub Discussions](https://github.com/qaechi/qaechi-parser/discussions).

## When you outgrow Lite

When several systems send documents all day, when you need to load whole archives, or when results
must land in your database by themselves, the same API runs on larger stacks. Your application code
stays the same.

<div class="qaechi-actions" markdown style="justify-content:flex-start">
[Compare the stacks](stacks.md){ .md-button }
[Talk to us](enterprise.md){ .md-button }
</div>
