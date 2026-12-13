---
date:
  created: 2026-12-14T00:00:00+09:00
slug: local-llm-extraction
image: assets/blog/local-llm-extraction/og.png
title: "Local LLM extraction: what it means, and why free models need a required quote before a bigger model"
description: "Local LLM extraction pulls values from documents on your own machine. On a CPU, making the quote required took a small Gemma 4 model from 46% to 94% correct."
authors: [taeyong]
categories: [LLM]
tags: [ollama, local-llm, gemma, citations]
---

# Local LLM extraction: what it means, and why free models need a required quote before a bigger model

Local LLM extraction is pulling structured values out of documents with a language model that runs on your own
computer or server instead of a cloud API. It is also called on-premises or offline extraction, and today it
usually means an open-weights model served by Ollama. Because no document leaves the machine and there is no
per-call bill, people often call it "free extraction" too; the two are not the same thing, and the difference is
covered below.

<!-- more -->

qaechi-parser supports Ollama as a built-in provider since 2.12.0, so we ran two small models over 24
synthetic documents on a work laptop with no GPU. In the first run, none of the 148 values the two models
returned came with a quote from the source. The cause was the output format we send to the model, not the
model's size. After we fixed the format in qaechi-parser 2.12.1, exact matches went from 34% to 79% for
gemma4:e2b and from 46% to 94% for gemma4:e4b.

## What local LLM extraction means

Local LLM extraction holds when two conditions are met.

- **The model runs on your hardware.** Neither the document nor the model's answer leaves your network. A
  runtime such as Ollama, llama.cpp or vLLM does the serving.
- **The result has the same shape as in the cloud.** Values, quotes and pages come back the same way, so you can
  switch to a paid model later and keep your review screen and storage.

Take the supply amount on a quotation. A local extraction should return
`{"value": 18200000, "quote": "18,200,000", "page": 1}`, not just `18200000`. A local extraction that returns
bare numbers is fast and cheap, but someone has to open the document again before trusting any of them.

Teams usually pick local extraction when:

- the documents (contracts, HR files) cannot go to an outside API
- the network is air-gapped and outside calls are blocked anyway
- volume is modest and getting approval matters more than the per-call price
- they want to settle the format and the workflow before adding a paid model

## Free models need a required quote before a bigger model

![Share of values that match the answer key and share of values with a quote, gemma4:e2b and gemma4:e4b, qaechi-parser 2.12.0 against the fix](../../assets/blog/local-llm-extraction/results.en.svg)

*24 synthetic Korean documents (8 contracts, 8 quotations, 8 tender notices), CPU only.*

### With the quote optional, none of 148 values had one

The first run used qaechi-parser 2.12.0 as released. gemma4:e2b matched 45 of 131 answers (34%) and
gemma4:e4b 60 (46%), and none of the 148 values they returned had a quote. Without a quote there is no way to
check a value against the source.

This is the model's answer exactly as Ollama returned it.

![Raw answer from gemma4:e4b under qaechi-parser 2.12.0: supply amount, VAT, total and validity date only, with no quote key](../../assets/blog/local-llm-extraction/raw-before.png){ width="614" }

*Before the fix: the answer as Ollama returned it. Vendor and customer are missing, and the values left have no `quote`.*

Ollama holds the model's output to the JSON schema we send. In that schema `quote` and `page` were optional,
and small models almost never write an optional key. The fields themselves were optional too, so the slightly
confusing ones, such as vendor and customer, were skipped entirely. Large cloud models fill optional keys
dutifully, which is why this had not shown up before.

### Making every key required took matches from 34% to 79% and from 46% to 94%

We made every key in the schema required. The model cannot leave a key out, and a value it cannot find can
still be `null`. The same models on the same documents:

![Raw answer from gemma4:e4b after the fix: all six fields have quote, page and value](../../assets/blog/local-llm-extraction/raw-after.png){ width="869" }

*After the fix: the same quotation and the same model. All six fields carry a quote and a page.*

| | gemma4:e2b 2.12.0 | gemma4:e2b fixed | gemma4:e4b 2.12.0 | gemma4:e4b fixed |
|---|---:|---:|---:|---:|
| Matches the answer (of 131) | 45 (34%) | 104 (79%) | 60 (46%) | 123 (94%) |
| Empty (null) | 67 | 12 | 48 | 2 |
| Wrong value | 20 | 17 | 23 | 7 |
| Values with a quote | 0 / 65 | 121 / 121 | 0 / 83 | 130 / 130 |
| Field not in the document left empty (of 5) | 4 | 3 | 5 | 4 |
| Time per document | 25 s | 40 s | 58 s | 85 s |

Fields that used to be skipped are now filled, and because the model has to find the line to quote, it also
reads the value from that line. Those two changes account for the higher match rate.

Dates were fixed at the same time. The models copy a date as the document writes it (`2027. 2. 28.`), and 2.12.0
stored it unchanged; 18 to 19 wrong values per model were only that format. A date is now turned into
`2027-02-28` when the value holds exactly one date; otherwise it is kept as it is, with a note.

Processing takes longer. Writing quotes and pages makes the output about 2.8 times as long, and each document
takes 1.5 to 1.6 times as long.

### A quote does not make a value right

