---
title: 導入効果
description: AI はドキュメントを読めても、何を読んだかを証明できません。qaechi はすべての値を引用とページとともに返し、原文と照合し、自社のインフラで動きます。
---

# qaechi の導入効果

## AI はドキュメントを読めます。でも、何を読んだかは証明できません。

抽出はデモでは簡単でも、信頼するのは難しいものです。モデルが合計、日付、取引先名を返しても、結局
誰かが PDF を開いて確かめる必要があります。誰も確かめなければ、誤った数字が請求書、契約システム、
RAG の回答に入り込みます。**業務データで「たぶん正しい」では足りません。**

qaechi は逆の考え方で作られています。**根拠のない値は返しません。**

## qaechi が違う点

<div class="grid cards" markdown>

-   **すべての値に根拠**

    ---

    すべての値が原文の引用とページとともに返ります。レビュー担当者は文書全体ではなく 1 行だけを
    確認すれば済みます。

-   **信じずに確かめる**

    ---

    引用が本当に原文にあるかを qaechi が照合します。モデルが作った引用には印がつき、根拠を示せない
    値は推測せずに空欄にします。

-   **効率を前提にした設計**

    ---

    文書ごとに qaechi が持つ最も効率のよい方法で読むので、コストは低く、結果は安定します。どの値も
    根拠の引用が必須です。

-   **ノート PC からクラスターまで同じ API**

    ---

    Python ライブラリ、HTTP サービス、Kafka ワーカープールで、リクエストと結果の形式は同じです。
    拡張は設定の変更であり、作り直しではありません。

-   **自社のインフラ**

    ---

    自社の DB(PostgreSQL、Supabase、MySQL、MongoDB)、自社のクラウドやデータセンター、社内モデルを
    含む自社のモデル。Apache-2.0 なので特定ベンダーに縛られません。

-   **測れる品質**

    ---

    ダッシュボードは件数と速さだけでなく**正確さ**、つまり根拠が確認された値の割合を示します。
    モデルやプロンプトを変えて下がれば、すぐにわかります。

</div>

## 設計で保証していること

<div class="qaechi-facts" markdown>

<div markdown>
**すべての値**

引用とページがあるか、空欄
</div>

<div markdown>
**あらゆる文書**

定型でも非定型でも
</div>

<div markdown>
**API は 1 つ**

ライブラリ、Lite、Scale で共通
</div>

<div markdown>
**書き込み先 4 種**

PostgreSQL、MySQL、MongoDB、webhook
</div>

<div markdown>
**Apache-2.0**

すべてのモジュールがオープンソース
</div>

<div markdown>
**署名つきリリース**

PyPI Trusted Publishing と来歴証明
</div>

</div>

## qaechi とよくある方法の比較

| | **qaechi** | LLM に直接プロンプト | OCR とテンプレート | クラウドの文書 AI サービス |
|---|---|---|---|---|
| 値ごとの根拠 | **引用とページ** | なし | フィールドの位置 | サービスによる |
| 根拠を原文と照合 | **する** | しない | 該当なし | まれ |
| 新しい書式にテンプレートなしで対応 | **可能** | 可能 | 不可: 書式ごとにテンプレート | 学習が必要なことが多い |
| 既知の書式のコスト | **低い**、書式ごとに最適化 | 文書ごとにトークン | 低い | ページごとの料金 |
| 自社ネットワーク内で実行 | **可能**、社内モデルで | セルフホストのモデルのみ | 可能 | 不可 |
| 結果を自社 DB へ | **標準機能** (sink) | 自作 | 自作 | そのサービスの API 経由 |
| 精度のモニタリング | **標準機能** (根拠ダッシュボード) | 自作 | まれ | そのサービスのコンソール |
| ロックイン | **なし**、Apache-2.0 | モデルベンダー | テンプレートツール | 高い |

ほかの方法が悪いということではありません。値の一つひとつを信じる理由を示せるのは一つだけ、という
ことです。

## 本番運用のために

- **失わず、重複もしない。** ジョブは原子的に確保され、結果を保存してからオフセットをコミットし、
  読めないメッセージは理由とともに dead-letter トピックへ送ります。
- **結果は自社システムがすでに見ている場所へ。** sink がジョブ、値、ページ、引用を自社 DB に
  upsert するか、署名つきの webhook を呼び出します。
- **安全なサプライチェーン。** リリースは CI でビルドして署名します。すべてのコンテナイメージは
  バージョンを固定してスキャンし、修正可能な HIGH、CRITICAL の脆弱性があればビルドを失敗させます。
- **初期設定から非公開。** 文書の一時コピーはジョブごとに削除し、文書の本文はログに残さず、API は
  インターネットに公開する前提ではありません。
- **端から端まで見える。** OpenTelemetry のトレース 1 本が、API から Kafka を経てすべての処理段階まで
  文書を追跡します。

## 既存のスタックに合う

| | 連携できるもの |
|---|---|
| 言語 | Python ライブラリ、HTTP で Java、Node.js、TypeScript など、すべてのメッセージの JSON Schema |
| メッセージング | Apache Kafka、Amazon MSK などの Kafka 互換サービス |
| データベース | PostgreSQL、Supabase、Neon、Amazon RDS と Aurora、MySQL、MariaDB、MongoDB、Atlas、DocumentDB |
| ストレージと検索 | AWS S3 と S3 互換ストレージ(SeaweedFS、Ceph、Cloudflare R2)、DuckDB、Athena、Spark 向けの Parquet、RAG 向けの pgvector |
| スケジューリング | Apache Airflow(サンプル DAG)、cron などあらゆるスクリプトから batch CLI と HTTP API で |
| モデル | ローカルモデル (Ollama)、OpenAI 互換エンドポイント、Claude、Azure OpenAI。判定には別のモデルも使えます |
| 可観測性 | OpenTelemetry: Grafana、Prometheus、VictoriaMetrics、Tempo、Elastic、Datadog など |
| デプロイ | 現在は Docker Compose、エンタープライズでは Helm と自動スケールつきの Kubernetes |

## 評価してみませんか

<div class="qaechi-actions" markdown style="justify-content:flex-start">
[スタック選定](stacks.md){ .md-button .md-button--primary }
[パーサーを試す](https://qaechi.github.io/qaechi-parser/){ .md-button }
[お問い合わせ](enterprise.md){ .md-button }
</div>
