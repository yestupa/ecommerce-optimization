# 独立站运营优化 · Ecommerce Optimization

[English](README.en.md)

从一个网址、一份订单表或一个具体问题开始。这里有 **56 个通用技能、31 个 Shopify 专用技能、1 个 WooCommerce SEO 技能**。每份技能都包含简体中文和英文两套说明，安装一次即可。默认按提问语言回答，可指定单一语言、双语对照，或将分析和交付内容分别指定语言。

| 手头的问题 | 建议先用 | 最少准备 |
|---|---|---|
| 只有网址，想找最值得改的地方 | [综合诊断](skills/store-audit/SKILL.md) | 网址、市场和经营目标 |
| 后台有单，GA4 或广告没记录 | [追踪对账](skills/store-tracking-audit/SKILL.md) | 脱敏订单与购买事件 |
| 明明有销售，广告还有没有利润 | [单笔利润](skills/store-profit-calculator/SKILL.md) | 折后收入、退款、实际费用与目标结余 |
| 两个集合页在争同一个词 | [集合页 SEO](skills/store-collection-seo/SKILL.md) | 两期查询与页面数据、集合网址 |
| 商品有库存却不能购买 | [多仓库存](skills/store-inventory/SKILL.md) | 变体、地点、可售量、配送范围 |
| 广告里的价格与打开页面不同 | [商品 Feed](skills/google-shopping-optimization/SKILL.md) | 条目 ID、国家、落地链接和目标价格 |

## 如何选版本

只分析页面、订单表、截图或跨平台业务，选通用版。需要查 Shopify 的后台设置、主题、销售渠道、应用或数据字段，选对应专用版。两种版本各自包含完整工作流程，通常选一个即可。

例如，同样是“今天还能卖多少”，通用版先核对可售、预留和冻结数量。Shopify 版会进一步区分 On hand、Available、Committed、Unavailable 和 Incoming，并检查该地点是否接线上订单。

- [31 组适配对照和平台替代方法](docs/platforms.md)
- [来源筛选与合并记录](docs/coverage.md)
- [四个离线工具和样例](docs/tools.md)

## 开始使用

**直接在对话里试用**

1. 在下方目录点开技能名称，打开对应的 SKILL.md。
2. 复制文件内容或将它作为附件提供给助手。带脚本的技能如需实际计算，请一并提供目录里的 scripts 和 assets 文件。带有 references 的定价技能也请附上其中的参考文件。也可按下面的方式安装。
3. 补充站点、国家、周期和希望解决的问题。订单号可用一致的匿名代号替换，删去姓名、电话、邮箱、地址和支付凭证。
4. 参考下面的提问。没有后台数据时，助手应说明能验证的范围。

> 使用 store-audit 检查我的澳洲户外家具站。先看手机端从餐桌集合页到商品页和购物车的体验。按影响排序列三项，给出页面位置、改法和如何复查。没有订单数据时先不估算损失。

如需跨语言交付，可以加一句“用中文解释诊断结果，面向顾客的文案用英文写”。

**在项目内安装**

1. 使用装有 Node.js 和 npm 的电脑。在项目文件夹打开 PowerShell 或终端，依次运行 `node --version` 和 `npx --version` 确认可用。
2. 运行下面的命令，按终端提示确认项目和目标助手。命令里的 store-audit 可换成目录中的任意技能名。

```bash
npx skills add yestupa/ecommerce-optimization --skill store-audit -a codex
```

3. 用 `npx skills list` 检查项目内已安装的技能。在该项目的新对话中用上面的例子试运行，并把示例场景替换成真实网址。
4. 需要更多专项能力时再安装对应目录。只装综合诊断不会自动安装其他技能。若不使用命令行，可下载仓库，把所选技能的整个目录放入支持 Agent Skills 的客户端指定位置。

