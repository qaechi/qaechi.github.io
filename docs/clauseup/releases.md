---
title: "ClauseUp release notes"
description: What each version of ClauseUp adds and fixes, and what to know before you update.
template: clauseup.html
---

# ClauseUp release notes

As of January 2, 2027. The app shows its version in Settings, under Versions.

| Version | Status | Main features |
|---|---|---|
| [1.3.0](#v1-3-0) | In development | seven more kinds of contract, changing the kind, more articles of law |
| [1.2.0](#v1-2-0) | In preparation | other contracts, articles of law and standard forms next to the clauses |
| [1.1.0](#v1-1-0) | In review at Microsoft Store | personal numbers under another name, an evaluation model |
| [1.0.0](#v1-0-0) | [In Microsoft Store](https://apps.microsoft.com/detail/9NVRFV1LGBHB) | values with their sentences, conflicting clauses, two contracts compared |

## 1.3.0 (in development) { #v1-3-0 }

You cannot install it yet. It goes to Microsoft Store after 1.2.0 is public, and may change before that.

<figure markdown="0"><img src="../../assets/clauseup/screen-basis.webp" width="1602" height="1003" loading="lazy" alt="The References screen in Korean: a table of acts with their number of articles, date of effect and kinds of contract"><figcaption>The References screen of 1.3.0, here in Korean. It lists the articles in the app by act.</figcaption></figure>

### Added { #v1-3-0-new }

- **Seven more kinds of contract:** loans and IOUs, confidentiality, construction, franchise and dealership, copyright and licences, rental and leasing of goods, membership and services. Each kind has its own items.
- **Changing the kind:** when the app takes a contract for another kind, change it in the result and the contract is read again. The file is not needed, and the covered numbers still go to the AI under another name.
- **More articles of law:** 73 articles of 22 Korean acts, up from 35 of 9. New are the acts on interest limits, construction, franchises, copyright, standard terms and door-to-door sales, among others.
- **More items to compare:** the standard private construction contract, two standard publishing contracts, and the contents that the law requires of franchise and dealership contracts.
- **References:** the articles and the items of the standard forms can be read on their own.

### Changed { #v1-3-0-changed }

- The menu is now Contracts, References, Tools, Statistics and Settings, each with its parts below it. Models moved into Settings.
- Ctrl+1 to 5 follow the new order of the menu.
- The "Standard form" tab of a result is now called "Items".

### Fixed { #v1-3-0-fixed }

- A period or an amount on a cover sheet that differs from the one in an article was sometimes not shown as a conflict.
- A value stayed empty when the AI left out the comma of an amount.

### Accuracy { #v1-3-0-accuracy }

Measured with the default model `gemma4:e2b` on two made-up contracts of each new kind, 14 in all. The right answers were written down before the test.

| Kind | Right in the first test | After the fixes |
|---|---|---|
| Loan | 29 of 30 | 30 of 30 |
| Confidentiality | 31 of 32 | 31 of 32 |
| Construction | 38 of 42 | 42 of 42 |
| Franchise | 38 of 38 | 38 of 38 |
| Copyright | 37 of 38 | 38 of 38 |
| Rental | 39 of 40 | 39 of 40 |
| Membership | 34 of 36 | 36 of 36 |
| **Total** | **246 of 256** | **254 of 256** |

Of 8 places written differently on purpose, the first test showed 7 as conflicts and the second all 8.

An item that is not in the contract counts as right when the app says so. The first test is closer to what a contract the app has never seen gives; the second used the same contracts again, with one wrong answer of ours corrected, and is therefore higher. The contracts are few and made up, so neither number is the accuracy on real ones.

### Before you update { #v1-3-0-notes }

- The app does not judge whether a clause breaks the law. Results come from AI and are not legal advice.
- Check the values of contracts other than home leases against the original.
- Reading a contract again as another kind clears its ticks. Its name and memo stay.
- There is no standard form for loan, confidentiality, rental and membership contracts, so only the articles of law are shown.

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
