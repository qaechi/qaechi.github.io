---
title: 導入・サーバー構成
description: qaechi のためのサーバー準備、モジュールごとの実行場所、スタックごとの最小構成と推奨構成、対応データベース。
---

# 導入・サーバー構成

## サーバーの準備

| | 要件 |
|---|---|
| **OS** | 64 ビット Linux、x86_64 または arm64: Ubuntu 24.04 LTS、Debian 13、RHEL や Rocky 9 など。開発用に macOS、Windows(WSL 2) |
| **コンテナ** | サーバー 1 台なら Docker Engine 27+ と Compose v2、クラスターなら Kubernetes 1.30+ |
| **Python** | 3.11 から 3.13。イメージを使わずパッケージを直接インストールする場合のみ |
| **外部通信** | ビルド時に PyPI と Docker Hub、LLM を使うなら LLM エンドポイント。ほかにはなし |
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

## モジュールごとの実行場所

| モジュール | 種類 | インストール | 一般的な配置 |
|---|---|---|---|
| qaechi-parser(ライブラリ) | ライブラリ | `pip install qaechi-parser` | Python アプリ内 |
| parser API | サーバー | qaechi-stack のイメージ、または `pip install "qaechi-parser[server,...]"` | アプリのネットワーク、ゲートウェイの背後 |
| parser ワーカー | サーバー | 同じイメージ、コマンド `qaechi-parser worker` | CPU ノード。レプリカで拡張 |
| qaechi-sink | サーバー | qaechi-stack のイメージ、または `pip install "qaechi-sink[kafka,...]"` | 自社 DB の近く |
| Kafka | インフラ | Apache Kafka 4.4(KRaft)または Amazon MSK などのマネージドサービス | プライベートサブネット |
| 元の文書 | インフラ | フォルダ、HTTP オブジェクトストア、または `qaechi-parser[s3]` で AWS S3 と S3 互換ストレージ (MinIO、Cloudflare R2) | API とすべてのワーカーから読める場所 |
| ジョブストア | インフラ | PostgreSQL、MySQL、MongoDB。セルフホストまたはマネージド | プライベートサブネット |
| 結果キャッシュと呼び出し制限 | インフラ | Redis 7+ または互換サーバー (Valkey、Amazon ElastiCache)。API とすべてのワーカーで共有 | プライベートサブネット |
| 可観測性 | インフラ | VictoriaMetrics、Tempo、Grafana(qaechi-stack に同梱)または自社の OTLP バックエンド | 運用ネットワーク |

## サーバー構成

目安です。非常に大きな PDF はワーカーあたりのメモリが多く必要です。
自社の文書で qaechi-stack の `scripts/loadtest.py` を実行して確認してください。

### スタックごと

| スタック | 最小 | 推奨 | 備考 |
|---|---|---|---|
| Library | 1 vCPU、1 GB RAM | 2 vCPU、2 GB | アプリのリソースの範囲内 |
| Lite(サーバー 1 台) | 2 vCPU、4 GB RAM、SSD 20 GB | 4 vCPU、8 GB、50 GB | パーサー、VictoriaMetrics、Tempo、Grafana |
| Scale(サーバー 1 台) | 4 vCPU、8 GB RAM、SSD 50 GB | 8 vCPU、16 GB、100 GB | Compose 1 つですべて。PoC と中規模向け |
| Scale(本番) | 下の表 | | 複数サーバーやクラスターに分割 |

### コンポーネントごと、本番 { #by-component-production }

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

## スタックの実行

```bash
git clone https://github.com/qaechi/qaechi-stack && cd qaechi-stack
cp .env.example .env        # パスワードと内部トークンを設定
docker compose --env-file versions.env --env-file .env -f stacks/scale/docker-compose.yml up -d --build --wait
scripts/smoke.sh scale
```

## セキュリティチェック

- parser API をインターネットに公開しないでください。内部トークンを持つ呼び出し元を信頼するので、
  前段に自社の認証を置いてください。
- パスワードとトークンはイメージや Git ではなく、シークレット管理ツールに置いてください。
- qaechi-stack のすべてのイメージはバージョンを固定し CI でスキャンしています。セキュリティ更新を含む
  qaechi-stack のリリースが出たら再ビルドしてください。
- Supabase では、sink のテーブルを API で公開する前に Row Level Security を有効にしてください。
- 文書には個人情報が含まれることがあります。パーサーはジョブごとに一時コピーを削除し、ログに文書の
  本文を残しません。
