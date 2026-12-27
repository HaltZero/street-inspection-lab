"""A small sensitivity analysis for street inspection coverage. Synthetic data only."""

from dataclasses import dataclass
from itertools import product
from statistics import mean
from typing import Optional, Sequence

# Four scheduled, equal-length visits. None is a missed visit, 0 is an observed count.
CEDAR = (4, 2, None, None)
ELM = (2, 1, 3, 2)
CAP = 6


@dataclass(frozen=True)
class Summary:
    observed: int
    scheduled: int
    observed_mean: Optional[float]
    lower: float
    upper: float


def summarize(visits: Sequence[Optional[int]], cap: int) -> Summary:
    """Bound the full-schedule mean assuming each count is between 0 and cap."""
    if not visits or type(cap) is not int or cap < 0:
        raise ValueError("Provide at least one visit and a nonnegative integer cap.")
    known = [x for x in visits if x is not None]
    if any(type(x) is not int or not 0 <= x <= cap for x in known):
        raise ValueError("Counts must be integers in [0, cap] or None.")
    n = len(visits)
    total = sum(known)
    return Summary(
        len(known), n, mean(known) if known else None,
        total / n, (total + (n - len(known)) * cap) / n,
    )


def compare_cedar_to_elm(cap: int = CAP) -> dict[str, int]:
    """Enumerate the two unknown slots. The counts are scenarios, not probabilities."""
    summary = summarize(CEDAR, cap)
    summarize(ELM, cap)
    counts = {"below": 0, "equal": 0, "above": 0}
    known_total = sum(x for x in CEDAR if x is not None)
    # Both streets have the same scheduled exposure, so integer totals suffice.
    for fill in product(range(cap + 1), repeat=summary.scheduled - summary.observed):
        delta = known_total + sum(fill) - sum(ELM)
        order = "below" if delta < 0 else "above" if delta > 0 else "equal"
        counts[order] += 1
    return counts


if __name__ == "__main__":
    print("Street  Coverage  Observed mean  Full-schedule bounds")
    for street, visits in (("Cedar", CEDAR), ("Elm", ELM)):
        s = summarize(visits, CAP)
        print(f"{street:7} {s.observed}/{s.scheduled}       {s.observed_mean:5.2f}"
              f"          [{s.lower:.2f}, {s.upper:.2f}]")
    print("Cedar vs Elm:", compare_cedar_to_elm())
