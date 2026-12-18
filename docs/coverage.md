# 筛选记录

[English](coverage.en.md) · [返回技能目录](../README.md)

按源仓库的 SKILL.md 文件逐个计数。基准为 [上游版本 55c38c0](https://github.com/nexscope-ai/eCommerce-Skills/tree/55c38c0fcc487d68041199cbd6a6c70fdd3d1f8a)。

| 处理 | 数量 | 范围 |
|---|---:|---|
| 采用并改编 | 89 | 独立站可直接使用的分析、运营、营销和履约任务 |
| 排除平台专属任务 | 69 | 依赖第三方交易市场的卖家后台、站内分发、评分、履约或广告流程 |
| 另行排除 | 4 | 文件完整性监控、公共状态页、最低宣传价格专项、货架份额统计。前两项属运维服务，后两项需要另行界定渠道约束或采样范围 |
| 源文件总数 | 162 | 以目录为准，包含多层子目录 |

合并内容相近的主题后，得到 52 个通用流程和 1 个 WooCommerce 流程。保留 Shopify 的 31 个专用入口，再补 4 个通用流程，合计 88 个可单独使用的技能。下表记录的是主题与方法的去向，未照搬仅列功能的介绍、品牌宣传、引流文案和与独立站无关的脚本。

## 主要修订

- 供应链按实际仓储、履约和收款记录测算。品牌保护按实际托管方及权属证据分流。
- 利润工具改用可审计的订单 CSV，支付、平台及退款不预设费率。旧版 JSON 参数不能直接套用。
- 收入按会话、每会话订单数和客单价拆解，避免重复乘以复购频率。广告复盘用总价值除以总花费。
- 价格定位、动态定价和候选价评估提供中英文决策参考。在这三个目录内附带许可证，便于单独分发。
- 计划和实际操作分开。未经连接或验证的数据源不视为已访问。

## 改编与合并去向

| 源技能名 | 主要入口 | Shopify 补充 |
|---|---|---|
| `affiliate-marketing-strategy` | [affiliate-marketing-strategy](../skills/affiliate-marketing-strategy/SKILL.md) | — |
| `brand-monitoring`、`online-reputation-management`、`review-monitoring`、`social-media-monitor` | [brand-monitoring](../skills/brand-monitoring/SKILL.md) | — |
| `competitive-pricing-strategy` | [competitive-pricing-strategy](../skills/competitive-pricing-strategy/SKILL.md) | — |
| `competitor-price-analysis`、`competitor-price-tracker` | [competitor-price-analysis](../skills/competitor-price-analysis/SKILL.md) | — |
| `conversion-rate-optimization`、`shopify-conversion-optimization` | [conversion-rate-optimization](../skills/conversion-rate-optimization/SKILL.md) | [shopify-conversion-optimization](../skills/shopify-conversion-optimization/SKILL.md) |
| `cross-border-ecommerce`、`localization-testing`、`shopify-international` | [cross-border-ecommerce](../skills/cross-border-ecommerce/SKILL.md) | [shopify-international](../skills/shopify-international/SKILL.md) |
| `dynamic-pricing-ecommerce` | [dynamic-pricing-ecommerce](../skills/dynamic-pricing-ecommerce/SKILL.md) | — |
| `ecommerce-ab-testing`、`shopify-ab-testing` | [ecommerce-ab-testing](../skills/ecommerce-ab-testing/SKILL.md) | [shopify-ab-testing](../skills/shopify-ab-testing/SKILL.md) |
| `ecommerce-checkout-optimization`、`shopify-checkout-customization` | [ecommerce-checkout-optimization](../skills/ecommerce-checkout-optimization/SKILL.md) | [shopify-checkout-customization](../skills/shopify-checkout-customization/SKILL.md) |
| `ecommerce-competitor-analysis`、`market-gap-analysis` | [ecommerce-competitor-analysis](../skills/ecommerce-competitor-analysis/SKILL.md) | — |
| `ecommerce-content-marketing`、`shopify-blog-strategy` | [ecommerce-content-marketing](../skills/ecommerce-content-marketing/SKILL.md) | [shopify-blog-strategy](../skills/shopify-blog-strategy/SKILL.md) |
| `ecommerce-customer-retention` | [ecommerce-customer-retention](../skills/ecommerce-customer-retention/SKILL.md) | — |
| `ecommerce-email-marketing-builder`、`shopify-email-flows` | [ecommerce-email-marketing-builder](../skills/ecommerce-email-marketing-builder/SKILL.md) | [shopify-email-flows](../skills/shopify-email-flows/SKILL.md) |
| `ecommerce-business-plan`、`ecommerce-growth-strategy` | [ecommerce-growth-strategy](../skills/ecommerce-growth-strategy/SKILL.md) | — |
| `ecommerce-keyword-research` | [ecommerce-keyword-research](../skills/ecommerce-keyword-research/SKILL.md) | — |
| `ecommerce-landing-page`、`shopify-landing-page-builder` | [ecommerce-landing-page](../skills/ecommerce-landing-page/SKILL.md) | [shopify-landing-page-builder](../skills/shopify-landing-page-builder/SKILL.md) |
| `ecommerce-marketing-strategy-builder`、`shopify-marketing` | [ecommerce-marketing-strategy-builder](../skills/ecommerce-marketing-strategy-builder/SKILL.md) | [shopify-marketing](../skills/shopify-marketing/SKILL.md) |
| `ecommerce-ppc-strategy-planner` | [ecommerce-ppc-strategy-planner](../skills/ecommerce-ppc-strategy-planner/SKILL.md) | — |
| `ecommerce-returns-management` | [ecommerce-returns-management](../skills/ecommerce-returns-management/SKILL.md) | — |
| `ecommerce-shipping-rates` | [ecommerce-shipping-rates](../skills/ecommerce-shipping-rates/SKILL.md) | — |
| `ecommerce-social-media-marketing`、`ecommerce-video-marketing`、`shoppable-video`、`tiktok-live-selling` | [ecommerce-video-marketing](../skills/ecommerce-video-marketing/SKILL.md) | — |
| `ecommerce-feed-management`、`google-shopping-optimization`、`shopify-google-channel` | [google-shopping-optimization](../skills/google-shopping-optimization/SKILL.md) | [shopify-google-channel](../skills/shopify-google-channel/SKILL.md) |
| `influencer-outreach`、`tiktok-creator-marketplace`、`tiktok-influencer-marketing` | [influencer-outreach](../skills/influencer-outreach/SKILL.md) | — |
| `price-optimization-tool` | [price-optimization-tool](../skills/price-optimization-tool/SKILL.md) | — |
| `product-description-generator`、`product-title-optimization` | [product-description-generator](../skills/product-description-generator/SKILL.md) | — |
| `ecommerce-branding`、`product-differentiation-shopify` | [product-differentiation](../skills/product-differentiation/SKILL.md) | [product-differentiation-shopify](../skills/product-differentiation-shopify/SKILL.md) |
| `product-launch-strategy` | [product-launch-strategy](../skills/product-launch-strategy/SKILL.md) | — |
| `product-page-seo` | [product-page-seo](../skills/product-page-seo/SKILL.md) | — |
| `shopify-product-photography-guide` | [product-photography](../skills/product-photography/SKILL.md) | [shopify-product-photography-guide](../skills/shopify-product-photography-guide/SKILL.md) |
| `customer-feedback-analysis`、`product-review-analysis` | [product-review-analysis](../skills/product-review-analysis/SKILL.md) | — |
| `sales-tracking-tool`、`shopify-analytics-guide` | [store-analytics](../skills/store-analytics/SKILL.md) | [shopify-analytics-guide](../skills/shopify-analytics-guide/SKILL.md) |
| `shopify-app-recommendations` | [store-app-audit](../skills/store-app-audit/SKILL.md) | [shopify-app-recommendations](../skills/shopify-app-recommendations/SKILL.md) |
| `brand-protection-shopify` | [store-brand-protection](../skills/store-brand-protection/SKILL.md) | [brand-protection-shopify](../skills/brand-protection-shopify/SKILL.md) |
| `shopify-cart-abandonment` | [store-cart-recovery](../skills/store-cart-recovery/SKILL.md) | [shopify-cart-abandonment](../skills/shopify-cart-abandonment/SKILL.md) |
| `dropshipping-product-research`、`shopify-dropshipping` | [store-dropshipping](../skills/store-dropshipping/SKILL.md) | [shopify-dropshipping](../skills/shopify-dropshipping/SKILL.md) |
| `inventory-tracking-software`、`restock-alert`、`shopify-inventory-management` | [store-inventory](../skills/store-inventory/SKILL.md) | [shopify-inventory-management](../skills/shopify-inventory-management/SKILL.md) |
| `shopify-loyalty-program` | [store-loyalty](../skills/store-loyalty/SKILL.md) | [shopify-loyalty-program](../skills/shopify-loyalty-program/SKILL.md) |
| `shopify-facebook-instagram-shop` | [store-meta-catalog](../skills/store-meta-catalog/SKILL.md) | [shopify-facebook-instagram-shop](../skills/shopify-facebook-instagram-shop/SKILL.md) |
| `shopify-migration` | [store-migration](../skills/store-migration/SKILL.md) | [shopify-migration](../skills/shopify-migration/SKILL.md) |
| `multichannel-ecommerce`、`omnichannel-ecommerce` | [store-omnichannel](../skills/store-omnichannel/SKILL.md) | — |
| `shopify-page-speed` | [store-page-speed](../skills/store-page-speed/SKILL.md) | [shopify-page-speed](../skills/shopify-page-speed/SKILL.md) |
| `profit-margin-calculator-shopify` | [store-profit-calculator](../skills/store-profit-calculator/SKILL.md) | [profit-margin-calculator-shopify](../skills/profit-margin-calculator-shopify/SKILL.md) |
| `shopify-seo` | [store-seo](../skills/store-seo/SKILL.md) | [shopify-seo](../skills/shopify-seo/SKILL.md) |
| `api-monitoring`、`domain-monitoring`、`shopify-store-setup`、`synthetic-monitoring` | [store-setup](../skills/store-setup/SKILL.md) | [shopify-store-setup](../skills/shopify-store-setup/SKILL.md) |
| `shopify-speed-optimization` | [store-speed-optimization](../skills/store-speed-optimization/SKILL.md) | [shopify-speed-optimization](../skills/shopify-speed-optimization/SKILL.md) |
| `ecommerce-subscription-model`、`shopify-subscription-setup` | [store-subscriptions](../skills/store-subscriptions/SKILL.md) | [shopify-subscription-setup](../skills/shopify-subscription-setup/SKILL.md) |
| `supply-chain-optimization-shopify` | [store-supply-chain](../skills/store-supply-chain/SKILL.md) | [supply-chain-optimization-shopify](../skills/supply-chain-optimization-shopify/SKILL.md) |
| `shopify-tax-compliance` | [store-tax-audit](../skills/store-tax-audit/SKILL.md) | [shopify-tax-compliance](../skills/shopify-tax-compliance/SKILL.md) |
| `shopify-theme-optimization`、`visual-regression-testing` | [store-theme-optimization](../skills/store-theme-optimization/SKILL.md) | [shopify-theme-optimization](../skills/shopify-theme-optimization/SKILL.md) |
| `ecommerce-personalization`、`shopify-upsell-cross-sell` | [store-upsell-cross-sell](../skills/store-upsell-cross-sell/SKILL.md) | [shopify-upsell-cross-sell](../skills/shopify-upsell-cross-sell/SKILL.md) |
| `shopify-wholesale-channel` | [store-wholesale](../skills/store-wholesale/SKILL.md) | [shopify-wholesale-channel](../skills/shopify-wholesale-channel/SKILL.md) |
| `warehouse-optimization` | [warehouse-optimization](../skills/warehouse-optimization/SKILL.md) | — |
| `woocommerce-seo` | [woocommerce-seo](../skills/woocommerce-seo/SKILL.md) | — |

## 新增任务

- [store-collection-seo](../skills/store-collection-seo/SKILL.md)　结合 GSC 与 GA4 判断同词多页应保留、收窄、合并或继续观察。
- [store-geo-audit](../skills/store-geo-audit/SKILL.md)　为电商品类设计可复测问题，验证品牌提及、引用网址及证据缺口。
- [store-tracking-audit](../skills/store-tracking-audit/SKILL.md)　排查 GA4 purchase、Google Ads 与订单后台的少报、重报、价值错配和退款。
- [store-audit](../skills/store-audit/SKILL.md)　根据店铺网址或销售异常安排排查顺序。
