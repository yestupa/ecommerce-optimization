# Run the four offline examples

[简体中文](tools.md) · [Skill directory](../README.en.md)

Python is optional for analysis and drafting. For local calculations, download and extract the repository. Open a terminal at the root containing README.md. Check `python3 --version` for Python 3.10 or later. Windows users can substitute `py -3` for `python3`. The scripts read local files and arguments, make no network calls and never modify the store.

1. Run the samples unchanged and compare your results.
2. Copy example data into a private folder outside the repository. Edit the copy, keep headers, save as UTF-8 CSV and preserve anonymous text IDs. Never upload real orders to a public repository.
3. Replace sample paths with your copies. Enclose paths containing spaces in double quotes.
4. Read the output in your terminal. To save it, append `> result.json` to the command, choosing an unused filename.

## Order contribution

```bash
python3 skills/store-profit-calculator/scripts/calculator.py skills/store-profit-calculator/assets/orders.csv
```

The baseline has net revenue of 100, pre-ad contribution of 40, post-ad contribution of 20 and a balance of 15 after allocated costs. To retain 10, spend at most 25 per order for a target ROAS of 4. The partially refunded balance is negative 6. A full refund leaves no positive ad allowance and the threshold returns null. See the [cost definitions](../skills/store-profit-calculator/SKILL.md#english).

## Replenishment

```bash
python3 skills/store-inventory/scripts/replenish.py 30 5 7 7 10 --pack 6 --minimum 12 --inbound 9:20
```

Start with 30 sellable units, daily demand of 5, a 7-day lead time, a 7-day review interval, 10 safety units, cases of 6 and a minimum order of 12. A receipt of 20 units at the start of day 9 still leaves a 5-unit gap on day 7. The proposed regular order is 30 units. Change the receipt to `--inbound 12:20` and the later delivery increases the proposal to 36 units. See [inventory definitions](../skills/store-inventory/SKILL.md#english).

## A/B test sample size

```bash
python3 skills/ecommerce-ab-testing/scripts/sample_size.py 0.02 0.022 2000 --lag 7
```

To detect a change from 2% to 2.2% with 2,000 new eligible users per day across both arms, this approximation returns 80,682 people per group, 81 enrollment days and a further 7 days of lag. Check business cycles and allocation before launch. See [model limits](../skills/ecommerce-ab-testing/SKILL.md#english).

## GA4 purchase reconciliation

```bash
python3 skills/store-tracking-audit/scripts/reconcile.py skills/store-tracking-audit/assets/paid.csv skills/store-tracking-audit/assets/events.csv
```

In the sample, 001 matches, 002 fires twice, 003 appears only in paid orders, 004 has a different amount, 005 has a different currency and 006 appears only in events. Align dates, purchase value and consent before diagnosing tracking issues. See the [file requirements](../skills/store-tracking-audit/SKILL.md#english).
