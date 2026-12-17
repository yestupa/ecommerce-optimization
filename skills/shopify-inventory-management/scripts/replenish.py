"""Single SKU/location. Deliveries arrive at the start of each day, shortages carry over."""
import argparse
import json
import math
from decimal import Decimal


def plan(available, daily, lead, review, safety, pack=1, minimum=0, inbound=()):
    if min(available, lead, review, safety, minimum) < 0 or pack < 1 or lead < 1:
        raise ValueError("expected non-negative quantities, lead and pack at least 1")
    if not math.isfinite(daily) or not 0 <= daily <= 1e12 or lead + review > 3650:
        raise ValueError("invalid demand or horizon beyond 3650 days")
    rate = Decimal(str(daily))
    receipts = {}
    for item in inbound:
        day, quantity = map(int, item.split(":"))
        if day < 1 or quantity < 1:
            raise ValueError("inbound must be day:units, both positive")
        receipts[day] = receipts.get(day, 0) + quantity
    horizon = lead + review
    position = available
    outage = None
    shortage = needed = 0
    for day in range(1, horizon + 1):
        position += receipts.get(day, 0)
        end = position - rate * day
        if end < 0 and outage is None:
            outage = day
        if day <= lead:
            shortage = max(shortage, math.ceil(-end))
        else:
            needed = max(needed, math.ceil(safety - end))
    if review == 0:
        needed = max(needed, math.ceil(safety - end))
    order = ((max(needed, minimum) + pack - 1) // pack) * pack if needed else 0
    return dict(reorder_point=math.ceil(rate*lead+safety), horizon_days=horizon,
                first_shortage_without_order=outage, max_gap_during_lead=shortage,
                new_order_arrives_day=lead+1, suggested_units=order,
                outside_horizon=sum(q for d,q in receipts.items() if d>horizon))


if __name__ == "__main__":
    p = argparse.ArgumentParser(description=__doc__)
    for name in ("available", "daily", "lead", "review", "safety"):
        p.add_argument(name, type=float if name=="daily" else int)
    p.add_argument("--pack", type=int, default=1)
    p.add_argument("--minimum", type=int, default=0)
    p.add_argument("--inbound", action="append", default=[])
    try:
        print(json.dumps(plan(**vars(p.parse_args()))))
    except (ValueError, OverflowError) as exc:
        p.error(str(exc))
