# Source selection and consolidation

[简体中文](coverage.md) · [Skill directory](../README.en.md)

Count each SKILL.md once, including nested directories, at [upstream revision 55c38c0](https://github.com/nexscope-ai/eCommerce-Skills/tree/55c38c0fcc487d68041199cbd6a6c70fdd3d1f8a).

| Decision | Count | Scope |
|---|---:|---|
| Adapted | 89 | Analysis, operations, marketing and fulfilment workflows relevant to online stores |
| Excluded marketplace tasks | 69 | Tasks dependent on marketplace seller tools, distribution, ratings, fulfilment or advertising |
| Other exclusions | 4 | File integrity monitoring and public status pages are infrastructure services. Minimum advertised price and share of shelf require separate channel rules or sampling definitions. |
| Source total | 162 | Includes nested folders |

Consolidation produced 52 general workflows and 1 WooCommerce workflow. Retaining 31 dedicated Shopify entry points and adding 4 new general workflows brings the total to 88. English and Chinese share each entry. The table maps topics and methods. Promotional copy, feature-only introductions and irrelevant scripts were excluded.

## Main changes

- Use actual warehousing, fulfilment and payout records for supply chain analysis. Route brand protection by hosting evidence and verified rights.
- Order profitability accepts auditable CSV records with explicit payment, platform and refund amounts. The legacy JSON input is incompatible.
- Decompose revenue into sessions, orders per session and AOV. Repeat purchases are already counted. Aggregate ad returns using total value divided by total spend.
- Competitive pricing, dynamic pricing and price evaluation include decision references in both languages. Each of these three folders includes its own license for standalone distribution.
- Separate proposed work from actual actions. Never claim access to data sources that have not been connected or verified.

## Workflow mapping

| Source skill names | Primary skill | Shopify counterpart |
|---|---|---|
| `affiliate-marketing-strategy` | [affiliate-marketing-strategy](../skills/affiliate-marketing-strategy/SKILL.md#english) | — |
| `brand-monitoring`, `online-reputation-management`, `review-monitoring`, `social-media-monitor` | [brand-monitoring](../skills/brand-monitoring/SKILL.md#english) | — |
| `competitive-pricing-strategy` | [competitive-pricing-strategy](../skills/competitive-pricing-strategy/SKILL.md#english) | — |
| `competitor-price-analysis`, `competitor-price-tracker` | [competitor-price-analysis](../skills/competitor-price-analysis/SKILL.md#english) | — |
| `conversion-rate-optimization`, `shopify-conversion-optimization` | [conversion-rate-optimization](../skills/conversion-rate-optimization/SKILL.md#english) | [shopify-conversion-optimization](../skills/shopify-conversion-optimization/SKILL.md#english) |
| `cross-border-ecommerce`, `localization-testing`, `shopify-international` | [cross-border-ecommerce](../skills/cross-border-ecommerce/SKILL.md#english) | [shopify-international](../skills/shopify-international/SKILL.md#english) |
| `dynamic-pricing-ecommerce` | [dynamic-pricing-ecommerce](../skills/dynamic-pricing-ecommerce/SKILL.md#english) | — |
| `ecommerce-ab-testing`, `shopify-ab-testing` | [ecommerce-ab-testing](../skills/ecommerce-ab-testing/SKILL.md#english) | [shopify-ab-testing](../skills/shopify-ab-testing/SKILL.md#english) |
| `ecommerce-checkout-optimization`, `shopify-checkout-customization` | [ecommerce-checkout-optimization](../skills/ecommerce-checkout-optimization/SKILL.md#english) | [shopify-checkout-customization](../skills/shopify-checkout-customization/SKILL.md#english) |
| `ecommerce-competitor-analysis`, `market-gap-analysis` | [ecommerce-competitor-analysis](../skills/ecommerce-competitor-analysis/SKILL.md#english) | — |
| `ecommerce-content-marketing`, `shopify-blog-strategy` | [ecommerce-content-marketing](../skills/ecommerce-content-marketing/SKILL.md#english) | [shopify-blog-strategy](../skills/shopify-blog-strategy/SKILL.md#english) |
| `ecommerce-customer-retention` | [ecommerce-customer-retention](../skills/ecommerce-customer-retention/SKILL.md#english) | — |
| `ecommerce-email-marketing-builder`, `shopify-email-flows` | [ecommerce-email-marketing-builder](../skills/ecommerce-email-marketing-builder/SKILL.md#english) | [shopify-email-flows](../skills/shopify-email-flows/SKILL.md#english) |
| `ecommerce-business-plan`, `ecommerce-growth-strategy` | [ecommerce-growth-strategy](../skills/ecommerce-growth-strategy/SKILL.md#english) | — |
| `ecommerce-keyword-research` | [ecommerce-keyword-research](../skills/ecommerce-keyword-research/SKILL.md#english) | — |
| `ecommerce-landing-page`, `shopify-landing-page-builder` | [ecommerce-landing-page](../skills/ecommerce-landing-page/SKILL.md#english) | [shopify-landing-page-builder](../skills/shopify-landing-page-builder/SKILL.md#english) |
| `ecommerce-marketing-strategy-builder`, `shopify-marketing` | [ecommerce-marketing-strategy-builder](../skills/ecommerce-marketing-strategy-builder/SKILL.md#english) | [shopify-marketing](../skills/shopify-marketing/SKILL.md#english) |
| `ecommerce-ppc-strategy-planner` | [ecommerce-ppc-strategy-planner](../skills/ecommerce-ppc-strategy-planner/SKILL.md#english) | — |
| `ecommerce-returns-management` | [ecommerce-returns-management](../skills/ecommerce-returns-management/SKILL.md#english) | — |
| `ecommerce-shipping-rates` | [ecommerce-shipping-rates](../skills/ecommerce-shipping-rates/SKILL.md#english) | — |
| `ecommerce-social-media-marketing`, `ecommerce-video-marketing`, `shoppable-video`, `tiktok-live-selling` | [ecommerce-video-marketing](../skills/ecommerce-video-marketing/SKILL.md#english) | — |
| `ecommerce-feed-management`, `google-shopping-optimization`, `shopify-google-channel` | [google-shopping-optimization](../skills/google-shopping-optimization/SKILL.md#english) | [shopify-google-channel](../skills/shopify-google-channel/SKILL.md#english) |
| `influencer-outreach`, `tiktok-creator-marketplace`, `tiktok-influencer-marketing` | [influencer-outreach](../skills/influencer-outreach/SKILL.md#english) | — |
| `price-optimization-tool` | [price-optimization-tool](../skills/price-optimization-tool/SKILL.md#english) | — |
| `product-description-generator`, `product-title-optimization` | [product-description-generator](../skills/product-description-generator/SKILL.md#english) | — |
| `ecommerce-branding`, `product-differentiation-shopify` | [product-differentiation](../skills/product-differentiation/SKILL.md#english) | [product-differentiation-shopify](../skills/product-differentiation-shopify/SKILL.md#english) |
| `product-launch-strategy` | [product-launch-strategy](../skills/product-launch-strategy/SKILL.md#english) | — |
| `product-page-seo` | [product-page-seo](../skills/product-page-seo/SKILL.md#english) | — |
| `shopify-product-photography-guide` | [product-photography](../skills/product-photography/SKILL.md#english) | [shopify-product-photography-guide](../skills/shopify-product-photography-guide/SKILL.md#english) |
| `customer-feedback-analysis`, `product-review-analysis` | [product-review-analysis](../skills/product-review-analysis/SKILL.md#english) | — |
| `sales-tracking-tool`, `shopify-analytics-guide` | [store-analytics](../skills/store-analytics/SKILL.md#english) | [shopify-analytics-guide](../skills/shopify-analytics-guide/SKILL.md#english) |
| `shopify-app-recommendations` | [store-app-audit](../skills/store-app-audit/SKILL.md#english) | [shopify-app-recommendations](../skills/shopify-app-recommendations/SKILL.md#english) |
| `brand-protection-shopify` | [store-brand-protection](../skills/store-brand-protection/SKILL.md#english) | [brand-protection-shopify](../skills/brand-protection-shopify/SKILL.md#english) |
| `shopify-cart-abandonment` | [store-cart-recovery](../skills/store-cart-recovery/SKILL.md#english) | [shopify-cart-abandonment](../skills/shopify-cart-abandonment/SKILL.md#english) |
| `dropshipping-product-research`, `shopify-dropshipping` | [store-dropshipping](../skills/store-dropshipping/SKILL.md#english) | [shopify-dropshipping](../skills/shopify-dropshipping/SKILL.md#english) |
| `inventory-tracking-software`, `restock-alert`, `shopify-inventory-management` | [store-inventory](../skills/store-inventory/SKILL.md#english) | [shopify-inventory-management](../skills/shopify-inventory-management/SKILL.md#english) |
| `shopify-loyalty-program` | [store-loyalty](../skills/store-loyalty/SKILL.md#english) | [shopify-loyalty-program](../skills/shopify-loyalty-program/SKILL.md#english) |
| `shopify-facebook-instagram-shop` | [store-meta-catalog](../skills/store-meta-catalog/SKILL.md#english) | [shopify-facebook-instagram-shop](../skills/shopify-facebook-instagram-shop/SKILL.md#english) |
| `shopify-migration` | [store-migration](../skills/store-migration/SKILL.md#english) | [shopify-migration](../skills/shopify-migration/SKILL.md#english) |
| `multichannel-ecommerce`, `omnichannel-ecommerce` | [store-omnichannel](../skills/store-omnichannel/SKILL.md#english) | — |
| `shopify-page-speed` | [store-page-speed](../skills/store-page-speed/SKILL.md#english) | [shopify-page-speed](../skills/shopify-page-speed/SKILL.md#english) |
| `profit-margin-calculator-shopify` | [store-profit-calculator](../skills/store-profit-calculator/SKILL.md#english) | [profit-margin-calculator-shopify](../skills/profit-margin-calculator-shopify/SKILL.md#english) |
| `shopify-seo` | [store-seo](../skills/store-seo/SKILL.md#english) | [shopify-seo](../skills/shopify-seo/SKILL.md#english) |
| `api-monitoring`, `domain-monitoring`, `shopify-store-setup`, `synthetic-monitoring` | [store-setup](../skills/store-setup/SKILL.md#english) | [shopify-store-setup](../skills/shopify-store-setup/SKILL.md#english) |
| `shopify-speed-optimization` | [store-speed-optimization](../skills/store-speed-optimization/SKILL.md#english) | [shopify-speed-optimization](../skills/shopify-speed-optimization/SKILL.md#english) |
| `ecommerce-subscription-model`, `shopify-subscription-setup` | [store-subscriptions](../skills/store-subscriptions/SKILL.md#english) | [shopify-subscription-setup](../skills/shopify-subscription-setup/SKILL.md#english) |
| `supply-chain-optimization-shopify` | [store-supply-chain](../skills/store-supply-chain/SKILL.md#english) | [supply-chain-optimization-shopify](../skills/supply-chain-optimization-shopify/SKILL.md#english) |
| `shopify-tax-compliance` | [store-tax-audit](../skills/store-tax-audit/SKILL.md#english) | [shopify-tax-compliance](../skills/shopify-tax-compliance/SKILL.md#english) |
| `shopify-theme-optimization`, `visual-regression-testing` | [store-theme-optimization](../skills/store-theme-optimization/SKILL.md#english) | [shopify-theme-optimization](../skills/shopify-theme-optimization/SKILL.md#english) |
| `ecommerce-personalization`, `shopify-upsell-cross-sell` | [store-upsell-cross-sell](../skills/store-upsell-cross-sell/SKILL.md#english) | [shopify-upsell-cross-sell](../skills/shopify-upsell-cross-sell/SKILL.md#english) |
| `shopify-wholesale-channel` | [store-wholesale](../skills/store-wholesale/SKILL.md#english) | [shopify-wholesale-channel](../skills/shopify-wholesale-channel/SKILL.md#english) |
| `warehouse-optimization` | [warehouse-optimization](../skills/warehouse-optimization/SKILL.md#english) | — |
| `woocommerce-seo` | [woocommerce-seo](../skills/woocommerce-seo/SKILL.md#english) | — |

## Added workflows

- [store-collection-seo](../skills/store-collection-seo/SKILL.md#english) — Use GSC and GA4 to decide whether competing collection URLs should stay, narrow their scope, merge or be monitored.
- [store-geo-audit](../skills/store-geo-audit/SKILL.md#english) — Design repeatable ecommerce prompts and verify brand mentions, cited URLs and evidence gaps.
- [store-tracking-audit](../skills/store-tracking-audit/SKILL.md#english) — Find missing, repeated or mismatched purchases and refunds across GA4, Google Ads and store orders.
- [store-audit](../skills/store-audit/SKILL.md#english) — Prioritize checks when given a store URL, multiple issues or an unexplained sales change.
