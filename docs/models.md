---
title: Choosing a model
og_title: Choosing a model for qaechi — from free local models to paid ones (as of December 2026)
description: How to pick the LLM behind qaechi-parser. Free local models (Ollama) by hardware, free cloud and paid models by cost and accuracy, with licenses and how to measure on your own documents. As of 2026-12-12.
---

# Choosing a model

<p class="qaechi-motto">A free model can take you all the way. Move to a paid one <mark>only when you need more accuracy</mark>.</p>

!!! warning "This page is as of December 12, 2026"
    New AI models ship every few months, and prices and free-tier terms change often. The
    recommendations, model sizes and licenses on this page are as of **2026-12-12**; paid prices
    are from the providers' pricing pages in **2026-11**. We review the page every quarter; the next
    review is due in **2027-03**. Check each provider's own pages before you commit.

Whatever model you use, qaechi's checks stay the same: every quote is matched verbatim against the
source, and a value without evidence comes back as `null`. A weaker model shows up as **more `null`s
and more quote mismatches, not as wrong numbers**. Starting with a free model is safe, and what it
misses is visible as numbers.

## How to choose { #how-to-choose }

| Step | Question | Then | Tier |
|---|---|---|---|
| 1 | Must the documents stay inside (contracts, HR, medical, NDA)? | Run the model on your PC or your own server | [Free, local](#local) |
| 2 | Are you trying it out with public documents? | Get one key and start | [Free, cloud](#free-cloud) |
| 3 | Did a test on your documents return too many `null`s? | Move up only when the measurement falls short | [Paid](#paid) |

| Tier | For | Cost | Documents leave your network |
|---|---|---|---|
| **Free, local** (recommended start) | Individuals, startups, any team with confidential documents | Free (your hardware) | No |
| Free, cloud | Trying it out on public documents | Free, rate-limited | Yes, **may be used to improve the provider's products** |
| **Paid** | Work that needs more care (contracts, finance, public sector), high volume | Per token | Yes, under a no-training data agreement |
| In-house GPU | Companies with no outbound network | Hardware | No. An [enterprise](enterprise.md) build |

## Free local models (Ollama) { #local }

Download an open model with [Ollama](https://ollama.com/) and run it on your PC or your own server.
Documents never leave the machine and there is no per-token bill. The one capability qaechi-parser
needs from a model is **tools (function calling)**.

### By hardware (as of 2026-12-12) { #local-hardware }

| Hardware (GPU memory, or Apple unified memory) | Model | Download | Context | Good for |
|---|---|---|---|---|
| CPU only, or 8 GB | `gemma4:e4b` | about 7 to 10 GB | 128K | Trying it out, short documents. Slow on CPU |
| 12 to 16 GB | `gemma4:12b` | about 8 GB | 256K | Documents with few tables |
| **24 GB** (RTX 4090/5090, Apple 32 GB) | **`qwen3.8:27b`** (recommended) | about 18 GB | 256K | The safest pick for tables and multi-page documents |
| 24 GB, speed first | `gemma4:26b` (MoE) | about 16 to 19 GB | 256K | Faster on the same memory |
| 48 GB and up (workstation, Apple 64 GB+) | `qwen4:35b-a3b` | about 37 GB | 1M | Long contracts and manuals in one request |

- **Start with `qwen3.8:27b`.** Short on memory: drop to `gemma4:12b`. Many `null`s on long documents: move up to `qwen4:35b-a3b`.
- These picks follow the published model specs and hardware needs. We will add qaechi's own measurements to this page when they are done.
- **Models to skip:** an Ollama model without the tools tag (for example the `gemma3` family) cannot extract. Check the [tool-capable models](https://ollama.com/search?c=tools).

!!! danger "Raise Ollama's context length"
    When a document is longer than Ollama's default context, Ollama **silently drops the start** of it
    and answers anyway. Values then come back `null` or with the wrong evidence, and the model looks
    weak. Set `OLLAMA_CONTEXT_LENGTH` when you start the Ollama server, sized to your documents (for
    example `32768` or more). Larger values use more memory.

### Embedding models (optional) { #embeddings }

Embeddings are needed only to store evidence vectors in a database or to turn on retrieval for very
long documents. Most documents are read more accurately whole, without embeddings.

| Model | Download | Dimensions | Pick |
|---|---|---|---|
| **`bge-m3`** | 1.2 GB | 1024 (fixed) | Recommended for many languages, Korean included. Fine on CPU |
| `qwen3-embedding:0.6b` | 639 MB | 32 to 4096, your choice | The lightest |
| `qwen3-embedding:4b`, `:8b` | 2.5 GB, 4.7 GB | 32 to 4096, your choice | Strong across languages; GPU recommended |

- English-first embedding models (for example `nomic-embed-text`) are reported to do much worse on Korean search, so we do not recommend them for Korean documents.
- Indexing and search must use the same dimensions. When you change the model, change the dimension setting with it.
- qaechi-parser's retrieval is tested with OpenAI embeddings only. With a local model, keep retrieval off.

## Free cloud (Gemini free tier) { #free-cloud }

Get a key from [Google AI Studio](https://aistudio.google.com/), no card needed. Good quality and a long context.

!!! danger "Do not send confidential documents"
    Google's pricing page marks free-tier content as *used to improve our products* (paid-tier content
    is not). Do not send contracts, personal data or anything under NDA through the free tier; use a
    local model or a paid tier for those.

## Paid models { #paid }

For work that needs more care and accuracy, such as contracts, finance and public-sector documents,
or for high volume without free-tier limits. Paid APIs do not train on your input under their terms;
check the provider's data agreement before you start.

### Cost and accuracy (USD per 1M tokens, input / output, as of 2026-11) { #paid-tiers }

| Tier | OpenAI | Gemini (paid) | Good for |
|---|---|---|---|
| High volume, low cost | `gpt-6-luna` 0.10 / 0.50, `gpt-4o-mini` 0.15 / 0.60 (current default) | `gemini-3.5-flash-lite` 0.30 / 2.50 | Many simple documents |
| **Balanced** (recommended for companies) | `gpt-6.1-terra` 1 / 5 | `gemini-3.8-flash` 0.75 / 3.75 (price until 2026-12-31) | Tables, multi-page documents |
| High accuracy | `gpt-6.2-sol` 2 / 10 | | Contracts and finance: ambiguous wording, references across pages |
| Hardest cases | `gpt-6.2-astra` 8 / 40 | | Only the hardest documents |

- Check current prices on the [OpenAI](https://developers.openai.com/api/docs/pricing) and [Gemini](https://aistudio.google.com/docs/pricing) pricing pages.
- **Claude** is not supported yet. More model providers are on the [roadmap](https://github.com/qaechi/qaechi-parser#roadmap).
- For the same results across months, pin an exact model ID in `QAECHI_LLM_MODEL` and measure again before you change it.

## Licenses (checked at the source on 2026-12-12) { #licenses }

Every open model recommended here can be used commercially. Ollama's pages show no license, so we
checked the model card in each model's own repository.

| Model | License | Source checked |
|---|---|---|
| Qwen3.8 (27B) | Apache 2.0 | [Hugging Face model card](https://huggingface.co/Qwen/Qwen3.8-27B) |
| Qwen4 | Apache 2.0 | Hugging Face model card |
| Gemma 4 | Apache 2.0 | [Gemma 4 license](https://gemma.ai/resources/apache-2/). The older Gemma Terms of Use do not apply to Gemma 4 |
| bge-m3 | MIT | [Hugging Face model card](https://huggingface.co/BAAI/bge-m3) |
| qwen3-embedding | Apache 2.0 | [Hugging Face model card](https://huggingface.co/Qwen/Qwen3-Embedding-0.6B) |

- The license covers the model weights. A model repackaged by another distributor may carry that distributor's terms too.
- Sizes in one family can have different licenses (the largest Qwen3.8 model has its own license, for example). We checked the sizes in this table only.

## Measure before you switch { #measure }

Model rankings depend on your documents. Before you pay for a bigger model, measure on your own.

1. Take 20 to 50 real documents and write down the values you expect.
2. Run them through two candidates (for example local `qwen3.8:27b` and paid `gpt-6.1-terra`).
3. Compare per field: values that match, values that come back `null`, and quotes listed in `quoteCheck.notInSource`.
4. Pick the cheapest model that meets your bar and pin its ID.

## Connecting a model { #setup }

Three environment variables choose the model: `OPENAI_API_KEY`, `OPENAI_BASE_URL` and `QAECHI_LLM_MODEL`.
Settings for Ollama, Gemini and OpenAI are in the qaechi-parser docs: [Choosing an LLM](https://qaechi.github.io/qaechi-parser/latest/models/).
In a stack, put the same variables in `.env` and start it again ([Quick start](start.md#first-document)).

<div class="qaechi-actions" markdown style="justify-content:flex-start">
[Quick start](start.md){ .md-button }
[Talk to us](enterprise.md){ .md-button }
</div>
