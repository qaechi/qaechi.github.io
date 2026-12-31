---
title: "ClauseUp release notes"
description: What each version of ClauseUp adds and fixes, and what to know before you update.
template: clauseup.html
---

# ClauseUp release notes

As of December 31, 2026. The app shows its version in Settings, under Versions.

| Version | Status | Main features |
|---|---|---|
| [1.1.0](#v1-1-0) | Store update in preparation | personal numbers under another name, an evaluation model |
| [1.0.0](#v1-0-0) | [In Microsoft Store](https://apps.microsoft.com/detail/9NVRFV1LGBHB) | values with their sentences, conflicting clauses, two contracts compared |

## 1.1.0 (in preparation) { #v1-1-0 }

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
