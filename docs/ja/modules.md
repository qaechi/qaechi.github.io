---
title: モジュール構成
description: qaechi のすべてのモジュール、ライブラリかサーバーか、どこで動くか、機能ごとに必要なモジュール。
---

# モジュール構成

qaechi は小さなモジュールの集まりです。**ライブラリ**はアプリケーションに依存関係として入り、**サーバー**は
自社のマシンでコンテナやサービスとして動きます。必要な機能に合うものだけを選んでください。

<div class="qaechi-diagram" data-hint="左右にスクロールして図全体を表示" markdown>

```mermaid
flowchart TB
  subgraph app["アプリケーション内(ライブラリ)"]
    lib["qaechi-parser<br/>ライブラリ"]
    con["qaechi-contracts<br/>メッセージスキーマ"]
    sec["qaechi-security<br/>識別番号の検出"]
    ev["qaechi-eval<br/>抽出結果の採点"]
  end
  subgraph servers["自社サーバー上"]
    api["parser API"]
    w["parser ワーカー"]
    sink["qaechi-sink"]
    bc["batch coordinator"]
  end
  subgraph infra["自社で運用または購入するインフラ"]
    k[("Kafka")]
    db[("PostgreSQL (pgvector),<br/>MySQL または MongoDB")]
    s3[("オブジェクトストレージ<br/>S3, SeaweedFS")]
    obs["VictoriaMetrics, Tempo,<br/>Grafana"]
  end
  con -. "同じメッセージ" .- api
  sec -. "番号を隠す" .- lib
  ev -. "採点" .- lib
  api --> k --> w
  w --> db
  k --> sink --> db
  bc -- "実行" --> k
  web["Web ページ<br/>(イントラネット、お知らせ)"] -- "クロール" --> bc
  bc -- "保存したページ" --> s3
  s3 -. "元文書" .-> w
  sink -- "Parquet" --> s3
  api & w & sink & bc -. "メトリクス、トレース" .-> obs
```

</div>

## ライブラリとサーバー { #libraries-and-servers }

