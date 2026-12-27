"""Run with Python 3 and PyYAML. These checks cannot recover the underlying games."""
from math import comb
from pathlib import Path

import yaml

root = Path(__file__).resolve().parents[2]
charts = yaml.safe_load((root / "hugo/data/mirage.yaml").read_text(encoding="utf-8-sig"))


def count(percent, total):
    """Require exactly one integer count compatible with rounding to one decimal."""
    matches = [n for n in range(total + 1) if round(100 * n / total, 1) == percent]
    assert len(matches) == 1, (percent, total, matches)
    return matches[0]


def fisher(left, right, n=98, m=206):
    """Two-sided conditional test. Sum outcomes no more likely than the observed table."""
    hits = left + right
    weights = {i: comb(n, i) * comb(m, hits - i)
               for i in range(max(0, hits-m), min(n, hits) + 1)}
    return sum(w for w in weights.values() if w <= weights[left]) / comb(n + m, hits)


assert 206 + 98 + 8 + 85 == 397
for row in charts["models"]["rows"]:
    a = count(row["values"][0], 98)
    b = count(row["values"][1], 206)
    p = fisher(a, b)
    if "p" in row:
        assert f"{p:.4f}" == row["p"]
    print(row["label"], a, b, f"p = {p:.8f}", "" if "p" in row else "(unprinted)")

motifs = [count(row["values"][0], 397) for row in charts["motifs"]["rows"]]
print("Overlapping category counts", motifs, "sum", sum(motifs))
for n in [12, 207, 11]:
    print(f"{n}/397 = {n/397:.4%}")

for c in charts["quota"]["scenarios"]:
    print(c["name"], "post ratio", round(c["surge"] / c["normal"], 4),
          "build ratio", round(c["surgegames"] / c["normalgames"], 4),
          "surge posts/day", round(c["surge"] / 7, 2),
          "surge posts/10 minutes", round(c["surge"] / 1008, 2))

assert charts["steam"]["series"][0]["values"] == [18395, 21134, 35554]
assert charts["steam"]["series"][1]["values"] == [15, 14, 10]
print(f"Steam growth {35554/21134-1:.3%}, disclosures {12311/29554:.3%}")
print(f"November at most ten concurrent players {1-1925/11127:.3%}")
print(f"Next Fest top 25 {2/25:.3%}, below 100 {2427/6942:.3%}")