安装方式可查 [Skills CLI](https://github.com/vercel-labs/skills)。技能提供分析方法和本地计算，不附带店铺、广告或分析账户的访问权限。没有连接数据源时，可使用脱敏导出。样例均为虚构数据。任何实际发信、扣费、改价、投放与发布均需单独授权。

## 技能目录

### 从问题开始

| 工作 | 通用或注明平台的版本 | Shopify 专用版 |
|---|---|---|
| 综合诊断 | [store-audit](skills/store-audit/SKILL.md) | 使用通用版 |
| 订单与 GA4 追踪对账 | [store-tracking-audit](skills/store-tracking-audit/SKILL.md) | 使用通用版 |
| 销售周报与客户价值 | [store-analytics](skills/store-analytics/SKILL.md) | [shopify-analytics-guide](skills/shopify-analytics-guide/SKILL.md) |
| 单笔利润与盈亏平衡 ROAS | [store-profit-calculator](skills/store-profit-calculator/SKILL.md) | [profit-margin-calculator-shopify](skills/profit-margin-calculator-shopify/SKILL.md) |
| 增长诊断与经营计划 | [ecommerce-growth-strategy](skills/ecommerce-growth-strategy/SKILL.md) | 使用通用版 |
| A/B 实验设计与判读 | [ecommerce-ab-testing](skills/ecommerce-ab-testing/SKILL.md) | [shopify-ab-testing](skills/shopify-ab-testing/SKILL.md) |

### 搜索、商品与内容

| 工作 | 通用或注明平台的版本 | Shopify 专用版 |
|---|---|---|
| 全站 SEO 技术审计 | [store-seo](skills/store-seo/SKILL.md) | [shopify-seo](skills/shopify-seo/SKILL.md) |
| 商品与分类 SEO 排查 | [woocommerce-seo](skills/woocommerce-seo/SKILL.md) | 仅 WooCommerce |
| 关键词与页面分配 | [ecommerce-keyword-research](skills/ecommerce-keyword-research/SKILL.md) | 使用通用版 |
| 集合页关键词冲突 | [store-collection-seo](skills/store-collection-seo/SKILL.md) | 使用通用版 |
| 商品页 SEO | [product-page-seo](skills/product-page-seo/SKILL.md) | 使用通用版 |
| AI 搜索与 GEO 引用核查 | [store-geo-audit](skills/store-geo-audit/SKILL.md) | 使用通用版 |
| 博客与内容规划 | [ecommerce-content-marketing](skills/ecommerce-content-marketing/SKILL.md) | [shopify-blog-strategy](skills/shopify-blog-strategy/SKILL.md) |
| 商品标题与详情文案 | [product-description-generator](skills/product-description-generator/SKILL.md) | 使用通用版 |
| 商品拍摄清单 | [product-photography](skills/product-photography/SKILL.md) | [shopify-product-photography-guide](skills/shopify-product-photography-guide/SKILL.md) |

### 投放与获客

| 工作 | 通用或注明平台的版本 | Shopify 专用版 |
|---|---|---|
| 整合营销 | [ecommerce-marketing-strategy-builder](skills/ecommerce-marketing-strategy-builder/SKILL.md) | [shopify-marketing](skills/shopify-marketing/SKILL.md) |
| 广告预算与投放复盘 | [ecommerce-ppc-strategy-planner](skills/ecommerce-ppc-strategy-planner/SKILL.md) | 使用通用版 |
| Google Shopping 与商品 Feed | [google-shopping-optimization](skills/google-shopping-optimization/SKILL.md) | [shopify-google-channel](skills/shopify-google-channel/SKILL.md) |
| Meta 商品目录与社交导购 | [store-meta-catalog](skills/store-meta-catalog/SKILL.md) | [shopify-facebook-instagram-shop](skills/shopify-facebook-instagram-shop/SKILL.md) |
| 广告落地页与活动页 | [ecommerce-landing-page](skills/ecommerce-landing-page/SKILL.md) | [shopify-landing-page-builder](skills/shopify-landing-page-builder/SKILL.md) |
| 联盟营销与佣金 | [affiliate-marketing-strategy](skills/affiliate-marketing-strategy/SKILL.md) | 使用通用版 |
| 达人合作与内容授权 | [influencer-outreach](skills/influencer-outreach/SKILL.md) | 使用通用版 |
| 社媒视频与直播导购 | [ecommerce-video-marketing](skills/ecommerce-video-marketing/SKILL.md) | 使用通用版 |
| 新品上市 | [product-launch-strategy](skills/product-launch-strategy/SKILL.md) | 使用通用版 |

### 转化与复购

| 工作 | 通用或注明平台的版本 | Shopify 专用版 |
|---|---|---|
| 转化漏斗诊断 | [conversion-rate-optimization](skills/conversion-rate-optimization/SKILL.md) | [shopify-conversion-optimization](skills/shopify-conversion-optimization/SKILL.md) |
| 结账流程与支付排障 | [ecommerce-checkout-optimization](skills/ecommerce-checkout-optimization/SKILL.md) | [shopify-checkout-customization](skills/shopify-checkout-customization/SKILL.md) |
| 弃购挽回 | [store-cart-recovery](skills/store-cart-recovery/SKILL.md) | [shopify-cart-abandonment](skills/shopify-cart-abandonment/SKILL.md) |
| 加购推荐与组合购 | [store-upsell-cross-sell](skills/store-upsell-cross-sell/SKILL.md) | [shopify-upsell-cross-sell](skills/shopify-upsell-cross-sell/SKILL.md) |
| 邮件自动化与文案 | [ecommerce-email-marketing-builder](skills/ecommerce-email-marketing-builder/SKILL.md) | [shopify-email-flows](skills/shopify-email-flows/SKILL.md) |
| 复购与沉睡客户 | [ecommerce-customer-retention](skills/ecommerce-customer-retention/SKILL.md) | 使用通用版 |
| 会员积分与推荐奖励 | [store-loyalty](skills/store-loyalty/SKILL.md) | [shopify-loyalty-program](skills/shopify-loyalty-program/SKILL.md) |
| 订阅与续费管理 | [store-subscriptions](skills/store-subscriptions/SKILL.md) | [shopify-subscription-setup](skills/shopify-subscription-setup/SKILL.md) |
| 评价与顾客反馈 | [product-review-analysis](skills/product-review-analysis/SKILL.md) | 使用通用版 |
| 品牌舆情与评价响应 | [brand-monitoring](skills/brand-monitoring/SKILL.md) | 使用通用版 |

### 竞争、定价与品牌

| 工作 | 通用或注明平台的版本 | Shopify 专用版 |
|---|---|---|
| 竞品与市场空白 | [ecommerce-competitor-analysis](skills/ecommerce-competitor-analysis/SKILL.md) | 使用通用版 |
| 产品差异化与品牌定位 | [product-differentiation](skills/product-differentiation/SKILL.md) | [product-differentiation-shopify](skills/product-differentiation-shopify/SKILL.md) |
| 竞品价格与变动追踪 | [competitor-price-analysis](skills/competitor-price-analysis/SKILL.md) | 使用通用版 |
| 价格定位与促销边界 | [competitive-pricing-strategy](skills/competitive-pricing-strategy/SKILL.md) | 使用通用版 |
| 候选售价与价格弹性 | [price-optimization-tool](skills/price-optimization-tool/SKILL.md) | 使用通用版 |
| 动态定价模拟 | [dynamic-pricing-ecommerce](skills/dynamic-pricing-ecommerce/SKILL.md) | 使用通用版 |
| 品牌冒用与仿站证据 | [store-brand-protection](skills/store-brand-protection/SKILL.md) | [brand-protection-shopify](skills/brand-protection-shopify/SKILL.md) |

### 建站与跨境

| 工作 | 通用或注明平台的版本 | Shopify 专用版 |
|---|---|---|
| 开店上线与交易验收 | [store-setup](skills/store-setup/SKILL.md) | [shopify-store-setup](skills/shopify-store-setup/SKILL.md) |
| 换站与数据迁移 | [store-migration](skills/store-migration/SKILL.md) | [shopify-migration](skills/shopify-migration/SKILL.md) |
| 应用和插件选型 | [store-app-audit](skills/store-app-audit/SKILL.md) | [shopify-app-recommendations](skills/shopify-app-recommendations/SKILL.md) |
| 主题改版与视觉回归 | [store-theme-optimization](skills/store-theme-optimization/SKILL.md) | [shopify-theme-optimization](skills/shopify-theme-optimization/SKILL.md) |
| 页面速度诊断 | [store-page-speed](skills/store-page-speed/SKILL.md) | [shopify-page-speed](skills/shopify-page-speed/SKILL.md) |
| 前端提速与回归 | [store-speed-optimization](skills/store-speed-optimization/SKILL.md) | [shopify-speed-optimization](skills/shopify-speed-optimization/SKILL.md) |
| 跨境市场与本地化 | [cross-border-ecommerce](skills/cross-border-ecommerce/SKILL.md) | [shopify-international](skills/shopify-international/SKILL.md) |
| 税费配置核对 | [store-tax-audit](skills/store-tax-audit/SKILL.md) | [shopify-tax-compliance](skills/shopify-tax-compliance/SKILL.md) |
| B2B 批发与分级报价 | [store-wholesale](skills/store-wholesale/SKILL.md) | [shopify-wholesale-channel](skills/shopify-wholesale-channel/SKILL.md) |

### 供应链与履约

| 工作 | 通用或注明平台的版本 | Shopify 专用版 |
|---|---|---|
| 供应链与现金占用 | [store-supply-chain](skills/store-supply-chain/SKILL.md) | [supply-chain-optimization-shopify](skills/supply-chain-optimization-shopify/SKILL.md) |
| 多仓库存与补货 | [store-inventory](skills/store-inventory/SKILL.md) | [shopify-inventory-management](skills/shopify-inventory-management/SKILL.md) |
| 代发选品与供应商验收 | [store-dropshipping](skills/store-dropshipping/SKILL.md) | [shopify-dropshipping](skills/shopify-dropshipping/SKILL.md) |
| 退货与逆向物流 | [ecommerce-returns-management](skills/ecommerce-returns-management/SKILL.md) | 使用通用版 |
| 运费与包邮门槛 | [ecommerce-shipping-rates](skills/ecommerce-shipping-rates/SKILL.md) | 使用通用版 |
| 仓库效率与第三方仓报价 | [warehouse-optimization](skills/warehouse-optimization/SKILL.md) | 使用通用版 |
| 门店自提与多渠道库存 | [store-omnichannel](skills/store-omnichannel/SKILL.md) | 使用通用版 |

## 维护检查

在仓库根目录用 Python 3.10 或更高版本运行 `python3 -m unittest discover -s tests -v`。Windows 可把 python3 换成 py -3。测试使用标准库，检查双语内容、目录与配对、文档链接、脚本示例以及异常数据处理。两版共用的工具各带一份，测试会校验内容一致。

授权条款见 [MIT LICENSE](LICENSE)。