=== "ライブラリ"

    | モジュール | インストール | 提供するもの |
    |---|---|---|
    | **qaechi-parser** | `pip install "qaechi-parser[parse]"` | プロセス内で解析: `parse_file(path, doc_type)` が引用とページつきの値を返す |
    | <a id="contracts"></a>**qaechi-contracts** | `pip install qaechi-contracts`、Maven `io.github.qaechi:qaechi-contracts` | メッセージと API のモデル(Python、Java record)、どの言語でも使える [JSON Schema](../schemas/v1/job-message.schema.json)。モジュール間の互換性の基準 |
    | qaechi-client | Maven `io.github.qaechi:qaechi-client`、Spring Boot starter | parser HTTP API の Java クライアント: ジョブの投入、完了待ち、結果の取得 |
    | qaechi-outbox | `pip install qaechi-outbox`、Maven `io.github.qaechi:qaechi-outbox-spring-boot-starter` | 業務の変更と解析リクエストを 1 つのトランザクションで |
    | qaechi-batch (クライアント) | `pip install qaechi-batch` | Python、スクリプト、Airflow タスクからバッチ実行を開始・追跡: `BatchClient` と `qaechi-batch` CLI。`[crawl]` を入れると `qaechi-batch crawl` が Web ページと添付ファイルを保存し、マニフェストを作成 |
    | qaechi-security | `pip install qaechi-security` | 韓国語と英語の文書から住民登録番号、カード番号、キーなどを見つける。保存前に隠すか、モデル呼び出しの前に印に置き換えて回答で戻す。依存関係とネットワーク通信なし。parser の `security` extra が利用 |
    | qaechi-eval | `pip install "qaechi-eval[parse]"` | 自分の文書の抽出結果を正解データと比べて採点し、モデルやプロンプトを変えた後に変わったフィールドを示す。値を 1 つずつモデルが判定する機能は実験段階で、判定を誤る割合は `judge-check` で測る。コマンドを 1 回実行して終了 |

    Java モジュール (Java 17 以上、[Maven Central](https://central.sonatype.com/namespace/io.github.qaechi)) はすべて同じバージョンです。BOM `io.github.qaechi:qaechi-bom` を取り込んでそろえてください。使い方: [qaechi-java](https://github.com/qaechi/qaechi-java)。

=== "サーバー"

    | モジュール | コマンド | 実行場所 | 拡張方法 |
    |---|---|---|---|
    | **parser API** | `qaechi-parser serve` | アプリの近く、ゲートウェイの背後のコンテナやサービス | ロードバランサー背後のレプリカ(DB を使えばステートレス) |
    | **parser ワーカー** | `qaechi-parser worker --processes N` | CPU ノードのコンテナ | レプリカあたりのプロセス数 x レプリカ数、最大でトピックのパーティション数 |
    | **qaechi-sink** | `qaechi-sink run` | 自社 DB の近くのコンテナ | レプリカ(同じコンシューマーグループ) |
    | **バッチコーディネーター** | `qaechi-batch serve` | DB と Kafka の近くのコンテナ | デプロイごとに 1 つ、複数の実行で共有 |

    すべてを接続済みのスタック: [qaechi-stack](https://github.com/qaechi/qaechi-stack)

## インストールオプション (extras) { #extras }

=== "qaechi-parser"

    | Extra | 追加されるもの |
    |---|---|
    | *(なし)* | エンジン: CSV とテキスト、プラグイン |
    | `parse` | PDF、PPTX、XLSX、DOCX、HWPX(韓国 Hancom Office)、HTML と MHTML、HTTP ソース |
    | `html` | Web ページの本文判定の向上(メニューやバナーを除外) |
    | `llm` | LLM 抽出と判定: ローカルモデル (Ollama)、OpenAI 互換エンドポイント、Claude、Azure OpenAI。判定には別のモデルも使えます |
    | `security` | モデルに送る前に住民登録番号などを印に置き換え、結果で戻す (`QAECHI_MASK_FOR_MODEL`)。保存する引用では隠す (`QAECHI_MASK_OUTPUT`)。qaechi-security を使用 |
    | `server` | HTTP API |
    | `otel` | OpenTelemetry のメトリクスとトレース |
    | `kafka` | キューモード: ワーカーと API からの発行 |
    | `postgres`、`mysql`、`mongodb` | 共有のジョブ、結果ストア。運用中のものを 1 つだけインストール |
    | `redis` | すべてのプロセスで共有する結果キャッシュと LLM 呼び出し制限 |
    | `s3` | AWS S3 または S3 互換ストレージ (SeaweedFS、Ceph、Cloudflare R2) のソース |
    | `ocr` | スキャンした PDF のページと画像ファイル (PNG、JPEG、TIFF) を Tesseract OCR で読む。Tesseract 本体が必要 (`-ocr` のコンテナタグに同梱) |

    - `qaechi-parser doctor` はプロンプトを送らずに、モデルサーバー、モデル、コンテキストを確認します。モデルの設定を変えたあとに実行します。
    - retrieval 用の埋め込みは `QAECHI_EMBEDDING_PROVIDER` (`openai` または `ollama`) で別に設定します。チャットモデルがローカルなら、埋め込みもローカルに置けます。

=== "qaechi-sink"

    | Extra | 追加される機能 |
    |---|---|
    | `kafka` | Kafka から結果イベントを読む(sink の実行に必要) |
    | `postgres`、`mysql`、`mongodb` | その DB に値と根拠を保存 |
    | `parquet` | フォルダや S3 に Parquet ファイルを保存、日付と実行ごとにパーティション |
    | `vectors` | pgvector を使う PostgreSQL に根拠ベクトルを保存、OpenAI 互換の埋め込み API を使用 |
    | `otel` | メトリクス: 保存、スキップ、dead-letter トピックへの送信件数、再試行、flush 時間、ベクトル数 |

## 機能ごとに必要なモジュール

| やりたいこと | モジュール | インフラ | スタック |
|---|---|---|---|
| Python アプリ内でファイルを解析 | qaechi-parser `[parse]` | なし | Library |
| どんな文書でも LLM で根拠つき抽出 | qaechi-parser `[llm]` | ローカルモデル (Ollama、無料) または有料 API | すべて |
| Java、Node.js などから HTTP で呼ぶ | qaechi-parser `[server]` | サーバー 1 台 | Lite |
| 処理量、遅延、根拠の品質を見る | `[otel]` とダッシュボード | VictoriaMetrics、Tempo、Grafana | Lite 以上 |
| 再起動してもジョブと結果を保持 | `[postgres]`、`[mysql]`、`[mongodb]` のいずれか | 自社 DB | Lite 以上 |
| 多数のワーカーで大量処理 | `[kafka]` と DB の extra | Kafka、DB | Scale |
| 結果を自社 DB やアプリへ自動で届ける | qaechi-sink | Kafka、自社 DB、webhook またはオブジェクトストレージ(Parquet) | Scale、Batch |
| ほかのサービスや言語からジョブを発行 | qaechi-contracts(スキーマ) | Kafka | Scale |
| 業務トランザクションに属するリクエストを絶対に失わない | outbox と CDC relay | Kafka、CDC | Enterprise |
| 大量の文書を一度に、または毎晩取り込む | バッチコーディネーター | Kafka、オブジェクトストレージ | Batch |
| Airflow から定期的にアーカイブを処理する | qaechi-batch クライアント | Batch スタック | Batch |
| Web ページ(イントラネット、Wiki、公的なお知らせ)から、ページへのリンク付きで抽出する | qaechi-batch `[crawl]` | オブジェクトストレージ | Batch |
| 意味で値を検索し、引用とページを示す | qaechi-sink `[vectors]` | pgvector を使う PostgreSQL、埋め込み API | Scale、Batch |
| 文書とモデルを社内ネットワークに置く | `[llm]` と Ollama のローカルモデル | GPU、Mac または CPU | すべて (スタックは `ollama` プロファイル)。外部通信を遮断した閉域網は Enterprise |
| スキャン文書と画像を読み、OCR で読んだ値は確認に回す | qaechi-parser `[ocr]` と Tesseract | CPU、1 ページ約 1 秒 | すべて (スタックは `QAECHI_PARSER_IMAGE_VARIANT=ocr`) |
| 住民登録番号などの番号を外してクラウドのモデルに文書を送る | qaechi-parser `[llm,security]` | なし | すべて (`QAECHI_MASK_FOR_MODEL=external`) |
| 保存する結果と sink のテーブルに識別番号を残さない | qaechi-parser `[security]` | なし | すべて (`QAECHI_MASK_OUTPUT`) |
| 保存する前に自分のテキストの番号を見つける、隠す | qaechi-security | なし | Library |
| 自分の文書で精度を測り、モデルを切り替える前に 2 つの結果を比べる | qaechi-eval `[parse]` | なし、または測定するモデル | Library、Lite (`eval` プロファイル)。Scale と Batch はパーサーとモデルが同じなので Lite で測定 |
