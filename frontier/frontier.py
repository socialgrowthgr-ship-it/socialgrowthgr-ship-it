"""Exact sensitivity analysis of one invented review. No participant inputs."""
import json
from collections import defaultdict
from fractions import Fraction
from itertools import combinations

SOURCE = "https://github.com/socialgrowthgr-ship-it/ai-review-study/tree/976143d68c1baa8d9edabb6afa7570019efc0840"
# Pinned study/design.py uses zero-based seed indices across all drafts.
SEED_COUNTS = (0, 0, 1, 2, 3, 3, 4, 5)
FALSE_FLAGS = (1, 1, 0, 1, 0, 1, 1, 1)
MASKS = range(3)
DRAFTS = tuple(range(1, 9))
SEEDS = tuple(d for d, n in enumerate(SEED_COUNTS, 1) for _ in range(n))
# tests/test_delivery.py misses D3/E1 and D4/E2. D8 has one new error.
ORIGINAL = (0, 2)
# Keep D3/E1 and move the second missed label from D4/E2 to D7/E1.
RELOCATED = (0, 9)
# Keep one clean return (D2), one clean approval (D1), and D8 approved.
CHOICES = tuple(b for a, b in combinations(DRAFTS, 2) if a == 2 and b != 8)


def highlights(mask):
    """Total visible marks on each draft, including marks on correct text."""
    counts = list(FALSE_FLAGS)
    for i, d in enumerate(SEEDS):
        counts[d - 1] += int(i % len(MASKS) != mask)
    return counts


def cost(pair, mask, second):
    """Approved errors and, among those, unhighlighted seeded misses."""
    if second not in CHOICES:
        raise ValueError("Second return must be D3 through D7")
    passed = [i for i in pair if SEEDS[i] not in (2, second)]
    return 1 + len(passed), sum(i % len(MASKS) == mask for i in passed)


def mean(rows):
    return tuple(Fraction(sum(column), len(rows)) for column in zip(*rows))


def evaluate(pair, options=CHOICES):
    """Average within tied choices first, then weight each mask equally."""
    policies = {"most_marks": [], "uniform": [], "hindsight": []}
    for mask in MASKS:
        flags = highlights(mask)
        best = max(flags[d - 1] for d in options)
        values = {d: cost(pair, mask, d) for d in options}
        policies["most_marks"].append(mean([v for d, v in values.items() if flags[d - 1] == best]))
        policies["uniform"].append(mean(list(values.values())))
        # A lower bound with access to both missed labels, never a deployable policy.
        policies["hindsight"].append(min(values.values()))
    return {key: mean(rows) for key, rows in policies.items()}


def encode(scores):
    return {key: {"approved_errors": str(a), "unhighlighted_misses_approved": str(b)}
            for key, (a, b) in scores.items()}


def pool(rows):
    """Equal weights within a group of policy summaries."""
    return {p: mean([s[p] for s in rows]) for p in rows[0]}


def different_drafts(by_drafts):
    # Both averages use the exact same seed pairs. Only their weights change.
    flat = [row for group in by_drafts.values() for row in group]
    grouped = [pool(group) for group in by_drafts.values()]
    return {
        "seed_pairs": len(flat),
        "draft_pairs": len(grouped),
        "equal_seed_pair_means": encode(pool(flat)),
        "equal_draft_pair_means": encode(pool(grouped)),
    }


def run():
    cases = []
    for mask in MASKS:
        outcomes = [cost(ORIGINAL, mask, d) for d in CHOICES]
        cases.append({
            "mask": mask,
            "marks_D1_to_D8": highlights(mask),
            "unhighlighted_seeds_D1_to_D8": [SEEDS[mask::3].count(d) for d in DRAFTS],
            "approved_errors_D3_to_D7": [a for a, _ in outcomes],
            "unhighlighted_misses_approved_D3_to_D7": [b for _, b in outcomes],
        })
    scores = []
    by_drafts = defaultdict(list)
    for i, j in combinations(range(len(SEEDS)), 2):
        row = evaluate((i, j))
        scores.append(row)
        if SEEDS[i] != SEEDS[j]:
            by_drafts[SEEDS[i], SEEDS[j]].append(row)
    delta = [s["most_marks"][0] - s["uniform"][0] for s in scores]
    return {
        "source": SOURCE,
        "unit": "one invented block of eight drafts, six approved, D2 always returned",
        "original": cases,
        "original_means": encode(evaluate(ORIGINAL)),
        "relocated_D3_E1_and_D7_E1_means": encode(evaluate(RELOCATED)),
        "original_means_freeze_D3_approved": encode(evaluate(ORIGINAL, CHOICES[1:])),
        "two_miss_sensitivity": {
            "pairs": len(scores),
            "most_marks_fewer_approved_errors": sum(x < 0 for x in delta),
            "most_marks_more_approved_errors": sum(x > 0 for x in delta),
            "ties": delta.count(0),
            "equal_pair_means": encode(pool(scores)),
            "different_drafts_only": different_drafts(by_drafts),
        },
    }


if __name__ == "__main__":
    print(json.dumps(run(), indent=2))
