---
title: スタック選定
description: 処理量と運用環境に合わせた qaechi スタックの選定基準。スタックごとの最小要件、必要なモジュールとサーバー配置、エンタープライズ導入の相談時期。
---

# スタック選定

<p class="qaechi-motto">すべてのスタックが同じ API を使います。コードはそのまま、<mark>規模だけが変わります</mark>。</p>

現在の要件を満たす最小のスタックから始めてください。すべてのスタックが同じ API と同じメッセージ仕様
([qaechi-contracts](modules.md#contracts))を使うため、上位のスタックへ移行してもアプリケーションのコードは変わりません。

## スタック比較と最小要件 { #requirements }

<div class="qaechi-matrix" markdown="0">
<table>
<thead>
<tr><th>項目</th><th><a href="#library">Library</a></th><th><a href="#lite">Lite</a></th><th><a href="#scale">Scale</a></th><th><a href="#batch">Batch</a></th><th><a href="#enterprise">Enterprise</a></th></tr>
</thead>
<tbody>
<tr class="qaechi-matrix__group"><th colspan="6">概要</th></tr>
<tr><th>適用対象</th><td>単一の Python<br>アプリケーション</td><td>チーム業務、PoC、<br>社内ツール</td><td>複数システム連携、<br>常時大量処理</td><td>大量一括処理、<br>夜間取り込み</td><td>基幹業務プロセス</td></tr>
<tr><th>処理規模</th><td>都度処理</td><td>1 日数千件</td><td>1 日数万件以上</td><td>1 回数十万件</td><td>制限なし</td></tr>
<tr><th>構成要素</th><td>なし (ライブラリ)</td><td>パーサーサービス 1 つ、<br>ダッシュボード</td><td>API、ワーカー、Kafka、<br>DB、Redis、sink</td><td>コーディネーター、ワーカー、<br>Kafka、ストレージ</td><td>Scale 構成 + outbox、<br>CDC、Kubernetes</td></tr>
<tr><th>サーバー構成</th><td>既存のアプリケーション<br>サーバー</td><td>小型サーバー 1 台</td><td>大型サーバー 1 台、<br>または役割別の複数台</td><td>複数台<br>(実行中のみ)</td><td>自社基盤</td></tr>
<tr class="qaechi-matrix__group"><th colspan="6">最小要件 <span class="qaechi-matrix__note">(括弧内は推奨)</span></th></tr>
<tr><th>OS</th><td>Linux、macOS、Windows</td><td>64 ビット Linux<br>(x86_64、arm64)<br>Ubuntu 22.04+、<br>Debian 12+、Rocky 9+</td><td>Lite と同じ</td><td>Scale と同じ</td><td>Scale と同じ</td></tr>
<tr><th>Python</th><td>3.11 以上<br>(3.11〜3.13 で検証)</td><td>不要<br>(イメージに 3.13 を同梱)</td><td>不要</td><td>不要</td><td>不要</td></tr>
<tr><th>コンテナ</th><td>不要</td><td>Docker Engine 27+、<br>Compose v2</td><td>単一サーバー: Compose v2<br>本番: Kubernetes 1.30+</td><td>Docker または<br>Kubernetes 1.30+</td><td>Kubernetes 1.30+</td></tr>
<tr><th>CPU</th><td>1 vCPU (2)</td><td>2 vCPU (4)</td><td>単一サーバー: 4 vCPU (8)<br>本番: <a href="#scale-placement">コンポーネント別</a></td><td>コンポーネント別</td><td>コンポーネント別</td></tr>
<tr><th>メモリ</th><td>1 GB (2)</td><td>4 GB (8)</td><td>単一サーバー: 8 GB (16)<br>本番: コンポーネント別</td><td>コンポーネント別</td><td>コンポーネント別</td></tr>
<tr><th>ディスク</th><td>空き 1 GB</td><td>SSD 20 GB (50)</td><td>単一サーバー: SSD 50 GB (100)<br>本番: コンポーネント別</td><td>SSD、オブジェクト<br>ストレージ</td><td>SSD、永続ボリューム</td></tr>
<tr><th>ネットワーク</th><td>LLM エンドポイント<br>(任意)</td><td>+ ビルド時に<br>PyPI、Docker Hub</td><td>Lite と同じ、<br>マネージド Kafka・DB</td><td>Scale と同じ</td><td>閉域網に対応<br>(イメージミラー)</td></tr>
</tbody>
</table>
</div>

目安です。大きな PDF はワーカーあたりのメモリが多く必要なため、実際の文書で
[qaechi-stack](https://github.com/qaechi/qaechi-stack) の `scripts/loadtest.py` を実行して容量を見積もってください。
ポート、セキュリティ、コンポーネント別の本番サイジング: [導入・サーバー構成](deploy.md)。

## スタック別の必要モジュールと設置場所 { #modules-by-stack }

各セルは、そのモジュールを**どのサーバーに設置するか**を示します。`-` はそのスタックで使わないモジュールです。

<div class="qaechi-matrix" markdown="0">
<table>
<thead>
<tr><th>モジュール</th><th>Library</th><th>Lite</th><th>Scale</th><th>Batch</th><th>Enterprise</th></tr>
</thead>
<tbody>
<tr><th>qaechi-parser ライブラリ<span class="qaechi-matrix__kind">ライブラリ</span></th><td>アプリケーションサーバー<br>(プロセス内)</td><td>-</td><td>-</td><td>-</td><td>-</td></tr>
<tr><th>parser API<span class="qaechi-matrix__kind">サーバー</span></th><td>-</td><td>パーサーサーバー</td><td>API サーバー 2 台以上<br>(ロードバランサー配下)</td><td>API サーバー</td><td>Kubernetes Pod</td></tr>
<tr><th>parser worker<span class="qaechi-matrix__kind">サーバー</span></th><td>-</td><td>API に内蔵<br>(バックグラウンド処理)</td><td>ワーカーノード N 台</td><td>ワーカーノード<br>(実行中に拡張)</td><td>Kubernetes Pod<br>(KEDA で自動拡張)</td></tr>
<tr><th>qaechi-sink<span class="qaechi-matrix__kind">サーバー</span></th><td>-</td><td>-</td><td>DB に近いサーバー</td><td>DB に近いサーバー</td><td>Kubernetes Pod</td></tr>
<tr><th>qaechi-contracts<span class="qaechi-matrix__kind">ライブラリ</span></th><td>-</td><td>任意<br>(呼び出し側アプリ)</td><td>ジョブを発行する<br>サービス</td><td>ジョブを発行する<br>サービス</td><td>業務サービス</td></tr>
<tr><th>Kafka<span class="qaechi-matrix__kind">インフラ</span></th><td>-</td><td>-</td><td>メッセージングサーバー 3 台<br>またはマネージド (MSK)</td><td>Scale と共用</td><td>マネージド Kafka</td></tr>
<tr><th>ジョブストア DB<span class="qaechi-matrix__kind">インフラ</span></th><td>-</td><td>任意: パーサーサーバー<br>またはマネージド DB</td><td>DB サーバー<br>(プライマリ + スタンバイ)</td><td>Scale と共用</td><td>マネージド DB</td></tr>
<tr><th>Redis<span class="qaechi-matrix__kind">インフラ: 結果キャッシュ、<br>共有呼び出し制限</span></th><td>-</td><td>-</td><td>Redis サーバー 1 台<br>またはマネージド (ElastiCache)</td><td>Scale と共用</td><td>マネージド Redis</td></tr>
<tr><th>オブザーバビリティ<span class="qaechi-matrix__kind">インフラ: VictoriaMetrics、<br>Tempo、Grafana</span></th><td>-</td><td>パーサーサーバー</td><td>監視サーバー</td><td>監視サーバー</td><td>ELK または<br>自社の監視基盤</td></tr>
<tr><th>batch coordinator<span class="qaechi-matrix__kind">サーバー</span></th><td>-</td><td>-</td><td>API の隣<br>(任意)</td><td>常駐サービス<br>1 つ</td><td>-</td></tr>
<tr><th>オブジェクトストレージ<span class="qaechi-matrix__kind">インフラ: S3、<br>SeaweedFS (<code>lake</code>)</span></th><td>-</td><td>任意<br>(元文書)</td><td>任意: 元文書、<br>Parquet の結果</td><td>元文書、マニフェスト、<br>レポート、Parquet</td><td>自社のオブジェクトストレージ</td></tr>
<tr><th>outbox、CDC relay<span class="qaechi-matrix__kind">ライブラリ・サーバー</span></th><td>-</td><td>-</td><td>-</td><td>-</td><td>業務サービスサーバー、<br>CDC サーバー</td></tr>
</tbody>
</table>
</div>

モジュールごとのインストール方法と拡張方法: [モジュール構成](modules.md)。

## スタックごとの詳細 { #stack-details }

=== "Library"

    <span id="library"></span>

    **推奨環境:** 単一の Python アプリケーションが自ら文書を解析し、結果を同期的に受け取ります。

    <div class="qaechi-diagram" data-hint="左右にスクロールして図全体を表示" markdown>

    ```mermaid
    flowchart LR
      app["業務アプリケーション<br/>(Python)"] -- "parse_file(path)" --> lib["qaechi-parser<br/>(同一プロセス)"]
      lib --> res["引用とページ付きの値"]
      res --> app
    ```

    </div>

    1. `pip install "qaechi-parser[parse]"` でインストールします。LLM 抽出には `llm` を追加します。
    2. `qaechi.parser.parse_file(path, doc_type)` を呼び出すと `Extraction` が返ります。
    3. 結果を業務システムのストレージに保存します。

    <span id="library-placement"></span>**サーバー配置**

    | サーバー | 設置モジュール | 備考 |
    |---|---|---|
    | 既存のアプリケーションサーバー | 業務アプリケーション + `qaechi-parser[parse]` | 追加サーバー不要。アプリケーションのリソース内で動作 |
    | LLM エンドポイント (任意) | クラウドまたは社内 LLM | LLM を使う場合のみ |

    他言語のサービスから呼び出す必要がある場合や、処理量と品質をダッシュボードで管理したい場合は Lite へ移行してください。

=== "Lite"

    <span id="lite"></span>

    **推奨環境:** 複数のアプリケーションや小規模チームが HTTP で文書を送信し、処理状況を監視する必要があります。

    <div class="qaechi-diagram" data-hint="左右にスクロールして図全体を表示" markdown>

    ```mermaid
    flowchart LR
      subgraph yours["業務システム"]
        app["業務アプリケーション<br/>(言語不問)"]
      end
      subgraph lite["Lite スタック (サーバー 1 台)"]
        api["qaechi-parser<br/>HTTP サービス"]
        obs["メトリクス、トレース、<br/>Grafana ダッシュボード"]
      end
      app -- "1. POST /jobs" --> api
      api -- "2. jobId を即時返却" --> app
      app -- "3. GET /jobs/{id}, /results/{id}" --> api
      api -. "メトリクスとトレース" .-> obs
    ```

    </div>

    1. アプリケーションがジョブを登録するとジョブ ID がすぐに返り、解析はバックグラウンドで進みます。
    2. ジョブの状態を確認してから結果を取得します。すべての値に引用とページが付きます。
    3. ダッシュボードで毎分の処理件数、p95 レイテンシ、根拠確認済みの値の割合を監視します。

    <span id="lite-placement"></span>**サーバー配置**

    | サーバー | 設置モジュール | 仕様 |
    |---|---|---|
    | パーサーサーバー (1 台) | parser API (`qaechi-parser serve`)、VictoriaMetrics、Tempo、Grafana | 2 vCPU、4 GB、SSD 20 GB (推奨 4 vCPU、8 GB) |
    | DB (任意) | PostgreSQL、MySQL、MongoDB のいずれか | パーサーサーバーに同居、またはマネージド DB |
    | 業務アプリケーションサーバー | 既存のアプリケーション (HTTP 呼び出しのみ) | 追加インストールなし |

    **構築方法:** [クイックスタート](start.md)のとおりに進めてください。[qaechi-stack](https://github.com/qaechi/qaechi-stack) の `stacks/lite`。結果は初期設定ではメモリに
    保持され、`QAECHI_DATABASE_URL` を設定すると PostgreSQL、MySQL、MongoDB に永続化されます。

=== "Scale"

    <span id="scale"></span>

    **推奨環境:** 複数のシステムから文書が常時流入し 1 プロセスでは処理が追いつかない場合、または結果を
    ポーリングなしで業務 DB に直接取り込む必要がある場合。

    <div class="qaechi-diagram" data-hint="左右にスクロールして図全体を表示" markdown>

    ```mermaid
    flowchart TB
      subgraph intake["① ジョブ受付"]
        direction LR
        app["業務アプリケーション"] -- "POST /jobs" --> api["parser API"] -- "発行" --> jobs[("Kafka<br/>ジョブトピック")]
      end
      subgraph proc["② 並列処理と結果の取り込み"]
        direction LR
        w["parser worker × N"] -- "結果イベント" --> results[("Kafka<br/>結果トピック")] --> sink["qaechi-sink"] -- "値と根拠" --> db[("業務 DB<br/>PostgreSQL (pgvector)、Supabase、<br/>MySQL、MongoDB、webhook、<br/>S3 の Parquet")]
      end
      intake --> proc
    ```

    </div>

    1. アプリケーションは Lite と同じ方法でジョブを登録します。API がジョブを保存し、Kafka に発行します。
    2. ワーカープロセスが並列で解析します。処理量はレプリカ数で調整します。
    3. ジョブが完了するたびに結果イベントが発行され、他のサービスも購読できます。
    4. **qaechi-sink** が値、ページ、引用を業務 DB に書き込むか、webhook を呼び出すか、S3 に Parquet ファイルとして書き出します。`vectors` を有効にすると、
       検証済みの値ごとに根拠ベクトルを pgvector に保存し、検索結果が出典を引用できます。
    5. アプリケーションは普段データを参照している場所から結果を参照します。

    再配信されたメッセージはスキップし、処理中に中断したジョブは決められた回数まで再試行し、処理できない
    メッセージは dead-letter トピックへ送ります。詳細: [アーキテクチャ](how-it-works.md#scale)。

    ??? info "サーバー配置 (本番環境)"

        <span id="scale-placement"></span>

        | サーバーの役割 | 設置モジュール | インスタンスあたり | 台数 |
        |---|---|---|---|
        | API サーバー | parser API | 1 vCPU、1 GB | 2 台以上、ロードバランサー配下 |
        | ワーカーノード | parser worker (`qaechi-parser worker`) | プロセスあたり 1 vCPU、1〜2 GB | 必要数 (ジョブトピックのパーティション数まで) |
        | メッセージングサーバー | Kafka 4.4 (KRaft) | 2 vCPU、8 GB、SSD 100 GB | 3 台、またはマネージド (Amazon MSK) |
        | DB サーバー | PostgreSQL、MySQL、MongoDB (ジョブストアと取り込み先) | 2 vCPU、8 GB、SSD 50 GB | プライマリ + スタンバイ、またはマネージド |
        | キャッシュサーバー | Redis 7+ または互換サーバー (結果キャッシュと共有 LLM 呼び出し制限) | 1 vCPU、2 GB | 1 台、またはマネージド (Amazon ElastiCache) |
        | 取り込みサーバー | qaechi-sink (DB と同じネットワーク) | 0.5 vCPU、512 MB | 1〜2 台 |
        | 監視サーバー | VictoriaMetrics、Tempo、Grafana | 2 vCPU、4 GB、SSD 50 GB | 1 台 |

    PoC や中規模であれば、上記すべてを 1 台のサーバー (4 vCPU、8 GB、SSD 50 GB 以上) 上の Compose 1 つで運用できます。

    **構築方法:** [qaechi-stack](https://github.com/qaechi/qaechi-stack) の `stacks/scale`。本番環境ではマネージド
    Kafka (例: Amazon MSK)、マネージド DB、マネージド Redis (例: Amazon ElastiCache) の利用を推奨します。

=== "Batch"

    <span id="batch"></span>

    **推奨環境:** 大量の文書を一括で、または毎晩取り込みます。例: RAG インデックスの構築。

    <div class="qaechi-diagram" data-hint="左右にスクロールして図全体を表示" markdown>

    ```mermaid
    flowchart LR
      t["CLI、POST /runs<br/>または Airflow"] --> c
      m["マニフェストまたはフォルダ<br/>(10 万ファイル、s3:// または dir:)"] --> c["batch coordinator"]
      c -- "ペース調整、再試行" --> jobs[("Kafka ジョブ")]
      jobs --> w["ワーカー × N<br/>(実行中に拡張)"]
      w --> results[("結果")]
      results --> c
      results --> sink["sink"] --> out[("Parquet、pgvector、<br/>業務 DB")]
      c --> rep["進捗、Grafana、<br/>最終レポート"]
    ```

    </div>

    Scale と同じワーカーと sink に、マニフェストを分割し、進捗を追跡し、レポート(JSON、CSV、HTML)を作成するコーディネーターを
    加えます。コーディネーターは HTTP API で実行を受け付ける常駐サービス 1 つ(`qaechi-batch serve`、PyPI 0.2.0 から)で、
    [qaechi-stack](https://github.com/qaechi/qaechi-stack) の `stacks/scale` に含まれています。Batch 構成は、Scale 構成にコーディネーターを加え、
    実行中だけワーカーを増やした形です。

    実行の流れ:

    1. マニフェストを**投入**します。文書の一覧(JSONL、CSV)またはフォルダ(`s3://bucket/prefix/`、
       `dir:/path/`)に、run spec を添えます。run spec には既定の `docType` とフィールド、ファイル
       パターンごとのルール、再試行、同時にキューに入れる文書数、`failThreshold` を指定します。
       `incremental` を有効にすると、以前の実行で処理済みのファイルはスキップします。
    2. コーディネーターはワーカーが処理できるペースで文書を jobs トピックに**発行**し、失敗はエラー
       コードごとに**再試行**します(タイムアウトや呼び出し制限は再試行し、存在しない・読めないファイルは
       再試行しません)。
    3. `qaechi-batch status <runId>` で進捗、処理速度、残り時間を確認し、一時停止、再開、キャンセルが
       でき、失敗した文書だけを `retry-failed` で再投入します。Grafana の **Qaechi: batch runs**
       ダッシュボードで、すべての実行のフロー、品質、取り込み状況を確認できます。
    4. 実行は `succeeded` で終わるか、最終的に失敗した文書の割合が `failThreshold` を超えると
       `completed_with_failures` で終わります。**レポート**(JSON、CSV、HTML)にすべての失敗とエラー
       コードが残ります。

    実行は CLI、HTTP(`POST /runs`)、Python の `BatchClient`(`pip install qaechi-batch`、クライアント
    のみ)から開始します。定期実行には、deferrable operator と夜間・backfill の DAG を含む
    [Airflow のサンプル](https://github.com/qaechi/qaechi-examples/tree/main/batch/airflow)があります。qaechi-stack の `lake` プロファイルを有効にすると
    SeaweedFS のオブジェクトストレージが加わり、元文書、マニフェスト、レポートを `s3://` に置き、
    すべての結果を Parquet で保存します。

    ??? info "サーバー配置"

        <span id="batch-placement"></span>

        | サーバーの役割 | 設置モジュール | 備考 |
        |---|---|---|
        | コーディネーター | batch coordinator (`qaechi-batch serve`) | 常駐サービス 1 つ。状態は DB にあるため、再起動しても実行を続きから再開 |
        | ワーカーノード | parser worker | 実行中のみ拡張し、終了後に縮小 |
        | メッセージング、DB、取り込み | Kafka、DB、qaechi-sink | Scale 構成と共用可能 |
        | ストレージ | S3 または S3 互換オブジェクトストレージ(qaechi-stack では SeaweedFS)、Parquet、pgvector を使う PostgreSQL | 元文書、マニフェスト、レポート、取り込み結果を保管 |

=== "Enterprise"

    <span id="enterprise"></span>

    **推奨環境:** 解析リクエストが業務トランザクション (注文、請求、契約) の一部で欠落が許されない場合、または
    データを社内ネットワークの外に出せない場合。

    <div class="qaechi-diagram" data-hint="左右にスクロールして図全体を表示" markdown>

    ```mermaid
    flowchart TB
      subgraph svc["① 業務トランザクション (単一コミット)"]
        direction LR
        biz["業務データ<br/>(注文、請求)"] ~~~ out["outbox レコード<br/>(解析リクエスト)"]
      end
      subgraph relay["② リクエストの中継"]
        direction LR
        cdc["CDC relay<br/>(Eventuate、Debezium)"] --> jobs[("Kafka<br/>ジョブトピック")]
      end
      subgraph proc["③ 処理と取り込み"]
        direction LR
        w["parser worker × N"] --> results[("結果トピック")] --> sink["qaechi-sink"] --> back[("業務 DB")]
      end
      svc --> relay --> proc
    ```

    </div>

    業務データの変更と解析リクエストが 1 つのトランザクションでコミットされ、CDC がリクエストを発行します。
    二重書き込みがないため、リクエストが失われません。さらに社内 LLM、キューの滞留に応じて自動拡張する
    Kubernetes、ELK を加えます。[お問い合わせ](enterprise.md)

    ??? info "サーバー配置"

        <span id="enterprise-placement"></span>

        | サーバーの役割 | 設置モジュール | 備考 |
        |---|---|---|
        | 業務サービスサーバー | 業務アプリケーション + qaechi-outbox | outbox テーブルは業務 DB と同じトランザクション |
        | CDC サーバー | Eventuate または Debezium | 業務 DB の outbox を Kafka へ中継 |
        | Kubernetes クラスター | parser API、parser worker (KEDA)、qaechi-sink | Helm チャート |
        | メッセージング、DB | マネージド Kafka、マネージド DB | 自社クラウドまたはデータセンター |
        | 推論サーバー | 社内 LLM (GPU または CPU) | 外部への通信なし |
        | 監視 | ELK または自社の監視基盤 | OpenTelemetry で連携 |
