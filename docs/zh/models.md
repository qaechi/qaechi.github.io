---
title: 模型选型
og_title: "qaechi 模型选型：从免费本地模型到付费模型 (截至 2026 年 12 月)"
description: 分四步为 qaechi-parser 选择 LLM：确定文档能否外发，选择适合硬件的模型，完成连接，用自己的文档验证后只在需要时升级到付费模型。截至 2026-12-12。
---

# 模型选型

<p class="qaechi-motto">从免费模型开始，用自己的文档验证，<mark>只在需要时升级到付费模型</mark>。</p>

!!! warning "截至 2026 年 12 月 12 日"
    模型和价格每隔几个月就会变化。推荐、模型大小和许可证截至 **2026-12-12**，付费价格取自 **2026-11**
    各厂商的价格页面。下次复查：**2027-03**。

## 快速选择 { #quick-pick }

| 你的情况 | 使用的模型 | 连接 |
|---|---|---|
| 机密文档，GPU 显存 24 GB | `qwen3.8:27b` (本地，免费) | [Ollama](#connect-ollama) |
| 机密文档，没有 GPU 或显存较小 | `gemma4:12b`，只有 CPU 时用 `gemma4:e4b` | [Ollama](#connect-ollama) |
| 先用可公开的文档试用 | `gemini-3.8-flash` (免费层级) | [Gemini](#connect-gemini) |
| 用免费模型测量后 `null` 较多 | `gpt-6.1-terra` 或 `claude-sonnet-5-5` (付费) | [OpenAI](#connect-openai)、[Claude](#connect-claude) |
| 抽取保持免费，依据评估用更强的模型 | 本地模型 + 仅评估用 `claude-sonnet-5-5` | [仅评估用付费模型](#grade-model) |

能直接从表中选定，就跳到 [第 3 步](#connect)。第 1~4 步说明每一行的依据以及其他情况。

## 第 1 步：确定文档能否外发 { #step-1 }

| 文档 | 选择 | 成本 | 文档去向 |
|---|---|---|---|
| 合同、人事、医疗、受 NDA 约束 | **本地模型** ([第 2 步](#step-2)) | 免费 (仅硬件) | 不外发 |
| 公开报告、宣传资料 | **Gemini 免费层级** | 免费，有调用限额 | Google。**免费层级的输入会被用于改进 Google 的产品** |
| 机密，但本地模型精度不够 | **付费 API** ([第 4 步](#step-4)) | 按 token 计费 | 厂商，在不用于训练的数据协议下 |
| 禁止外部通信的内网 | 内部 GPU 服务器 | 硬件 | 不外发。[企业版](enterprise.md)搭建 |

请勿通过 Gemini 免费层级发送合同、个人信息或受 NDA 约束的文档。

## 第 2 步：选择适合硬件的本地模型 { #step-2 }

先确认 GPU 显存：NVIDIA 看 `nvidia-smi` 中的 `Memory`，Mac 看 **关于本机** 中的内存
(Apple 芯片的 CPU 和 GPU 共用内存)。

| GPU 显存 | 模型 | 下载大小 | 上下文 | 适合的文档 |
|---|---|---|---|---|
| 无 (仅 CPU) 或 8 GB | `gemma4:e4b` | 约 7~10 GB | 128K token | 试用、短文档。CPU 上较慢 |
| 12~16 GB | `gemma4:12b` | 约 8 GB | 256K | 表格较少的文档 |
| **24 GB** (RTX 4090/5090，Mac 32 GB) | **`qwen3.8:27b`** | 约 18 GB | 256K | 表格、多页文档。默认推荐 |
| 24 GB，更看重速度 | `gemma4:26b` | 约 16~19 GB | 256K | 相同显存下更快 |
| 48 GB 以上 (Mac 64 GB 以上) | `qwen4:35b-a3b` | 约 37 GB | 1M | 整份长合同、手册一次读入 |

- 模型要能装进显存，还要留出读取文档的余量。比较勉强时，选下一行的模型。
- 长文档 `null` 较多时，升到上一行的模型。
- 此表依据公开规格和硬件需求。qaechi 自己的测量结果出来后会补充。
- 用 `QAECHI_LLM_PROVIDER=ollama` 连接时，没有 **tools** 标记的模型也能使用。通过 OpenAI 兼容地址连接时，没有 tools 标记的模型 (例如 `gemma3`) 无法抽取值，请在 [支持 tools 的模型](https://ollama.com/search?c=tools) 中选择。

## 第 3 步：连接 { #connect }

模型由几个环境变量决定。在技术栈中，把同样的值写入 `.env`，再运行一次 [启动命令](start.md#run)。

### Ollama (本地) { #connect-ollama }

```bash
ollama pull qwen3.8:27b                 # 下载模型
export QAECHI_LLM_PROVIDER=ollama       # 无需密钥，默认模型是 qwen3.8:27b
export QAECHI_LLM_MODEL=gemma4:12b      # 仅在第 2 步选了其他模型时设置
qaechi-parser doctor                    # 检查服务器、模型和上下文
```

qaechi-parser 2.12.0 起直接连接 Ollama，并按每份文档调整上下文大小。文档仍然放不下时，会用更大的上下文
重新请求；达到上限时以 `source_too_large` 失败，而不是只根据文档的一部分作答。

从技术栈 (Docker) 连接本机的 Ollama 时，设置 `QAECHI_OLLAMA_URL=http://host.docker.internal:11434`。在
Linux 服务器上，用 `OLLAMA_HOST=0.0.0.0:11434` 启动 Ollama，并用防火墙阻止外部访问 11434 端口。要在技术栈
内一起运行 Ollama，参见[部署与服务器配置](deploy.md#ollama)。

??? note "通过 Ollama 的 OpenAI 兼容地址连接时"
    也可以用 `OPENAI_BASE_URL=http://localhost:11434/v1` 加任意非空的 `OPENAI_API_KEY` 连接。但这时 Ollama
    使用默认上下文，**会丢弃长文档的开头，并且不报错照常回答**，结果值变成 `null`，看起来像是模型太弱。用这种
    方式时，请用 `OLLAMA_CONTEXT_LENGTH=32768` 或更大的值启动 Ollama，并选择带 **tools** 标记的模型。

### Gemini (免费层级) { #connect-gemini }

在 [Google AI Studio](https://aistudio.google.com/) 申请密钥，无需信用卡。

```bash
export OPENAI_BASE_URL=https://generativelanguage.googleapis.com/v1beta/openai/
export OPENAI_API_KEY=<Gemini 密钥>
export QAECHI_LLM_MODEL=gemini-3.8-flash
```

### OpenAI (付费) { #connect-openai }

```bash
export OPENAI_API_KEY=<OpenAI 密钥>
export QAECHI_LLM_MODEL=gpt-6.1-terra
```

`OPENAI_BASE_URL` 留空。完整设置见 qaechi-parser 文档
[Choosing an LLM](https://qaechi.github.io/qaechi-parser/latest/models/)。

### Claude (付费) { #connect-claude }

```bash
ant auth login                              # 或 export ANTHROPIC_API_KEY=<Anthropic 密钥>
export QAECHI_LLM_PROVIDER=anthropic
export QAECHI_LLM_MODEL=claude-sonnet-5-5   # 不设置时为 claude-opus-5-5
qaechi-parser doctor
```

在技术栈中，把 `ANTHROPIC_API_KEY` 写入 `.env`。容器无法读取 `ant auth login` 的配置文件。
需要 qaechi-parser 2.13.0 及以上，技术栈需使用包含该版本的发布。暂不支持 Bedrock、Vertex AI、Foundry 上的 Claude。

### Azure OpenAI (付费) { #connect-azure }

```bash
export QAECHI_LLM_PROVIDER=azure
export AZURE_OPENAI_ENDPOINT=https://<资源>.openai.azure.com
export AZURE_OPENAI_API_KEY=<Azure 密钥>
export OPENAI_API_VERSION=2025-04-01-preview
export QAECHI_LLM_MODEL=<部署名称>           # 是部署名称，不是模型名称
qaechi-parser doctor
```

适合已有 Azure 合同的企业。Azure 不会用密钥列出部署，所以部署名称有误时会在第一份文档上表现为 `upstream_error`。

## 第 4 步：用自己的文档验证，只在需要时升级 { #step-4 }

模型较弱时，qaechi 也不会返回错误的值。在原文中找不到依据的值会返回 `null`，所以弱模型表现为
**`null` 和引用不一致增多**。从免费开始，看数字再决定即可。

1. 选取 20~50 份真实文档，写下期望的值。
2. 用当前模型和一个候选模型处理同一批文档。
3. 按字段统计：匹配的值、返回 `null` 的值、列入 `quoteCheck.notInSource` 的引用数量。
4. 选出达标且最便宜的模型，在 `QAECHI_LLM_MODEL` 中固定确切的模型 ID。

### 可升级的付费模型 (美元 / 100 万 token，输入 / 输出，截至 2026-11) { #paid }

| 何时 | OpenAI | Claude | Gemini (付费) |
|---|---|---|---|
| 大量简单文档，低成本 | `gpt-6-luna` 0.10 / 0.50 | `claude-haiku-5-5` 0.10 / 0.50 | `gemini-3.5-flash-lite` 0.30 / 2.50 |
| **表格、多页文档 (企业推荐)** | `gpt-6.1-terra` 1 / 5 | `claude-sonnet-5-5` 2 / 10 | `gemini-3.8-flash` 0.75 / 3.75 (2026-12-31 前的价格) |
| 合同、金融等措辞模糊、跨页引用的文档 | `gpt-6.2-sol` 2 / 10 | `claude-opus-5-5` 4 / 20 | |
| 用上面的模型仍有 `null` 的最难文档 | `gpt-6.2-astra` 8 / 40 | `claude-fable-5-2` 8 / 40 | |

- 当前默认值 `gpt-4o-mini` (0.15 / 0.60) 在只设置密钥时使用。
- `claude-haiku-5-5` 在输入超过 10 万 token 的请求中为 0.50 / 2.50。
- 请在 [OpenAI](https://developers.openai.com/api/docs/pricing)、[Claude](https://platform.claude.com/docs/en/about-claude/pricing)、[Gemini](https://aistudio.google.com/docs/pricing) 的价格页面再次确认价格。

### 仅评估用付费模型，抽取保持免费 { #grade-model }

每个结果都会经过评估：第二次调用读取值、引用和原文，回答原文是否支持这些值 (`groundedness`)。
评估的输入很短，所以抽取可以留在免费的本地模型上，只把评估交给更强的付费模型。

```bash
export QAECHI_LLM_PROVIDER=ollama              # 抽取：本地，免费
export QAECHI_GRADE_PROVIDER=anthropic         # 评估：Claude
export QAECHI_GRADE_MODEL=claude-sonnet-5-5
qaechi-parser doctor                           # 会多出 Grade 一行
```

评估模型同样会读取文档原文，因此需要与抽取相同的数据协议。

## 参考 { #reference }

### 嵌入模型 { #embeddings }

只有在把依据向量存入数据库或开启 retrieval 时才需要。普通抽取不使用。

| 模型 | 下载大小 | 维度 | 何时 |
|---|---|---|---|
| **`bge-m3`** | 1.2 GB | 1024 | 包括中文、韩文在内的多语言默认推荐。CPU 即可 |
| `qwen3-embedding:0.6b` | 639 MB | 32~4096 可选 | 最轻量 |
| `qwen3-embedding:4b`、`:8b` | 2.5 GB、4.7 GB | 32~4096 可选 | 有 GPU、想进一步提高检索质量时 |

- 建索引和检索的维度必须一致。更换模型时，请同时修改维度设置。
- 据报告，`nomic-embed-text` 等以英文为主的模型韩文检索质量明显下降。
- 聊天模型在本地时，在设置 `QAECHI_EMBEDDING_PROVIDER=ollama` 之前 retrieval (`QAECHI_RETRIEVE`) 保持关闭，以免文档片段被发送到云端嵌入 API。设置：[Retrieval and embeddings](https://qaechi.github.io/qaechi-parser/latest/models/#embeddings)。

### 许可证 (2026-12-12 核对原文) { #licenses }

推荐的开源模型均可商用。Ollama 页面不显示许可证，因此我们在原始仓库中核对。

| 模型 | 许可证 | 原文 |
|---|---|---|
| Qwen3.8 (27B) | Apache 2.0 | [模型卡](https://huggingface.co/Qwen/Qwen3.8-27B) |
| Qwen4 | Apache 2.0 | Hugging Face 模型卡 |
| Gemma 4 | Apache 2.0 | [Gemma 4 许可证](https://gemma.ai/resources/apache-2/)。旧的 Gemma 使用条款不适用 |
| bge-m3 | MIT | [模型卡](https://huggingface.co/BAAI/bge-m3) |
| qwen3-embedding | Apache 2.0 | [模型卡](https://huggingface.co/Qwen/Qwen3-Embedding-0.6B) |

许可证针对的是模型权重。从其他分发方获取的打包模型，可能另附该分发方的条款。
同一系列的不同大小可能不同 (最大的 Qwen3.8 使用单独的许可证)，因此我们只核对了表中的大小。

<div class="qaechi-actions" markdown style="justify-content:flex-start">
[快速开始](start.md){ .md-button }
[咨询引入](enterprise.md){ .md-button }
</div>
