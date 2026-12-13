---
title: 모델 선정
og_title: "qaechi 모델 선정: 무료 로컬 모델부터 유료 모델까지 (2026-12 기준)"
description: qaechi-parser에 연결할 LLM을 네 단계로 고릅니다. 문서를 밖으로 보내도 되는지 정하고, 장비에 맞는 모델을 고르고, 연결하고, 내 문서로 확인한 뒤 필요할 때만 유료로 올립니다. 2026-12-12 기준.
---

# 모델 선정

<p class="qaechi-motto">무료 모델로 시작해서, 내 문서로 확인한 뒤 <mark>필요할 때만 유료로 올립니다</mark>.</p>

!!! warning "2026년 12월 12일 기준"
    모델과 가격은 몇 달마다 바뀝니다. 추천, 모델 크기, 라이선스는 **2026-12-12**, 유료 가격은 **2026-11**
    공급자 가격표 기준입니다. 다음 점검은 **2027-03**입니다.

## 한눈에 고르기 { #quick-pick }

| 내 상황 | 쓸 모델 | 연결 |
|---|---|---|
| 기밀 문서, GPU 메모리 24 GB | `qwen3.8:27b` (로컬, 무료) | [Ollama](#connect-ollama) |
| 기밀 문서, GPU 없음 또는 메모리가 작음 | `gemma4:12b`, CPU만 있으면 `gemma4:e4b` | [Ollama](#connect-ollama) |
| 공개해도 되는 문서로 먼저 시험 | `gemini-3.8-flash` (무료 등급) | [Gemini](#connect-gemini) |
| 무료 모델로 측정했더니 `null`이 많음 | `gpt-6.1-terra` 또는 `claude-sonnet-5-5` (유료) | [OpenAI](#connect-openai), [Claude](#connect-claude) |
| 추출은 무료로, 근거 판정은 더 강한 모델로 | 로컬 모델 + 판정만 `claude-sonnet-5-5` | [판정만 유료로](#grade-model) |

표에서 바로 고를 수 있으면 [3단계 연결](#connect)로 넘어갑니다. 아래 1~4단계는 표의 각 행을 어떻게 정했는지와
다른 경우를 설명합니다.

## 1단계. 문서를 밖으로 보내도 되는지 정하기 { #step-1 }

| 문서 | 고를 곳 | 비용 | 문서가 나가는 곳 |
|---|---|---|---|
| 계약, 인사, 의료, NDA 대상 | **로컬 모델** ([2단계](#step-2)) | 0원 (장비만) | 없음 |
| 공개 보고서, 홍보 자료 | **Gemini 무료 등급** | 0원, 호출 한도 있음 | Google. **무료 등급 입력은 Google 제품 개선에 쓰입니다** |
| 기밀이지만 로컬 정확도가 모자람 | **유료 API** ([4단계](#step-4)) | 토큰당 과금 | 공급자. 입력을 학습에 쓰지 않는 약정 아래 |
| 외부 통신이 막힌 사내망 | 사내 GPU 서버 | 장비 | 없음. [엔터프라이즈](enterprise.md) 구축 |

Gemini 무료 등급에는 계약서, 개인정보, NDA 대상 문서를 보내지 않습니다.

## 2단계. 장비에 맞는 로컬 모델 고르기 { #step-2 }

먼저 GPU 메모리를 확인합니다. NVIDIA는 `nvidia-smi`의 `Memory` 값, Mac은 **이 Mac에 관하여**의 메모리 값입니다
(Apple은 CPU와 GPU가 메모리를 나눠 씁니다).

| GPU 메모리 | 모델 | 받는 크기 | 한 번에 읽는 양 | 맞는 문서 |
|---|---|---|---|---|
| 없음 (CPU만) 또는 8 GB | `gemma4:e4b` | 약 7~10 GB | 128K 토큰 | 시험, 짧은 문서. CPU에서는 느립니다 |
| 12~16 GB | `gemma4:12b` | 약 8 GB | 256K | 표가 적은 문서 |
| **24 GB** (RTX 4090/5090, Mac 32 GB) | **`qwen3.8:27b`** | 약 18 GB | 256K | 표, 여러 쪽 문서. 기본 추천 |
| 24 GB, 속도가 더 중요 | `gemma4:26b` | 약 16~19 GB | 256K | 같은 메모리에서 더 빠름 |
| 48 GB 이상 (Mac 64 GB 이상) | `qwen4:35b-a3b` | 약 37 GB | 1M | 긴 계약서, 매뉴얼을 통째로 |

- 모델 크기는 메모리보다 작아야 하고, 문서를 읽을 여유도 남아야 합니다. 애매하면 한 줄 아래 모델을 고릅니다.
- 처리해 보고 긴 문서에서 `null`이 많으면 한 줄 위 모델로 올립니다.
- 이 표는 공개 사양과 장비 기준입니다. qaechi 측정 결과는 나오는 대로 추가합니다.
- `QAECHI_LLM_PROVIDER=ollama`로 연결하면 **tools** 표시가 없는 모델도 쓸 수 있습니다. OpenAI 호환 주소로 연결할 때는 tools 표시가 없는 모델(예: `gemma3`)이 값을 추출하지 못하므로 [tools 지원 목록](https://ollama.com/search?c=tools)에서 고릅니다.

## 3단계. 연결하기 { #connect }

qaechi-parser는 환경 변수 몇 개로 모델을 정합니다. 스택에서는 같은 값을 `.env`에 넣고
[기동 명령](start.md#run)을 다시 실행합니다.

### Ollama (로컬) { #connect-ollama }

```bash
ollama pull qwen3.8:27b                 # 모델 받기
export QAECHI_LLM_PROVIDER=ollama       # 키 불필요. 기본 모델은 qwen3.8:27b
export QAECHI_LLM_MODEL=gemma4:12b      # 2단계에서 다른 모델을 골랐을 때만
qaechi-parser doctor                    # 서버, 모델, 컨텍스트 점검
```

qaechi-parser 2.12.0부터는 Ollama에 직접 연결해 문서마다 컨텍스트 크기를 맞춥니다. 그래도 문서가 다
들어가지 않으면 더 큰 컨텍스트로 다시 요청하고, 상한에 닿으면 문서 일부로 답하는 대신 `source_too_large`로
실패합니다.

스택(Docker)에서 내 PC의 Ollama에 붙일 때는 `QAECHI_OLLAMA_URL=http://host.docker.internal:11434`를
설정합니다. Linux 서버에서는 Ollama를 `OLLAMA_HOST=0.0.0.0:11434`로 실행하고, 11434 포트는 방화벽으로
외부에서 막습니다. Ollama를 스택 안에서 함께 기동하려면 [설치 및 서버 구성](deploy.md#ollama)을 참고합니다.

??? note "Ollama의 OpenAI 호환 주소로 연결할 때"
    `OPENAI_BASE_URL=http://localhost:11434/v1`과 비어 있지 않은 `OPENAI_API_KEY`로도 연결할 수 있습니다.
    다만 이때 Ollama는 기본 컨텍스트를 쓰므로 **긴 문서의 앞부분을 버리고도 오류 없이 답합니다**. 값이
    `null`로 나와 모델이 약한 것처럼 보입니다. 이 방식에서는 Ollama를 `OLLAMA_CONTEXT_LENGTH=32768` 이상으로
    실행하고, **tools** 표시가 있는 모델을 고릅니다.

### Gemini (무료 등급) { #connect-gemini }

[Google AI Studio](https://aistudio.google.com/)에서 키를 받습니다. 카드는 필요 없습니다.

```bash
export OPENAI_BASE_URL=https://generativelanguage.googleapis.com/v1beta/openai/
export OPENAI_API_KEY=<Gemini 키>
export QAECHI_LLM_MODEL=gemini-3.8-flash
```

### OpenAI (유료) { #connect-openai }

```bash
export OPENAI_API_KEY=<OpenAI 키>
export QAECHI_LLM_MODEL=gpt-6.1-terra
```

`OPENAI_BASE_URL`은 비워 둡니다. 설정 전체는 qaechi-parser 문서의
[LLM 모델 선택](https://qaechi.github.io/qaechi-parser/latest/ko/models/)에 있습니다.

### Claude (유료) { #connect-claude }

```bash
ant auth login                              # 또는 export ANTHROPIC_API_KEY=<Anthropic 키>
export QAECHI_LLM_PROVIDER=anthropic
export QAECHI_LLM_MODEL=claude-sonnet-5-5   # 없으면 claude-opus-5-5
qaechi-parser doctor
```

스택에서는 `.env`에 `ANTHROPIC_API_KEY`를 넣습니다. 컨테이너는 `ant auth login` 프로필을 읽지 못합니다.
qaechi-parser 2.13.0 이상이 필요하고, 스택은 이 버전을 담은 릴리스부터 쓸 수 있습니다. Bedrock, Vertex AI,
Foundry의 Claude는 아직 지원하지 않습니다.

### Azure OpenAI (유료) { #connect-azure }

```bash
export QAECHI_LLM_PROVIDER=azure
export AZURE_OPENAI_ENDPOINT=https://<리소스>.openai.azure.com
export AZURE_OPENAI_API_KEY=<Azure 키>
export OPENAI_API_VERSION=2025-04-01-preview
export QAECHI_LLM_MODEL=<배포 이름>         # 모델 이름이 아니라 배포 이름
qaechi-parser doctor
```

이미 Azure 계약이 있는 기업용입니다. Azure는 키로 배포 목록을 보여 주지 않으므로, 배포 이름이 틀리면 첫 문서에서
`upstream_error`로 드러납니다.

## 4단계. 내 문서로 확인하고, 필요할 때만 올리기 { #step-4 }

모델이 약해도 qaechi는 틀린 값을 내지 않습니다. 근거를 원문과 대조해 찾지 못한 값은 `null`로 돌려주므로,
약한 모델은 **`null`과 인용 불일치가 늘어나는 것**으로 드러납니다. 그래서 무료로 시작해 숫자를 보고 정하면 됩니다.

1. 실제 문서 20~50건을 골라 기대하는 값을 적어 둡니다.
2. 지금 모델과 후보 모델 하나로 같은 문서를 처리합니다.
3. 필드별로 맞은 값, `null`로 나온 값, `quoteCheck.notInSource`에 들어간 인용의 수를 셉니다.
4. 기준을 넘는 가장 싼 모델을 고르고, `QAECHI_LLM_MODEL`에 정확한 모델 ID를 고정합니다.

### 올릴 때 고르는 유료 모델 (USD / 100만 토큰, 입력 / 출력, 2026-11 기준) { #paid }

| 언제 | OpenAI | Claude | Gemini (유료) |
|---|---|---|---|
| 단순한 문서를 많이, 싸게 | `gpt-6-luna` 0.10 / 0.50 | `claude-haiku-5-5` 0.10 / 0.50 | `gemini-3.5-flash-lite` 0.30 / 2.50 |
| **표, 여러 쪽 문서 (기업 기본 추천)** | `gpt-6.1-terra` 1 / 5 | `claude-sonnet-5-5` 2 / 10 | `gemini-3.8-flash` 0.75 / 3.75 (2026-12-31까지 가격) |
| 계약, 금융처럼 표현이 모호하고 쪽을 넘나드는 문서 | `gpt-6.2-sol` 2 / 10 | `claude-opus-5-5` 4 / 20 | |
| 위 모델로도 `null`이 남는 가장 어려운 문서 | `gpt-6.2-astra` 8 / 40 | `claude-fable-5-2` 8 / 40 | |

- 현재 기본값 `gpt-4o-mini`(0.15 / 0.60)는 키만 넣었을 때 쓰입니다.
- `claude-haiku-5-5`는 입력이 10만 토큰을 넘는 요청에서 0.50 / 2.50입니다.
- 가격은 [OpenAI](https://developers.openai.com/api/docs/pricing), [Claude](https://platform.claude.com/docs/en/about-claude/pricing), [Gemini](https://aistudio.google.com/docs/pricing) 가격표에서 다시 확인합니다.

### 판정만 유료로, 추출은 무료로 { #grade-model }

모든 결과는 판정을 거칩니다. 두 번째 호출이 값과 인용, 원문을 읽고 원문이 값을 뒷받침하는지(`groundedness`) 답합니다.
판정 입력은 짧으므로 추출은 무료 로컬 모델에 두고 판정만 더 강한 유료 모델로 보낼 수 있습니다.

```bash
export QAECHI_LLM_PROVIDER=ollama              # 추출: 로컬, 무료
export QAECHI_GRADE_PROVIDER=anthropic         # 판정: Claude
export QAECHI_GRADE_MODEL=claude-sonnet-5-5
qaechi-parser doctor                           # Grade 줄이 더해집니다
```

판정 모델도 문서 원문을 읽으므로 추출과 같은 데이터 약정이 필요합니다.

## 참고 { #reference }

### 임베딩 모델 { #embeddings }

근거 벡터를 DB에 저장하거나 retrieval을 켤 때만 필요합니다. 기본 추출에는 쓰지 않습니다.

| 모델 | 받는 크기 | 차원 | 언제 |
|---|---|---|---|
| **`bge-m3`** | 1.2 GB | 1024 | 한국어를 포함한 다국어 기본 추천. CPU로 충분 |
| `qwen3-embedding:0.6b` | 639 MB | 32~4096 중 선택 | 가장 가볍게 |
| `qwen3-embedding:4b`, `:8b` | 2.5 GB, 4.7 GB | 32~4096 중 선택 | GPU가 있고 검색 품질을 더 높일 때 |

- 색인과 검색의 차원은 같아야 합니다. 모델을 바꾸면 차원 설정도 바꿉니다.
- `nomic-embed-text` 같은 영어 중심 모델은 한국어 검색 품질이 크게 떨어진다는 보고가 있습니다.
- 채팅 모델이 로컬이면 `QAECHI_EMBEDDING_PROVIDER=ollama`를 설정하기 전까지 retrieval(`QAECHI_RETRIEVE`)이 꺼져 있습니다. 문서 조각이 클라우드 임베딩 API로 나가지 않게 하기 위해서입니다. 설정: [Retrieval and embeddings](https://qaechi.github.io/qaechi-parser/latest/models/#embeddings).

### 라이선스 (2026-12-12 원문 확인) { #licenses }

추천한 공개 모델은 모두 상업적으로 쓸 수 있습니다. Ollama 페이지에는 라이선스가 없어서 원 저장소에서 확인했습니다.

| 모델 | 라이선스 | 원문 |
|---|---|---|
| Qwen3.8 (27B) | Apache 2.0 | [모델 카드](https://huggingface.co/Qwen/Qwen3.8-27B) |
| Qwen4 | Apache 2.0 | Hugging Face 모델 카드 |
| Gemma 4 | Apache 2.0 | [Gemma 4 라이선스](https://gemma.ai/resources/apache-2/). 이전 Gemma 이용약관은 적용되지 않음 |
| bge-m3 | MIT | [모델 카드](https://huggingface.co/BAAI/bge-m3) |
| qwen3-embedding | Apache 2.0 | [모델 카드](https://huggingface.co/Qwen/Qwen3-Embedding-0.6B) |

라이선스는 모델 가중치에 대한 것입니다. 다른 배포처에서 포장된 모델을 받으면 그 배포처 약관이 더 붙을 수 있습니다.
같은 계열도 크기마다 다를 수 있어(초대형 Qwen3.8은 별도 라이선스) 표에 적은 크기만 확인했습니다.

<div class="qaechi-actions" markdown style="justify-content:flex-start">
[바로 시작하기](start.md){ .md-button }
[도입 문의](enterprise.md){ .md-button }
</div>
