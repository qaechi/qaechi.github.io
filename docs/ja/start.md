---
title: クイックスタート
og_title: qaechi クイックスタート — リリースタグ 1 つと .env で Lite スタックを起動
description: リリースタグを 1 つ取得して .env を埋めるだけで qaechi Lite スタックが立ち上がります。ダウンロードから、引用とページつきの最初の結果、根拠の品質を示すダッシュボードまでの 7 ステップ。
---

# クイックスタート

<p class="qaechi-motto">リリースタグを 1 つ取得して <code>.env</code> を埋めるだけで、<mark>全体が立ち上がります</mark>。</p>

```bash
git clone --branch 2026.12.13 https://github.com/qaechi/qaechi-stack && cd qaechi-stack
cp .env.example .env     # change-me を 2 つ置き換えるだけ
docker compose --env-file versions.env --env-file .env -f stacks/lite/docker-compose.yml up -d --build --wait
```

これで全部です。下のステップで 1 行ずつ説明し、最初の結果まで確認します。

**Lite** スタックは、1 台のマシンで動くパーサーサービス 1 つとダッシュボードです。qaechi のお試し、PoC、
小規模なチーム向けで、1 日数千件まで扱えます。このページのとおりに進めると、最初の文書を読み、すべての値が
**読み取った引用とページ**つきで返ってくることを確認できます。

