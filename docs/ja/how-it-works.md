---
title: アーキテクチャ
description: qaechi が解く問題とその方法。すべての値の根拠、定型と非定型の文書をひとつのエンジンで、大量処理のためのキューとワーカープール、業務トランザクションのための outbox。
---

# アーキテクチャ

## 問題: 確かめられない値

多くの抽出ツールや LLM のプロンプトは、数字や名前を返しても、それがどこから来たかは示しません。
誰かが文書を開いて確かめる必要があり、誰も確かめなければ誤った値が請求書、契約システム、RAG の回答に
流れていきます。

## 根拠を第一に

qaechi-parser はすべての値を**原文の引用とページとともに**返し、その引用が本当に文書にあるかを確認
します。根拠を示せない値は推測せずに空欄にします。

<div class="qaechi-diagram" data-hint="左右にスクロールして図全体を表示" markdown>

```mermaid
flowchart LR
  doc["文書<br/>(PDF, PPTX, XLSX, CSV)"] --> ex["抽出"]
  ex --> v["値: 1,225,000<br/>ページ: 3<br/>引用: 'Total 1,225,000'"]
  v --> chk{"引用は文書に<br/>あるか?"}
  chk -- "はい" --> ok["確認済み"]
  chk -- "いいえ" --> bad["印をつけ、信用しない"]
```

</div>

何を受け入れるかはアプリケーションが決めます。確認済みの値はそのまま流し、残りは人に回せば済みます。

## どんな文書も、ひとつの結果に

決まった書式の文書も自由記述の文書も、同じエンジンに入り、同じ形で返ります。すべての値に原文の引用と
ページがつき、原文と照合されます。

<div class="qaechi-diagram" data-hint="左右にスクロールして図全体を表示" markdown>

```mermaid
flowchart LR
  in["定型または<br/>非定型の文書"] --> x["qaechi-parser<br/>抽出"]
  x --> g["根拠チェック"] --> r["根拠つきの結果"]
```

</div>

## 問題: 処理量 { #scale }

1 プロセスは一度に 1 文書しか処理できず、数分かかる応答を待つリクエストは呼び出し側を止めてしまいます。
複数のシステムから一日中文書が届くなら、仕事をすぐに受け付けて多くのワーカーに分け、しかも一つも
失わず、重複させない必要があります。

## キューとワーカープール

キューモードでは、API はジョブを受け付けて Kafka に発行するだけです。ワーカープロセスが並列にジョブを
取り、速くしたければレプリカを増やします。

<div class="qaechi-diagram" data-hint="左右にスクロールして図全体を表示" markdown>

```mermaid
sequenceDiagram
  participant App as アプリ
  participant API as parser API
  participant K as Kafka
  participant W as ワーカー
  participant DB as ジョブストア
  App->>API: POST /jobs
  API->>DB: ジョブ待機
  API->>K: ジョブメッセージ
  API-->>App: 202 jobId
  K->>W: 配信
  W->>DB: 確保(1 回だけ)
  W->>W: 根拠つきで解析
  W->>DB: 結果を保存
  W->>K: 結果イベント
  W->>K: オフセットをコミット
```

</div>

安全な理由:

- **1 回だけ確保。** ワーカーは解析の前にジョブを原子的に確保するので、2 回配信されたメッセージは
  スキップされます。
- **保存してからコミット。** ワーカーが途中で落ちると Kafka が再配信し、何度か失敗すると無限に
  繰り返さず失敗として記録します。
- **Dead-letter トピック。** 誰も読めないメッセージは理由とともに別に置き、延々と再試行しません。
- **トレースは 1 本。** W3C `traceparent` がメッセージに載るので、リクエスト、キュー、すべての処理段階を
  1 本のトレースで見られます。

## 結果を自社システムへ

結果のポーリングもスケールしません。完了したジョブごとに**結果イベント**が発行され、**qaechi-sink** が
それを運用中の DB の行に変えます。PostgreSQL(Supabase を含む)、MySQL、MongoDB、または自社の webhook
です。データレイクなら S3 やフォルダに Parquet ファイルとして書き出し、DuckDB、Athena、Spark から
そのまま読めるようにもできます。RAG 向けには、検証済みの値ごとに**根拠ベクトル**を引用とページと
ともに pgvector 入りの PostgreSQL に保存するため、検索結果ごとに出典を示せます。

<div class="qaechi-diagram" data-hint="左右にスクロールして図全体を表示" markdown>

```mermaid
flowchart LR
  r[("結果イベント")] --> s["qaechi-sink"]
  s -- "GET /results/{id}" --> p["parser API"]
  s -- "upsert" --> db[("自社テーブル:<br/>extractions,<br/>extraction_values")]
  s -- "Parquet" --> lake[("データレイク<br/>S3 またはフォルダ")]
  s -- "検証済みの値を埋め込み" --> vec[("根拠ベクトル<br/>pgvector")]
  r --> other["ほかの購読者:<br/>検索インデックス、通知"]
```

</div>

書き込みは upsert なので、再配信されたイベントは何も変えません。書き込みに失敗すれば再試行し、それでも
だめなら dead-letter トピックに送ります。

失敗したジョブのイベントには `errorCode`(`source_not_found`、`timeout`、`rate_limited` など)も入るので、
プログラムは再試行しても無駄な文書と、再試行する価値のある文書を見分けられます。

## 問題: 二重書き込み

解析リクエストが業務の変更に属する場合、たとえば新しい契約書を読む必要があるとき、サービスは契約を
保存し、**同時に**リクエストを発行しなければなりません。別々に行うと、その間の障害でどちらかを失います。
DB と Kafka をまたぐ分散トランザクションは選択肢になりません。

## Transactional outbox と CDC

サービスは業務レコードと **outbox** レコードを 1 つのローカルトランザクションで書きます。CDC relay が
outbox を読んで Kafka に発行します。両方起きるか、どちらも起きないかのどちらかです。

<div class="qaechi-diagram" data-hint="左右にスクロールして図全体を表示" markdown>

```mermaid
sequenceDiagram
  participant S as 自社サービス
  participant DB as 自社 DB
  participant R as CDC relay
  participant K as Kafka
  S->>DB: BEGIN
  S->>DB: 契約を保存
  S->>DB: outbox を保存(解析リクエスト)
  S->>DB: COMMIT
  R->>DB: 新しい outbox を読む
  R->>K: ジョブメッセージを発行
```

</div>

Spring Boot と Python 向けの outbox starter は [エンタープライズ](enterprise.md) の段階に含まれます。
発行するジョブメッセージは API と同じ[契約](modules.md#contracts)なので、ワーカーには違いがわかりません。

## すべてを見渡す

すべてのモジュールが OpenTelemetry のメトリクスとトレースを出力します。付属の Grafana ダッシュボードは
3 つの問いに答えます。どれだけ多く、どれだけ速く、そして**どれだけ正確に**、つまり根拠が確認された
値の割合です。モデルやプロンプトを変えたあとに割合が下がれば、すぐにわかります。

| ダッシュボード | 表示する内容 |
|---|---|
| **Qaechi: parser overview** | 処理量、レイテンシ、根拠の品質、トレース、Scale ではキューとバッチ実行の概要 |
| **Qaechi: batch runs** | 実行ごとの流れ、品質(失敗率、再試行、タイムアウト)、sink の取り込み、coordinator の状態、実行ごとの詳細 |

qaechi-sink も独自のメトリクスを出力します。書き込んだイベント、スキップしたイベント、dead-letter トピックに
送ったイベント、再試行、flush 時間、書き込んだベクトル数です。
