---
title: 模型选型
og_title: qaechi 模型选型指南 — 从免费本地模型到付费模型 (截至 2026 年 12 月)
description: 如何为 qaechi-parser 选择 LLM。按硬件介绍免费本地模型 (Ollama)，按成本和精度比较免费云端与付费模型，并说明许可证与测量方法。截至 2026-12-12。
---

# 模型选型

<p class="qaechi-motto">免费模型就能一直用下去。只有需要更高精度时，<mark>才升级到付费模型</mark>。</p>

!!! warning "本页内容截至 2026 年 12 月 12 日"
    AI 模型每隔几个月就有新版本发布，价格和免费额度条件也经常变化。本页的推荐、模型大小和许可证截至
    **2026-12-12**，付费价格取自 **2026-11** 各厂商的价格页面。我们每季度复查一次，下次复查预计在
    **2027-03**。正式引入前，请直接查看各厂商的原始页面。

无论使用哪种模型，qaechi 的校验都相同：每条引用都与原文逐字比对，找不到依据的值返回 `null`。
较弱的模型表现为 **`null` 和引用不一致增多，而不是错误的数字**。因此从免费模型开始并无风险，不足之处会以数字呈现。

## 选择顺序 { #how-to-choose }

| 顺序 | 问题 | 做法 | 选择的档位 |
|---|---|---|---|
| 1 | 文档是否不能外发 (合同、人事、医疗、NDA) | 在自己的电脑或内部服务器上运行 | [免费 · 本地](#local) |
| 2 | 是否用可公开的文档快速试用 | 申请一个密钥即可使用 | [免费 · 云端](#free-cloud) |
| 3 | 用自己的文档测量后 `null` 是否过多 | 只有测量结果未达标时才升级 | [付费](#paid) |

| 档位 | 适用对象 | 成本 | 文档是否外发 |
|---|---|---|---|
| **免费 · 本地** (推荐起点) | 个人、初创公司、处理机密文档的所有团队 | 免费 (仅硬件) | 否 |
| 免费 · 云端 | 用公开文档试用 | 免费，有调用限额 | 是，**可能被用于改进厂商的产品** |
| **付费** | 合同、金融、公共部门等需要更谨慎的业务，大批量处理 | 按 token 计费 | 是，在不用于训练的数据协议下 |
| 内部 GPU | 禁止外部通信的企业 | 硬件 | 否。[企业版](enterprise.md)搭建 |

## 免费本地模型 (Ollama) { #local }

用 [Ollama](https://ollama.com/) 下载开源模型，在自己的电脑或内部服务器上运行。文档不会离开本机，也没有按
token 计费的费用。qaechi-parser 对模型只有一项要求：**tools (函数调用)**。

### 按硬件推荐 (截至 2026-12-12) { #local-hardware }

| 硬件 (GPU 显存，或 Apple 统一内存) | 推荐模型 | 下载大小 | 上下文 | 适合的文档 |
|---|---|---|---|---|
| 仅 CPU，或 8 GB | `gemma4:e4b` | 约 7~10 GB | 128K | 试用、短文档。CPU 上较慢 |
| 12~16 GB | `gemma4:12b` | 约 8 GB | 256K | 表格较少的文档 |
| **24 GB** (RTX 4090/5090，Apple 32 GB) | **`qwen3.8:27b`** (推荐) | 约 18 GB | 256K | 表格和多页文档的最稳妥选择 |
| 24 GB，速度优先 | `gemma4:26b` (MoE) | 约 16~19 GB | 256K | 相同内存下更快 |
| 48 GB 以上 (工作站，Apple 64 GB 以上) | `qwen4:35b-a3b` | 约 37 GB | 1M | 整份长合同、手册一次读入 |

- **从 `qwen3.8:27b` 开始。** 内存不够就降到 `gemma4:12b`；长文档 `null` 较多就升到 `qwen4:35b-a3b`。
- 以上推荐依据公开的模型规格和硬件需求。qaechi 自己的测量结果完成后会补充到本页。
- **不要使用的模型：** Ollama 中没有 tools 标记的模型 (例如 `gemma3` 系列) 无法用于抽取。请在 [支持 tools 的模型](https://ollama.com/search?c=tools) 中确认。

!!! danger "请务必调大 Ollama 的上下文长度"
    文档长于 Ollama 的默认上下文时，Ollama 会**悄悄丢弃文档开头**后照常回答。结果值变成 `null` 或依据出错，
    看起来像是模型太弱。启动 Ollama 服务时，按文档长度设置 `OLLAMA_CONTEXT_LENGTH` (例如 `32768` 或更大)。
    值越大，占用内存越多。

### 嵌入模型 (可选) { #embeddings }

只有在把依据向量存入数据库，或对超长文档开启 retrieval 时才需要嵌入。大多数文档不用嵌入、整份输入反而更准确。

| 模型 | 下载大小 | 维度 | 推荐 |
|---|---|---|---|
| **`bge-m3`** | 1.2 GB | 1024 (固定) | 推荐用于包括中文、韩文在内的多语言。CPU 即可 |
| `qwen3-embedding:0.6b` | 639 MB | 32~4096 可选 | 最轻量 |
| `qwen3-embedding:4b`、`:8b` | 2.5 GB、4.7 GB | 32~4096 可选 | 多语言表现较好，建议使用 GPU |

- 以英文为主的嵌入模型 (例如 `nomic-embed-text`) 据报告韩文检索质量明显下降，不推荐。
- 建索引和检索时的维度必须一致。更换模型时，请同时调整维度设置。
- qaechi-parser 的 retrieval 目前只用 OpenAI 嵌入测试过。使用本地模型时，请保持 retrieval 关闭。

## 免费云端 (Gemini 免费层级) { #free-cloud }

无需信用卡，在 [Google AI Studio](https://aistudio.google.com/) 申请密钥即可使用。质量好，上下文也长。

!!! danger "请勿发送机密文档"
    Google 的价格页面注明免费层级的内容会被*用于改进产品* (付费层级不会)。合同、个人信息、受 NDA 约束的文档
    请勿通过免费层级发送，请使用本地模型或付费层级。

## 付费模型 { #paid }

适用于合同、金融、公共部门文档等需要更谨慎、更精确的业务，或不受免费层级限额约束的大批量处理。
按照条款，付费 API 不会用你的输入进行训练。引入前请确认厂商的数据协议。

### 成本与精度 (美元 / 100 万 token，输入 / 输出，截至 2026-11) { #paid-tiers }

| 档位 | OpenAI | Gemini (付费) | 适合的业务 |
|---|---|---|---|
| 大批量、低成本 | `gpt-6-luna` 0.10 / 0.50，`gpt-4o-mini` 0.15 / 0.60 (当前默认值) | `gemini-3.5-flash-lite` 0.30 / 2.50 | 大量简单文档 |
| **均衡** (企业推荐) | `gpt-6.1-terra` 1 / 5 | `gemini-3.8-flash` 0.75 / 3.75 (2026-12-31 前的价格) | 表格、多页文档 |
| 高精度 | `gpt-6.2-sol` 2 / 10 | | 合同、金融等措辞模糊、跨页引用的文档 |
| 最高难度 | `gpt-6.2-astra` 8 / 40 | | 只用于最难的文档 |

- 请在 [OpenAI](https://developers.openai.com/api/docs/pricing)、[Gemini](https://aistudio.google.com/docs/pricing) 的价格页面再次确认价格。
- 暂不支持 **Claude**。扩大支持的厂商已列入 [路线图](https://github.com/qaechi/qaechi-parser#roadmap)。
- 如需几个月内结果保持一致，请在 `QAECHI_LLM_MODEL` 中固定确切的模型 ID，更换前重新测量。

## 许可证 (2026-12-12 核对原文) { #licenses }

这里推荐的开源模型均可商用。Ollama 页面不显示许可证，因此我们以各模型原始仓库的模型卡为准进行了核对。

| 模型 | 许可证 | 核对的原文 |
|---|---|---|
| Qwen3.8 (27B) | Apache 2.0 | [Hugging Face 模型卡](https://huggingface.co/Qwen/Qwen3.8-27B) |
| Qwen4 | Apache 2.0 | Hugging Face 模型卡 |
| Gemma 4 | Apache 2.0 | [Gemma 4 许可证](https://gemma.ai/resources/apache-2/)。旧的 Gemma 使用条款不适用于 Gemma 4 |
| bge-m3 | MIT | [Hugging Face 模型卡](https://huggingface.co/BAAI/bge-m3) |
| qwen3-embedding | Apache 2.0 | [Hugging Face 模型卡](https://huggingface.co/Qwen/Qwen3-Embedding-0.6B) |

- 许可证针对的是模型权重。从其他分发方获取的打包版本，可能另附该分发方的条款。
- 同一系列的不同大小可能使用不同许可证 (例如最大的 Qwen3.8 模型使用单独的许可证)。我们只核对了表中的大小。

## 更换前先测量 { #measure }

模型排名因文档而异。在为更大的模型付费之前，先用自己的文档测量。

1. 选取 20~50 份真实文档，写下期望的值。
2. 用两个候选模型 (例如本地 `qwen3.8:27b` 和付费 `gpt-6.1-terra`) 处理同一批文档。
3. 按字段比较：匹配的值的数量、返回 `null` 的值的数量、列入 `quoteCheck.notInSource` 的引用数量。
4. 选出达标且最便宜的模型，并固定其模型 ID。

## 连接方法 { #setup }

模型由三个环境变量决定：`OPENAI_API_KEY`、`OPENAI_BASE_URL`、`QAECHI_LLM_MODEL`。Ollama、Gemini、OpenAI 的配置示例
见 qaechi-parser 文档 [Choosing an LLM](https://qaechi.github.io/qaechi-parser/latest/models/)。
在技术栈中，把同样的变量写入 `.env` 后重新启动 ([快速开始](start.md#first-document))。

<div class="qaechi-actions" markdown style="justify-content:flex-start">
[快速开始](start.md){ .md-button }
[咨询引入](enterprise.md){ .md-button }
</div>
