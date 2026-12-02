---
date:
  created: 2026-12-03T00:00:00+09:00
slug: llm-extraction-with-citations
title: "LLM extraction with citations: every value with its quote and page"
description: "How to make LLM document extraction checkable: return each value with the exact quote and page it came from, verify the quote, and leave unsupported values empty."
authors: [taeyong]
categories: [LLM]
tags: [pdf, hallucination, citations, python]
pin: true
---

# LLM extraction with citations: every value with its quote and page

Ask an LLM to pull the monthly fee out of a contract and you get a number. Is it right? The only way
to know is to open the PDF and look. This post shows a different contract with the model: **no value
without the quote and page it was read from**, and a check that the quote is really in the document.

<!-- more -->

## The problem: a number with nothing behind it

Most extraction pipelines, and most prompts, look like this:

```text
document  ->  LLM  ->  {"fee": 1225000}
```

The value may be correct. It may also come from the wrong clause, an older amendment, or nowhere
at all. Nothing in the output tells you which, so someone has to re-read the document, or nobody
does and the wrong number flows into an invoice, a contract system or a RAG answer.

Better prompts lower the error rate, but they do not make a single answer *checkable*. For that the
output has to carry its own evidence.

## Evidence first: value, quote, page

The rule we use in [qaechi-parser](https://github.com/qaechi/qaechi-parser) is simple:

1. Every extracted value comes back with a **quote** cut from the source as-is, and the **page** it is on.
2. After extraction, every quote is **matched verbatim** against the document.
3. A value the model cannot support comes back as `null`, not as a guess.

In Python:

```python
import qaechi.parser as qp

result = qp.parse("contract.pdf", "contract",
                  fields=[{"name": "fee", "kind": "integer"}])

fee = result.fields["fee"]
print(fee.value)                # 1225000
print(fee.provenance.page)      # 3
print(fee.provenance.quote)     # 'Monthly fee: KRW 1,225,000'
```

The same result over the HTTP API (shortened):

```json
{
  "docType": "contract",
  "fields": {
    "fee": {
      "value": 1225000,
      "confidence": 0.92,
      "provenance": { "documentId": "doc-1", "page": 3, "quote": "Monthly fee: KRW 1,225,000" }
    }
  },
  "groundedness": "yes",
  "quoteCheck": { "checked": 1, "notInSource": [] }
}
```

A reviewer no longer re-reads the contract. They read one line on page 3.

## Why the quote check matters

Asking the model for a quote is not enough: models can paraphrase, merge two sentences, or invent a
quote that *sounds* like the document. So the quote itself is verified:

- Each quote is looked up in the loaded text of the document, exactly.
- Quotes that are not found are listed in `quoteCheck.notInSource`.
- Your code decides what to do with them: reject the value, send it to review, or accept it with a flag.

This turns "the model is usually right" into a rule your application can enforce. A value whose
quote is missing from the source is never silently trusted.

## Leaving a value empty is a feature

A blank field is cheap: a person fills it in. A wrong value that looks right is expensive: it goes
unnoticed. qaechi-parser is built to prefer the first. When the model is unsure, the field comes back
`null`; a second pass grades the whole result `yes`, `no` or `unknown` (`groundedness`), and an
opt-in rewrite step retries once with the full document when the grade is a clear `no`.

## Where the quote comes from

Citations are only as good as the text they are matched against. Before any model call, the
document is loaded into pages with anchors, including the parts that are easy to miss:

- every sheet of a workbook, hidden ones too,
- grouped shapes, chart values and speaker notes in PPTX,
- tables chunked together with their header row, so a value never loses its column.

Pages with no text (a scanned page, for example) are listed in the result's `notes` instead of
being skipped silently.

## Try it

```bash
pip install "qaechi-parser[all]"
qaechi-parser parse contract.pdf --doc-type contract \
  --field "party:text:the counterparty name" \
  --field "fee:integer:monthly fee"
```

No API key yet? Without one the parser runs in stub mode and returns `null`s, so you can wire up your
application first. Free and local models (Ollama, Gemini free tier) work too; see
[Choosing an LLM](https://qaechi.github.io/qaechi-parser/latest/models/).

For the full pipeline, from fetch to the saved result, see the
[architecture overview](../../how-it-works.md).
