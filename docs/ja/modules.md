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
  end
  subgraph servers["自社サーバー上"]
    api["parser API"]
    w["parser ワーカー"]
    sink["qaechi-sink"]
  end
  subgraph infra["自社で運用または購入するインフラ"]
    k[("Kafka")]
    db[("PostgreSQL, MySQL<br/>または MongoDB")]
    obs["VictoriaMetrics, Tempo,<br/>Grafana"]
  end
  con -. "同じメッセージ" .- api
  api --> k --> w
  w --> db
  k --> sink --> db
  api & w & sink -. "メトリクス、トレース" .-> obs
```

</div>

## ライブラリ

| モジュール | インストール | 提供するもの |
|---|---|---|
| **qaechi-parser** | `pip install "qaechi-parser[parse]"` | プロセス内で解析: `parse_file(path, doc_type)` が引用とページつきの値を返す |
| <a id="contracts"></a>**qaechi-contracts** | `pip install qaechi-contracts` | メッセージと API のモデル(Python)、どの言語でも使える [JSON Schema](../schemas/v1/job-message.schema.json)。モジュール間の互換性の基準 |
| qaechi-client <span class="badge badge--plan">予定</span> | PyPI、Maven、npm | HTTP と Kafka を同じクライアントで。設定 1 つで Lite から Scale へ |
| qaechi-outbox <span class="badge badge--plan">予定</span> | Spring Boot starter、PyPI | 業務の変更と解析リクエストを 1 つのトランザクションで |

## サーバー

| モジュール | コマンド | 実行場所 | 拡張方法 |
|---|---|---|---|
| **parser API** | `qaechi-parser serve` | アプリの近く、ゲートウェイの背後のコンテナやサービス | ロードバランサー背後のレプリカ(DB を使えばステートレス) |
| **parser ワーカー** | `qaechi-parser worker --processes N` | CPU ノードのコンテナ | レプリカあたりのプロセス数 x レプリカ数、最大でトピックのパーティション数 |
| **qaechi-sink** | `qaechi-sink run` | 自社 DB の近くのコンテナ | レプリカ(同じコンシューマーグループ) |
| バッチコーディネーター <span class="badge badge--plan">予定</span> | `qaechi-batch serve` | 実行中のコンテナ | 実行ごとに 1 つ |

すべてを接続済みのスタック: [qaechi-stack](https://github.com/qaechi/qaechi-stack)

## qaechi-parser の extras

| Extra | 追加されるもの |
|---|---|
| *(なし)* | エンジン: CSV とテキスト、パーサープラグイン |
| `parse` | PDF、PPTX、XLSX、HTTP ソース |
| `llm` | LLM 抽出と判定(社内モデルを含む OpenAI 互換エンドポイント) |
| `server` | HTTP API |
| `otel` | OpenTelemetry のメトリクスとトレース |
| `kafka` | キューモード: ワーカーと API からの発行 |
| `postgres`、`mysql`、`mongodb` | 共有のジョブ、結果ストア。運用中のものを 1 つだけインストール |

## 機能ごとに必要なモジュール

| やりたいこと | モジュール | インフラ | スタック |
|---|---|---|---|
| Python アプリ内でファイルを解析 | qaechi-parser `[parse]` | なし | Library |
| どんな文書でも LLM で根拠つき抽出 | qaechi-parser `[llm]` | LLM エンドポイント(クラウドまたは社内) | すべて |
| Java、Node.js などから HTTP で呼ぶ | qaechi-parser `[server]` | サーバー 1 台 | Lite |
| 処理量、遅延、根拠の品質を見る | `[otel]` とダッシュボード | VictoriaMetrics、Tempo、Grafana | Lite 以上 |
| 再起動してもジョブと結果を保持 | `[postgres]`、`[mysql]`、`[mongodb]` のいずれか | 自社 DB | Lite 以上 |
| 多数のワーカーで大量処理 | `[kafka]` と DB の extra | Kafka、DB | Scale |
| 結果を自社 DB やアプリへ自動で届ける | qaechi-sink | Kafka、自社 DB または webhook | Scale |
| ほかのサービスや言語からジョブを発行 | qaechi-contracts(スキーマ) | Kafka | Scale |
| 業務トランザクションに属するリクエストを絶対に失わない | outbox と CDC relay <span class="badge badge--plan">予定</span> | Kafka、CDC | Enterprise |
| 大量の文書を一度に、または毎晩取り込む | バッチコーディネーター <span class="badge badge--plan">予定</span> | Kafka、オブジェクトストレージ | Batch |
| 文書とモデルを社内ネットワークに置く | `[llm]` と社内モデル | GPU または CPU の推論サーバー | Enterprise |
