---
title: Choosing a model
og_title: "Choosing a model for qaechi: from free local models to paid ones (as of December 2026)"
description: Pick the LLM behind qaechi-parser in four steps. Decide whether documents may leave your network, pick a model that fits your hardware, connect it, and check it on your own documents before you pay for more. As of 2026-12-12.
---

# Choosing a model

<p class="qaechi-motto">Start free, check on your own documents, and <mark>pay only when you need to</mark>.</p>

!!! warning "As of December 12, 2026"
    Models and prices change every few months. Recommendations, model sizes and licenses are as of
    **2026-12-12**; paid prices are from the providers' pricing pages in **2026-11**. Next review: **2027-03**.

## Quick pick { #quick-pick }

| Your situation | Model | Connect |
|---|---|---|
| Confidential documents, 24 GB GPU memory | `qwen3.8:27b` (local, free) | [Ollama](#connect-ollama) |
| Confidential documents, no GPU or a small one | `gemma4:12b`; on CPU only, `gemma4:e4b` | [Ollama](#connect-ollama) |
| Trying it out on public documents | `gemini-3.8-flash` (free tier) | [Gemini](#connect-gemini) |
| A free model returned too many `null`s in your test | `gpt-6.1-terra` or `claude-sonnet-5-5` (paid) | [OpenAI](#connect-openai), [Claude](#connect-claude) |
| Free extraction, but a stronger check of the evidence | local model + `claude-sonnet-5-5` for the grade only | [Grade with a paid model](#grade-model) |

If a row fits, go straight to [step 3](#connect). Steps 1 to 4 explain how each row was chosen and cover the other cases.

## Step 1. Decide whether documents may leave your network { #step-1 }

| Documents | Use | Cost | Where documents go |
|---|---|---|---|
| Contracts, HR, medical, under NDA | **A local model** ([step 2](#step-2)) | Free (your hardware) | Nowhere |
| Public reports, marketing material | **Gemini free tier** | Free, rate-limited | Google. **Free-tier input is used to improve Google's products** |
| Confidential, but the local model is not accurate enough | **A paid API** ([step 4](#step-4)) | Per token | The provider, under a no-training data agreement |
| An internal network with no outbound access | An in-house GPU server | Hardware | Nowhere. An [enterprise](enterprise.md) build |

Do not send contracts, personal data or anything under NDA through the Gemini free tier.

## Step 2. Pick a local model for your hardware { #step-2 }

Check your GPU memory first: the `Memory` value in `nvidia-smi` on NVIDIA, or the memory in **About This Mac**
(on Apple silicon the CPU and GPU share it).

| GPU memory | Model | Download | Context | Good for |
|---|---|---|---|---|
| None (CPU only) or 8 GB | `gemma4:e4b` | about 7 to 10 GB | 128K tokens | Trying it out, short documents. Slow on CPU |
| 12 to 16 GB | `gemma4:12b` | about 8 GB | 256K | Documents with few tables |
| **24 GB** (RTX 4090/5090, Mac 32 GB) | **`qwen3.8:27b`** | about 18 GB | 256K | Tables, multi-page documents. Our default pick |
| 24 GB, speed matters more | `gemma4:26b` | about 16 to 19 GB | 256K | Faster on the same memory |
| 48 GB and up (Mac 64 GB and up) | `qwen4:35b-a3b` | about 37 GB | 1M | Long contracts and manuals in one request |

- The model must fit in memory with room left for the document. If it is close, take the row below.
- If long documents come back with many `null`s, move one row up.
- This table follows published specs and hardware needs. We will add qaechi's own measurements when they are done.
- With `QAECHI_LLM_PROVIDER=ollama` a model does not need the **tools** tag. Through Ollama's OpenAI-compatible address it does: a model without it (for example `gemma3`) cannot extract values there. See the [tool-capable models](https://ollama.com/search?c=tools).

## Step 3. Connect it { #connect }

A few environment variables choose the model. In a stack, put the same values in `.env` and run the
[start command](start.md#run) again.

### Ollama (local) { #connect-ollama }

```bash
ollama pull qwen3.8:27b                 # download the model
export QAECHI_LLM_PROVIDER=ollama       # no key needed; qwen3.8:27b is the default model
export QAECHI_LLM_MODEL=gemma4:12b      # only if you picked another model in step 2
qaechi-parser doctor                    # checks the server, the model and its context
```

qaechi-parser 2.12.0 and later talk to Ollama directly and size the context to each document. If a
document still does not fit, it asks again with a larger context, and at the limit it fails with
`source_too_large` instead of answering from part of the document.

From a stack (Docker) to Ollama on your machine, set `QAECHI_OLLAMA_URL=http://host.docker.internal:11434`.
On a Linux server, start Ollama with `OLLAMA_HOST=0.0.0.0:11434` and block port 11434 from outside
with a firewall. To run Ollama inside the stack instead, see [Deployment](deploy.md#ollama).

??? note "Through Ollama's OpenAI-compatible address"
    `OPENAI_BASE_URL=http://localhost:11434/v1` with any non-empty `OPENAI_API_KEY` also works, but
    Ollama then keeps its default context and **drops the start of a longer document without an
    error**: values come back `null` and the model looks weak. On that route, start Ollama with
    `OLLAMA_CONTEXT_LENGTH=32768` or more and pick a model with the **tools** tag.

### Gemini (free tier) { #connect-gemini }

Get a key from [Google AI Studio](https://aistudio.google.com/). No card needed.

```bash
export OPENAI_BASE_URL=https://generativelanguage.googleapis.com/v1beta/openai/
export OPENAI_API_KEY=<Gemini key>
export QAECHI_LLM_MODEL=gemini-3.8-flash
```

### OpenAI (paid) { #connect-openai }

```bash
export OPENAI_API_KEY=<OpenAI key>
export QAECHI_LLM_MODEL=gpt-6.1-terra
```

Leave `OPENAI_BASE_URL` unset. All settings are in the qaechi-parser docs:
[Choosing an LLM](https://qaechi.github.io/qaechi-parser/latest/models/).

### Claude (paid) { #connect-claude }

```bash
ant auth login                              # or: export ANTHROPIC_API_KEY=<Anthropic key>
export QAECHI_LLM_PROVIDER=anthropic
export QAECHI_LLM_MODEL=claude-sonnet-5-5   # without it: claude-opus-5-5
qaechi-parser doctor
```

In the stack, put `ANTHROPIC_API_KEY` in `.env` (a container cannot read an `ant auth login` profile).
Needs qaechi-parser 2.13.0 or later, and in the stack a release that includes it. Claude on Bedrock,
Vertex AI or Foundry is not supported yet.

### Azure OpenAI (paid) { #connect-azure }

```bash
export QAECHI_LLM_PROVIDER=azure
export AZURE_OPENAI_ENDPOINT=https://<resource>.openai.azure.com
export AZURE_OPENAI_API_KEY=<Azure key>
export OPENAI_API_VERSION=2025-04-01-preview
export QAECHI_LLM_MODEL=<deployment name>   # the deployment name, not the model name
qaechi-parser doctor
```

For companies that already have an Azure contract. Azure does not list deployments to a key, so a wrong
deployment name shows up on the first document as `upstream_error`.

## Step 4. Check on your documents, and move up only when needed { #step-4 }

A weak model does not make qaechi return wrong values. A value whose evidence is not found in the source comes back
as `null`, so a weak model shows up as **more `null`s and more quote mismatches**. Start free and decide on the numbers.

1. Take 20 to 50 real documents and write down the values you expect.
2. Run them through your current model and one candidate.
3. Count per field: values that match, values that come back `null`, and quotes listed in `quoteCheck.notInSource`.
4. Pick the cheapest model that meets your bar and pin its exact ID in `QAECHI_LLM_MODEL`.

### Paid models to move up to (USD per 1M tokens, input / output, as of 2026-11) { #paid }

| When | OpenAI | Claude | Gemini (paid) |
|---|---|---|---|
| Many simple documents, at low cost | `gpt-6-luna` 0.10 / 0.50 | `claude-haiku-5-5` 0.10 / 0.50 | `gemini-3.5-flash-lite` 0.30 / 2.50 |
| **Tables, multi-page documents (our pick for companies)** | `gpt-6.1-terra` 1 / 5 | `claude-sonnet-5-5` 2 / 10 | `gemini-3.8-flash` 0.75 / 3.75 (price until 2026-12-31) |
| Contracts and finance: ambiguous wording, references across pages | `gpt-6.2-sol` 2 / 10 | `claude-opus-5-5` 4 / 20 | |
| The hardest documents, still `null` with the models above | `gpt-6.2-astra` 8 / 40 | `claude-fable-5-2` 8 / 40 | |

- The current default, `gpt-4o-mini` (0.15 / 0.60), is used when you set only a key.
- `claude-haiku-5-5` costs 0.50 / 2.50 for a request over 100K input tokens.
- Check prices again on the [OpenAI](https://developers.openai.com/api/docs/pricing), [Claude](https://platform.claude.com/docs/en/about-claude/pricing) and [Gemini](https://aistudio.google.com/docs/pricing) pricing pages.

### Grade with a paid model, extract for free { #grade-model }

Every result is graded: a second call reads the values with their quotes and the source and answers whether the
source supports them (`groundedness`). The grade input is short, so extraction can stay on a free local model while
only the grade goes to a stronger paid one:

```bash
export QAECHI_LLM_PROVIDER=ollama              # extraction: local, free
export QAECHI_GRADE_PROVIDER=anthropic         # grade: Claude
export QAECHI_GRADE_MODEL=claude-sonnet-5-5
qaechi-parser doctor                           # adds a Grade line
```

The grade model reads each document's text too, so it needs the same data agreement as extraction.

## Reference { #reference }

### Embedding models { #embeddings }

Needed only to store evidence vectors in a database or to turn on retrieval. Plain extraction does not use them.

| Model | Download | Dimensions | When |
|---|---|---|---|
| **`bge-m3`** | 1.2 GB | 1024 | Default pick for many languages, Korean included. Fine on CPU |
| `qwen3-embedding:0.6b` | 639 MB | 32 to 4096, your choice | The lightest |
| `qwen3-embedding:4b`, `:8b` | 2.5 GB, 4.7 GB | 32 to 4096, your choice | With a GPU, for better search quality |

- Indexing and search must use the same dimensions. When you change the model, change the dimension setting too.
- English-first models such as `nomic-embed-text` are reported to do much worse on Korean search.
- With a local chat model, retrieval (`QAECHI_RETRIEVE`) stays off until you set `QAECHI_EMBEDDING_PROVIDER=ollama`, so document chunks are not sent to a cloud embeddings API. Settings: [Retrieval and embeddings](https://qaechi.github.io/qaechi-parser/latest/models/#embeddings).

### Licenses (checked at the source on 2026-12-12) { #licenses }

Every open model recommended here can be used commercially. Ollama's pages show no license, so we checked each model's own repository.

| Model | License | Source |
|---|---|---|
| Qwen3.8 (27B) | Apache 2.0 | [Model card](https://huggingface.co/Qwen/Qwen3.8-27B) |
| Qwen4 | Apache 2.0 | Hugging Face model card |
| Gemma 4 | Apache 2.0 | [Gemma 4 license](https://gemma.ai/resources/apache-2/). The older Gemma Terms of Use do not apply |
| bge-m3 | MIT | [Model card](https://huggingface.co/BAAI/bge-m3) |
| qwen3-embedding | Apache 2.0 | [Model card](https://huggingface.co/Qwen/Qwen3-Embedding-0.6B) |

The license covers the model weights. A model repackaged by another distributor may carry that distributor's terms too.
Sizes in one family can differ (the largest Qwen3.8 has its own license), so we checked only the sizes in this table.

<div class="qaechi-actions" markdown style="justify-content:flex-start">
[Quick start](start.md){ .md-button }
[Talk to us](enterprise.md){ .md-button }
</div>