A small model sometimes writes a label where the quote goes: `"부가세"` (VAT) as
the quote for the VAT amount, `"합계(부가세 포함)"` (total, VAT included) for the total. In one case the vendor's
quote was the company name and the value was its business registration number. The quote is in the source, so a
check that only asks whether the quote is in the document lets all of these through.

So each value is now held against its own quote. A number has to be written in the quote (units such as
`3,300만원` included), a date has to be the date in the quote, and a text value has to appear in the quote. When
they disagree the value is kept, a note names the field, and the document's verdict drops to `unknown`. A
reviewer can start with the values that have a note.

![Part of the final run log and the notes in the same quotation's result: four fields, vendor, supply amount, VAT and total, carry a note that the value is not what its quote says](../../../assets/blog/local-llm-extraction/notes.png){ width="1039" }

*gemma4:e2b's run log after the fix, and the result for the same quotation. The vendor and supply amount are
wrong; the VAT and total are right, but their quotes are labels, so they carry a note too.*

Applied to the same answers, this check puts a note on 12 of gemma4:e2b's 17 wrong values and 3 of gemma4:e4b's
7. It also notes some right values (6 for e2b, 2 for e4b); in every one the quote was a label such as `"부가세"`
or `"견 적 서"` (the document's title), which cannot show the value even when the value is right. Most wrong
values left are whole phrases taken as the value, such as `"주식회사 가람교육 귀중"` ("To: Garam Education
Co."). The quote and the value agree there, so this check cannot catch them.

## Local extraction and free extraction are not the same

| | Local extraction | Free extraction |
|---|---|---|
| Defined by | where the model runs | whether calls are billed |
| Does the document leave? | no | yes, on a free API tier |
| Where the cost is | hardware, power, waiting | rate limits and terms |
| How to raise accuracy | a stricter output format; a bigger model when the hardware allows | a paid tier or a bigger model |
| In qaechi | `QAECHI_LLM_PROVIDER=ollama` | the same settings, another provider |

A free API tier costs nothing, but the document still goes to the provider's servers. If documents must not
leave, choose by where the model runs, not by price.

## How we measured

![ollama ps shows gemma4:e2b running on 100% CPU, and the Ollama server log says it drops the integrated GPU](../../assets/blog/local-llm-extraction/ollama-cpu.png){ width="1039" }

*The machine. By default Ollama does not use this laptop's integrated GPU (Intel Arc), so everything ran on the CPU.*

![qaechi-parser doctor output: LLM ok, ollama, gemma4:e4b, 128K context, thinking off](../../assets/blog/local-llm-extraction/doctor.png){ width="801" }

*`qaechi-parser doctor` confirming the provider and the model.*

- Machine: Windows 11 laptop, Intel Core Ultra 5 125H, 32 GB RAM, no GPU used (CPU only). Ollama 0.40.21.
- Models: gemma4:e2b and gemma4:e4b, one model call per document, temperature 0.
- Documents: 24 synthetic Korean documents made for this test: 8 contracts, 8 quotations and 8 tender
  notices; 18 PDF and 6 HWPX. Three are long (4 to 8 pages), and the set includes amounts written in Korean
  words, dates in three formats, and decoy numbers such as deposits and estimated prices.
- Answer key: 131 of the 136 fields have an answer; 5 are not in the document, and the right answer there is
  an empty value.
- Scoring: spacing, `(주)` versus `주식회사` (both mean "Co., Ltd.") and hyphens in phone numbers count as the
  same value. A date matches only as the same `YYYY-MM-DD`.

This test has limits. The documents are synthetic and include no real scans. Each model ran once, and even at
temperature 0 one document's result can differ a little between runs, so the totals say more than any single
document. Models of 27B and up were not measured on this machine.

## How to check your own setup

1. Install Ollama and pull a model: `ollama pull gemma4:e4b`
2. Set `QAECHI_LLM_PROVIDER=ollama` and `QAECHI_LLM_MODEL=gemma4:e4b`, then run `qaechi-parser doctor`. A line
   `LLM ok ollama gemma4:e4b` means it is ready.
3. Extract one document and look at `fields.<name>.provenance.quote`. A value with an empty quote is the problem
   this post describes.
4. Search `notes` for `is not what its quote ... says` and `no quote`, and check those fields against the source
   first.
5. A `groundedness` of `unknown` means some value has a note. Review those documents before the ones marked `yes`.

The fix is in qaechi-parser 2.12.1. On 2.12.0 the quote in step 3 may be empty, so upgrade first.

## Which setup for which situation

| Situation | What we suggest |
|---|---|
| Documents must not leave, and the PC has no GPU | Start with gemma4:e4b: about 85 seconds per document and 94% matches in this test. |
| Same, but time matters more | Use gemma4:e2b: 40 seconds per document and 79% matches; always check values with a note. |
| A GPU, or a server with plenty of memory | Consider a bigger model. We did not measure one here, so measure it the same way. |
| Documents may leave and accuracy comes first | Keep the settings and switch the provider to a paid model. The result format stays the same. |

We do not recommend reading empty quotes as "local models are less accurate" and reaching for a bigger model
first. In this test, what changed accuracy most was an output format that does not let the quote be left out,
not the model's size.

## In short

Local LLM extraction works on a laptop without a GPU. Small models write only what they are required to write,
though, so with quotes and pages optional they return values with no evidence. Before reaching for a bigger
model, check that quotes come back; once they do, check that each value is what its quote says.
