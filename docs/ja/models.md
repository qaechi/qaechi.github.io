---
title: モデル選定
og_title: "qaechi モデル選定: 無料のローカルモデルから有料モデルまで (2026 年 12 月時点)"
description: qaechi-parser に接続する LLM を 4 つのステップで選びます。文書を外部に出してよいかを決め、機材に合うモデルを選び、接続し、自社の文書で確認してから必要なときだけ有料に切り替えます。2026-12-12 時点。
---

# モデル選定

<p class="qaechi-motto">無料モデルで始め、自社の文書で確認し、<mark>必要なときだけ有料に切り替えます</mark>。</p>

!!! warning "2026 年 12 月 12 日時点"
    モデルと価格は数か月ごとに変わります。推奨、モデルサイズ、ライセンスは **2026-12-12**、有料の価格は
    **2026-11** の各社料金ページ時点です。次回の見直しは **2027-03** です。

## すぐに選ぶ { #quick-pick }

| 状況 | 使うモデル | 接続 |
|---|---|---|
| 機密文書、GPU メモリ 24 GB | `qwen3.8:27b` (ローカル、無料) | [Ollama](#connect-ollama) |
| 機密文書、GPU なしまたはメモリが小さい | `gemma4:12b`、CPU のみなら `gemma4:e4b` | [Ollama](#connect-ollama) |
| 公開してよい文書でまず試す | `gemini-3.8-flash` (無料枠) | [Gemini](#connect-gemini) |
| 無料モデルで測定したら `null` が多い | `gpt-6.1-terra` または `claude-sonnet-5-5` (有料) | [OpenAI](#connect-openai)、[Claude](#connect-claude) |
| 抽出は無料のまま、根拠の判定はより強いモデルで | ローカルモデル + 判定だけ `claude-sonnet-5-5` | [判定だけ有料に](#grade-model) |

表で選べたら[ステップ 3](#connect) に進みます。ステップ 1〜4 では各行の選び方とその他のケースを説明します。

## ステップ 1. 文書を外部に出してよいかを決める { #step-1 }

| 文書 | 使うもの | コスト | 文書の送信先 |
|---|---|---|---|
| 契約、人事、医療、NDA 対象 | **ローカルモデル** ([ステップ 2](#step-2)) | 無料 (機材のみ) | なし |
| 公開レポート、広報資料 | **Gemini 無料枠** | 無料、呼び出し上限あり | Google。**無料枠の入力は Google の製品改善に使われます** |
| 機密だがローカルの精度が足りない | **有料 API** ([ステップ 4](#step-4)) | トークン課金 | 提供元。入力を学習に使わない契約のもとで |
| 外部通信が遮断された社内ネットワーク | 社内 GPU サーバー | 機材 | なし。[エンタープライズ](enterprise.md)構築 |

契約書、個人情報、NDA 対象の文書は Gemini 無料枠に送らないでください。

## ステップ 2. 機材に合うローカルモデルを選ぶ { #step-2 }

まず GPU メモリを確認します。NVIDIA は `nvidia-smi` の `Memory`、Mac は **この Mac について** のメモリです
(Apple シリコンは CPU と GPU がメモリを共有します)。

| GPU メモリ | モデル | ダウンロード | コンテキスト | 向いている文書 |
|---|---|---|---|---|
| なし (CPU のみ) または 8 GB | `gemma4:e4b` | 約 7〜10 GB | 128K トークン | 試用、短い文書。CPU では遅くなります |
| 12〜16 GB | `gemma4:12b` | 約 8 GB | 256K | 表の少ない文書 |
| **24 GB** (RTX 4090/5090、Mac 32 GB) | **`qwen3.8:27b`** | 約 18 GB | 256K | 表、複数ページの文書。標準の推奨 |
| 24 GB、速度を優先 | `gemma4:26b` | 約 16〜19 GB | 256K | 同じメモリでより高速 |
| 48 GB 以上 (Mac 64 GB 以上) | `qwen4:35b-a3b` | 約 37 GB | 1M | 長い契約書やマニュアルを丸ごと |

- モデルはメモリに収まり、さらに文書を読む余裕が必要です。ぎりぎりなら 1 行下のモデルを選びます。
- 長い文書で `null` が多ければ 1 行上のモデルに上げます。
- この表は公開仕様と機材要件に基づきます。qaechi 自身の測定結果は出しだい追加します。
- `QAECHI_LLM_PROVIDER=ollama` で接続すれば、**tools** の表示がないモデルも使えます。OpenAI 互換のアドレスで接続するときは、tools の表示がないモデル (例: `gemma3`) は値を抽出できないので、[tools 対応モデル](https://ollama.com/search?c=tools)から選びます。

## ステップ 3. 接続する { #connect }

モデルはいくつかの環境変数で決まります。スタックでは同じ値を `.env` に入れ、[起動コマンド](start.md#run)をもう一度実行します。

### Ollama (ローカル) { #connect-ollama }

```bash
ollama pull qwen3.8:27b                 # モデルを取得
export QAECHI_LLM_PROVIDER=ollama       # キー不要。既定のモデルは qwen3.8:27b
export QAECHI_LLM_MODEL=gemma4:12b      # ステップ 2 で別のモデルを選んだときだけ
qaechi-parser doctor                    # サーバー、モデル、コンテキストを確認
```

qaechi-parser 2.12.0 以降は Ollama に直接接続し、文書ごとにコンテキストの大きさを合わせます。それでも
文書が収まらなければ、より大きなコンテキストでもう一度リクエストし、上限に達したら文書の一部から答える
代わりに `source_too_large` で失敗します。

スタック (Docker) から自分の PC の Ollama に接続するときは `QAECHI_OLLAMA_URL=http://host.docker.internal:11434`
を設定します。Linux サーバーでは Ollama を `OLLAMA_HOST=0.0.0.0:11434` で起動し、11434 番ポートは
ファイアウォールで外部から遮断します。Ollama をスタックの中で一緒に動かすには
[導入・サーバー構成](deploy.md#ollama)を参照してください。

??? note "Ollama の OpenAI 互換アドレスで接続する場合"
    `OPENAI_BASE_URL=http://localhost:11434/v1` と空でない `OPENAI_API_KEY` でも接続できます。ただしこのとき
    Ollama は既定のコンテキストを使うため、**長い文書の先頭を捨てたうえでエラーなしに回答します**。値が
    `null` になり、モデルが弱いように見えます。この方法では Ollama を `OLLAMA_CONTEXT_LENGTH=32768` 以上で
    起動し、**tools** の表示があるモデルを選びます。

### Gemini (無料枠) { #connect-gemini }

[Google AI Studio](https://aistudio.google.com/) でキーを取得します。カードは不要です。

```bash
export OPENAI_BASE_URL=https://generativelanguage.googleapis.com/v1beta/openai/
export OPENAI_API_KEY=<Gemini のキー>
export QAECHI_LLM_MODEL=gemini-3.8-flash
```

### OpenAI (有料) { #connect-openai }

```bash
export OPENAI_API_KEY=<OpenAI のキー>
export QAECHI_LLM_MODEL=gpt-6.1-terra
```

`OPENAI_BASE_URL` は空のままにします。設定の全体は qaechi-parser のドキュメント
[Choosing an LLM](https://qaechi.github.io/qaechi-parser/latest/models/) にあります。

### Claude (有料) { #connect-claude }

```bash
ant auth login                              # または export ANTHROPIC_API_KEY=<Anthropic のキー>
export QAECHI_LLM_PROVIDER=anthropic
export QAECHI_LLM_MODEL=claude-sonnet-5-5   # 未設定なら claude-opus-5-5
qaechi-parser doctor
```

スタックでは `.env` に `ANTHROPIC_API_KEY` を設定します。コンテナは `ant auth login` のプロファイルを読めません。
qaechi-parser 2.13.0 以上が必要で、スタックではこのバージョンを含むリリースから使えます。Bedrock、Vertex AI、
Foundry の Claude はまだ対応していません。

### Azure OpenAI (有料) { #connect-azure }

```bash
export QAECHI_LLM_PROVIDER=azure
export AZURE_OPENAI_ENDPOINT=https://<リソース>.openai.azure.com
export AZURE_OPENAI_API_KEY=<Azure のキー>
export OPENAI_API_VERSION=2025-04-01-preview
export QAECHI_LLM_MODEL=<デプロイ名>         # モデル名ではなくデプロイ名
qaechi-parser doctor
```

すでに Azure の契約がある企業向けです。Azure はキーでデプロイの一覧を返さないため、デプロイ名の誤りは最初の文書で
`upstream_error` として現れます。

## ステップ 4. 自社の文書で確認し、必要なときだけ切り替える { #step-4 }

モデルが弱くても qaechi は誤った値を返しません。根拠が原文に見つからない値は `null` で返すため、弱いモデルは
**`null` と引用の不一致の増加**として現れます。無料で始めて、数値を見て決めれば十分です。

1. 実際の文書を 20〜50 件選び、期待する値を書き出します。
2. 今のモデルと候補モデル 1 つで同じ文書を処理します。
3. フィールドごとに、一致した値、`null` で返った値、`quoteCheck.notInSource` に入った引用の数を数えます。
4. 基準を満たす最も安いモデルを選び、`QAECHI_LLM_MODEL` に正確なモデル ID を固定します。

### 切り替え先の有料モデル (USD / 100 万トークン、入力 / 出力、2026-11 時点) { #paid }

| いつ | OpenAI | Claude | Gemini (有料) |
|---|---|---|---|
| 単純な文書を大量に、安く | `gpt-6-luna` 0.10 / 0.50 | `claude-haiku-5-5` 0.10 / 0.50 | `gemini-3.5-flash-lite` 0.30 / 2.50 |
| **表、複数ページの文書 (企業向けの推奨)** | `gpt-6.1-terra` 1 / 5 | `claude-sonnet-5-5` 2 / 10 | `gemini-3.8-flash` 0.75 / 3.75 (2026-12-31 までの価格) |
| 契約、金融など表現が曖昧でページをまたぐ文書 | `gpt-6.2-sol` 2 / 10 | `claude-opus-5-5` 4 / 20 | |
| 上のモデルでも `null` が残る最も難しい文書 | `gpt-6.2-astra` 8 / 40 | `claude-fable-5-2` 8 / 40 | |

- 現在の既定値 `gpt-4o-mini` (0.15 / 0.60) は、キーだけを設定したときに使われます。
- `claude-haiku-5-5` は入力が 10 万トークンを超えるリクエストで 0.50 / 2.50 です。
- 価格は [OpenAI](https://developers.openai.com/api/docs/pricing)、[Claude](https://platform.claude.com/docs/en/about-claude/pricing)、[Gemini](https://aistudio.google.com/docs/pricing) の料金ページで改めて確認します。

### 判定だけ有料に、抽出は無料のまま { #grade-model }

すべての結果は判定を通ります。2 回目の呼び出しが値と引用、原文を読み、原文が値を裏付けるか (`groundedness`) を答えます。
判定の入力は短いため、抽出は無料のローカルモデルのまま、判定だけをより強い有料モデルに送れます。

```bash
export QAECHI_LLM_PROVIDER=ollama              # 抽出: ローカル、無料
export QAECHI_GRADE_PROVIDER=anthropic         # 判定: Claude
export QAECHI_GRADE_MODEL=claude-sonnet-5-5
qaechi-parser doctor                           # Grade の行が加わります
```

判定モデルも文書の原文を読むため、抽出と同じデータの取り決めが必要です。

## 参考 { #reference }

### 埋め込みモデル { #embeddings }

根拠のベクトルを DB に保存するときと、retrieval を有効にするときだけ必要です。通常の抽出では使いません。

| モデル | ダウンロード | 次元 | いつ |
|---|---|---|---|
| **`bge-m3`** | 1.2 GB | 1024 | 日本語・韓国語を含む多言語の標準推奨。CPU で十分 |
| `qwen3-embedding:0.6b` | 639 MB | 32〜4096 から選択 | 最も軽く |
| `qwen3-embedding:4b`、`:8b` | 2.5 GB、4.7 GB | 32〜4096 から選択 | GPU があり、検索品質をさらに上げたいとき |

- 索引と検索の次元は同じでなければなりません。モデルを変えたら次元の設定も変えます。
- `nomic-embed-text` のような英語中心のモデルは、韓国語の検索品質が大きく下がるとの報告があります。
- チャットモデルがローカルの場合、`QAECHI_EMBEDDING_PROVIDER=ollama` を設定するまで retrieval (`QAECHI_RETRIEVE`) はオフのままです。文書の断片がクラウドの埋め込み API に送られないようにするためです。設定: [Retrieval and embeddings](https://qaechi.github.io/qaechi-parser/latest/models/#embeddings)。

### ライセンス (2026-12-12 に原文で確認) { #licenses }

推奨した公開モデルはすべて商用利用できます。Ollama のページにはライセンスの表示がないため、元のリポジトリで確認しました。

| モデル | ライセンス | 原文 |
|---|---|---|
| Qwen3.8 (27B) | Apache 2.0 | [モデルカード](https://huggingface.co/Qwen/Qwen3.8-27B) |
| Qwen4 | Apache 2.0 | Hugging Face モデルカード |
| Gemma 4 | Apache 2.0 | [Gemma 4 ライセンス](https://gemma.ai/resources/apache-2/)。以前の Gemma 利用規約は適用されません |
| bge-m3 | MIT | [モデルカード](https://huggingface.co/BAAI/bge-m3) |
| qwen3-embedding | Apache 2.0 | [モデルカード](https://huggingface.co/Qwen/Qwen3-Embedding-0.6B) |

ライセンスはモデルの重みに対するものです。別の配布元がパッケージしたモデルには、その配布元の規約が加わることがあります。
同じ系列でもサイズによって異なる場合があるため (最大の Qwen3.8 は別ライセンス)、表にあるサイズだけを確認しました。

<div class="qaechi-actions" markdown style="justify-content:flex-start">
[クイックスタート](start.md){ .md-button }
[導入の相談](enterprise.md){ .md-button }
</div>
