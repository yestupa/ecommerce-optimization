"""Two-sided, fixed horizon, equal allocation test of two independent proportions."""
import argparse
import json
import math
from statistics import NormalDist


def plan(baseline, target, daily, alpha=0.05, power=0.8, lag=0):
    if not (0 < baseline < 1 and 0 < target < 1 and abs(baseline-target) >= 1e-9):
        raise ValueError("use distinct proportions in (0,1) with absolute difference >= 1e-9")
    if not (0 < alpha < .5 and .5 < power < 1 and daily > 0 and lag >= 0):
        raise ValueError("invalid alpha, power, traffic or conversion lag")
    mean = (baseline + target) / 2
    z = NormalDist().inv_cdf
    a = z(1 - alpha / 2) * math.sqrt(2 * mean * (1 - mean))
    b = z(power) * math.sqrt(baseline*(1-baseline) + target*(1-target))
    n = math.ceil(((a + b) / (target - baseline)) ** 2)
    days = math.ceil(2 * n / daily)
    sparse = n * min(baseline, target, 1-baseline, 1-target) < 10
    return dict(per_arm=n, total=2*n, enrollment_days=days,
                earliest_read_day=days+lag, sparse_normal_approximation=sparse)


if __name__ == "__main__":
    p = argparse.ArgumentParser(description=__doc__)
    p.add_argument("baseline", type=float)
    p.add_argument("target", type=float)
    p.add_argument("daily", type=int, help="new eligible unique users per day across both arms")
    p.add_argument("--alpha", type=float, default=.05)
    p.add_argument("--power", type=float, default=.8)
    p.add_argument("--lag", type=int, default=0)
    try:
        print(json.dumps(plan(**vars(p.parse_args()))))
    except ValueError as exc:
        p.error(str(exc))
