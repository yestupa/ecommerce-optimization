# Price candidates and elasticity · Decision rules

[中文](decision.zh-CN.md) · [English](decision.md)

## 1. Define the Decision and Evidence Boundary

State the SKU, market, channel, objective, candidate range, time horizon, and decision owner. List inspected sources and label inputs:

- **Confirmed:** supported by inspected evidence.
- **Assumption:** an explicit scenario input, not an observed fact.
- **Unknown:** missing information that blocks a calculation or conclusion.

Choose one primary objective, such as contribution dollars, contribution per visitor, cash recovery, revenue, sell-through, launch learning, or a constrained balance. Do not silently optimize revenue when the seller asked for profit, or units when inventory is limited.

## 2. Audit and Align the Data

Build a time-aligned dataset at the most reliable common granularity. Check:

- realized price rather than list price alone
- seller-funded discount and promotion stacking
- currency, tax, pack size, product version, channel, and market consistency
- stockouts, suppressed listings, missing traffic, cancellations, and returns
- changes in ads, traffic mix, content, reviews, fulfillment, competitors, and seasonality
- sufficient observations and meaningful price variation.

Exclude or flag non-comparable periods. Do not interpret a price-demand correlation as causal when other material variables changed.

## 3. Calculate Unit Economics and Constraints

For each observed or candidate price:

```text
Net Revenue = Selling Price - Seller-Funded Discounts - Refund Allowance
Contribution $ = Net Revenue - COGS - Variable Selling Costs
Contribution % = Contribution $ / Net Revenue
```

When percentage fees apply to selling price:

```text
Price Floor = (Unit Cost + Fixed Variable Costs + Target Contribution $) / (1 - Variable Fee Rate)
```

Run base, high-return, high-ad-cost, fee-change, and promotion-stack scenarios. Keep gross margin, markup, contribution margin, and net profit distinct. Remove candidates that violate approved economics, legal or contractual constraints, platform rules, or customer-trust limits.

## 4. Assess Whether Elasticity Is Estimable

Use a numeric estimate only when there is sufficient clean price variation, comparable exposure, reliable quantity or conversion data, and manageable confounding. A simple midpoint diagnostic is:

```text
Price Elasticity = ((Q2 - Q1) / ((Q2 + Q1) / 2)) / ((P2 - P1) / ((P2 + P1) / 2))
```

Report the observation window, units, exclusions, uncertainty, and whether the result is descriptive or plausibly causal. Segment only when sample size and decision relevance justify it.

If evidence is weak:

- state that elasticity is not reliably estimable
- use a range of explicitly labeled demand-response scenarios
- recommend the smallest useful controlled test
- never substitute an unverified category benchmark and call it product evidence.

## 5. Model Candidate Prices

Create a candidate grid that includes the current price, economically meaningful lower and higher options, and any approved bundle or tier. For each candidate, calculate:

```text
Expected Units = Baseline Units × Demand Response Scenario
Expected Revenue = Candidate Realized Price × Expected Units
Expected Contribution = Contribution per Unit × Expected Units
Break-Even Unit Change = Baseline Total Contribution / Candidate Contribution per Unit - Baseline Units
```

Show base, downside, and upside cases. If elasticity is supported, translate the estimate into a bounded scenario rather than presenting a single precise forecast. Include inventory, capacity, cash-flow, return, cannibalization, and promotion implications.

For bundles and tiers, compare component economics, customer savings, incremental units, attach rate assumptions, fulfillment cost, and cannibalization. Do not use an inflated standalone reference price to manufacture savings.

## 6. Select the Decision Path

Choose one of three outcomes:

- **Recommend:** evidence is sufficiently strong and the candidate satisfies all gates.
- **Test:** the candidate is plausible but uncertainty is material and measurable.
- **Hold and collect data:** economics, data quality, policy, or authorization is inadequate.

Rank candidates against the declared primary objective and secondary constraints. Explain why the selected option wins and what evidence could reverse the decision.

## 7. Design a Controlled Price Test

Specify:

- hypothesis, treatment price, comparison baseline, scope, owner, and approval
- primary metric and guardrails such as contribution, conversion, returns, complaints, inventory, or price-display compliance
- a platform-permitted assignment method, such as sequential periods, matched SKU cohorts, or markets where operationally and legally appropriate
- minimum observation rule based on decision risk, traffic, purchase cycle, and seasonality rather than an invented universal sample size
- controls for ads, traffic mix, content, inventory, fulfillment, promotions, and major competitor events
- keep, extend, stop, and revert conditions defined before launch.

Do not recommend deceptive simultaneous prices for comparable customers, discriminatory personalized pricing, or a test that conflicts with platform rules. If clean randomization is not possible, label the test quasi-experimental and limit causal claims.

## 8. Roll Out and Monitor

Start with the smallest reversible scope. Record the approved old and new price, time, owner, reason, assumptions, and affected promotions. Monitor realized price, units, net revenue, contribution, conversion where reliable, returns, customer response, inventory, and confounders.

Re-estimate only after sufficient comparable observations. A winning test is not permanent proof: fees, competitors, traffic, product maturity, and customer value can change.

## Domain rules

- Never claim an optimal price from sparse, synthetic, or confounded evidence.
- Use realized price and seller-funded economics, not list price alone.
- Show formulas, units, assumptions, exclusions, and uncertainty for every material calculation.
- Do not use category elasticity as if it were observed product elasticity.
- Separate correlation, descriptive comparison, quasi-experiment, and controlled causal evidence.
- Do not recommend collusion, deceptive reference prices, price gouging, or discriminatory personalized pricing.
- Never publish a live price or promotion without explicit authorization.
- Recheck current platform, legal, tax, MAP, and consumer-protection requirements.
