# Competitive pricing and promotion limits · Decision rules

[中文](decision.zh-CN.md) · [English](decision.md)

## 1. Establish the Evidence Boundary

List the pages, exports, cost sheets, and seller facts actually inspected. Classify inputs as:

- **Confirmed:** directly supported by inspected evidence.
- **Assumption:** seller-approved placeholder used for a scenario.
- **Unknown:** missing information that prevents a reliable conclusion.

Treat competitor prices as point-in-time observations. Do not invent historical price changes, sales, market share, conversion, fees, elasticity, or customer willingness to pay.

## 2. Normalize Comparable Offers

Compare like with like. For each offer, record:

- exact variant, quantity, size, condition, and included accessories
- item price, mandatory shipping, visible seller-funded discount, and displayed final price
- seller, fulfillment method, delivery promise, availability, and membership requirement
- review count and rating only when visibly confirmed
- capture time and source.

Calculate unit and delivered price when inputs permit:

```text
Delivered Price = Item Price - Seller-Funded Discount + Mandatory Shipping
Unit Price = Delivered Price / Comparable Units
```

Keep coupons, loyalty credits, platform-funded incentives, taxes, and membership benefits separate unless their treatment is confirmed. Exclude non-comparable offers or explain the adjustment.

## 3. Build the Economic Guardrails

Model economics before recommending a market position:

```text
Net Revenue = Selling Price - Seller-Funded Discounts - Refund Allowance
Contribution $ = Net Revenue - COGS - Variable Selling Costs
Contribution % = Contribution $ / Net Revenue
```

When percentage fees apply to selling price:

```text
Price Floor = (Unit Cost + Fixed Variable Costs + Target Contribution $) / (1 - Variable Fee Rate)
```

Show every included cost, rate, source, and assumption. Run base, downside, and promotion-stack scenarios. Do not call gross margin, markup, or contribution margin interchangeable.

## 4. Map the Price-Value Landscape

Place comparable offers into defensible tiers:

- **Budget:** lowest total cost with a basic value promise.
- **Value:** competitive price with a clear feature or service advantage.
- **Parity:** close to the reference set when differentiation is limited.
- **Premium:** higher price supported by demonstrable product, brand, service, warranty, bundle, or experience value.

Identify clusters and gaps, but do not label an empty price band an opportunity without demand evidence. Explain whether the seller can support the selected position through controllable proof.

## 5. Design the Price Architecture

Define per SKU and channel:

- regular price and positioning rationale
- minimum approved price and required contribution
- launch or trial price with end date and success gate
- promotional price and maximum seller-funded discount
- bundle or quantity offer with component economics
- premium or good-better-best tier where justified
- channel or market differences caused by costs, service, currency, or customer value.

Do not use an inflated reference price to manufacture a discount. Verify MAP, MSRP, price-display, tax, and consumer-protection requirements with qualified counsel or current official guidance.

## 6. Create Competitor-Response Rules

For each material event, specify observation, response, owner, and limit:

| Event | Diagnose first | Allowed response | Do not cross |
|---|---|---|---|
| Competitor price cut | duration, stock, seller, promotion, comparability | hold, message value, test offer, or bounded match | approved floor |
| Competitor stockout | availability and expected duration | hold or test a limited increase | customer-trust and platform limits |
| New low-price entrant | quality, condition, fulfillment, credibility | monitor or defend differentiated segment | race-to-bottom trigger |
| Category promotion | eligibility and discount stack | planned promotion with scenario economics | contribution or policy gate |
| Own inventory risk | aging, weeks of cover, replenishment | controlled markdown or bundle | clearance stop-loss |

Price is only one response lever. Consider packaging, service, shipping, proof, bundles, and targeting before matching a non-comparable offer.

## 7. Plan the Rollout and Measurement

Select a reversible rollout: one SKU group, one channel, or one defined period. Capture the pre-change baseline and monitor realized price, units, net revenue, contribution dollars, conversion where available, return rate, promotion cost, inventory, and competitor response.

Set a review date and explicit keep, revise, or revert thresholds. Do not attribute a result to price alone when traffic, ads, stock, content, seasonality, or promotions changed at the same time.

## Domain rules

- Preserve the seller's approved floor, legal constraints, brand promise, and inventory strategy.
- Use delivered and unit price, not headline price alone, for competitor comparisons.
- Keep platform-funded and seller-funded discounts separate.
- Treat MAP and resale-price restrictions as legal or contractual matters requiring jurisdiction-specific review.
- Do not recommend coordination with competitors, deceptive reference prices, price gouging, discriminatory pricing, or misleading variant pricing.
- Do not change a live price, promotion, or repricing rule without explicit authorization.
- Recheck current storefront rules before implementation.
