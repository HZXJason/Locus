<div align="center">

<img src="assets/locus-icon.png" alt="Locus" width="80" height="80" />

# Locus

**在本机看盘、写指标、验证交易策略**

美股 · A 股 · 加密资产　｜　免费使用，无需注册

**简体中文** · [English](README.en.md)

[下载 macOS 通用版和 Windows x64 版](https://github.com/HZXJason/Locus/releases/latest) · [v0.2.8 更新说明](CHANGELOG.md) · [官网](https://locuschart.com/)

</div>

## v0.2.8 公式引擎

同一条公式可以用来看盘、提醒、选股和回测。以「收盘价突破前 20 根 K 线的最高价」为例，你可以在图上标出突破点，筛选刚刚突破的标的，再用相同的卖出规则，比较 20、30 和 60 根 K 线三种周期的历史表现。

- **自编指标**　在内置编辑器里从模板起步，随时调整参数。Rust 引擎在本机编译和计算，支持自定义函数、循环和跨 K 线保存状态，公式随工作区一起备份。
- **动态绘图**　在主图或副图画出趋势线、通道和支撑区，给关键 K 线上色，用标签和表格显示最新信号。图形随行情更新。
- **提醒与选股**　把公式信号设为交易计划的提醒条件，或在当前标签页选定的分屏中筛选标的，按自定义分数排序。
- **策略回测**　直接测试草稿。单标的回测可引用其他标的或周期的已确认数据。组合回测可让多个标的共用资金，计入佣金和滑点，批量比较不同参数下的期末权益与最大回撤，再逐笔核对模拟成交。

## 界面缩放

在设置中选择 **90%、100%、115%、125% 或 150%**。小屏幕上可以多看几张图，高分屏上可以放大文字和工具栏。按住 ⌘ 或 Ctrl，再按 `+`、`-` 或 `0` 即可放大、缩小或恢复原始大小。Locus 会记住上次的比例。

![Locus 多市场分屏工作区，使用模拟行情演示](assets/hero-workspace.png)

[使用条款](docs/legal/TERMS.zh-CN.md) · [软件许可](LICENSE) · [隐私政策](docs/legal/PRIVACY.zh-CN.md) · [行情来源](docs/legal/DATA_SOURCES.zh-CN.md) · [风险说明](docs/legal/RISK.zh-CN.md) · [第三方许可](THIRD_PARTY_NOTICES.md) · [反馈](https://github.com/HZXJason/Locus/issues)
