# Dynamic pricing simulation · Decision rules

[中文](decision.zh-CN.md) · [English](decision.md)

## 1. Establish the Evidence Boundary

List the exports, pages, cost sheets, platform settings, and seller facts actually inspected. Label each material input:

- **Confirmed:** supported by inspected evidence.
- **Assumption:** an explicit scenario placeholder, not an observed fact.
- **Unknown:** missing information that blocks reliable automation.

Do not invent demand, competitor history, costs, fees, elasticity, conversion, or platform capability. A visible competitor price is a point-in-time observation, not a durable market signal.

## 2. Calculate Economic Guardrails

Use realized seller-funded economics:

```text
Net Revenue = Selling Price - Seller-Funded Discounts - Refund Allowance
Contribution $ = Net Revenue - COGS - Variable Selling Costs
Contribution % = Contribution $ / Net Revenue
```

When percentage fees apply to selling price:

```text
Price Floor = (Unit Cost + Fixed Variable Costs + Target Contribution $) / (1 - Variable Fee Rate)
```

Model base, high-return, high-ad-cost, promotion-stack, and fee-change cases. Keep a contractual or legal minimum separate from the calculated economic floor. Define a ceiling from value, reference-price, policy, and customer-trust constraints. Do not create artificial scarcity or an inflated reference price.

## 3. Classify SKU Automation Eligibility

Assign each SKU to one control tier:

| Tier | Appropriate when | Required control |
|---|---|---|
| Auto-eligible | reliable economics, stable identifier, trusted signals, reversible changes | bounded rules, logs, alerts, kill switch |
| Approval-required | launch, high margin risk, large price step, strategic product, sparse data | human review before publish |
| Manual-only | missing costs, MAP/legal ambiguity, bundles, custom products, unstable feed, sensitive category | analysis only |

Default uncertain SKUs to the more restrictive tier. Automation convenience is not evidence that a SKU is safe to automate.

## 4. Select and Validate Signals

For every signal, record source, freshness, coverage, failure mode, and fallback:

- **Competitor:** only normalized, comparable, available offers. Reject mismatched packs, used items, suspicious sellers, and stale captures.
- **Demand:** use observed seller traffic and orders with timestamps. Separate price effects from ads, content, seasonality, and stock.
- **Inventory:** use on-hand, age, sell-through, lead time, and replenishment risk. Do not treat a feed error as surplus or scarcity.
- **Time or event:** use scheduled windows with explicit start, end, timezone, and promotion interaction.
- **Own promotion:** distinguish seller-funded from platform-funded incentives and confirm whether discounts stack.

Never use protected personal characteristics or opaque customer vulnerability to set individualized prices. Avoid price-gouging, collusion, and discriminatory outcomes.

## 5. Build the Rule Matrix

Each rule must specify:

| Field | Requirement |
|---|---|
| Scope | channel, market, SKU group, exclusions |
| Trigger | measurable condition and minimum duration |
| Evidence gate | freshness and completeness required |
| Action | hold, increase, decrease, or request approval |
| Step limit | maximum absolute and percentage change per action |
| Floor/ceiling | seller-approved hard bounds |
| Cooldown | minimum time before another change |
| Precedence | which rule wins when triggers conflict |
| Approval | automatic, reviewer, or manual-only |
| Recovery | revert target and anomaly response |

Use deterministic rules first when data is sparse or explainability matters. An algorithmic recommendation still requires the same economics, input-quality, authorization, and rollback gates.

## 6. Simulate Before Enabling

Replay or model at least:

- ordinary demand and competitor movement
- a competitor stockout or feed disappearance
- an extreme competitor price or mismatched offer
- promotion and coupon stacking
- a high-return or fee-change downside
- low inventory, excess inventory, and replenishment delay
- repeated undercutting that could create a price loop
- stale or unavailable input data.

Report rule firings, resulting price, contribution, approval path, clipped actions, and stop conditions. If reliable historical data is unavailable, use clearly labeled synthetic boundary cases rather than pretending to backtest.

## 7. Design Governance and Rollback

Require:

- least-privilege account access and an authorized owner
- versioned rules, change reason, actor, timestamp, old price, new price, and signal snapshot
- alerts for floor or ceiling contact, excessive frequency, missing data, feed mismatch, and abnormal price movement
- a circuit breaker that freezes or reverts changes when thresholds are breached
- a documented manual override and emergency stop
- current platform, legal, tax, MAP, and consumer-protection review.

The system must fail closed: when a required signal, cost, rule, or authorization is missing, hold the last approved price or route to review.

## 8. Stage the Rollout and Measurement

Start in observe-only mode, then shadow recommendations, then a small reversible pilot, and only then expand approved automation. Capture the pre-change baseline and monitor realized price, units, net revenue, contribution dollars, conversion where reliable, return rate, promotion cost, inventory, rule frequency, overrides, errors, and competitor response.

Define keep, revise, pause, and revert gates before launch. Do not attribute changes to price alone when traffic, ads, content, assortment, stock, seasonality, or promotions changed simultaneously.

## Domain rules

- Never enable, edit, or publish a live price or repricing rule without explicit authorization.
- The seller-approved hard floor and ceiling override every signal and model output.
- Do not automatically follow the lowest visible offer or create an undercutting loop.
- Keep platform-funded and seller-funded discounts separate and model discount stacking.
- Treat MAP and resale-price restrictions as legal or contractual matters requiring jurisdiction-specific review.
- Do not recommend collusion, deceptive reference prices, price gouging, or discriminatory personalized pricing.
- Use observable rules, logs, approvals, rollback, and a kill switch for every automated scope.
- Recheck current platform rules and account capabilities before implementation.
