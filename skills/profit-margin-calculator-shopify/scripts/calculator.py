"""Offline order economics. Each row is an actual or modelled order, not an order line."""
import argparse
import csv
import json
import sys
from decimal import Decimal as D, InvalidOperation, ROUND_HALF_UP, ROUND_CEILING

FIELDS = "goods shipping_income refunds net_cogs fulfillment payment platform other ads overhead target".split()
HEAD = ["case", "currency", *FIELDS]


def amount(value):
    if not value or not value.strip():
        raise ValueError("missing amount, use explicit 0 only when confirmed")
    v = D(value.strip())
    if not v.is_finite() or v < 0 or v > D("1E14") or v != v.quantize(D("0.01")):
        raise ValueError("expected finite non-negative amount with up to two decimals")
    return v


def money(v):
    return str(v.quantize(D("0.01"), rounding=ROUND_HALF_UP))


def calculate(row):
    if not row.get("case") or not row["case"].strip():
        raise ValueError("missing case")
    currency = (row.get("currency") or "").strip()
    if not (currency.isascii() and currency.isalpha() and currency.isupper() and len(currency) == 3):
        raise ValueError("currency must be three uppercase letters")
    x = {k: amount(row[k]) for k in FIELDS}
    net = x["goods"] + x["shipping_income"] - x["refunds"]
    if net < 0:
        raise ValueError("refund exceeds revenue; reconcile order scope")
    variable = sum(x[k] for k in ("net_cogs", "fulfillment", "payment", "platform", "other"))
    before = net - variable
    after = before - x["ads"]
    cap = before - x["overhead"]
    target_cap = cap - x["target"]

    def threshold(limit):
        if limit <= 0 or net <= 0:
            return None
        return str((net / limit).quantize(D("0.0001"), rounding=ROUND_CEILING))

    return dict(case=row["case"], currency=currency, revenue=money(net),
                before_ads=money(before), after_ads=money(after),
                balance=money(after-x["overhead"]), break_even_budget=money(cap),
                break_even_roas=threshold(cap), target_budget=money(target_cap),
                target_roas=threshold(target_cap),
                actual_roas=str((net/x["ads"]).quantize(D("0.0001"), rounding=ROUND_HALF_UP))
                if x["ads"] else None)


def run(stream):
    rows = csv.DictReader(stream, strict=True)
    if sorted(rows.fieldnames or []) != sorted(HEAD):
        raise ValueError("expected unique columns: " + ",".join(HEAD))
    results, seen = [], set()
    for row in rows:
        try:
            if None in row or (row.get("case") or "").strip() in seen:
                raise ValueError("extra column or duplicate case")
            results.append(calculate(row))
            seen.add(row["case"].strip())
        except (ValueError, InvalidOperation) as err:
            raise ValueError(f"line {rows.line_num}: invalid amounts or fields ({err})") from err
    if not results:
        raise ValueError("empty dataset")
    return results


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("csv_path")
    args = parser.parse_args()
    try:
        with open(args.csv_path, encoding="utf-8-sig", newline="") as stream:
            print(json.dumps(run(stream), ensure_ascii=False, indent=2))
    except (OSError, ValueError, csv.Error) as err:
        sys.exit(str(err))
