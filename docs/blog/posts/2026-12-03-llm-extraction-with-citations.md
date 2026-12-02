---
date:
  created: 2026-12-03T00:00:00+09:00
slug: llm-extraction-with-citations
image: assets/blog/llm-extraction-with-citations/og.png
title: "LLM extraction with citations: what it means, and why the quote check matters more than the prompt"
description: "LLM extraction with citations returns every value with the exact quote and page it came from. Why asking for a quote is not enough, and how to check one."
authors: [taeyong]
categories: [LLM]
tags: [pdf, hallucination, citations, python]
pin: true
---

# LLM extraction with citations: what it means, and why the quote check matters more than the prompt

LLM extraction with citations is a way of pulling structured values out of documents in which every value
the model returns comes with the exact quote and page it was read from, and that quote is checked against
the document before the value is trusted. It is also called evidence-backed or grounded extraction. It is
close to, but not the same as, the citations a RAG chatbot shows under an answer; the difference is covered below.

<!-- more -->

## What LLM extraction with citations means

Plain LLM extraction returns a value and nothing else. Ask for the monthly fee in a contract and you get
`1225000`. The number may be right, or it may come from an older amendment, a different clause or nowhere at
all, and the output does not say which. Extraction with citations returns the same value together with
`page: 3` and `quote: "Monthly fee: KRW 1,225,000"`, so a reviewer reads one line instead of the whole contract.

Two conditions have to hold. The quote must be cut from the document as it is, not paraphrased, and the quote
must be verified to actually be in the document. A model that is only *asked* for a quote can meet the first
condition; it cannot meet the second on its own.

Values without evidence usually get into a system in one of these ways:

- **The model fills a gap.** The field is not in the document, and the model returns a plausible value instead of nothing.
- **The right number comes from the wrong place.** A contract has an original fee and an amended fee; the model picks one without saying which.
- **The text the model saw is incomplete.** A hidden sheet, a chart label or a speaker note was never loaded, so the true value was not in front of the model.
- **Nobody checks.** Without a pointer back to the source, checking costs as much as extracting by hand, so it is skipped.

The difference from plain extraction, side by side:

| | Plain LLM extraction | Extraction with citations |
|---|---|---|
| What comes back | The value | The value, the quote, the page |
| How a reviewer checks it | Opens the document and searches | Reads the quote on the cited page |
| A value that is not in the document | Often a plausible guess | `null`, or a quote that fails the check |
| Where errors show up | Downstream, in the invoice or the report | At extraction time, in the result |

## Why the quote check matters more than the prompt

### Asking for a quote is not the same as having one

A prompt can ask the model to quote its source, and most models will. But a model can also shorten the
sentence, merge two lines from different pages, or produce a sentence that reads like the document without
being in it. A quote that was never compared with the source is one more generated string.

In [qaechi-parser](https://github.com/qaechi/qaechi-parser) every quote is therefore matched verbatim against
the loaded text of the document after extraction. The quotes that are not found are listed in
`quoteCheck.notInSource`, and the caller decides what to do with them. The check turns "the model is usually
right" into a rule your code can enforce.

### An empty value is cheaper than a wrong one

A blank field costs a person a minute to fill in. A wrong value that looks right can travel into an invoice or
a contract system before anyone notices. qaechi-parser is built to prefer the first: when the model cannot
support a value, the field comes back `null`. A second pass then grades the whole result `yes`, `no` or
`unknown` (`groundedness`), and an opt-in rewrite step (`QAECHI_REWRITE`) retries once with the full document
when the grade is a clear `no`.

### A citation is only as good as the text it is matched against

If a value sits in a hidden sheet or a chart and the loader skipped it, the model cannot quote it, and the
check cannot find it. The document is therefore loaded into pages with anchors before any model call:
every sheet of a workbook including hidden ones, grouped shapes, chart values and speaker notes in PPTX, and
tables cut into chunks together with their header row. Pages with no text, such as a scanned page, are
listed in the result's `notes` instead of being skipped silently.

## How it differs from RAG citations

A RAG chatbot answers a question in prose and shows the chunks it retrieved underneath. Extraction with
citations fills named fields, and each field carries its own quote.

| | RAG citations | Extraction with citations |
|---|---|---|
| Output | A paragraph of text | Named fields with typed values |
| What is cited | The chunks used for the whole answer | One quote per value |
| Granularity | Passage | Sentence or cell |
| Verification | Usually none: the chunk was retrieved, not checked against the claim | The quote is matched verbatim against the document |
| Typical use | Answering questions | Filling a database, an invoice, a contract register |

The two work well together. Extracted fields with quotes are a clean input for a RAG index, because every
fact already points to its page.

## How to check a result

The result for one document has everything needed to decide whether to trust it.

```python
import qaechi.parser as qp

result = qp.parse("contract.pdf", "contract",
                  fields=[{"name": "fee", "kind": "integer"}])

fee = result.fields["fee"]
print(fee.value, fee.provenance.page, fee.provenance.quote)
print(result.groundedness, result.quote_check.not_in_source, result.notes)
```

1. Read each field's `provenance`. A value with a `quote` and a `page` can be checked in seconds; a value without one cannot.
2. Look at `quoteCheck.notInSource`. Any quote listed there was not found in the document, so the value it supports is not proven.
3. Look at `groundedness`. `yes` means the grader found the result supported, `no` is a reason to review, and `unknown` means there was no grader (for example, no API key).
4. Look at `notes`. Pages without text, such as scans, are listed there; a field that should be on such a page needs OCR or a person.

## What to do when a value fails the check

| Situation | What to do |
|---|---|
| The value is `null` | Leave it empty or send it to a person. Do not fill it with a default. |
| The quote is in `notInSource` | Treat the value as unproven: reject it, or accept it only with a review flag. |
| `groundedness` is `no` | Turn on `QAECHI_REWRITE`, or review the whole document. |
| The field lives on a scanned page (`notes`) | Run OCR first, or route the document to a person. |
| Two candidate values (original and amended) | Ask for the field more precisely, such as "the monthly fee after the latest amendment". |

One thing not to do is drop the check because it slows a pipeline down. Matching quotes is a string search over
text that is already loaded, and it is the only step that tells you a value came from the document rather
than from the model.

In short: a value with a verified quote is a proposal you can accept in seconds, and a value without one is a
claim you have to re-derive by hand. Most of the value of LLM extraction comes from that difference, not from
the prompt. For the full pipeline, from fetching the file to saving the result, see the
[architecture overview](../../how-it-works.md).
