---
title: "ClauseUp release notes"
description: What each version of ClauseUp adds and fixes, and what to know before you update.
template: clauseup.html
---

# ClauseUp release notes

As of January 2, 2027. The app shows its version in Settings, under Versions.

| Version | Status | Main features |
|---|---|---|
| [1.2.0](#v1-2-0) | In preparation | other contracts, articles of law and standard forms next to the clauses |
| [1.1.0](#v1-1-0) | In review at Microsoft Store | personal numbers under another name, an evaluation model |
| [1.0.0](#v1-0-0) | [In Microsoft Store](https://apps.microsoft.com/detail/9NVRFV1LGBHB) | values with their sentences, conflicting clauses, two contracts compared |

## 1.2.0 (in preparation) { #v1-2-0 }

You cannot install it yet. This page will say so when it has passed the review of Microsoft Store.

### Added { #v1-2-0-new }

- **Other contracts:** besides home leases it reads employment, service, supply, sales, shop lease, insurance, transfer and other contracts. Amounts, dates, periods and rates that differ between the articles and the special terms are shown as conflicts.
- **Articles of law:** next to a clause stands the article on the same subject, word for word, with its date of effect and the number of the act. The app holds 35 articles of 9 Korean acts, checked at the Korean Law Information Center on January 2, 2027.
- **Standard forms:** shows which items of the government's standard employment contract, standard home lease and standard shop lease are missing from your contract, and adds them to the questions for the other side.
- **What the AI read:** lists the name the AI received for each personal number. A switch shows the contract text with those names in place of the numbers.
- **Current text of an article:** a conflict links to its article, and the article opens at the Korean Law Information Center in your browser. Nothing from the contract is sent.
- **Question before closing:** closing the window asks first and names the work that would stop. Ollama and the running model can be closed along with it.
- **Notice of a new version:** shown at the bottom right when one is out. You can put it off, skip that version, or turn the check off in Settings. Nothing about contracts or the PC is sent.

### Fixed { #v1-2-0-fixed }

- An account number whose label was split over two lines in a narrow table went to the AI as it was.
- Amounts that differ between the articles and the special terms were sometimes not shown as a conflict.
- "null" appeared under a value when the evaluation model was off.

### Before you update { #v1-2-0-notes }

- The app does not judge whether a clause breaks the law. Results come from AI and are not legal advice.
- Accuracy has been measured for home leases only. Check the values of other contracts against the original.
- Read a contract again to see the replaced numbers and the articles if it was read with an earlier version.
- A history opened in 1.2.0 does not open in earlier versions.

## 1.1.0 (in review) { #v1-1-0 }

<figure markdown="0"><img src="../../assets/clauseup/screen-names.webp" width="1602" height="970" loading="lazy" alt="A result that says five personal numbers went to the AI under another name, with a verdict on each value"><figcaption>A result in 1.1.0, with the count of replaced numbers and the verdicts of the evaluation model. The contract is made up.</figcaption></figure>

### Added { #v1-1-0-new }

- **Personal numbers under another name:** resident, foreigner registration, phone, card, account, passport and driver's license numbers and email addresses found in the contract go to the AI as `[RRN#1]` and the like. The app puts the originals back into the answer.
- **Count of replaced numbers:** the reading screen and the result show how many were replaced, and of which kind.
- **Evaluation model (optional):** turn it on in Models and `gemma4:e4b` (6.6 GB) compares each value with the whole contract once more, then marks it "Confirmed" or "Check it". It is off at first, and reading takes longer when it is on.

### Fixed { #v1-1-0-fixed }

- An account or resident number that appeared again in another clause was stored uncovered in the history on your PC. Results already stored do not change, so after updating delete them and read the contract again.

### Before you update { #v1-1-0-notes }

- Names of people and addresses are not replaced, and a number can be missed.
- The evaluation model is AI too and can mark a wrong value "Confirmed".
- A history opened in 1.1.0 does not open in 1.0.0.

## 1.0.0 (December 31, 2026) { #v1-0-0 }

The first version in Microsoft Store.

### Added { #v1-0-0-new }

- 12 items of a Korean home lease, each with the sentence it came from
- Clauses that disagree between the articles and the special terms, side by side
- Questions to send to the other side
- Two contracts compared
- Reviewed marks, memos and text search
- Document tools: extract text, cover personal data, extract chosen values
- Reads PDF, DOCX, HWPX, XLSX, TXT and photos (JPG, PNG, TIFF, BMP)

### Known problem { #v1-0-0-known }

- An account or resident number that appears again in another clause can be stored uncovered in the history. Fixed in 1.1.0.
