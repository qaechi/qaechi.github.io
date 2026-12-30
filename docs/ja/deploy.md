---
title: 導入・サーバー構成
description: qaechi のためのサーバー準備、モジュールごとの実行場所、スタックごとの最小構成と推奨構成、対応データベース。
---

# 導入・サーバー構成

<p class="qaechi-motto">リリースタグでバージョンを固定し、秘密情報は Git の外に、<mark>API は内部ネットワークだけに</mark>。</p>

## サーバーの準備

| | 要件 |
|---|---|
| **OS** | 64 ビット Linux、x86_64 または arm64: Ubuntu 24.04 LTS、Debian 13、RHEL や Rocky 9 など。開発用に macOS、Windows(WSL 2) |
| **コンテナ** | サーバー 1 台なら Docker Engine 27+ と Compose v2、クラスターなら Kubernetes 1.30+ |
| **Python** | 3.11 から 3.13。イメージを使わずパッケージを直接インストールする場合のみ |
| **外部通信** | ビルド時に PyPI と Docker Hub、有料の LLM を使うならそのエンドポイント、ローカルモデルの初回ダウンロード時に一度だけ Ollama のモデルライブラリ。ほかにはなし |
| **ストレージ** | SSD。Kafka と DB には永続ボリュームが必要 |
| **時刻** | すべてのサーバーで NTP(トレースと Kafka のタイムスタンプ) |

ポートは、明示的に公開しない限りすべて内部ネットワークだけに置きます。

| ポート | サービス | 公開先 |
|---|---|---|
| 3100 | parser API | 自社アプリのみ(loopback またはプライベートネットワーク)。インターネットには絶対に公開しない |
| 3000 | Grafana | 運用担当者 |
| 9092 | Kafka | 内部のみ |
| 5432、3306、27017 | PostgreSQL、MySQL、MongoDB | 内部のみ |
| 6379 | Redis | 内部のみ |
| 4318、8428、3200 | OTLP、VictoriaMetrics、Tempo | 内部のみ |
| 3200 (ホスト) | batch coordinator API | 運用担当者と Airflow などのスケジューラーのみ(loopback またはプライベートネットワーク)。qaechi-stack では Tempo の 3200 はスタック内部のネットワークのみ |
| 8333 | オブジェクトストレージの S3 API(SeaweedFS、`lake` プロファイル) | 内部のみ |

## モジュールごとの実行場所

| モジュール | 種類 | インストール | 一般的な配置 |
|---|---|---|---|
| qaechi-parser(ライブラリ) | ライブラリ | `pip install qaechi-parser` | Python アプリ内 |
| parser API | サーバー | qaechi-stack のイメージ、または `pip install "qaechi-parser[server,...]"` | アプリのネットワーク、ゲートウェイの背後 |
| parser ワーカー | サーバー | 同じイメージ、コマンド `qaechi-parser worker` | CPU ノード。レプリカで拡張 |
| qaechi-sink | サーバー | qaechi-stack のイメージ、または `pip install "qaechi-sink[kafka,...]"` | 自社 DB の近く |
| Kafka | インフラ | Apache Kafka 4.4(KRaft)または Amazon MSK などのマネージドサービス | プライベートサブネット |
| 元の文書 | インフラ | フォルダ、HTTP オブジェクトストア、または `qaechi-parser[s3]` で AWS S3 と S3 互換ストレージ (SeaweedFS、Ceph、Cloudflare R2) | API とすべてのワーカーから読める場所 |
| ジョブストア | インフラ | PostgreSQL、MySQL、MongoDB。セルフホストまたはマネージド | プライベートサブネット |
| 結果キャッシュと呼び出し制限 | インフラ | Redis 7+ または互換サーバー (Valkey、Amazon ElastiCache)。API とすべてのワーカーで共有 | プライベートサブネット |
| 可観測性 | インフラ | VictoriaMetrics、Tempo、Grafana(qaechi-stack に同梱)または自社の OTLP バックエンド | 運用ネットワーク |
| バッチコーディネーター | サーバー | qaechi-stack のイメージ、または `pip install "qaechi-batch[server,s3,otel]"` | Kafka と DB の近く、デプロイごとに 1 つ |
| オブジェクトストレージ | インフラ | AWS S3 または S3 互換ストレージ。qaechi-stack の `lake` プロファイルは SeaweedFS を使用 | ワーカー、コーディネーター、sink から読める場所 |

## サーバー構成

