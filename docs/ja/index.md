---
title: qaechi Foundation
og_title: qaechi — 根拠検証型ドキュメント抽出エンジン
description: 根拠つきのドキュメント抽出オープンソース。抽出したすべての値が、原文の引用とページとともに返ります。ライブラリから始めて、アプリを書き直さずに Kafka スタックまで拡張できます。
hide: [navigation, toc]
---

<div class="qaechi-hero" markdown>

<img class="qaechi-mark" src="../assets/brand/qaechi-avatar.svg" alt="qaechi ロゴ">

# qaechi

<p class="qaechi-say">読み方は「キャッチー」</p>

<p class="qaechi-tagline" lang="ja">値をキャッチして、<mark>領収書（根拠）</mark>まで残す。</p>

<p lang="ja">AI が取り出した値には、どれも領収書が付きます。エンジンが原文と照合し、評価モデルが根拠をもう一度採点するので、気になるときは書かれたページを開くだけです。</p>

<div class="qaechi-actions" markdown>
[:material-rocket-launch: クイックスタート (Lite)](start.md){ .md-button .md-button--primary }
[スタック選定](stacks.md){ .md-button }
[qaechi-parser ドキュメント](https://qaechi.github.io/qaechi-parser/){ .md-button }
</div>

<p class="qaechi-start-note">リリースタグを 1 つ取得して <code>.env</code> を埋めるだけで、全体が立ち上がります。</p>

<div class="qaechi-links" markdown>
[:fontawesome-brands-github:](https://github.com/qaechi "GitHub"){ aria-label="GitHub" }
[:fontawesome-brands-python:](https://pypi.org/project/qaechi-parser/ "PyPI"){ aria-label="PyPI" }
[:simple-apachemaven:](https://central.sonatype.com/namespace/io.github.qaechi "Maven Central"){ aria-label="Maven Central" }
[:fontawesome-brands-instagram:](https://www.instagram.com/legacyadaptor/ "Instagram @legacyadaptor"){ aria-label="Instagram @legacyadaptor" }
[:fontawesome-brands-threads:](https://www.threads.com/@legacyadaptor "Threads @legacyadaptor"){ aria-label="Threads @legacyadaptor" }
</div>

</div>

## 導入効果

AI はドキュメントを読めますが、どこを読んだのかは示せません。qaechi は**すべての値を原文の引用と
ページとともに**返し、その引用が本当に文書にあるかを確認し、根拠がなければ推測せずに空欄にします。

- **すべての値に根拠**、原文と照合して確認
- **定型でも非定型でも**、ひとつのエンジン、ひとつの結果形式
- Python ライブラリから Kafka ワーカープールまで**同じ API**
- **自社のインフラ**: 自社の DB、クラウド、モデル。Apache-2.0

[qaechi を選ぶ理由](why.md)

<!-- overview:start -->
<!-- Written by tools/make_overview.py: edit CARDS there. -->
<div class="qaechi-overview" data-label="qaechi スタック">
<img src="../assets/concept/qaechi-stack-library-ja.svg" alt="qaechi Library: 業務アプリが qaechi-parser を Python ライブラリとして読み込み、抽出したすべての値が根拠チェックを通り、確認できた値だけが RAG 索引と業務 DB に入ります" width="1090" height="680" loading="lazy" data-name="Library" data-tag="Python ライブラリ">
<img class="is-default" src="../assets/concept/qaechi-stack-lite-ja.svg" alt="qaechi Lite: サーバー 1 台に parser API とダッシュボードが加わり、業務アプリは API で抽出を依頼します" width="1090" height="680" loading="lazy" data-name="Lite" data-tag="サーバー 1 台で運用">
<img src="../assets/concept/qaechi-stack-scale-ja.svg" alt="qaechi Scale: Kafka、parser workers、qaechi-sink が加わって大量の処理を常時こなし、sink が業務 DB と RAG 索引に書き込みます" width="1090" height="680" loading="lazy" data-name="Scale" data-tag="大規模な常時処理">
<img src="../assets/concept/qaechi-stack-batch-ja.svg" alt="qaechi Batch: qaechi-batch がアーカイブ全体やクロールした Web ページを Kafka に流して実行ごとにレポートを作り、qaechi-sink は Parquet のデータレイクにも書き込みます" width="1090" height="680" loading="lazy" data-name="Batch" data-tag="アーカイブの一括処理">
<img src="../assets/concept/qaechi-stack-enterprise-ja.svg" alt="qaechi Enterprise: 業務トランザクションと一緒に commit された解析リクエストが CDC relay を通って欠けずに Kafka に届き、Kubernetes で自動スケールする parser workers が社内 LLM を使います。設定の詳細は表示しません" width="1090" height="680" loading="lazy" data-name="Enterprise" data-tag="トランザクション連携の大規模処理">
</div>
<!-- overview:end -->

## 小さく始めて、書き直さずに拡張

どのスタックも同じ API と同じメッセージを使うので、上の段階への移行は設定の変更であり、作り直しでは
ありません。

<div class="qaechi-stack-table" markdown>

| スタック | 対象 | 動かすもの |
|---|---|---|
| [Library](stacks.md#library) | Python アプリ 1 つ | なし: `pip install qaechi-parser` |
| [Lite](stacks.md#lite) | チーム、1 日数千件まで | 小さなサーバー 1 台でパーサーとダッシュボード |
| [Scale](stacks.md#scale) | 複数システム、常時大量 | API、ワーカー、Kafka、自社 DB、sink |
| [Batch](stacks.md#batch) | アーカイブ全体を一度に、または毎晩 | Scale に batch coordinator とオブジェクトストレージ |
| [Enterprise](enterprise.md) | 基幹業務、規制データ | Scale に 欠損のない業務連携、社内 LLM、Kubernetes |

</div>

スタックごとの最小 CPU、メモリ、ディスク、OS、Python のバージョン: [スタック選定](stacks.md#requirements)

## ドキュメントの流れ

<div class="qaechi-diagram" data-hint="左右にスクロールして図全体を表示" markdown>

```mermaid
flowchart LR
  A["アプリが<br/>文書を送る"] --> B["qaechi-parser が<br/>読んで抽出"]
  B --> C["値ごとに<br/>引用とページ"]
  C --> D{"確認または<br/>承認"}
  D --> E["自社 DB、<br/>ERP、RAG インデックス"]
```

</div>

パーサーは**提案**し、決めるのはアプリケーションです。根拠のない値は推測せず空欄で返します。
[アーキテクチャ](how-it-works.md)

## プロジェクト

| リポジトリ | 役割 |
|---|---|
| [qaechi-parser](https://github.com/qaechi/qaechi-parser) | 抽出エンジン: ライブラリ、CLI、HTTP サービス、Kafka ワーカー。PDF、PPTX、XLSX、DOCX、HWPX(韓国 Hancom Office)、HTML、CSV を読み、OCR を有効にするとスキャン文書と画像も読みます。値ごとに `quote` と `page` を返します。[ドキュメント](https://qaechi.github.io/qaechi-parser/)、[PyPI](https://pypi.org/project/qaechi-parser/) |
| [qaechi-stack](https://github.com/qaechi/qaechi-stack) | すぐ動く Lite、Scale スタック。Kafka、pgvector 入りの PostgreSQL、Redis、Grafana、任意の SeaweedFS データレイク、セキュリティスキャン、負荷テスト。リリースごとに検証済みのバージョンの組み合わせ |
| [qaechi-sink](https://github.com/qaechi/qaechi-sink) | 完了したジョブの値と根拠を PostgreSQL、Supabase、MySQL、MongoDB、webhook、S3 の Parquet ファイルに書き込み。RAG 用の根拠ベクトルを pgvector に書き、OpenTelemetry メトリクスを出力、[PyPI](https://pypi.org/project/qaechi-sink/) |
| [qaechi-batch](https://github.com/qaechi/qaechi-batch) | アーカイブ全体の抽出: 実行ごとにペース調整、再試行、レポートを担う coordinator と、スクリプトや Airflow から実行を始めるクライアントと CLI、Web ページをクロールして実行に渡すクローラー、[PyPI](https://pypi.org/project/qaechi-batch/)、[Batch スタック](stacks.md#batch) |
| [qaechi-contracts](https://github.com/qaechi/qaechi-contracts) | すべてのモジュールが使うメッセージと API のスキーマ(Python モデル、JSON Schema) |
| [qaechi-java](https://github.com/qaechi/qaechi-java) | Java 17 以上向けライブラリ: 契約のレコード、パーサー HTTP クライアント、トランザクショナルアウトボックス、それぞれの Spring Boot スターター。BOM ひとつでバージョンをそろえます。[Maven Central](https://central.sonatype.com/namespace/io.github.qaechi) |
| [qaechi-outbox](https://github.com/qaechi/qaechi-outbox) | 業務データの変更と解析リクエストを 1 つのトランザクションで保存 (PostgreSQL、MySQL) し、Kafka に届く前にリクエストが消えないようにします。Java のアウトボックスと同じテーブルを使います。[PyPI](https://pypi.org/project/qaechi-outbox/) |
| [qaechi-examples](https://github.com/qaechi/qaechi-examples) | Python、Node.js、TypeScript、Java のサンプルアプリと、qaechi-batch を定期実行する Airflow DAG(サイトをクロールする DAG を含む) |

## 連絡先

- 質問とアイデア: [GitHub Discussions](https://github.com/qaechi/qaechi-parser/discussions)
- バグと要望: [Issues](https://github.com/qaechi/qaechi-parser/issues/new/choose)
- セキュリティ: [非公開で報告](https://github.com/qaechi/qaechi-parser/security/advisories/new)
- 短い動画と新しい投稿: [Instagram](https://www.instagram.com/legacyadaptor/)、[Threads](https://www.threads.com/@legacyadaptor) (@legacyadaptor)
- エンタープライズ導入: [ceo.cntsoft@gmail.com](mailto:ceo.cntsoft@gmail.com?subject=qaechi%20enterprise)
