# Ecommerce Optimization for Online Stores

[简体中文](README.md)

Start with a URL, an order export or a specific question. Choose from **56 platform-neutral skills, 31 Shopify skills and 1 WooCommerce SEO skill**. Every skill includes both English and Simplified Chinese. Install it once. Request either language, a bilingual report, or different languages for the analysis and the final copy.

| Question | Start here | Minimum inputs |
|---|---|---|
| What should I fix first with only a URL? | [Store review](skills/store-audit/SKILL.md#english) | URL, market and objective |
| Why do paid orders go missing in GA4 or ads? | [Tracking reconciliation](skills/store-tracking-audit/SKILL.md#english) | Redacted orders and purchase events |
| Can I afford this ad spend? | [Order profitability](skills/store-profit-calculator/SKILL.md#english) | Net sales, refunds, actual fees and target balance |
| Are two collections competing for one keyword? | [Collection SEO](skills/store-collection-seo/SKILL.md#english) | Query and page data for two periods, collection URLs |
| Why can't shoppers buy an item in stock? | [Inventory](skills/store-inventory/SKILL.md#english) | Variant, location, available units and shipping coverage |
| Why does the ad price differ from the page? | [Product feeds](skills/google-shopping-optimization/SKILL.md#english) | Item ID, country, landing URL and expected price |

## Choose a workflow

For cross-platform work, exports, screenshots or a public page, start with the general skill. Choose the Shopify version for admin settings, themes, channels, apps and platform fields. Each version is self-contained. One is usually enough.

For example, to calculate how much can sell today, start with available, reserved and unavailable units. The Shopify workflow also checks On hand, Available, Committed, Unavailable and Incoming and whether the location handles online orders.

- [31 pairs and platform alternatives](docs/platforms.en.md)
- [Source selection and consolidation](docs/coverage.en.md)
- [Four offline tools with examples](docs/tools.en.md)

## Try a skill in chat

1. Select a skill in the directory below to open the English section of its SKILL.md.
2. Copy the instructions or attach the file. For calculations include the scripts and assets folders when present. Include the references folder for detailed pricing decisions. You can also install the skill as described below.
3. Add the site, market, time period and question. Replace order numbers with consistent anonymous IDs. Remove names, addresses, email addresses, telephone numbers and payment credentials.
4. Try the example below with your own store. If account data is unavailable, ask the assistant to identify what it can verify.

> Use store-audit on my Australian outdoor furniture store. Review the mobile journey from the dining table collection to a product and the cart. Rank three fixes by impact. Give the page location, change and verification step for each. Skip loss estimates if order data is missing.

To work across languages, add a request such as “Explain the findings in Chinese and write the customer-facing copy in English.”

## Install in a project

1. With Node.js and npm installed, open PowerShell or a terminal in your project folder. Verify that `node --version` and `npx --version` both return versions.
2. Run the command below, then follow the prompts for your project and assistant. Replace store-audit with any skill name in the directory.

```bash
npx skills add yestupa/ecommerce-optimization --skill store-audit -a codex
```

3. Run `npx skills list` to check installation. Try the example above in a new conversation for the project, using your store URL.
4. Install specialist skills individually as needed. The general review does not install the others. For manual installation, download the repository and copy the entire selected folder into the skills location specified by your Agent Skills client.

See the [Skills CLI](https://github.com/vercel-labs/skills) for installation options. These skills provide analysis and local calculations. Store, ad and analytics access must be connected separately. Redacted exports work offline. The examples use fictional data. Sending, charging, changing prices, running ads or publishing requires explicit authorization.

## Skill directory

### First checks

| Task | General or named platform | Shopify |
|---|---|---|
| Store diagnostic review | [store-audit](skills/store-audit/SKILL.md#english) | Use the general skill |
| Order and GA4 tracking reconciliation | [store-tracking-audit](skills/store-tracking-audit/SKILL.md#english) | Use the general skill |
| Sales reporting and customer value | [store-analytics](skills/store-analytics/SKILL.md#english) | [shopify-analytics-guide](skills/shopify-analytics-guide/SKILL.md#english) |
| Order profitability and break-even ROAS | [store-profit-calculator](skills/store-profit-calculator/SKILL.md#english) | [profit-margin-calculator-shopify](skills/profit-margin-calculator-shopify/SKILL.md#english) |
| Growth diagnosis and business planning | [ecommerce-growth-strategy](skills/ecommerce-growth-strategy/SKILL.md#english) | Use the general skill |
| A/B test design and evaluation | [ecommerce-ab-testing](skills/ecommerce-ab-testing/SKILL.md#english) | [shopify-ab-testing](skills/shopify-ab-testing/SKILL.md#english) |

### Search, products and content

| Task | General or named platform | Shopify |
|---|---|---|
| Technical SEO audit | [store-seo](skills/store-seo/SKILL.md#english) | [shopify-seo](skills/shopify-seo/SKILL.md#english) |
| Product and category SEO troubleshooting | [woocommerce-seo](skills/woocommerce-seo/SKILL.md#english) | WooCommerce only |
| Keyword research and page mapping | [ecommerce-keyword-research](skills/ecommerce-keyword-research/SKILL.md#english) | Use the general skill |
| Collection keyword cannibalization | [store-collection-seo](skills/store-collection-seo/SKILL.md#english) | Use the general skill |
| Product page SEO | [product-page-seo](skills/product-page-seo/SKILL.md#english) | Use the general skill |
| AI search visibility and citation audit | [store-geo-audit](skills/store-geo-audit/SKILL.md#english) | Use the general skill |
| Editorial planning for ecommerce | [ecommerce-content-marketing](skills/ecommerce-content-marketing/SKILL.md#english) | [shopify-blog-strategy](skills/shopify-blog-strategy/SKILL.md#english) |
| Product titles and copy | [product-description-generator](skills/product-description-generator/SKILL.md#english) | Use the general skill |
| Product photography shot list | [product-photography](skills/product-photography/SKILL.md#english) | [shopify-product-photography-guide](skills/shopify-product-photography-guide/SKILL.md#english) |

### Advertising and acquisition

| Task | General or named platform | Shopify |
|---|---|---|
| Integrated marketing plan | [ecommerce-marketing-strategy-builder](skills/ecommerce-marketing-strategy-builder/SKILL.md#english) | [shopify-marketing](skills/shopify-marketing/SKILL.md#english) |
| Paid media budgeting and review | [ecommerce-ppc-strategy-planner](skills/ecommerce-ppc-strategy-planner/SKILL.md#english) | Use the general skill |
| Google Shopping and product feeds | [google-shopping-optimization](skills/google-shopping-optimization/SKILL.md#english) | [shopify-google-channel](skills/shopify-google-channel/SKILL.md#english) |
| Meta catalog and social shopping | [store-meta-catalog](skills/store-meta-catalog/SKILL.md#english) | [shopify-facebook-instagram-shop](skills/shopify-facebook-instagram-shop/SKILL.md#english) |
| Campaign landing pages | [ecommerce-landing-page](skills/ecommerce-landing-page/SKILL.md#english) | [shopify-landing-page-builder](skills/shopify-landing-page-builder/SKILL.md#english) |
| Affiliate strategy and commissions | [affiliate-marketing-strategy](skills/affiliate-marketing-strategy/SKILL.md#english) | Use the general skill |
| Creator partnerships and licensing | [influencer-outreach](skills/influencer-outreach/SKILL.md#english) | Use the general skill |
| Social video and live shopping | [ecommerce-video-marketing](skills/ecommerce-video-marketing/SKILL.md#english) | Use the general skill |
| Product launch planning | [product-launch-strategy](skills/product-launch-strategy/SKILL.md#english) | Use the general skill |

### Conversion and retention

| Task | General or named platform | Shopify |
|---|---|---|
| Conversion funnel diagnosis | [conversion-rate-optimization](skills/conversion-rate-optimization/SKILL.md#english) | [shopify-conversion-optimization](skills/shopify-conversion-optimization/SKILL.md#english) |
| Checkout and payment troubleshooting | [ecommerce-checkout-optimization](skills/ecommerce-checkout-optimization/SKILL.md#english) | [shopify-checkout-customization](skills/shopify-checkout-customization/SKILL.md#english) |
| Cart and checkout recovery | [store-cart-recovery](skills/store-cart-recovery/SKILL.md#english) | [shopify-cart-abandonment](skills/shopify-cart-abandonment/SKILL.md#english) |
| Upsells, cross-sells and bundles | [store-upsell-cross-sell](skills/store-upsell-cross-sell/SKILL.md#english) | [shopify-upsell-cross-sell](skills/shopify-upsell-cross-sell/SKILL.md#english) |
| Email automation and copy | [ecommerce-email-marketing-builder](skills/ecommerce-email-marketing-builder/SKILL.md#english) | [shopify-email-flows](skills/shopify-email-flows/SKILL.md#english) |
| Customer retention and win-back | [ecommerce-customer-retention](skills/ecommerce-customer-retention/SKILL.md#english) | Use the general skill |
| Loyalty points and referrals | [store-loyalty](skills/store-loyalty/SKILL.md#english) | [shopify-loyalty-program](skills/shopify-loyalty-program/SKILL.md#english) |
| Subscriptions and renewals | [store-subscriptions](skills/store-subscriptions/SKILL.md#english) | [shopify-subscription-setup](skills/shopify-subscription-setup/SKILL.md#english) |
| Reviews and customer feedback | [product-review-analysis](skills/product-review-analysis/SKILL.md#english) | Use the general skill |
| Brand mentions and review response | [brand-monitoring](skills/brand-monitoring/SKILL.md#english) | Use the general skill |

### Competition, pricing and brand

| Task | General or named platform | Shopify |
|---|---|---|
| Competitors and market gaps | [ecommerce-competitor-analysis](skills/ecommerce-competitor-analysis/SKILL.md#english) | Use the general skill |
| Product differentiation and positioning | [product-differentiation](skills/product-differentiation/SKILL.md#english) | [product-differentiation-shopify](skills/product-differentiation-shopify/SKILL.md#english) |
| Competitive price tracking | [competitor-price-analysis](skills/competitor-price-analysis/SKILL.md#english) | Use the general skill |
| Competitive pricing and promotion limits | [competitive-pricing-strategy](skills/competitive-pricing-strategy/SKILL.md#english) | Use the general skill |
| Price candidates and elasticity | [price-optimization-tool](skills/price-optimization-tool/SKILL.md#english) | Use the general skill |
| Dynamic pricing simulation | [dynamic-pricing-ecommerce](skills/dynamic-pricing-ecommerce/SKILL.md#english) | Use the general skill |
| Brand impersonation evidence | [store-brand-protection](skills/store-brand-protection/SKILL.md#english) | [brand-protection-shopify](skills/brand-protection-shopify/SKILL.md#english) |

### Store setup and international expansion

| Task | General or named platform | Shopify |
|---|---|---|
| Store launch and transaction checks | [store-setup](skills/store-setup/SKILL.md#english) | [shopify-store-setup](skills/shopify-store-setup/SKILL.md#english) |
| Store and data migration | [store-migration](skills/store-migration/SKILL.md#english) | [shopify-migration](skills/shopify-migration/SKILL.md#english) |
| App and plugin selection | [store-app-audit](skills/store-app-audit/SKILL.md#english) | [shopify-app-recommendations](skills/shopify-app-recommendations/SKILL.md#english) |
| Theme design and visual regression | [store-theme-optimization](skills/store-theme-optimization/SKILL.md#english) | [shopify-theme-optimization](skills/shopify-theme-optimization/SKILL.md#english) |
| Page speed diagnosis | [store-page-speed](skills/store-page-speed/SKILL.md#english) | [shopify-page-speed](skills/shopify-page-speed/SKILL.md#english) |
| Front-end performance fixes | [store-speed-optimization](skills/store-speed-optimization/SKILL.md#english) | [shopify-speed-optimization](skills/shopify-speed-optimization/SKILL.md#english) |
| International expansion and localization | [cross-border-ecommerce](skills/cross-border-ecommerce/SKILL.md#english) | [shopify-international](skills/shopify-international/SKILL.md#english) |
| Tax configuration review | [store-tax-audit](skills/store-tax-audit/SKILL.md#english) | [shopify-tax-compliance](skills/shopify-tax-compliance/SKILL.md#english) |
| B2B wholesale and tiered quotes | [store-wholesale](skills/store-wholesale/SKILL.md#english) | [shopify-wholesale-channel](skills/shopify-wholesale-channel/SKILL.md#english) |

### Supply chain and fulfilment

| Task | General or named platform | Shopify |
|---|---|---|
| Supply chain and working capital | [store-supply-chain](skills/store-supply-chain/SKILL.md#english) | [supply-chain-optimization-shopify](skills/supply-chain-optimization-shopify/SKILL.md#english) |
| Multi-location inventory and replenishment | [store-inventory](skills/store-inventory/SKILL.md#english) | [shopify-inventory-management](skills/shopify-inventory-management/SKILL.md#english) |
| Dropshipping and supplier acceptance | [store-dropshipping](skills/store-dropshipping/SKILL.md#english) | [shopify-dropshipping](skills/shopify-dropshipping/SKILL.md#english) |
| Returns and reverse logistics | [ecommerce-returns-management](skills/ecommerce-returns-management/SKILL.md#english) | Use the general skill |
| Shipping rates and free shipping | [ecommerce-shipping-rates](skills/ecommerce-shipping-rates/SKILL.md#english) | Use the general skill |
| Warehouse performance and 3PL quotes | [warehouse-optimization](skills/warehouse-optimization/SKILL.md#english) | Use the general skill |
| Pickup and multichannel inventory | [store-omnichannel](skills/store-omnichannel/SKILL.md#english) | Use the general skill |

## Maintenance checks

Run `python3 -m unittest discover -s tests -v` from the repository root with Python 3.10 or later. On Windows, substitute py -3 for python3. The standard-library suite checks both languages, directory entries, links, paired workflows, runnable examples and invalid inputs. Shared tools ship in each standalone folder and are checked for identical contents.

See the [MIT license](LICENSE).
