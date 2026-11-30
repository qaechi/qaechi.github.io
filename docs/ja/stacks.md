---
title: スタックの選び方
description: Python ライブラリからワーカープールを持つ Kafka スタックまで、どの Qaechi モジュールを動かすか、そしてエンタープライズ導入の相談のタイミング。
---

# スタックの選び方

今の用途に合う、いちばん小さなスタックを選んでください。どのスタックも同じ API と同じメッセージ
([qaechi-contracts](modules.md#contracts))を使うので、上の段階へ移ってもアプリケーションのコードは
変わりません。

| | Library | Lite | Scale | Batch | Enterprise |
|---|---|---|---|---|---|
| **対象** | Python アプリ 1 つ | チーム、PoC、社内ツール | 複数システム、常時大量 | 大量の一括処理や夜間処理 | 基幹業務 |
| **処理量** | 数件ずつ | 1 日数千件まで | 1 日数万件以上 | 1 回数十万件 | 制限なし |
| **動かすもの** | なし | パーサー 1 つとダッシュボード | API、ワーカー、Kafka、DB、sink | コーディネーター、ワーカー、Kafka、ストレージ | Scale に outbox、CDC、Kubernetes |
| **サーバー** | アプリと同じ | 小さなサーバー 1 台 | 大きなサーバー 1 台または複数 | 複数、実行中のみ | 自社基盤 |
| **状態** | 利用可能 | 利用可能 | 利用可能 | 予定 | [お問い合わせ](enterprise.md) |

## 最小要件 { #requirements }

| | Library | Lite | Scale、サーバー 1 台 | Scale、本番 |
|---|---|---|---|---|
| **OS** | Linux、macOS、Windows | 64 ビット Linux、x86_64 または arm64: Ubuntu 22.04+、Debian 12+、RHEL や Rocky 9+(開発用に macOS、WSL 2 の Windows) | Lite と同じ | 同じ、または Kubernetes 1.30+ |
| **Python** | 3.11 以上(3.11、3.12、3.13 でテスト) | 不要: イメージに Python 3.13 を同梱 | 不要 | 不要 |
| **コンテナ** | なし | Docker Engine 27+ と Compose v2 | Docker Engine 27+ と Compose v2 | Docker または Kubernetes 1.30+ |
| **CPU** | 1 vCPU | 2 vCPU(推奨 4) | 4 vCPU(推奨 8) | コンポーネントごと、[導入とサーバー](deploy.md#by-component-production)を参照 |
| **メモリ** | 1 GB | 4 GB(推奨 8) | 8 GB(推奨 16) | コンポーネントごと |
| **ディスク** | 空き 1 GB | SSD 20 GB(推奨 50) | SSD 50 GB(推奨 100) | コンポーネントごと、SSD |
| **ネットワーク** | LLM 経路を使うときだけ LLM エンドポイント | ビルド時に PyPI と Docker Hub を追加 | Lite と同じ | 同じ、マネージドの Kafka と DB を使うならその接続先 |

パーサー経路を基準にした目安です。大きな PDF はワーカーあたりのメモリが多く必要です。自社の文書で
[qaechi-stack](https://github.com/qaechi/qaechi-stack) の `scripts/loadtest.py` を実行して確認してください。
ポート、配置、本番の構成: [導入とサーバー](deploy.md)

## Library { #library }

**使う場面:** Python アプリケーション 1 つが自分で文書を解析し、結果を待ちます。

<div class="qaechi-diagram" data-hint="横にスクロールして図全体を表示" markdown>

```mermaid
flowchart LR
  app["Python アプリ"] -- "qp.parse(file)" --> lib["qaechi-parser<br/>(同じプロセス内)"]
  lib --> res["引用とページ<br/>つきの値"]
  res --> app
```

</div>

1. `pip install "qaechi-parser[parse]"`(LLM 抽出には `llm` を追加)。
2. `qaechi.parser.parse_file(path, doc_type)` を呼ぶと `Extraction` が返ります。
3. 好きな場所に保存します。

ほかに動かすものはありません。ほかの言語やサービスから使いたいとき、処理量や品質をダッシュボードで
見たいときは Lite に移りましょう。

## Lite { #lite }

**使う場面:** 複数のアプリや小さなチームが HTTP で文書を送り、パーサーの動きを見たいとき。

<div class="qaechi-diagram" data-hint="横にスクロールして図全体を表示" markdown>

```mermaid
flowchart LR
  subgraph yours["自社側"]
    app["任意の言語のアプリ"]
  end
  subgraph lite["Lite スタック、サーバー 1 台"]
    api["qaechi-parser<br/>HTTP サービス"]
    obs["メトリクス、トレース、<br/>Grafana ダッシュボード"]
  end
  app -- "1. POST /jobs" --> api
  api -- "2. すぐに jobId" --> app
  app -- "3. GET /jobs/{id}, /results/{id}" --> api
  api -. "メトリクスとトレース" .-> obs
```

</div>

1. アプリがジョブを送るとすぐにジョブ ID が返り、解析はバックグラウンドで進みます。
2. ジョブの状態を確認してから結果を読みます。すべての値に引用とページがついています。
3. ダッシュボードで毎分のジョブ数、p95、根拠が確認された値の割合を見られます。

**実行:** [qaechi-stack](https://github.com/qaechi/qaechi-stack) の `stacks/lite`。結果は初期設定では
メモリに置かれ、`QAECHI_DATABASE_URL` を設定すると PostgreSQL、MySQL、MongoDB に保存します。

## Scale { #scale }

**使う場面:** 複数のシステムから一日中文書が届き、1 プロセスでは追いつかない、または結果をポーリング
なしで自社 DB に入れたいとき。

<div class="qaechi-diagram" data-hint="横にスクロールして図全体を表示" markdown>

```mermaid
flowchart LR
  app["自社アプリ"]
  db[("自社データベース<br/>PostgreSQL, Supabase,<br/>MySQL, MongoDB<br/>または webhook")]
  subgraph scale["Scale スタック"]
    api["parser API"]
    jobs[("Kafka<br/>ジョブ")]
    w["ワーカー x N"]
    results[("Kafka<br/>結果")]
    sink["qaechi-sink"]
  end
  app -- "1. POST /jobs" --> api
  api -- "2. 発行" --> jobs
  jobs --> w
  w -- "3. 結果イベント" --> results
  results --> sink
  sink -- "4. 値と根拠" --> db
```

</div>

1. アプリはこれまでどおりジョブを送ります。API がジョブを保存して Kafka に発行します。
2. ワーカープロセスが並列に解析します。速くしたければレプリカを増やします。
3. 完了したジョブごとに結果イベントが出ます。どのサービスでも購読できます。
4. **qaechi-sink** が値、ページ、引用を自社 DB に書き込むか、webhook を呼び出します。
5. アプリはいつもデータを読んでいる場所で結果を読みます。

再配信されたメッセージはスキップし、処理中に落ちたジョブは決まった回数だけ再試行し、読めない
メッセージは dead-letter トピックへ送ります。詳しくは [仕組み](how-it-works.md#scale)。

**実行:** [qaechi-stack](https://github.com/qaechi/qaechi-stack) の `stacks/scale`。本番ではマネージドの
Kafka(例: Amazon MSK)とマネージド DB に接続してください。

## Batch <span class="badge badge--plan">予定</span> { #batch }

**使う場面:** 大量の文書を一度に、または毎晩取り込むとき。例: RAG インデックスの構築。

<div class="qaechi-diagram" data-hint="横にスクロールして図全体を表示" markdown>

```mermaid
flowchart LR
  m["マニフェスト<br/>(10 万ファイル)"] --> c["バッチコーディネーター"]
  c -- "分割" --> jobs[("Kafka ジョブ")]
  jobs --> w["ワーカー x N<br/>(実行中だけ拡張)"]
  w --> results[("結果")]
  results --> c
  results --> sink["sink"] --> out[("Parquet, pgvector,<br/>自社 DB")]
  c --> rep["進捗と<br/>最終レポート"]
```

</div>

Scale と同じワーカーと sink に、マニフェストを分割して進捗を追い、レポートを書くコーディネーターを
加えます。段階 C で提供します。

## Enterprise { #enterprise }

**使う場面:** 解析リクエストが業務トランザクション(注文、請求、契約)の一部で絶対に失えないとき、
またはデータを社外に出せないとき。

<div class="qaechi-diagram" data-hint="横にスクロールして図全体を表示" markdown>

```mermaid
flowchart LR
  subgraph svc["自社サービス、1 トランザクション"]
    biz["業務レコード<br/>(注文、請求)"]
    out["outbox レコード<br/>(解析リクエスト)"]
  end
  svc --> cdc["CDC relay<br/>(Eventuate, Debezium)"]
  cdc --> jobs[("Kafka ジョブ")]
  jobs --> w["ワーカー x N"]
  w --> results[("結果")]
  results --> sink["sink"] --> back[("自社 DB")]
```

</div>

業務の変更と解析リクエストが一緒にコミットされ、CDC がリクエストを発行します。二重書き込みがないので、
失われるリクエストもありません。社内 LLM、キューの滞留に応じて自動スケールする Kubernetes、ELK を
加えます。[お問い合わせ](enterprise.md)
