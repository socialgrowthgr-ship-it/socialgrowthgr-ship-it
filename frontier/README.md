# Should the draft with the most highlights go back?

**Social Growth Research · Exact calculation on one fictional batch**

[Try the decision in English](https://socialgrowthgr-ship-it.github.io/socialgrowthgr-ship-it/articles/one-return/) · [Δοκίμασέ το στα ελληνικά](https://socialgrowthgr-ship-it.github.io/socialgrowthgr-ship-it/el/articles/one-return/)

Companion to [I approved six posts](https://socialgrowthgr-ship-it.github.io/socialgrowthgr-ship-it/articles/six-approvals/). No participants or client data. This extension has no peer review.

Eight drafts, six approvals, two returns. D2 has already gone back. In the example below, D7 has four highlights and D3 has one. **Returning D7 lets three errors through. Returning D3 lets two through.** The count that matters is how many errors remain after editing.

## What stays fixed

We use the [published dry run][dry] and its [test fixture][fixture], separate from the 576-review audit. In 724 seconds the fictional reviewer catches 16 of 18 planted errors, misses D3/E1 and D4/E2 and introduces one error on D8.

D1 and D2 started clean. We keep D1 approved and D2 returned to preserve both decisions. [By definition][code], a returned draft cannot have an introduced error, so D8 must stay approved. Of the 28 pairs of returns, just five keep these constraints. A catch on a returned draft can represent an issue named in a reason for return. We vary the coded decision only. We do not model actual edits, reasons, later revisions or publication.

## Check one pattern by hand

The [study design][design] numbers the planted errors from 0 to 17 in draft order. Mask *m* leaves error *i* unhighlighted if *i* modulo 3 equals *m*. Each pattern contains 12 correct and six false highlights. The table shows the original input, before any edits.

| Draft | Planted errors | False highlights | Visible highlights, masks 0 / 1 / 2 | Unhighlighted seeds, masks 0 / 1 / 2 | Residual if approved |
|---|---:|---:|---:|---:|---|
| D1 | 0 | 1 | 1 / 1 / 1 | 0 / 0 / 0 | None |
| D2 | 0 | 1 | 1 / 1 / 1 | 0 / 0 / 0 | None |
| D3 | 1 | 0 | 0 / 1 / 1 | 1 / 0 / 0 | E1 missed |
| D4 | 2 | 1 | 3 / 2 / 2 | 0 / 1 / 1 | E2 missed |
| D5 | 3 | 0 | 2 / 2 / 2 | 1 / 1 / 1 | None |
| D6 | 3 | 1 | 3 / 3 / 3 | 1 / 1 / 1 | None |
| D7 | 4 | 1 | 3 / 4 / 4 | 2 / 1 / 1 | None |
| D8 | 5 | 1 | 5 / 4 / 4 | 1 / 2 / 2 | One new error |

| Second return | Approved errors, all masks | Unhighlighted misses approved, mask 0 | Mask 1 | Mask 2 |
|---|---:|---:|---:|---:|
| D3 | 2 | 0 | 0 | 1 |
| D4 | 2 | 1 | 0 | 0 |
| D5 | 3 | 1 | 0 | 1 |
| D6 | 3 | 1 | 0 | 1 |
| D7 | 3 | 1 | 0 | 1 |

**Mask 1** leaves D4/E1 unhighlighted. The fictional reviewer catches that error and misses D4/E2, which was highlighted. **Mask 2** leaves D4/E2 unhighlighted. The visible counts are identical. Which passages were highlighted matters. The new error on D8 contributes to the total only.

## Three ways to choose the second return

Give each mask weight 1/3. Within a mask, average equally over tied choices. Each entry is an exact mean per eight-draft batch under that rule.

| Rule | Approved errors | Of which unhighlighted planted misses |
|---|---:|---:|
| Most original highlights among D3–D7 | 26/9 | 2/3 |
| Uniform choice among D3–D7 | 13/5 | 8/15 |
| Hindsight minimum, breaking ties by fewer unhighlighted misses | 2 | 0 |

The first rule selects D4, D6 or D7 with equal weight in mask 0, then D7 in both other masks. Its mean is (8/3 + 3 + 3) / 3. Hindsight needs the answer key. If we also freeze D3 because its sole error was missed, the uniform mean rises to 11/4 and the most-highlights mean stays at 26/9.

## What if the misses were elsewhere?

**Move just one miss.** Leave D3/E1 missed and move the second miss from D4/E2 to D7/E1. Every highlight stays in place. In mask 1 both misses are still on highlighted passages. Sending D7 back now lets two errors through and sending D4 back lets three through. Across the three masks, the most-highlights mean falls from 26/9 to **20/9** because D7 goes back with probability 7/9 instead of D4's 1/9. Uniform choice stays at **13/5**. One relocation reverses the ranking. The number of unhighlighted misses changes in masks 0 and 2.

**Try every placement.**
Move the two misses to each unordered pair of distinct planted errors. Two can occur in the same draft. Keep all other inputs fixed, including D8's new error. Moving misses can change the unhighlighted-miss score. We compare rules **within** each pair, averaging over masks and ties before comparing.

Among 153 pairs, the most-highlights rule passes fewer errors than uniform choice for **62**, more for **81** and the same number for **10**. Yet under equal weighting of pairs it passes **70/27** errors on average versus **122/45** for uniform choice, a reduction of **16/135**. The sizes of the differences matter. When both misses sit on D7, the means are 13/9 and 13/5. Every pair touching D7 favours the first rule. The ten pairs on D8 alone are ties.

As a check, each seed appears in 2/18 of the pairs. The two rules return a draft with an average of 11/3 and 13/5 planted errors respectively. Subtracting these averages times 2/18 from three recovers both means.

## What gets equal weight?

| Placement of the two misses | Most highlights | Uniform return | Fewer approved errors under most highlights |
|---|---:|---:|---:|
| 153 equally weighted seed pairs | 70/27 | 122/45 | 16/135 |
| 130 equally weighted seed pairs on different drafts | 3041/1170 | 27/10 | 59/585 |
| Same 130 placements, weighting each of 15 draft pairs equally | 8/3 | 8/3 | 0 |

First exclude the 23 pairs with both misses on the same draft. The advantage shrinks but remains. A pair of drafts with *a* and *b* seeds contributes *a × b* placements. D7 and D8 together contribute 20, while D3 and D4 contribute just two.

Now give each pair of distinct affected drafts among D3–D8 weight 1/15. Within each affected draft choose one planted error uniformly and independently. The same 130 placements remain possible. Each draft is affected in five of the 15 draft pairs. Whichever eligible draft the rule returns, it removes one error with probability 1/3, leaving **3 − 1/3 = 8/3** on average. D8 is eligible to contain a miss, but its new error keeps it out of the return choices.

The tie concerns total approved errors. Unhighlighted approved misses average 47/81 under most highlights and 5/9 under uniform return. A rule can look better on total errors when drafts with more planted errors carry more weight. A team needs evidence about where errors remain before treating either weighting as realistic.

The 153 cases exhaust a mathematical assumption. Real misses could cluster by difficulty or depend on the highlights. The exercise estimates neither reviewer behaviour nor the effect of showing highlights. Before using a count to prioritise review, compare it with independently checked errors in the approved text and record the cost of sending work back.

## A follow-up test for the approval screen

This is a proposal for a separate experiment. It does not amend the archived study. The decision to vary is whether a reviewer sees the **original count beside each draft** after editing. Showing a count could make a reviewer prioritise a draft that has already been fixed.

* Prepare fictional batches with corrected and unresolved claims. Freeze each final draft before the return decision. Show every reviewer identical highlighted passages and access to the brief. Vary only the visibility of the numerical count. Keep the queue order balanced across arms. Randomly assign reviewers to an arm, with no repeat of the same batch for an individual. Do not select only examples that favour one rule.
* Require exactly six approvals per eight drafts. For this future test all eight are eligible. Let independent scorers, blind to the display and decision, check **all eight** against the brief. Resolve disagreements before linking the scores to the decisions. Retain the frozen versions so an error found later cannot be silently removed from the original outcome.
* Define the primary contrast as the difference in mean residual errors per six approvals, visible count minus hidden count. A positive estimate would favour hiding counts. Estimate uncertainty across reviewers and batches. Report time, returns of correct drafts and the fraction of approvals containing any error separately. Predefine severity weights, if used, before seeing outcomes. A fixed quota is artificial and says little about teams free to delay the whole batch.
* Use a balanced pilot to estimate variability for a planned sample size. Complete ethics review as applicable, informed consent and preregistration before recruitment. No reader choices or social reactions enter this dataset.

The fixed quota borrows the idea of comparing risk at a given coverage from [Franc, Prusa and Voracek (2023), §2.3](https://www.jmlr.org/papers/volume24/21-0048/21-0048.pdf#page=8). Our example counts residual mistakes in a fixed batch. It does not fit a classifier. [Wei (2021)](https://proceedings.mlr.press/v139/wei21a.html) discusses outcomes selectively observed after decisions. Auditing every saved draft addresses missing editorial labels. It still cannot show what customers would have experienced had the returned copy gone live.

## Reproduce

Run from the repository root with Python 3.12 or later. No packages, network access or input files are needed. The script transcribes the pinned public constants. AI assistants prepared code and text. ChatGPT (Astra 6.3 High) and Gemini (Neon High in Antigravity) reviewed the one-miss reversal. The Python calculation supplies the reported numbers. Tests include independent arithmetic checks.

```sh
python3 frontier/frontier.py
python3 -m unittest discover -s frontier -v
```

[Results](results.json) use exact rational strings for means. D3–D7 arrays follow the second return in ascending order. [Code](frontier.py) · [Tests](test_frontier.py)

[dry]: https://github.com/socialgrowthgr-ship-it/ai-review-study/blob/976143d68c1baa8d9edabb6afa7570019efc0840/DRY_RUN.md
[fixture]: https://github.com/socialgrowthgr-ship-it/ai-review-study/blob/976143d68c1baa8d9edabb6afa7570019efc0840/tests/test_delivery.py
[design]: https://github.com/socialgrowthgr-ship-it/ai-review-study/blob/976143d68c1baa8d9edabb6afa7570019efc0840/study/design.py
[code]: https://github.com/socialgrowthgr-ship-it/ai-review-study/blob/976143d68c1baa8d9edabb6afa7570019efc0840/ERROR_CODEBOOK.md
