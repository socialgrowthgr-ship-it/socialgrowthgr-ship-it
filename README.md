# Stamatios Kalogeropoulos

Founder of [Social Growth](https://socialgrowth.gr) · Applied AI research and development

I build tools for the people who decide whether AI-generated content is ready to publish. My background is in economics. At Social Growth, I study the trade-off between the time a review takes and the errors it catches.

**[Try four review examples](https://socialgrowthgr-ship-it.github.io/socialgrowthgr-ship-it/)** · [Δοκιμάστε τον έλεγχο στα ελληνικά](https://socialgrowthgr-ship-it.github.io/socialgrowthgr-ship-it/el/) · [Methods and limitations](https://github.com/socialgrowthgr-ship-it/ai-review-study/blob/main/PROTOCOL.md)

## When a tool flags errors, what do reviewers stop seeing?

I can miss a wrong date twice. Once I send the post back for a different correction. Once I approve it. My review score is the same. The customer faces a different risk.

Our [technical report](https://socialgrowthgr-ship-it.github.io/socialgrowthgr-ship-it/review/) uses 576 invented reviews to show when the review score and the number of errors on approved drafts can move in opposite directions. The human experiment is still a proposal. [DOI 10.5281/zenodo.25691583](https://doi.org/10.5281/zenodo.25691583) · [Read the PDF](https://socialgrowthgr-ship-it.github.io/socialgrowthgr-ship-it/review/SG-TR-2026-01.pdf) · [Reproduce the calculation](https://github.com/socialgrowthgr-ship-it/ai-review-study/tree/main/audit) · [Run four checks on eight drafts](https://github.com/socialgrowthgr-ship-it/ai-review-study/blob/976143d68c1baa8d9edabb6afa7570019efc0840/DRY_RUN.md) · [AI contributions](https://github.com/socialgrowthgr-ship-it/ai-review-study/blob/main/AI_USE.md)

**Where should I spend three minutes?** Before I build a tool that assigns creative work to people and models, I want to know whether a creator’s advantage on one brief carries over to the next. [Explore the planning simulation](https://github.com/socialgrowthgr-ship-it/ai-review-study/tree/main/trailer).

## From the first idea to the final post

1. [Three minutes to improve a trailer. Do I change the idea or the shots?](https://socialgrowthgr-ship-it.github.io/socialgrowthgr-ship-it/articles/three-minutes/) · [Ελληνικά](https://socialgrowthgr-ship-it.github.io/socialgrowthgr-ship-it/el/articles/three-minutes/)
2. [I approved six posts. How many still had an error?](https://socialgrowthgr-ship-it.github.io/socialgrowthgr-ship-it/articles/six-approvals/) · [Ελληνικά](https://socialgrowthgr-ship-it.github.io/socialgrowthgr-ship-it/el/articles/six-approvals/)
3. [The file passed. Would you still hold the post?](https://socialgrowthgr-ship-it.github.io/socialgrowthgr-ship-it/articles/after-approval/) · [Ελληνικά](https://socialgrowthgr-ship-it.github.io/socialgrowthgr-ship-it/el/articles/after-approval/)
4. [Which draft would you send back?](https://socialgrowthgr-ship-it.github.io/socialgrowthgr-ship-it/articles/one-return/) · [Ελληνικά](https://socialgrowthgr-ship-it.github.io/socialgrowthgr-ship-it/el/articles/one-return/) · [Reproduce the 153 cases](https://github.com/socialgrowthgr-ship-it/socialgrowthgr-ship-it/tree/main/frontier)

## What happens between a draft and a published post?

In a fictional brief, a workshop costs **€40 per person**. The brief says materials cost another **€8**. An AI draft reads *“Join us for €40, materials included.”*

**Before approval** · Can a highlight help someone catch that error? What if it draws attention to another detail instead? Our [study protocol](https://github.com/socialgrowthgr-ship-it/ai-review-study) compares review with and without highlights. It includes a plan to measure missed errors, false alarms and review time. It contains synthetic examples and no participant findings.

**After approval** · If someone changes the corrected caption, how can the team tell? [SG Artifact Guard](https://github.com/socialgrowthgr-ship-it/sg-artifact-guard) is our open-source Python tool for checking files and delivery details against a recorded review decision. It can flag a changed caption. A person still has to check whether the price is right.

[Reproduce our five software checks](https://github.com/socialgrowthgr-ship-it/socialgrowthgr-ship-it/blob/main/checks/NOTE.md) · [Run the tool](https://github.com/socialgrowthgr-ship-it/sg-artifact-guard#requirements-and-installation) · [Practical examples in Greek and English](https://github.com/socialgrowthgr-ship-it/sg-artifact-guard/blob/main/USE_CASES.md)

## Research collaboration

I welcome feedback on review methods, independent replications and examples of errors that are hard to catch. Please use fictional examples and keep client material private.

[info@socialgrowth.gr](mailto:info@socialgrowth.gr) · [Social Growth](https://socialgrowth.gr/en)