| | ステップ |
|---|---|
| 0 | [マシンの確認](#before) |
| 1 | [ダウンロード](#download) |
| 2 | [パスワードを 2 つ設定](#configure) |
| 3 | [起動](#run) |
| 4 | [動作確認](#check) |
| 5 | [最初の文書を読む](#first-document) |
| 6 | [ダッシュボードを開く](#dashboard) |

## 0. マシンの確認 { #before }

| | 必要なもの |
|---|---|
| OS | Linux (x86_64、arm64)、macOS、または WSL2 を使う Windows |
| Docker | Docker Engine 27 以降と Compose v2 (`docker compose version` が動くこと) |
| ツール | `git`、`curl`、`python3` (確認スクリプト用) |
| スペック | 2 vCPU、メモリ 4 GB、空きディスク 20 GB (4 vCPU、8 GB なら余裕あり) |

### Docker がインストールされていない場合 { #install-docker }

まず、インストール済みかどうかを確認します。

```bash
docker --version && docker compose version
```

両方ともバージョンが表示されればステップ 1 へ進んでください。`command not found` が出たら、下のタブで OS を選んでインストールします。

=== "Linux"

    Docker 公式のインストールスクリプトで、Docker Engine と Compose v2 がまとめて入ります。

    ```bash
    curl -fsSL https://get.docker.com | sudo sh
    sudo usermod -aG docker $USER     # sudo なしで docker を使う
    newgrp docker                     # またはログアウトして再ログイン
    sudo apt-get install -y git curl python3     # Rocky Linux: sudo dnf install -y git curl python3
    ```

    本番サーバーでは、ディストリビューションのパッケージリポジトリからのインストールをおすすめします: [Docker Engine のインストール](https://docs.docker.com/engine/install/)。

=== "macOS"

    [Docker Desktop](https://docs.docker.com/desktop/) をインストールし (Compose v2 を含む)、メニューバーに Docker のアイコンが出るよう一度起動しておきます。Homebrew の場合:

    ```bash
    brew install --cask docker
    xcode-select --install            # git、python3 がない場合
    ```

=== "Windows"

    PowerShell を管理者として開き、WSL2 (既定で Ubuntu) をインストールして PC を再起動します。

    ```powershell
    wsl --install
    ```

    続けて [Docker Desktop](https://docs.docker.com/desktop/) をインストールし、**Settings → Resources → WSL integration** で Ubuntu を有効にします。以降、このページのコマンドはすべて Ubuntu (WSL) のターミナルで実行してください。リポジトリも Windows のフォルダではなく WSL の中に clone すると、スクリプトの改行が Linux 形式のまま保たれます。Ubuntu で:

    ```bash
    sudo apt-get install -y git curl python3
    ```

!!! note "Docker Desktop のライセンス"
    Docker Desktop は、一定規模以上の企業 (従業員 250 人以上、または年間売上 1,000 万米ドル超) が業務で使う場合、有料サブスクリプションが必要です。Linux の Docker Engine は無料です。

## 1. ダウンロード { #download }

```bash
git clone --branch 2026.12.13 https://github.com/qaechi/qaechi-stack
cd qaechi-stack
```

`2026.12.13` はリリース名で、一緒に検証されたバージョンの組み合わせ 1 つを指します。タグで取得すれば、
検証済みのものをそのまま使えます。

## 2. パスワードを 2 つ設定 { #configure }

```bash
cp .env.example .env
```

エディタで `.env` を開き、先頭にある 2 つの `change-me` を置き換えてください。

| 設定 | 意味 |
|---|---|
| `QAECHI_INTERNAL_TOKEN` | アプリがリクエストごとに送るキー。長くランダムな値にしてください。例: `openssl rand -hex 24` の出力 |
| `GRAFANA_ADMIN_PASSWORD` | ダッシュボードのパスワード (ユーザー `admin`) |

ほかはそのままで構いません。このページではモデルの API キーは不要です。

## 3. 起動 { #run }

```bash
docker compose --env-file versions.env --env-file .env -f stacks/lite/docker-compose.yml up -d --build --wait
```

初回はイメージをビルドするため少し時間がかかります。コマンドが戻り、すべてのコンテナが `Healthy` または
`Started` になれば完了です。

## 4. 動作確認 { #check }

```bash
scripts/smoke.sh
```

サンプル文書を 5 回読み、メトリクス、トレース、ダッシュボードを確認します。最後に次の行が出れば成功です。

```text
== smoke OK
```

## 5. 最初の文書を読む { #first-document }

スタックは `qaechi-stack` の `documents/` フォルダからファイルを読みます。サンプルの台帳がすでに入って
います。ジョブとして送り、結果を読んでみましょう。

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

返ってくる結果の一部です。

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

すべての値に**レシート (根拠)** がついています。`quote` は値を読み取った原文そのもの、`page` はその場所
です。`groundedness: yes` は、根拠を文書と照合して確認したという意味です。

!!! note "自分の文書で試す"
    ファイルを `documents/` にコピーし、そのファイル名を `source` として送ってください。サンプルのような
    Excel や CSV の台帳はモデルなしで読みます。契約書、請求書、プレゼン資料などの PDF はモデルが読みます。
    [無料のローカルモデル](#local-model)を設定するか、`.env` にキーを入れ (`OPENAI_API_KEY`、または OpenAI 互換のサービス。[モデル選定](models.md)を参照)、
    ステップ 3 のコマンドをもう一度実行してから、欲しい項目を指定します。

    ```json
    {"documentId":"c-1","source":"contract.pdf","docType":"contract",
     "fields":[{"name":"party","kind":"text"},{"name":"fee","kind":"integer"}]}
    ```

    モデルがなければ、結果は `"stub": true` と空の値で返ります。推測した値で埋めることはありません。

## 6. ダッシュボードを開く { #dashboard }

<http://127.0.0.1:3000> を開き、`admin` とステップ 2 のパスワードでログインしてください。**Qaechi: parser
overview** ダッシュボードが最初に開きます。見るべき数字は 3 つです。

| パネル | わかること |
|---|---|
| Jobs in range、Success rate | どれだけ読み、そのうちどれだけ成功したか |
| Job p95 | 文書 1 件にかかる時間 |
| Values with verified evidence | 文書の中で実際に見つかった引用つきの値の割合 |

## 無料のローカルモデルで始める { #local-model }

Ollama で公開モデルをローカルに動かせば、契約書、請求書、プレゼン資料をトークン料金なしで読め、文書も
マシンの外に出ません。自分の文書で値を取りこぼすようなら、有料モデルに切り替えます
([モデル選定のステップ 4](models.md#step-4))。

=== "この PC の Ollama"

    Mac、Windows PC、または Ollama をすでに入れたサーバー向けです。[ollama.com/download](https://ollama.com/download)
    から Ollama をインストールし、モデルをダウンロードします。

    ```bash
    ollama pull qwen3.8:27b      # 約 18 GB。GPU (または統合) メモリ 24 GB 向け
    ```

    `.env` に追加します。

    ```bash
    QAECHI_LLM_PROVIDER=ollama
    QAECHI_OLLAMA_URL=http://host.docker.internal:11434
    ```

    Linux では、コンテナから接続できるように Ollama を `OLLAMA_HOST=0.0.0.0:11434` で起動し、ポート 11434 は
    ファイアウォールで外部から遮断してください。

=== "スタック内の Ollama"

    Linux サーバー向けです。スタックが Ollama コンテナも起動し、初回起動時にモデルをダウンロードします
    (`qwen3.8:27b` は約 18 GB)。`.env` に追加します。

    ```bash
    COMPOSE_PROFILES=ollama
    QAECHI_LLM_PROVIDER=ollama
    QAECHI_LLM_MODEL=qwen3.8:27b
    ```

    NVIDIA GPU がある場合 (NVIDIA Container Toolkit が必要)、ステップ 3 の起動コマンドでスタックファイルの
    後ろに `-f stacks/ollama-gpu.yml` を付けます。GPU なしの CPU だけなら、`gemma4:e4b` のような小さな
    モデルが現実的です。

ステップ 3 の起動コマンドをもう一度実行し、最初の文書を送る前にモデルを確認します。

```bash
docker compose --env-file versions.env --env-file .env -f stacks/lite/docker-compose.yml exec parser qaechi-parser doctor
```

最初の行が次のように `ok` なら準備完了です。

```text
LLM        ok    ollama  qwen3.8:27b  256K context, thinking off
```

`doctor` はプロンプトを送らずにサーバーとモデルだけを確認し、問題があれば直し方を表示します。あとは上の
「自分の文書で試す」のように契約書を送ります。GPU メモリ、Mac、CPU ごとのモデル選びは
[モデル選定](models.md#step-2)にまとめています。

## アプリから使う

アプリに必要なのは HTTP だけです。`POST /jobs` で送り、ステップ 5 のように結果を読みます。Python、
Node.js、TypeScript、Java のサンプルは [qaechi-examples](https://github.com/qaechi/qaechi-examples) に、
リクエストと結果の形式は [API リファレンス](https://qaechi.github.io/qaechi-parser/latest/api/)にあります。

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

??? info "サーバーで動かす場合"
    パーサー (3100) と Grafana (3000) は、あえて `127.0.0.1` だけで待ち受けます。API はトークンを持つ
    相手をすべて信頼するため、インターネットに公開してはいけません。ノート PC からは SSH 経由で接続します。

    ```bash
    ssh -L 3000:127.0.0.1:3000 -L 3100:127.0.0.1:3100 you@your-server
    ```

    Lite は結果をメモリに保持するため、必要な結果はアプリ側で保存してください。

## よく使うコマンド

すべて `qaechi-stack` フォルダで実行します。コマンドを短くするため、先に次を設定してください。

```bash
LITE="docker compose --env-file versions.env --env-file .env -f stacks/lite/docker-compose.yml"
```

| やりたいこと | コマンド |
|---|---|
| 停止 | `$LITE stop` |
| 再開 | `$LITE up -d --wait` |
| パーサーのログを見る | `$LITE logs -f parser` |
| 新しいリリースに更新 | `git fetch --tags && git checkout <新しいタグ>` のあと `$LITE up -d --build --wait` |
| データも含めてすべて削除 | `$LITE down -v` |

## うまくいかないとき

| 症状 | 対処 |
|---|---|
| `/var/run/docker.sock` で `permission denied` | ユーザーがまだ `docker` グループに入っていません。`sudo usermod -aG docker $USER` を実行して再ログインしてください |
| `Cannot connect to the Docker daemon` | Docker が動いていません。Docker Desktop を起動するか (macOS、Windows)、`sudo systemctl start docker` を実行してください (Linux) |
| `port is already allocated` | ほかのプログラムが 3000 か 3100 番ポートを使っています。止めるか、`stacks/lite/docker-compose.yml` の左側のポート番号を変えてください |
| `401 unauthorized` | 送ったトークンが `.env` の値と違います。ステップ 5 の `TOKEN=` の行で読み直してください |
| ジョブが `failed`、`source_not_found` | ファイルが `documents/` にないか、`source` の名前が違います |
| `"stub": true` | この種類の文書を読むモデルが設定されていません。[無料のローカルモデルで始める](#local-model)または上の「自分の文書で試す」を参照してください |
| Windows で `bad interpreter` や `\r` のエラー | スクリプトが Windows の改行で取得されています。WSL の中で clone し直してください |

それでも解決しなければ [GitHub Discussions](https://github.com/qaechi/qaechi-parser/discussions) で質問してください。

## Lite では足りなくなったら

複数のシステムが一日中文書を送る、アーカイブ全体を取り込む、結果を自動で業務 DB に入れたい、といった場合も、
同じ API をより大きなスタックでそのまま使えます。アプリのコードは変わりません。

<div class="qaechi-actions" markdown style="justify-content:flex-start">
[スタックを比較](stacks.md){ .md-button }
[導入の相談](enterprise.md){ .md-button }
</div>