目安です。非常に大きな PDF はワーカーあたりのメモリが多く必要で、OCR はスキャンしたページごとに CPU を約 1 秒使います。
自社の文書で qaechi-stack の `scripts/loadtest.py` を実行して確認してください。`ollama` プロファイルを使う場合は、モデル用のメモリが
別に必要です ([モデル選定](models.md#step-2)を参照)。

=== "スタックごと"

    | スタック | 最小 | 推奨 | 備考 |
    |---|---|---|---|
    | Library | 1 vCPU、1 GB RAM | 2 vCPU、2 GB | アプリのリソースの範囲内 |
    | Lite(サーバー 1 台) | 2 vCPU、4 GB RAM、SSD 20 GB | 4 vCPU、8 GB、50 GB | パーサー、VictoriaMetrics、Tempo、Grafana |
    | Scale(サーバー 1 台) | 4 vCPU、8 GB RAM、SSD 50 GB | 8 vCPU、16 GB、100 GB | Compose 1 つですべて。PoC と中規模向け |
    | Scale(本番) | 下の表 | | 複数サーバーやクラスターに分割 |

=== "コンポーネントごと、本番"

    <span id="by-component-production"></span>

    | コンポーネント | インスタンスあたり | 台数 |
    |---|---|---|
    | parser API | 1 vCPU、1 GB | 2 台以上、ロードバランサーの背後 |
    | ワーカープロセス | 1 vCPU、1 から 2 GB | 必要なだけ、ジョブトピックのパーティション数まで |
    | qaechi-sink | 0.5 vCPU、512 MB | 1 から 2 |
    | Kafka ブローカー | 2 vCPU、8 GB、SSD 100 GB | 3(またはマネージドサービス) |
    | データベース | 2 vCPU、8 GB、SSD 50 GB | プライマリ 1 とスタンバイ 1(またはマネージドサービス) |
    | Redis | 1 vCPU、2 GB | 1(またはマネージドサービス) |
    | 可観測性 | 2 vCPU、4 GB、SSD 50 GB | 1 |

## データベース

URL のスキームで選びます。同じ DB を parser のジョブストア(`QAECHI_DATABASE_URL`)にも sink の
書き込み先(`QAECHI_SINK_TARGET`)にも使えます。

| データベース | URL | ジョブストア | sink の書き込み先 |
|---|---|---|---|
| PostgreSQL 14+、Amazon RDS、Aurora PostgreSQL、Neon、Cloud SQL | `postgresql://user:pass@host:5432/db` | 対応 | 対応 |
| Supabase | ダッシュボードの接続文字列に `?sslmode=require`(直接接続、pooler とも可) | 対応 | 対応 |
| MySQL 8.4+、MariaDB 11+、Aurora MySQL | `mysql://user:pass@host:3306/db`(マネージドは `?ssl=true`) | 対応 | 対応 |
| MongoDB 7+、MongoDB Atlas、Amazon DocumentDB | `mongodb://...` または `mongodb+srv://...` | 対応 | 対応 |
| HTTPS で受け取る自社アプリ | `https://your-app/hooks/qaechi`(HMAC 署名) | | 対応 |
| その他の DB | 小さな `Store` または `Target` インターフェースを実装 | プラグイン | プラグイン |

**根拠ベクトル**(qaechi-sink `vectors`)には、pgvector 0.8 以降を入れた PostgreSQL と OpenAI 互換の
埋め込み API が必要です。sink は検証済みの値ごとに、引用とページとともにベクトルを 1 つ保存するため、
検索結果で出典を示せます。qaechi-stack の PostgreSQL イメージには pgvector が含まれています。

## スタックの実行

=== "Lite"

    ```bash
    git clone --branch 2026.12.15 https://github.com/qaechi/qaechi-stack && cd qaechi-stack
    cp .env.example .env        # QAECHI_INTERNAL_TOKEN, GRAFANA_ADMIN_PASSWORD
    docker compose --env-file versions.env --env-file .env -f stacks/lite/docker-compose.yml up -d --build --wait
    scripts/smoke.sh
    ```

    [クイックスタート](start.md)で各ステップと最初の文書の解析まで案内しています。

=== "Scale"

    ```bash
    git clone --branch 2026.12.15 https://github.com/qaechi/qaechi-stack && cd qaechi-stack
    cp .env.example .env        # パスワードと内部トークンを設定
    docker compose --env-file versions.env --env-file .env -f stacks/scale/docker-compose.yml up -d --build --wait
    scripts/smoke.sh scale
    ```

    追加の構成は `.env` の `COMPOSE_PROFILES` で有効にします。`lake` は SeaweedFS のオブジェクト
    ストレージを加えてすべての結果を Parquet で保存し、`vectors` は根拠ベクトルを pgvector に保存します
    (先に埋め込み API を設定)。`sample-site` は Web ページのクロールを試せるよう、スタックのネットワーク内に
    小さな静的サイトを起動します。バッチコーディネーターは Scale スタックに含まれています。
    [Batch](stacks.md#batch) を参照してください。

    スキャンした PDF のページと画像を読むには、`.env` に `QAECHI_PARSER_IMAGE_VARIANT=ocr` を設定し、`--build` で
    起動し直します。parser とすべてのワーカーに Tesseract (韓国語、英語のデータ) が入ります (イメージは約 90 MB
    増加)。[スキャン文書](how-it-works.md#ocr) を参照してください。

### 無料のローカルモデル (Ollama) { #ollama }

Lite と Scale のどちらも、モデルをスタックの中で一緒に動かせます。文書は社内ネットワークの外に出ず、
トークン料金もかかりません。`.env` に追加します。

```bash
COMPOSE_PROFILES=ollama          # ほかと一緒に: COMPOSE_PROFILES=lake,ollama
QAECHI_LLM_PROVIDER=ollama
QAECHI_LLM_MODEL=qwen3.8:27b     # GPU メモリに合わせて選ぶ。モデル選定を参照
```

最初の 2 行はセットで必要です。プロファイルが Ollama を起動し、`QAECHI_LLM_PROVIDER` がパーサー (Scale ではすべての
ワーカーも) をその Ollama に向けます。初回起動時はパーサーより先にモデルを `ollama-models` ボリュームに
ダウンロードし (`qwen3.8:27b` は約 18 GB)、以後の起動ではそれを再利用します。

| 環境 | 設定 |
|---|---|
| NVIDIA GPU | スタックファイルの後ろに `-f stacks/ollama-gpu.yml` を付けます。ホストに NVIDIA Container Toolkit が必要です |
| CPU のみ | 追加の設定はありません。`gemma4:e4b` のような小さなモデルだけが現実的です |
| Mac、またはホストに Ollama がある | Mac の Docker Desktop はコンテナに GPU を渡せません。ホストで Ollama を動かし、プロファイルは使わずに `QAECHI_OLLAMA_URL=http://host.docker.internal:11434` を設定します |

モデルの接続は `docker compose ... exec parser qaechi-parser doctor` で確認します。`OLLAMA_NUM_PARALLEL`
(既定 `1`) は Ollama サーバーが同時に処理するリクエスト数で、すべてのパーサープロセスとワーカーで共有します。
メモリが足りなければ `QAECHI_OLLAMA_MAX_CTX` を下げます。ダッシュボードの **Model calls** 行で、モデルごとの
毎分トークン数と呼び出し時間を確認できます。モデルの選び方は[モデル選定](models.md)を参照してください。

## バージョン { #versions }

qaechi-stack のリリース 1 つは、一緒にテストした正確なバージョンの組み合わせです。後で同じ構成を
起動するには、そのタグを checkout してください。

| qaechi-stack | qaechi-parser | qaechi-sink | qaechi-batch | qaechi-eval | qaechi-contracts | スキーマ | Java モジュール | qaechi-outbox |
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

モジュールは qaechi-contracts のメッセージだけでやり取りするため、同じスキーマバージョンの中では
リリースが異なっても連携します。新しい qaechi-batch と以前の parser を組み合わせても動作し、結果の
実行 ID とエラーコードのフィールドだけが空になります。パッケージを直接インストールする場合は
`qaechi-parser>=2.6,<3` のように範囲で固定してください。

Java モジュール(`io.github.qaechi`、BOM で 1 つのバージョン)と qaechi-outbox はスタックではなく
業務アプリに入ります。この列は、そのスタックリリースが最新である間に出た最も新しい版です。1.x はすべてスキーマ v1 に従うため、上の
どのリリースとも連携します。こちらも `qaechi-bom` 1.x、`qaechi-outbox>=1.0,<2` のように範囲で
固定してください。

どの言語からでもジョブを発行し、結果を読むための JSON Schema(v1):
[ジョブリクエスト](../schemas/v1/job-request.schema.json)、
[ジョブメッセージ](../schemas/v1/job-message.schema.json)、
[結果イベント](../schemas/v1/result-event.schema.json)、
[抽出結果](../schemas/v1/extraction.schema.json)。

## セキュリティチェック

!!! warning "本番運用の前に必ず確認"

    - parser API をインターネットに公開しないでください。内部トークンを持つ呼び出し元を信頼するので、
      前段に自社の認証を置いてください。
    - パスワードとトークンはイメージや Git ではなく、シークレット管理ツールに置いてください。
    - qaechi-stack のすべてのイメージはバージョンを固定し CI でスキャンしています。セキュリティ更新を含む
      qaechi-stack のリリースが出たら再ビルドしてください。
    - Supabase では、sink のテーブルを API で公開する前に Row Level Security を有効にしてください。
    - 文書には個人情報が含まれることがあります。パーサーはジョブごとに一時コピーを削除し、ログに文書の
      本文を残しません。
    - モデルが社内ネットワークの外にある場合は、`QAECHI_MASK_FOR_MODEL=external` (parser の `security` extra) を
      設定し、住民登録番号などが文書と一緒に出ていかないようにしてください。[外部から受け取った文書](how-it-works.md#untrusted-documents) を参照。
