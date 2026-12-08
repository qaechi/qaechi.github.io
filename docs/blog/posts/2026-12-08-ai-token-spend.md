---
date:
  created: 2026-12-08T00:00:00+09:00
slug: ai-token-spend
image: assets/blog/ai-token-spend/og.png
title: "AI token spend: what it means, and why flat spend with rising usage moves the bottleneck from cost to trust"
description: "AI token spend is what a business pays model providers for tokens. Ramp's data shows spend flat since August while usage keeps climbing, and what that changes."
authors: [taeyong]
categories: [LLM]
tags: [llm, tokens, cost, ramp, verification]
---

# AI token spend: what it means, and why flat spend with rising usage moves the bottleneck from cost to trust

AI token spend is the money a business pays model providers for the tokens its applications send to a model and
get back. People also call it LLM API spend, inference spend or token cost. It is a different number from token
volume, the amount of tokens actually used, and this month the two pointed in different directions.

<!-- more -->

I read the [Ramp AI Index](https://ramp.com/data/ai-index?metric=token-spend&detail=maker&mode=volume) every
month. Ramp Economics Lab builds it from the card and bill data of US businesses on Ramp. This month I stopped
at the Tokenomics section for a while. At first it read as "AI growth has stalled", but next to the chart beside
it, it told a very different story. The charts below are screenshots of that page, taken on December 8, 2026,
with the source under each one.

## What AI token spend means

Token spend is a product of two numbers:

- **Volume.** How many tokens went in and out: the documents, prompts and answers.
- **Price.** What one million tokens cost, which depends on the model, the provider and any discounts.

Spend only grows when the product grows. If volume doubles and the price halves, twice the work gets done and the
bill stays where it was.

Picture a team that extracts fields from 10,000 invoices a month in spring. By autumn it processes 20,000, and
its provider has cut prices by half. Its spend line is flat. Someone reading only the bill would say AI use
stopped growing; the team actually doubled it.

## Spend stopped growing in August; usage did not

![Ramp AI Index chart of total token spend by businesses, indexed, by model maker, April 2025 to November 2026](../../assets/blog/ai-token-spend/ramp-token-spend.png)

*Source: [Ramp AI Index](https://ramp.com/data/ai-index?metric=token-spend&detail=maker&mode=volume), total token spend by businesses (indexed), data from Ramp AI Token Spend Management; captured December 8, 2026.*

The spend index climbed steeply from April to July 2026. From August on it has moved sideways, between roughly 130
and 155. In the latest week Ramp reports (ending November 27, 2026), total token spending was 10.6% lower than in
the same week a month earlier. On this chart alone, it looks like the growth is over.

![Ramp AI Index chart of total token usage by businesses, indexed, by model maker, April 2025 to November 2026](../../assets/blog/ai-token-spend/ramp-token-volume.png)

*Source: [Ramp AI Index](https://ramp.com/data/ai-index?metric=token-volume&detail=maker&mode=volume), total token usage by businesses (indexed), data from Ramp AI Token Spend Management; captured December 8, 2026.*

The usage index kept rising through the same months, and faster after July. Over the same one-month comparison,
total token volume rose 8.1%. Businesses are not using AI less. They are using much more of it and paying about
the same.

The price closed the gap. Here is the blended price per million tokens from Ramp's Tokenomics table:

| Blended price per million tokens | Week ending Oct 30, 2026 | Week ending Nov 27, 2026 | Change |
|---|---:|---:|---:|
| OpenAI and Anthropic | $0.50 | $0.42 | -16.2% |
| OpenAI | $0.46 | $0.32 | -30.1% |
| Anthropic | $0.52 | $0.48 | -7.7% |

A 16% lower price with 8% more tokens comes out at roughly 10% less spend, close to what the summary reports. The
mix moved too. Anthropic's share of token spend rose from 55.5% to 60.7% and OpenAI's fell from 40.5% to 35.2%,
while their shares of token volume barely moved (Anthropic 58.6% to 58.4%, OpenAI 38.4% to 39.5%). OpenAI's
tokens got cheaper faster.

## The bottleneck moves from cost to trust

Putting the two charts side by side, one thought stayed with me: what runs short now is not tokens but the time
of the person who has to check the output.

### More tokens mean more values that can be wrong

When each call was expensive, the question was "can we afford to run this on every document?" Once the bill stops
growing, the answer is usually yes, and the volume follows, as the second chart shows.

Volume does not make an extraction more accurate. A model that misreads one amount in a hundred still misreads
one in a hundred; at ten times the documents there are ten times as many wrong amounts to find. The cost of a
payment sent twice or a contract term booked wrong does not fall with the token price. I think this asymmetry is
where teams automating documents will run into trouble most often from here on.

### Saving tokens can erase the evidence

As volume keeps rising, it is natural to want to save tokens. The easiest way is to send less: only the first few
pages, a trimmed table, a summary of a long sheet.

The trouble starts when the part you cut held the answer. Drop the page that holds the answer and you save money
but lose the evidence. The model still answers something, and nobody can tell where that value came from. A
decision made to cut the token bill ends up raising the review bill.

So I think sending less and keeping evidence have to move together. Send only the sheets, sections and pages that
matter, and have every value come back with the page and sentence it came from, checked against the source. It
sounds simple and takes a lot of work: keeping a table's header with every row, reading hidden sheets, marking
values that came from a scanned page as OCR readings.

Someone has to build that layer. If your documents come in a few fixed formats and you have people who know
parsing, building it yourself can be the right call. If the formats vary and you need an audit trail, a tool that
does this for a living gets you there faster. That is, in the end, why we built qaechi. On our benchmark, sending
only what the fields need cut the spreadsheet text sent to the model by 78% with every value still reachable
([qaechi-parser benchmarks](https://github.com/qaechi/qaechi-parser#benchmarks)). Why the quote check matters more
than the prompt is in [LLM extraction with citations](../llm-extraction-with-citations/).

## How token spend differs from token volume and AI adoption

| | Token spend | Token volume | AI adoption |
|---|---|---|---|
| What it counts | Money paid for tokens | Tokens sent and received | Share of businesses paying for any AI product |
| Moves with | Volume and price together | Work done by models | New customers starting to pay |
| Latest Ramp reading | -10.6% (week vs same week a month earlier) | +8.1% (same comparison) | 56.8% in October 2026, +1.0 points from September |
| What it says alone | Little, unless you know the price | How much AI work is being done | How widely AI is used, not how much |

Read together: AI is used by slightly more businesses each month, those businesses run much more through models,
and they pay about the same as in August.

## What the data says, and what it does not

Before reading too much into the numbers, the limits are worth stating. Ramp describes them carefully itself.

- **The token figures come from one product.** Token volume, spend and prices cover businesses that use Ramp's
  AI Spend Management. Ramp says this is not representative of its total AI spend, though the results are
  directionally similar.
- **Past values get revised.** When a business connects a new provider, Ramp imports its history, so earlier
  points on the charts can change.
- **The latest week includes a holiday.** The week ending November 27, 2026 contains US Thanksgiving (November 26).
  I think the 10.6% drop is likely larger than the real change. The flat line since August does not depend on
  that week.
- **One week against one week is a narrow comparison.** I put more weight on the trend in the charts.
- **Adoption keeps rising, slowly.** In October 2026, 56.8% of US businesses on Ramp paid for AI, up 1.0 point
  from September and 13.2 points from a year earlier. AI's share of business spend (excluding payroll) fell from
  5.65% to 5.35% over the same month, consistent with prices falling faster than use grows.

The part I liked most was in the methodology. Ramp says the index itself is built by extracting line-item text
from the receipts and bills businesses upload. Even a dataset about AI spending is, at its base, a document
extraction problem, which was nice to see as someone who works on exactly that.

## What to measure now

If you keep watching only the cost per token after tokens got cheap, you miss the cost that is actually growing.
This is how I would change the numbers a team looks at:

1. **Cost per checked value.** Add review time to the token bill and divide by the values people actually
   trusted and used. If this rises while the token price falls, the cost has moved from the bill to the reviewer.
2. **Share of values that come with evidence.** A value with a quote and a page found in the source takes seconds
   to check; one without means reopening the document. This share decides how much review the rising volume will
   need.
3. **Whether that share drops each time you cut input.** If tokens went down and the share of evidenced values
   went down with them, you did not save anything; you threw away the page with the answer.
4. **How often people reopen the source.** If the evidence shows next to each value in review, this number should
   fall.

Then decide what fills those numbers.

| Situation | The direction I would take |
|---|---|
| A few fixed formats and people who know parsing | Build it yourself, with the quote check and page record in from the start. |
| PDFs, spreadsheets, Hancom Office files and scans arriving mixed | Use a tool that already parses each format and checks evidence; building per format is expensive. |
| An audit trail or regulation applies | Make a quote, a page and an OCR flag on every value a requirement. |
| Run cheap and in bulk now, check later | I would not. Values piled up without evidence have to be checked again, all at once. |

One thing I would not do: pick the cheapest model on price alone. A model that costs half as much and fails the
quote check twice as often moves the cost from the bill to the reviewer, where it is larger and harder to see.

## Closing

When token spend is flat and token volume keeps rising, the price is doing the work and demand is not slowing.
What I read in this data is a signal that whether you can trust the output is becoming a bigger problem than what
the tokens cost. The question to ask now is not "how do we spend less?" but "how do we trust more values in the
same time?", and I think the answer is a quote and a page on every value.
