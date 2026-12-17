"""Compare paid orders with individual purchase events; no network and no aggregation across currencies."""
import argparse
import csv
import json
import re
import sys
from collections import Counter, defaultdict
from decimal import Decimal, InvalidOperation


def read(path, unique):
    by_id = defaultdict(list)
    with open(path, encoding="utf-8-sig", newline="") as stream:
        rows = csv.DictReader(stream, strict=True)
        if sorted(rows.fieldnames or []) != ["currency", "transaction_id", "value"]:
            raise ValueError("Expected only transaction_id,currency,value")
        for row in rows:
            key = row.get("transaction_id")
            cur = row.get("currency")
            if None in row or not key or key.strip() != key or not re.fullmatch(r"[A-Z]{3}", cur or ""):
                raise ValueError(f"Invalid key, currency or columns on line {rows.line_num}")
            if unique and key in by_id:
                raise ValueError(f"Duplicate paid order on line {rows.line_num}; provide one row per order")
            try:
                value = Decimal(row["value"] or "")
                if not value.is_finite() or value < 0 or value > Decimal("1E14"):
                    raise ValueError
            except (InvalidOperation, ValueError):
                raise ValueError(f"Invalid value on line {rows.line_num}") from None
            by_id[key].append((cur, value))
    return by_id


def reconcile(orders_path, events_path, tolerance=Decimal("0")):
    if not tolerance.is_finite() or tolerance < 0:
        raise ValueError("Use a finite non-negative absolute tolerance")
    orders, events = read(orders_path, True), read(events_path, False)
    if not (orders or events):
        raise ValueError("Both files are empty")
    exceptions = []
    counts = Counter()
    for key in sorted(orders.keys() | events.keys()):
        order = orders.get(key)
        hits = events.get(key, [])
        flags = []
        if not order:
            flags.append("events_only")
        if not hits:
            flags.append("orders_only")
        if len(hits) > 1:
            flags.append("duplicate_events")
        if order and hits:
            cur, value = order[0]
            if any(c != cur for c, v in hits):
                flags.append("currency_mismatch")
            if any(c == cur and abs(v-value) > tolerance for c, v in hits):
                flags.append("value_mismatch")
        if flags:
            counts.update(flags)
            exceptions.append(dict(transaction_id=key, flags=flags, order=order, events=hits))
        else:
            counts["matched"] += 1
    return dict(orders=len(orders), event_rows=sum(map(len, events.values())),
                event_ids=len(events), counts=dict(counts), exceptions=exceptions)


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("orders_path")
    parser.add_argument("events_path")
    parser.add_argument("--tolerance", default="0")
    try:
        args = parser.parse_args()
        args.tolerance = Decimal(args.tolerance)
        print(json.dumps(reconcile(**vars(args)), ensure_ascii=False, default=str, indent=2))
    except InvalidOperation:
        sys.exit("Invalid decimal tolerance")
    except (OSError, ValueError, csv.Error) as exc:
        sys.exit(str(exc))
