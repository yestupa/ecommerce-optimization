# 用样例检查四个离线工具

[English](tools.en.md) · [返回技能目录](../README.md)

只做分析和起草时无需安装 Python。若要在电脑上重算，请先下载仓库并解压，在含 README.md 的项目根目录打开终端。运行 `python3 --version`，确认使用 Python 3.10 或更新版本。Windows 用户可用 `py -3` 替代 `python3`。脚本只读本地文件和参数，不联网，不会修改店铺。

1. 原样运行下面的样例，核对输出。
2. 将样表复制到仓库外的本地私有文件夹。只改副本中的行，保留首行列名，保存为 UTF-8 CSV。保留脱敏的文本编号，不要上传真实订单到公开仓库。
3. 把命令末尾的示例路径换成副本的实际路径。路径有空格时用双引号包住。
4. 结果显示在终端。若需保存，在命令末尾追加 `> result.json`，选择尚未使用的文件名。

## 订单贡献

```bash
python3 skills/store-profit-calculator/scripts/calculator.py skills/store-profit-calculator/assets/orders.csv
```

基准行净收入 100，广告前贡献 40，广告后贡献 20，分摊后为 15。若希望留下 10，广告费上限是 25，目标 ROAS 为 4。部分退款样例结余为负 6。全退样例没有正的可投金额，门槛为 null。字段和范围见 [成本说明](../skills/store-profit-calculator/SKILL.md)。

## 补货

```bash
python3 skills/store-inventory/scripts/replenish.py 30 5 7 7 10 --pack 6 --minimum 12 --inbound 9:20
```

按当前可售 30、每天卖 5、交期 7 天、每 7 天复核、安全量 10、每箱 6、起订 12 计算。第 9 天开始收到 20 件在途货。第 7 天先缺 5 件，常规建议补 30 件。改成 `--inbound 12:20`，因为到货更晚，需要 36 件。[库存口径](../skills/store-inventory/SKILL.md)

## A/B 实验样本量

```bash
python3 skills/ecommerce-ab-testing/scripts/sample_size.py 0.02 0.022 2000 --lag 7
```

从 2% 检测到 2.2%，每天两组共新增 2000 人，按给定近似每组 80682 人，招募 81 天，另等 7 天。实际还需核对周期与分流。[适用限制](../skills/ecommerce-ab-testing/SKILL.md)

## GA4 事件对账

```bash
python3 skills/store-tracking-audit/scripts/reconcile.py skills/store-tracking-audit/assets/paid.csv skills/store-tracking-audit/assets/events.csv
```

样例中 001 完全匹配，002 重复上报，003 仅后台有记录，004 金额不同，005 币种不同，006 仅有事件。先对齐日期、购买价值和同意情况再查追踪原因。两个文件的格式见 [对账规则](../skills/store-tracking-audit/SKILL.md)。
