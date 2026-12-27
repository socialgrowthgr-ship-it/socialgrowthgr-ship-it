# What can change after approval?

**Social Growth · Engineering check · 27 December 2026**

A fictional workshop costs €40 per person plus €8 for materials. A caption saying “materials included” would mislead readers. Can a file consistency check tell when that mistake entered the process?

## What we observed

Each row starts with a fresh text poster, metadata and simulated approval. We ran the local `freeze`, `record` and `verify` commands in a temporary directory. In the first four cases we approved the accurate caption. In the fifth, we deliberately approved the misleading caption.

| Case | What changed after approval | CLI result |
| --- | --- | --- |
| Baseline | Nothing | Valid |
| Caption | Materials changed from an €8 extra to included | Metadata mismatch |
| Destination | Example account A changed to B | Metadata mismatch |
| Poster | Saturday changed to Thursday | Poster mismatch |
| Misleading at approval | Nothing | Valid |

The **same misleading caption** failed when introduced after approval and passed when present at approval. The CLI identifies the changed file. Both the caption and destination live in that file, so a metadata mismatch alone does not distinguish them.

## Reproduce the check

Tested with Python 3.12.14 and [SG Artifact Guard v0.1.1 at commit 6d067fd](https://github.com/socialgrowthgr-ship-it/sg-artifact-guard/tree/6d067fde24d7f650c6150e13243437724b3397e5). Use Python 3.10 or later. From the directory containing [check_handoff.py](check_handoff.py), run the following in a clean workspace.

```sh
git clone https://github.com/socialgrowthgr-ship-it/sg-artifact-guard.git
git -C sg-artifact-guard checkout --detach 6d067fde24d7f650c6150e13243437724b3397e5
python3 check_handoff.py sg-artifact-guard/sg_artifact_guard.py
```

[Recorded output](results.txt) lists all five cases. The script checks the exit code and JSON result for each verification and stops on an unexpected outcome. After checkout, it needs no network access or third-party packages.

These are five synthetic software checks. They say nothing about human accuracy, time savings or performance in production. The unsigned receipt cannot authenticate a reviewer or grant permission to publish. A person still has to check the price against the brief.
