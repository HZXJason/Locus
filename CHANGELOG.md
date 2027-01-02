# Locus v0.5.6

[English](https://github.com/HZXJason/Locus/releases/tag/v0.5.6#english)

## 中文

### 标的搜索、交易日历与期货成交明细

- **标的搜索**　大列表只渲染可见结果及附近行，减少打开搜索和移动鼠标时的卡顿。
- **历史数据**　修正美股日线 CSV 纯日期可能提前一天的问题。统一部分外汇和 CFD 图表、回放与指标的交易日边界。已导入且日期错位的文件需要重新导入，显式时间戳保持不变。
- **图表**　修复 KDJ 等副图被 Pine 信号标记压缩、文字被裁切的问题。新增两种三图布局，支持拖动设置窗口和右键结束画线。
- **期货成交明细**　在支持的期货合约上查看相邻行情快照之间的成交量变化。一次快照增量可能包含多笔成交，开平根据持仓量变化和成交方向估算。
- **大单筛选**　打开「同时显示大单明细」，可为当前合约设置最少手数，也可按前一交易日均量的倍数筛选。均量根据本机缓存的快照增量估算，样本可能不完整。
- **订单流**　开启声音提醒后，查看图表其他区域时也能听到订单流变化提示。
- **周期和导入**　MT5 支持两分钟周期。国内期货可导入自备的 1 分钟和 5 分钟 CSV，主连数据须自行拼接，离线数据不接续实时行情。
- **自选和分析工具**　新增自选分类、成交额列、区间动量 RSI 和带筛选的 IIO 指标，支持斐波那契警报模板和批量删除计划。成交额取决于行情源。

macOS [安装包](https://github.com/HZXJason/Locus/releases/download/v0.5.6/Locus_0.5.6_universal.dmg) 沿用 `universal` 文件名，仅支持 Apple M 系列芯片。Intel Mac 请保留 [0.5.1](https://github.com/HZXJason/Locus/releases/tag/v0.5.1)。Windows x64 请沿用原安装格式（EXE 或 MSI）。手动安装包未加 Authenticode 签名，请先核对 SHA-256。应用内更新包有独立签名。

**Linux 预览版**　适用于 Ubuntu 24.04 x86_64 桌面。下载 [安装包](https://github.com/HZXJason/Locus/releases/download/v0.5.6/Locus_0.5.6_amd64.deb) 和 [校验文件](https://github.com/HZXJason/Locus/releases/download/v0.5.6/Locus_0.5.6_amd64.deb.sha256)，在下载目录运行 `sha256sum -c Locus_0.5.6_amd64.deb.sha256`，通过后运行 `sudo apt install ./Locus_0.5.6_amd64.deb`。更新需手动安装。保存凭据需要 Secret Service（如 GNOME Keyring），暂不支持 MT5。

[下载与校验文件](https://github.com/HZXJason/Locus/releases/tag/v0.5.6) · [中文使用指南](https://github.com/HZXJason/Locus/blob/v0.5.6/README.zh-CN.md)

## English

### Symbol search, trading calendars and the futures tape

- **Symbol search** Search opens and highlights rows more smoothly in large symbol lists.
- **Historical data** Fixed a one-day shift in US daily CSV imports. Aligned trading days across charts, replay and indicators for selected FX and CFD feeds. Reimport affected date-only files. Explicit timestamps are preserved.
- **Charts** Fixed Pine signal markers compressing panes such as KDJ and clipping labels. Try two new three-chart layouts, drag settings windows and right-click to finish drawing.
- **Futures tape** View volume changes between quotes for supported futures contracts. A single snapshot can include several trades. Opening and closing activity is estimated from changes in open interest and trade direction.
- **Large trades** Enable “Show large trades” and set a minimum lot count per contract or a multiple of the prior trading day’s average volume change. The average uses locally cached snapshots and may reflect an incomplete session.
- **Order flow** Enable sound alerts to follow changes in order flow while looking elsewhere on the chart.
- **Intervals and imports** MT5 supports two-minute bars. Import your own one-minute and five-minute mainland futures CSVs. Supply a preassembled continuous series when needed. Offline bars stay separate from live data.
- **Watchlists and analysis** Added watchlist categories, turnover where supplied by the feed, Range RSI, filtered IIO, Fibonacci alert templates and bulk plan deletion.

macOS [downloads](https://github.com/HZXJason/Locus/releases/download/v0.5.6/Locus_0.5.6_universal.dmg) retain the legacy `universal` filename and require Apple silicon. Intel Mac users can stay on [0.5.1](https://github.com/HZXJason/Locus/releases/tag/v0.5.1). On Windows x64, keep your existing installer format (EXE or MSI). Installers lack Authenticode signatures. Check SHA-256 before manual installation. In-app updates are signed separately.

**Linux preview** For Ubuntu 24.04 x86_64 desktops, download the [installer](https://github.com/HZXJason/Locus/releases/download/v0.5.6/Locus_0.5.6_amd64.deb) and [checksum](https://github.com/HZXJason/Locus/releases/download/v0.5.6/Locus_0.5.6_amd64.deb.sha256). Run `sha256sum -c Locus_0.5.6_amd64.deb.sha256` in the download directory, then `sudo apt install ./Locus_0.5.6_amd64.deb` after verification. Install updates manually. Saving credentials requires a Secret Service provider such as GNOME Keyring. MT5 is unavailable on Linux.

[Downloads and checksums](https://github.com/HZXJason/Locus/releases/tag/v0.5.6) · [English guide](https://github.com/HZXJason/Locus/blob/v0.5.6/README.en.md)

# Locus v0.5.4

[English](https://github.com/HZXJason/Locus/releases/tag/v0.5.4#english)

## 中文

### 足迹 CVD、移动筹码分布与按日期回放

- **订单流**　普通 K 线图也可以添加「足迹累计成交量差」来查看买卖净量变化。CVD 从可见区间开始累计，遇到数据缺口会重新起算。需要行情源提供成交方向，≈ 表示估算或部分数据。在足迹图上拖动 Σ Δ 标题可将成交量分布移到另一侧。
- **移动筹码分布**　添加 CYQ 后，移动十字光标可查看当时的成本分布与获利比例。分布由已加载的价格和成交量估算，获利比例按多头计算。查看期货主连时，可以选换月后的首个交易日作为起算日。
- **历史回放**　选择回放起点时，可以按日期定位或加载更早的 K 线。例如，在 5 分钟图选择「按日期定位」，再点击当天要开始回放的那根 K 线。历史范围取决于行情源。无法核实来源或复权方式时，回放会保留原有数据。
- **离线行情**　在「下载历史行情」中粘贴多个代码，或选「自选分组」批量下载。可分别选择沪深 A 股、美股和 Binance 现货的周期，下载后查看覆盖日期，再选用相应的离线库。美股需先启用 Yahoo Finance。
- **行情与界面**　新增 biquote、Gate CFD 和 Gate Stocks 只读行情，分别标明报价和成交量限制。Gate Stocks 仅接收实时推送。指标面板支持按组查找，回放练习使用图表中已保存的指标参数。
- **公式和回测**　改进 Pine 参数预览、数组运算和通达信公式调试。部分简单的 Pine v4 均线指标可预览并另存为 v5 副本，原稿保留。修正策略回测中的小数手数、部分成交和反手处理，低于最小交易单位的反向入场不会误平已有仓位。

macOS [安装包](https://github.com/HZXJason/Locus/releases/download/v0.5.4/Locus_0.5.4_universal.dmg) 沿用 `universal` 文件名，仅支持 Apple M 系列芯片。Intel Mac 请保留 [0.5.1](https://github.com/HZXJason/Locus/releases/tag/v0.5.1)。Windows x64 请沿用原安装格式（EXE 或 MSI）。手动安装包未加 Authenticode 签名，请先核对 SHA-256。应用内更新包有独立签名。

**Linux 预览版**　适用于 Ubuntu 24.04 x86_64 桌面。下载 [安装包](https://github.com/HZXJason/Locus/releases/download/v0.5.4/Locus_0.5.4_amd64.deb) 和 [校验文件](https://github.com/HZXJason/Locus/releases/download/v0.5.4/Locus_0.5.4_amd64.deb.sha256)，在下载目录运行 `sha256sum -c Locus_0.5.4_amd64.deb.sha256`，通过后运行 `sudo apt install ./Locus_0.5.4_amd64.deb`。更新需手动安装。保存凭据需要 Secret Service（如 GNOME Keyring），暂不支持 MT5。

[下载与校验文件](https://github.com/HZXJason/Locus/releases/tag/v0.5.4) · [中文使用指南](https://github.com/HZXJason/Locus/blob/v0.5.4/README.zh-CN.md)

## English

### Footprint CVD, moving cost distribution and replay by date

- **Order flow** Add Footprint CVD to a regular candlestick chart to track the net volume of buys and sells. It starts at the visible range and resets after gaps. The feed must supply trade direction. An ≈ marks estimates or partial data. On a footprint chart, drag the Σ Δ heading to move the volume profile to the other side.
- **Moving cost distribution** Add CYQ and move the crosshair to see estimated costs and the share in profit at that bar. The estimate uses loaded prices and volume and assumes long positions. On a continuous futures chart, you can start at the first session after a roll.
- **Bar replay** Jump to a date or load earlier bars while choosing your replay starting point. On a 5-minute chart, choose Go to date and click a candle on that day. History depends on your feed. Replay keeps the existing data if it cannot verify the source or price adjustment.
- **Offline history** Paste multiple symbols into Download history or choose a watchlist. Pick intervals for mainland Chinese stocks, US stocks and Binance spot separately. Check the stored dates before selecting a library for your chart. Enable Yahoo Finance first for US stocks.
- **Feeds and workspace** Added read-only biquote, Gate CFD and Gate Stocks feeds with price and volume limitations shown for each. Gate Stocks uses live data only. Browse indicators by group and use saved chart settings in replay practice.
- **Formulas and backtests** Improved Pine input previews, array handling and TDX debugging. Preview and save a separate v5 copy of supported simple Pine v4 moving averages. Backtests handle fractional lots and partial fills more accurately. A reversal entry below the minimum tradable size no longer closes an existing position.

macOS [downloads](https://github.com/HZXJason/Locus/releases/download/v0.5.4/Locus_0.5.4_universal.dmg) retain the legacy `universal` filename and require Apple silicon. Intel Mac users can stay on [0.5.1](https://github.com/HZXJason/Locus/releases/tag/v0.5.1). On Windows x64, keep your existing installer format (EXE or MSI). Installers lack Authenticode signatures. Check SHA-256 before manual installation. In-app updates are signed separately.

**Linux preview** For Ubuntu 24.04 x86_64 desktops, download the [installer](https://github.com/HZXJason/Locus/releases/download/v0.5.4/Locus_0.5.4_amd64.deb) and [checksum](https://github.com/HZXJason/Locus/releases/download/v0.5.4/Locus_0.5.4_amd64.deb.sha256). Run `sha256sum -c Locus_0.5.4_amd64.deb.sha256` in the download directory, then `sudo apt install ./Locus_0.5.4_amd64.deb` after verification. Install updates manually. Saving credentials requires a Secret Service provider such as GNOME Keyring. MT5 is unavailable on Linux.

[Downloads and checksums](https://github.com/HZXJason/Locus/releases/tag/v0.5.4) · [English guide](https://github.com/HZXJason/Locus/blob/v0.5.4/README.en.md)

# Locus v0.5.3

## 中文

### Pine 数组兼容性与回放交易改进

- 改进 Pine 数组切片的边界检查，修复部分脚本在循环中读取错误数据的问题。
- 改进绘图对象数组的复制和编辑器提示，方便定位脚本错误。
- 改进回放交易中的指标处理与工作区指标恢复。

macOS 版本仅支持 Apple 芯片。Windows 和 Linux 版本适用于 x64。

[版本下载](https://github.com/HZXJason/Locus/releases/tag/v0.5.3)

## English

### Pine array compatibility and replay trading improvements

- Fixed cases where Pine scripts read the wrong array slice inside a loop.
- Improved drawing array copies and editor hints for diagnosing script errors.
- Improved indicator handling in replay trading and when restoring workspaces.

macOS requires Apple silicon. Windows and Linux builds support x64.

[Downloads](https://github.com/HZXJason/Locus/releases/tag/v0.5.3)

# Locus v0.5.2

[English](https://github.com/HZXJason/Locus/releases/tag/v0.5.2#english)

## 中文

### 自定义周期历史与图表回测（Mac 仅支持 M 系列）

- **自定义周期**　向左拖动 4 分钟等自定义周期图表，现在可以看到更早交易日的 K 线。新添标的也可以直接加载。Locus 用同一行情源的基础 K 线合成历史，按交易时段处理午休、收盘和跨日边界。可回看的范围取决于该行情源提供的历史和本地已有数据。
- **图表回测**　可以在图表上用策略模板运行回测，查看每笔交易并比较不同参数的结果。回测使用历史行情，不会向券商发送订单。
- **macOS**　从 0.5.2 起，macOS 版仅支持 Apple M 系列芯片。Intel Mac 请继续使用 [0.5.1](https://github.com/HZXJason/Locus/releases/tag/v0.5.1)。
- **行情连接**　改进富途 OpenD 与长桥的登录和重连流程。搜索港股时可以使用代码、中文名或英文名。
- **图表显示**　可调整订单流成交气泡的样式，改进对比品种的时间对齐和回放时切换周期的显示。

**Linux 预览版**　适用于 Ubuntu 24.04 x86_64 桌面。下载 [安装包](https://github.com/HZXJason/Locus/releases/download/v0.5.2/Locus_0.5.2_amd64.deb) 和 [校验文件](https://github.com/HZXJason/Locus/releases/download/v0.5.2/Locus_0.5.2_amd64.deb.sha256)，在下载目录运行 `sha256sum -c Locus_0.5.2_amd64.deb.sha256`，核对通过后运行 `sudo apt install ./Locus_0.5.2_amd64.deb`。更新需手动安装新包。保存凭据需要可用的 Secret Service（如 GNOME Keyring）。此版本暂不支持 MT5。

macOS [M 系列安装包](https://github.com/HZXJason/Locus/releases/download/v0.5.2/Locus_0.5.2_universal.dmg) 沿用文件名中的 `universal`，仅包含 Apple 芯片版应用。Windows x64 请沿用现有安装格式（EXE 或 MSI）。Windows 安装包未加 Authenticode 签名，手动安装前请核对 SHA-256。应用内更新包有独立签名。

[下载与校验文件](https://github.com/HZXJason/Locus/releases/tag/v0.5.2) · [中文使用指南](https://github.com/HZXJason/Locus/blob/v0.5.2/README.zh-CN.md)

## English

### Custom interval history and backtests (Apple silicon required on Mac)

- **Custom intervals.** Scroll back across trading days on 4-minute charts and other custom intervals. This also works for newly added symbols. Locus builds candles from the same feed and respects session breaks, market closes and trading day boundaries. How far back you can go depends on the history your feed provides and the data stored locally.
- **Chart backtests.** Run a strategy template on a chart, inspect individual trades and compare parameter settings. Backtests use historical data and never send orders to your broker.
- **macOS.** Starting with 0.5.2, Locus requires an Apple M-series chip on macOS. Intel Mac users can stay on [0.5.1](https://github.com/HZXJason/Locus/releases/tag/v0.5.1).
- **Market connections.** Sign-in and reconnection are improved for Futu OpenD and Longbridge. Find Hong Kong stocks by code, Chinese name or English name.
- **Charts.** Customize order flow trade bubbles. Comparison symbols align more closely in time, and switching intervals during replay preserves the replay cutoff.

**Linux preview.** For Ubuntu 24.04 x86_64 desktops, download the [installer](https://github.com/HZXJason/Locus/releases/download/v0.5.2/Locus_0.5.2_amd64.deb) and [checksum](https://github.com/HZXJason/Locus/releases/download/v0.5.2/Locus_0.5.2_amd64.deb.sha256). In the download directory, run `sha256sum -c Locus_0.5.2_amd64.deb.sha256`. If verification succeeds, run `sudo apt install ./Locus_0.5.2_amd64.deb`. Install updates manually. Saving credentials requires a Secret Service provider such as GNOME Keyring. MT5 is unavailable on Linux.

macOS [downloads](https://github.com/HZXJason/Locus/releases/download/v0.5.2/Locus_0.5.2_universal.dmg) keep the historical `universal` filename and contain only the Apple silicon app. On Windows x64, keep your existing installer format (EXE or MSI). The Windows installers have no Authenticode signature. Check SHA-256 before installing manually. In-app update packages are signed separately.

[Downloads and checksums](https://github.com/HZXJason/Locus/releases/tag/v0.5.2) · [English guide](https://github.com/HZXJason/Locus/blob/v0.5.2/README.en.md)

# Locus v0.5.1

[English](https://github.com/HZXJason/Locus/releases/tag/v0.5.1#english)

## 中文

### 图表标签快速切换、本机模拟交易与行情连接

- **图表标签**　最近使用的五个图表标签可持续接收行情，切回来时保留缩放和指标。后台图表暂停绘制。超过五个标签或资源不足时，最久未查看的后台图表会先释放。离开正在回放的图表后，切回时会重新加载行情。
- **模拟交易**　在「交易 → 模拟交易」连接本机账户，用当前图表行情练习下单、改单和撤单。每个结算币种各有 10 万虚拟资金。订单只在本机按最新有效成交价模拟撮合，采用 1 倍净持仓，不计手续费，不模拟排队。断开或退出后保留持仓和委托，重连后只处理新报价。订单不会发往券商。
- **行情连接**　在「行情连接」管理行情账户，查看加密货币、美股和 A 股行情源卡片。卡片上的毫秒数表示连接检测耗时，行情本身的时效取决于数据源和账户权限。自定义接口和代理设置集中在「接口与代理」。
- **回放**　顶栏只保留一个「回放」入口。选择「K 线回放」在图上指定起点，或选择「回放交易」新建、继续历史训练。训练记录与本机模拟账户分开保存。
- **自选列表**　可以自定义显示列，并为自选分组中支持实时行情的品种批量创建警报。请保持 Locus 运行，休眠或断网可能导致本机警报遗漏。

**Linux 预览版**　适用于 Ubuntu 24.04 x86_64 桌面。下载 [安装包](https://github.com/HZXJason/Locus/releases/download/v0.5.1/Locus_0.5.1_amd64.deb) 和 [校验文件](https://github.com/HZXJason/Locus/releases/download/v0.5.1/Locus_0.5.1_amd64.deb.sha256)，在下载目录运行 `sha256sum -c Locus_0.5.1_amd64.deb.sha256`，核对通过后运行 `sudo apt install ./Locus_0.5.1_amd64.deb`。更新需手动安装新包。保存凭据需要可用的 Secret Service（如 GNOME Keyring）。此版本暂不支持 MT5。

macOS 通用版支持 Apple 芯片和 Intel。Windows x64 请沿用现有安装格式（EXE 或 MSI）。Windows 安装包未加 Authenticode 签名，手动安装前请核对 SHA-256。应用内更新包有独立签名。

[下载与校验文件](https://github.com/HZXJason/Locus/releases/tag/v0.5.1) · [中文使用指南](https://github.com/HZXJason/Locus/blob/v0.5.1/README.zh-CN.md)

## English

### Faster chart switching, local paper trading and market connections

- **Chart tabs.** Your five most recent chart tabs can keep receiving quotes and retain their zoom and indicators. Background charts pause drawing. When you open a sixth chart or resources run low, Locus releases the least recently viewed background chart first. If you leave a chart during Bar Replay, it reloads market data when you return.
- **Paper trading.** Open “Trade → Paper Trading” to practice placing, changing and canceling orders on your chart. Each settlement currency starts with 100,000 in virtual funds. The local simulator uses the latest valid trade price and 1× net positions, with no fees or queue simulation. Disconnecting or quitting preserves positions and orders. Matching resumes with fresh quotes only. Orders never reach a broker.
- **Market connections.** Manage data accounts and compare crypto, US stock and A-share feeds in “Market Connections”. The time in milliseconds measures the connection check. Quote delays depend on your provider and data permissions. Find custom API and proxy settings under “APIs & proxy”.
- **Replay.** The toolbar now has one Replay menu. Choose “Bar Replay” to pick a starting candle on the chart, or “Replay trading” to start or resume a historical practice session. Replay records stay separate from your paper trading account.
- **Watchlists.** Choose which columns to show and create alerts for symbols with live feeds across a watchlist group. Keep Locus running for local monitoring. Sleep or network outages can interrupt alerts.

**Linux preview.** For Ubuntu 24.04 x86_64 desktops, download the [installer](https://github.com/HZXJason/Locus/releases/download/v0.5.1/Locus_0.5.1_amd64.deb) and [checksum](https://github.com/HZXJason/Locus/releases/download/v0.5.1/Locus_0.5.1_amd64.deb.sha256). In the download directory, run `sha256sum -c Locus_0.5.1_amd64.deb.sha256`. If verification succeeds, run `sudo apt install ./Locus_0.5.1_amd64.deb`. Install updates manually. Saving credentials requires a Secret Service provider such as GNOME Keyring. MT5 is unavailable on Linux.

The universal macOS build supports Apple silicon and Intel. On Windows x64, keep your existing installer format (EXE or MSI). The Windows installers have no Authenticode signature. Check SHA-256 before installing manually. In-app update packages are signed separately.

[Downloads and checksums](https://github.com/HZXJason/Locus/releases/tag/v0.5.1) · [English guide](https://github.com/HZXJason/Locus/blob/v0.5.1/README.en.md)

# Locus v0.5.0

[English](https://github.com/HZXJason/Locus/releases/tag/v0.5.0#english)

## 中文

### 回放模拟交易、通达信公式与自定义选股

- **模拟交易**　在历史 K 线上练习下单、分批平仓和盲测。打开「K 线回放 → 模拟交易」，从当前时点、指定时间或自选分组随机抽取的样本开始。可以隐藏标的，暂停后继续训练，结束时查看每笔成交、净盈亏和回撤。训练记录单独保存在本机，常规备份不包含这些记录。模拟订单不会发往券商。
- **通达信公式**　可以粘贴通达信明文源码，设置参数并在主图或副图绘制指标。在「技术指标 → 自定义 → 新建自编公式」选择「通达信」，试用 KDJ 示例。支持部分绘图函数、已确认的高周期数据和本地指标引用。关联时会复制一份源码，原指标修改后需重新关联。暂不支持加密文件和部分依赖未来数据的函数。
- **公式选股**　用通达信或 Locus 公式筛选股票，查看命中和跳过的原因。在「选股器 → 公式选股」选择「通达信 → 条件选股」，输入 `XG:C>MA(C,20);` 查找收盘价高于 20 日均线的股票。默认使用本机已收盘、不复权的日线。首次使用可点「更新日线并选股」，会消耗行情源额度。启用「行情连接 → A 股 → 通达信」后可选沪深目录，日线仍沿用当前行情源。
- **成交与统计**　训练前请核对币种、最小变动价位、数量步长、合约乘数、每笔费用和滑点。模拟采用单币种线性盈亏和 1 倍净持仓。市价单在下一根执行柱开盘时撮合，已有持仓同一根柱内同时触及止盈和止损时先计止损。回看时只读，结束时未平仓部分按当前收盘价估值。最大回撤按每根执行柱收盘净值计算，无法反映柱内全部波动。
- **警报**　可编辑现有警报的条件、到期时间、冷却时间和通知渠道。修复盘外报价到来时部分指标涨跌条件可能错用前一根 K 线的问题。已完成的警报需重新布防，若提示核对价格口径，请确认后再开启。本机监控需要 Locus 持续运行，休眠、断网或通知权限受限可能导致遗漏。
- **行情连接与期权**　在「行情连接 → 国内期货」配置天勤后，可搜索商品期权，例如输入「期权 甲醇」再按月份查找。可用合约和行情取决于数据源及账户权限。改进了连接失败提示和 HTTP、WebSocket 代理处理。跟随系统时，代理设置变更约两秒后可用于新连接，已有连接需重连。暂不解析 PAC 脚本。
- **图表与更新**　拖动多空仓位框时在松手后确定入场位置。修正透明柱对标签避让的影响，改进自选分组拖动和 Windows 窗口按钮。更新窗口可显示本次变化摘要和开发者公告。更新前请保存编辑内容。

**Linux 预览版**　适用于 Ubuntu 24.04 x86_64 桌面。下载 [安装包](https://github.com/HZXJason/Locus/releases/download/v0.5.0/Locus_0.5.0_amd64.deb) 和 [校验文件](https://github.com/HZXJason/Locus/releases/download/v0.5.0/Locus_0.5.0_amd64.deb.sha256)，在下载目录运行 `sha256sum -c Locus_0.5.0_amd64.deb.sha256`，核对通过后运行 `sudo apt install ./Locus_0.5.0_amd64.deb`。更新需手动安装新包。保存凭据需要可用的 Secret Service（如 GNOME Keyring）。此版本暂不支持 MT5。

macOS 通用版支持 Apple 芯片和 Intel。Windows x64 请沿用现有安装格式（EXE 或 MSI）。Windows 安装包未加 Authenticode 签名，手动安装前请核对 SHA-256。应用内更新包有独立签名。

[下载与校验文件](https://github.com/HZXJason/Locus/releases/tag/v0.5.0) · [中文使用指南](https://github.com/HZXJason/Locus/blob/v0.5.0/README.zh-CN.md)

## English

### Replay trading, TongDaXin formulas and custom stock screens

- **Replay trading.** Practice entries, partial exits and blind sessions on historical candles. Open “Bar Replay → Replay trading”. Start at the cursor, pick a time or draw a random sample from a watchlist group. Hide the symbol, pause and resume, then review fills, net P&L and drawdown. Sessions stay on this device, outside regular backups. Simulated orders never reach a broker.
- **TongDaXin formulas.** Paste plain-text TDX formulas, set parameters and plot studies on the chart or in a separate pane. Open “Indicators → Custom → New Formula”, choose “TongDaXin” and try the KDJ example. Supported features include selected drawing functions, confirmed higher-timeframe data and local studies. A linked study is a snapshot. Link it again to pick up changes. Encrypted files and some functions that use future data are unsupported.
- **Formula screens.** Screen stocks with TongDaXin or Locus formulas and see which symbols were skipped and why. In “Stock Screener → Formula screen”, select “TongDaXin → Screen” and try `XG:C>MA(C,20);` to find closes above the 20-day moving average. The screen uses cached, closed, unadjusted daily bars. “Fetch bars and run” draws on your provider quota. Enable TongDaXin under “Connections → A shares” for the Shanghai and Shenzhen catalog. Daily bars still come from your chosen feed.
- **Fills and results.** Check the currency, tick size, quantity step, multiplier, flat fee per fill and slippage before starting. The simulation uses single-currency linear P&L and a 1× net position. Market orders fill at the next execution bar’s open. If a bar hits both protective levels on an existing position, the stop takes priority. Rewinding is read-only. Open positions are marked at the current close when you finish. Drawdown uses closing equity on each execution bar and can miss intrabar moves.
- **Alerts.** Edit conditions, expiration, cooldown and notification channels. Fixed an off-by-one error in indicator movement alerts when a quote arrives outside the session. Rearm completed alerts and confirm the price basis if prompted. Local monitoring requires Locus to stay open. Sleep, network outages and notification permissions can interrupt alerts.
- **Connections and options.** Set up TqSdk under “Market Connections → CN Futures” and search for commodity options by product or month, for example `期权 甲醇` for methanol. Coverage depends on the provider and account permissions. Improved connection diagnostics and HTTP and WebSocket proxy handling. Allow about two seconds for system proxy changes to reach new connections. Reconnect existing sessions. PAC scripts are unsupported.
- **Charts and updates.** Long and short position drawings now set the entry on release. Transparent histogram bars no longer displace labels. Improved watchlist group dragging and Windows window controls. The update window can show release highlights and a developer announcement. Save edits before updating.

**Linux preview.** For Ubuntu 24.04 x86_64 desktops, download the [installer](https://github.com/HZXJason/Locus/releases/download/v0.5.0/Locus_0.5.0_amd64.deb) and [checksum](https://github.com/HZXJason/Locus/releases/download/v0.5.0/Locus_0.5.0_amd64.deb.sha256). In the download directory, run `sha256sum -c Locus_0.5.0_amd64.deb.sha256`. If verification succeeds, run `sudo apt install ./Locus_0.5.0_amd64.deb`. Install updates manually. Saving credentials requires a Secret Service provider such as GNOME Keyring. MT5 is unavailable on Linux.

The universal macOS build supports Apple silicon and Intel. On Windows x64, keep your existing installer format (EXE or MSI). The Windows installers have no Authenticode signature. Check SHA-256 before installing manually. In-app update packages are signed separately.

[Downloads and checksums](https://github.com/HZXJason/Locus/releases/tag/v0.5.0) · [English guide](https://github.com/HZXJason/Locus/blob/v0.5.0/README.en.md)

# Locus v0.4.10

[English](https://github.com/HZXJason/Locus/releases/tag/v0.4.10#english)

## 中文

### 实时图表、公式回放与更新恢复改进

- **实时行情**　最新价在图表上平滑移动。行情密集时会跳过过时的画面，指标计算与提醒仍使用实际报价。修复未收盘 K 线在行情短暂中断后可能停住的问题。
- **标签智能避让**　在带标签的自定义指标设置中，将「标签智能避让」设为「开启」。例如，波段高点的文字会尽量避开 K 线、该指标的线条、圆点和其他标签，标记的时间与价格保持不变。选择「跟随公式」可恢复脚本设定。
- **公式与回放**　改进 Pine 公式的条件数据请求、循环绘图和长历史回放。例如，从 5 分钟切换到 15 分钟时，支持的跨周期计算会跟随回放时点。复杂脚本仍受历史数据、单帧绘图和内存限制。修复一份公式草稿保存失败时，另一份已删除草稿可能重新出现的问题。
- **交易时段与历史数据**　修正港股正常交易日下午 3 点至 4 点的回放时钟和部分特殊交易日。国内期货与期权可在首次设置时单独选择，改进夜盘时段和通达信分钟线历史回补。中文界面下，更多周期和指标名称使用中文。
- **更新与工作区**　改进标签页、分窗和监控状态的恢复。若更新后有窗口未恢复，可在更新提示中重试。导入备份时，标签校验失败会保留原有界面偏好。更新前请保存编辑内容，退出应用期间本机提醒会暂停。
- **连接 AI**　桌面端未能响应 MCP 初始化请求时，连接会在约 5 秒后报告超时。请检查 Locus 是否已运行，以及「连接 AI」中的配置。

**Linux 预览版**　适用于 Ubuntu 24.04 x86_64 桌面。下载 [安装包](https://github.com/HZXJason/Locus/releases/download/v0.4.10/Locus_0.4.10_amd64.deb) 和 [校验文件](https://github.com/HZXJason/Locus/releases/download/v0.4.10/Locus_0.4.10_amd64.deb.sha256)，在下载目录运行 `sha256sum -c Locus_0.4.10_amd64.deb.sha256`，核对通过后运行 `sudo apt install ./Locus_0.4.10_amd64.deb`。更新需手动安装新包。保存凭据需要可用的 Secret Service（如 GNOME Keyring）。此版本暂不支持 MT5。

macOS 通用版支持 Apple 芯片和 Intel。Windows x64 请沿用现有安装格式（EXE 或 MSI）。Windows 安装包未加 Authenticode 签名，手动安装前请核对 SHA-256。应用内更新包有独立签名。

[下载与校验文件](https://github.com/HZXJason/Locus/releases/tag/v0.4.10) · [中文使用指南](https://github.com/HZXJason/Locus/blob/v0.4.10/README.zh-CN.md)

## English

### Smoother live charts, more accurate formula replay and better update recovery

- **Live quotes.** The last price moves smoothly on the chart. When quotes arrive in bursts, Locus skips stale frames. Indicators and alerts still use actual quotes. Fixed a case where an open candle could stop updating after a brief interruption.
- **Smart label placement.** In the settings for a custom indicator that draws labels, set “Smart label placement” to “On”. For example, a swing-high label can move clear of candles and the indicator’s lines, dots and other labels while keeping the same time and price. Choose “Follow formula” to restore the script’s setting.
- **Formulas and replay.** Improved conditional data requests, drawing loops and long-history replay for Pine formulas. For example, supported multi-timeframe calculations follow the replay cursor when switching from 5-minute to 15-minute bars. Data availability, per-frame drawing limits and memory budgets still apply. Deleting a draft now works even when another draft fails to save at the same time.
- **Trading hours and history.** Corrected the Hong Kong replay clock for the final hour of regular trading and some exceptional sessions. You can select China Futures & Options separately during setup. Improved night sessions and the loading of older minute bars from TongDaXin. More intervals and indicators have Chinese names in the Chinese interface.
- **Updates and workspaces.** Improved recovery of tabs, detached windows and monitors. If a window fails to reopen after an update, retry from the update prompt. When importing a backup, a failed tab check now leaves existing interface preferences intact. Save your work before updating. Local alerts pause while Locus is closed.
- **Connect AI.** If the desktop app does not respond to MCP initialization, the connection reports a timeout after about five seconds. Check that Locus is running and review the Connect AI settings.

**Linux preview.** For Ubuntu 24.04 x86_64 desktops, download the [installer](https://github.com/HZXJason/Locus/releases/download/v0.4.10/Locus_0.4.10_amd64.deb) and [checksum](https://github.com/HZXJason/Locus/releases/download/v0.4.10/Locus_0.4.10_amd64.deb.sha256). In the download directory, run `sha256sum -c Locus_0.4.10_amd64.deb.sha256`. If verification succeeds, run `sudo apt install ./Locus_0.4.10_amd64.deb`. Install updates manually. Saving credentials requires a Secret Service provider such as GNOME Keyring. MT5 is unavailable on Linux.

The universal macOS build supports Apple silicon and Intel. On Windows x64, keep your existing installer format (EXE or MSI). The Windows installers have no Authenticode signature. Check SHA-256 before installing manually. In-app update packages are signed separately.

[Downloads and checksums](https://github.com/HZXJason/Locus/releases/tag/v0.4.10) · [English guide](https://github.com/HZXJason/Locus/blob/v0.4.10/README.en.md)

# Locus v0.4.8

[English](https://github.com/HZXJason/Locus/releases/tag/v0.4.8#english)

## 中文

### 修复订单流切换、期货交易日和仓位绘图问题

- **订单流**　切换周期再打开足迹图时，优先加载当前视窗的价档，减少等待和重复读取。修复历史 K 线时间修正后足迹可能没有及时刷新的问题。首次打开或缺少成交记录时，仍需等待数据源回补。
- **国内期货**　改进通达信合约搜索、连续合约切换和夜盘交易日归属。例如，搜索 `AL0` 后选择「加权」可找到沪铝加权合约。选择「广期所价差」可查看近远月买卖报价，点击月份打开对应合约。可用合约和报价取决于数据源。
- **仓位绘图**　多头和空头仓位支持「仅鼠标悬停时显示文字」。修复回放到入场前切换标签显示时，已保存的止损调整可能丢失的问题。

**Linux 预览版**　适用于 Ubuntu 24.04 x86_64 桌面。下载 [安装包](https://github.com/HZXJason/Locus/releases/download/v0.4.8/Locus_0.4.8_amd64.deb) 和 [校验文件](https://github.com/HZXJason/Locus/releases/download/v0.4.8/Locus_0.4.8_amd64.deb.sha256)，在下载目录运行 `sha256sum -c Locus_0.4.8_amd64.deb.sha256`，核对通过后运行 `sudo apt install ./Locus_0.4.8_amd64.deb`。更新需手动安装新包。保存凭据需要可用的 Secret Service（如 GNOME Keyring）。此版本暂不支持 MT5。

macOS 通用版支持 Apple 芯片和 Intel。Windows x64 请沿用现有安装格式（EXE 或 MSI）。Windows 安装包未加 Authenticode 签名，手动安装前请核对 SHA-256。应用内更新包有独立签名。

[下载与校验文件](https://github.com/HZXJason/Locus/releases/tag/v0.4.8) · [中文使用指南](https://github.com/HZXJason/Locus/blob/v0.4.8/README.zh-CN.md)

## English

### Fixes for footprint charts, futures sessions and position drawings

- **Footprint charts.** Switching timeframes and reopening a chart now prioritizes visible price levels and reuses recent trades. Footprints also refresh when historical candle times are corrected. The first load and gaps in trade history may still require a download from your provider.
- **Chinese futures.** Improved TongDaXin contract search, continuous series selection and trading dates for night sessions. For example, search for `AL0` and choose Weighted to find the aluminum series. Choose GFEX spreads to view calendar spread bids and asks, then select a month to open that contract. Coverage depends on the feed.
- **Position drawings.** Long and short positions now offer Show labels only on hover. Changing label visibility while replaying bars before entry now preserves saved stop adjustments.

**Linux preview.** For Ubuntu 24.04 x86_64 desktops, download the [installer](https://github.com/HZXJason/Locus/releases/download/v0.4.8/Locus_0.4.8_amd64.deb) and [checksum](https://github.com/HZXJason/Locus/releases/download/v0.4.8/Locus_0.4.8_amd64.deb.sha256). In the download directory, run `sha256sum -c Locus_0.4.8_amd64.deb.sha256`. If verification succeeds, run `sudo apt install ./Locus_0.4.8_amd64.deb`. Install updates manually. Saving credentials requires a Secret Service provider such as GNOME Keyring. MT5 is unavailable on Linux.

The universal macOS build supports Apple silicon and Intel. On Windows x64, keep your existing installer format (EXE or MSI). The Windows installers have no Authenticode signature. Check SHA-256 before installing manually. In-app update packages are signed separately.

[Downloads and checksums](https://github.com/HZXJason/Locus/releases/tag/v0.4.8) · [English guide](https://github.com/HZXJason/Locus/blob/v0.4.8/README.en.md)

# Locus v0.4.7

[English](https://github.com/HZXJason/Locus/releases/tag/v0.4.7#english)

## 中文

### 更多行情来源、AI 连接与图表绘图升级

- **行情与搜索**　在数据源中配置通达信查看 A 股行情和资金流，或通过天勤查看国内商品期权链。搜索 BTC/USDT 时可按交易所和现货、合约类型筛选。行情深度、延迟、历史长度和期权覆盖取决于数据源与账户权限。
- **连接 AI**　在 MCP 设置中选择客户端，按需开放行情和分析工具，再按页面提示配置连接。例如让客户端读取当前标的的 K 线并比较不同周期。请只授权可信客户端，发给外部 AI 的数据由相应服务处理。
- **绘图**　再次点击已选中的工具组展开列表。普通斐波那契时区用两点确定跨度，从第一点按 0、1、2、3、5、8 等档位投射。趋势斐波那契时间用第三点指定起点。可单独调节档间背景、基线和标签，把背景不透明度设为 0 仍能看到线条。
- **图表与自选**　可自定义 K 线颜色和工作区外观，按时间定位图表，多图布局下使用紧凑图例。拖动主图指标手柄或手动排序的自选行，可预览新位置，按 Esc 取消。自选导入导出保留标的和分段。
- **分析工具**　新增 RSI 背离指标，改进公式运行、历史回放、仓位绘图、盘口展示及小时线历史数据处理。

**Linux 预览版**　适用于 Ubuntu 24.04 x86_64 桌面。下载 [安装包](https://github.com/HZXJason/Locus/releases/download/v0.4.7/Locus_0.4.7_amd64.deb) 和 [校验文件](https://github.com/HZXJason/Locus/releases/download/v0.4.7/Locus_0.4.7_amd64.deb.sha256)，在下载目录运行 `sha256sum -c Locus_0.4.7_amd64.deb.sha256`，核对通过后运行 `sudo apt install ./Locus_0.4.7_amd64.deb`。更新需手动安装新包。保存凭据需要可用的 Secret Service（如 GNOME Keyring）。此版本暂不支持 MT5。

macOS 通用版支持 Apple 芯片和 Intel。Windows x64 请沿用现有安装格式（EXE 或 MSI）。Windows 安装包未加 Authenticode 签名，手动安装前请核对 SHA-256。应用内更新包有独立签名。

[下载与校验文件](https://github.com/HZXJason/Locus/releases/tag/v0.4.7) · [中文使用指南](https://github.com/HZXJason/Locus/blob/v0.4.7/README.zh-CN.md)

## English

### More market data, AI connections and chart drawing controls

- **Market data and search.** Configure TongDaXin for mainland China quotes and fund flows, or TqSdk for Chinese commodity options chains. Search for BTC/USDT and filter by exchange and instrument type. Depth, latency, historical coverage and available options depend on your provider and account permissions.
- **Connect an AI client.** In MCP settings, choose a client, enable the market data and analysis tools you need, and follow the connection instructions. For example, ask your client to compare candles across timeframes. Authorize only trusted clients. External AI services process the data you share with them.
- **Drawings.** Click the active tool group again to see its tools. Fib Time Zone measures two points and projects intervals of 0, 1, 2, 3, 5, 8 and beyond from the first point. Trend-Based Fib Time uses a third point as its origin. Adjust bands, baselines and labels separately. Setting background opacity to zero keeps the lines visible.
- **Charts and watchlists.** Customize candle colors and workspace appearance, jump to a time and use compact legends in tiled charts. Drag a main chart indicator handle or a manually ordered watchlist row to preview its destination. Press Esc to cancel. Watchlist transfers preserve symbols and sections.
- **Analysis.** Try the RSI divergence indicator. This release also improves formula execution, replay, position drawings, order book display and hourly history handling.

**Linux preview.** For Ubuntu 24.04 x86_64 desktops, download the [installer](https://github.com/HZXJason/Locus/releases/download/v0.4.7/Locus_0.4.7_amd64.deb) and [checksum](https://github.com/HZXJason/Locus/releases/download/v0.4.7/Locus_0.4.7_amd64.deb.sha256). In the download directory, run `sha256sum -c Locus_0.4.7_amd64.deb.sha256`. If verification succeeds, run `sudo apt install ./Locus_0.4.7_amd64.deb`. Install updates manually. Saving credentials requires a Secret Service provider such as GNOME Keyring. MT5 is unavailable on Linux.

The universal macOS build supports Apple silicon and Intel. On Windows x64, keep your existing installer format (EXE or MSI). The Windows installers have no Authenticode signature. Check SHA-256 before installing manually. In-app update packages are signed separately.

[Downloads and checksums](https://github.com/HZXJason/Locus/releases/tag/v0.4.7) · [English guide](https://github.com/HZXJason/Locus/blob/v0.4.7/README.en.md)

# Locus v0.4.6

[English](https://github.com/HZXJason/Locus/releases/tag/v0.4.6#english)

## 中文

### Locus Hub 社区指标、图例排序与周期栏滚动

- **浏览和安装**　在「技术指标 → 社区」选择「仅同步一次」或「开启每 6 小时同步」。首发 11 个开源指标，无需登录。试试搜索 `hzxjason/atr-rails`，查看合成行情预览和公式源码，安装后添加到图表。[浏览全部指标](https://locuschart.com/hub/)
- **管理版本**　目录与下载内容会在本机校验。已安装的指标可以离线使用，更新不会自动替换图表中已有的版本。可对比版本或编辑副本。已撤销的版本在成功同步后停用，离线时无法立即收到撤销信息。
- **分享公式**　在自编公式编辑器的脚本菜单选择「分享至 Locus Hub」，检查并预览要公开的文件，导出投稿包后按 [GitHub 投稿指南](https://github.com/HZXJason/Locus-Hub/blob/main/CONTRIBUTING.zh-CN.md) 提交。导出只写入本机，应用内直接送审尚未开放。
- **整理图表**　拖动图例手柄调整同一窗格内的指标顺序。周期栏放不下全部选项时，用滚轮横向浏览，选中项自动进入可见区域。指标的线条显示与背景不透明度可以分别设置，例如隐藏边线并保留淡色区域。

**Linux 预览版**　适用于 Ubuntu 24.04 x86_64 桌面。下载 [安装包](https://github.com/HZXJason/Locus/releases/download/v0.4.6/Locus_0.4.6_amd64.deb) 和 [校验文件](https://github.com/HZXJason/Locus/releases/download/v0.4.6/Locus_0.4.6_amd64.deb.sha256)，在下载目录运行 `sha256sum -c Locus_0.4.6_amd64.deb.sha256`，核对通过后运行 `sudo apt install ./Locus_0.4.6_amd64.deb`。更新需手动安装新包。保存凭据需要可用的 Secret Service（如 GNOME Keyring）。此版本暂不支持 MT5。

macOS 通用版支持 Apple 芯片和 Intel。Windows x64 请沿用现有安装格式（EXE 或 MSI）。Windows 安装包未加 Authenticode 签名，手动安装前请核对 SHA-256。应用内更新包有独立签名。

[下载与校验文件](https://github.com/HZXJason/Locus/releases/tag/v0.4.6) · [中文使用指南](https://github.com/HZXJason/Locus/blob/v0.4.6/README.zh-CN.md)

## English

### Locus Hub community indicators, legend sorting and timeframe scrolling

- **Browse and install.** Open Indicators → Community and choose Sync once or Sync every 6 hours. Explore 11 open-source indicators without signing in. Search for `hzxjason/atr-rails`, inspect the synthetic chart and source, then install it and add it to a chart. [Browse all indicators](https://locuschart.com/en/hub/)
- **Manage versions.** Locus verifies the signed catalog and downloaded files locally. Installed indicators work offline. Updates preserve versions already in use on charts. Compare versions or edit a copy. A successful sync disables revoked versions. Offline devices learn of revocations when they next sync.
- **Share formulas.** Choose Share to Locus Hub in the formula editor’s script menu, check and preview the files, then export a package and follow the [GitHub contribution guide](https://github.com/HZXJason/Locus-Hub/blob/main/CONTRIBUTING.md). Exporting keeps the files on your device. Direct in-app submission is not available yet.
- **Organize charts.** Drag legend handles to reorder indicators within a pane. Scroll the timeframe bar with the wheel when it overflows. The selected interval stays in view. Adjust line visibility independently of background opacity to keep a shaded area without its outline.

**Linux preview.** For Ubuntu 24.04 x86_64 desktops, download the [installer](https://github.com/HZXJason/Locus/releases/download/v0.4.6/Locus_0.4.6_amd64.deb) and [checksum](https://github.com/HZXJason/Locus/releases/download/v0.4.6/Locus_0.4.6_amd64.deb.sha256). In the download directory, run `sha256sum -c Locus_0.4.6_amd64.deb.sha256`. If verification succeeds, run `sudo apt install ./Locus_0.4.6_amd64.deb`. Install updates manually. Saving credentials requires a Secret Service provider such as GNOME Keyring. MT5 is unavailable on Linux.

The universal macOS build supports Apple silicon and Intel. On Windows x64, keep your existing installer format (EXE or MSI). The Windows installers have no Authenticode signature. Check SHA-256 before installing manually. In-app update packages are signed separately.

[Downloads and checksums](https://github.com/HZXJason/Locus/releases/tag/v0.4.6) · [English guide](https://github.com/HZXJason/Locus/blob/v0.4.6/README.en.md)

# Locus v0.4.5

[English](#english)

## 中文

### 股票筛选、快捷预警与指标样式

- **筛选股票**　在自选里按行情快照或日线技术条件筛选，例如找出收盘价高于 20 日均线的股票。连接长桥或富途 OpenD 后，还可以用券商选股，结果取决于市场权限和接口限频。
- **快捷预警**　在图表选取目标价，单独设置上限或下限，也可以同时设置两条提醒。按住 Shift 在图上拖动可临时测量涨跌幅。交易计划支持选用不同周期的条件。
- **指标样式**　在指标设置中将布林带背景不透明度调到 0%，仅保留轨道线。自编指标的线条与填充可分开控制。另修正缠论笔的延伸判定。
- **Pine 库**　在自编公式编辑器的脚本菜单中打开「Pine 库」，查看内置版本或安装本地源码。保存指标会保留引用的本地依赖。仅支持部分 Pine 语法和库，不会自动联网下载。
- **后台监控**　有活跃计划或提醒时可设置关闭主窗口后继续监控。Windows 可在接通电源时请求防止自动休眠。唤醒后可尝试恢复原 MT5 账户的行情连接。退出应用或电脑休眠期间无法监控。

**Linux 预览版**　适用于 Ubuntu 24.04 x86_64 桌面。下载 [安装包](https://github.com/HZXJason/Locus/releases/download/v0.4.5/Locus_0.4.5_amd64.deb) 和 [校验文件](https://github.com/HZXJason/Locus/releases/download/v0.4.5/Locus_0.4.5_amd64.deb.sha256)，在下载目录运行 `sha256sum -c Locus_0.4.5_amd64.deb.sha256`，核对通过后运行 `sudo apt install ./Locus_0.4.5_amd64.deb`。更新需手动安装新包。保存凭据需要可用的 Secret Service（如 GNOME Keyring）。此版本暂不支持 MT5。

macOS 通用版支持 Apple 芯片和 Intel。Windows x64 请沿用现有安装格式（EXE 或 MSI）。Windows 安装包未加 Authenticode 签名，手动安装前请核对 SHA-256。应用内更新包有独立签名。

[下载与校验文件](https://github.com/HZXJason/Locus/releases/tag/v0.4.5) · [中文使用指南](https://github.com/HZXJason/Locus/blob/v0.4.5/README.zh-CN.md)

## English

### Stock screening, quick alerts and indicator styling

- **Screen stocks.** Filter a watchlist using quote snapshots or daily technicals. For example, look for stocks closing above their 20-day moving average. Connect Longbridge or Futu OpenD to use broker screens, subject to market permissions and rate limits.
- **Quick alerts.** Pick a chart price and set an upper alert, a lower alert or both. Hold Shift and drag to measure a move. Trade plans can use conditions from different timeframes.
- **Indicator styling.** Set Bollinger fill opacity to 0% to keep only the lines. Adjust custom indicator strokes independently of fills. This release also corrects Chan pen extensions.
- **Pine libraries.** Open Pine libraries from the formula editor’s script menu to inspect built-in versions or install local source. Saved indicators retain their local dependencies. Only a subset of Pine syntax and libraries is supported. No code is downloaded automatically.
- **Background monitoring.** Keep active plans and alerts running when the main window closes. On Windows, request that the PC stay awake on AC power. Locus can try to reconnect to the same MT5 account after wake. Monitoring stops during sleep or when you quit.

**Linux preview.** For Ubuntu 24.04 x86_64 desktops, download the [installer](https://github.com/HZXJason/Locus/releases/download/v0.4.5/Locus_0.4.5_amd64.deb) and [checksum](https://github.com/HZXJason/Locus/releases/download/v0.4.5/Locus_0.4.5_amd64.deb.sha256). In the download directory, run `sha256sum -c Locus_0.4.5_amd64.deb.sha256`. If verification succeeds, run `sudo apt install ./Locus_0.4.5_amd64.deb`. Install updates manually. Saving credentials requires a Secret Service provider such as GNOME Keyring. MT5 is unavailable on Linux.

The universal macOS build supports Apple silicon and Intel. On Windows x64, keep your existing installer format (EXE or MSI). The Windows installers have no Authenticode signature. Check SHA-256 before installing manually. In-app update packages are signed separately.

[Downloads and checksums](https://github.com/HZXJason/Locus/releases/tag/v0.4.5) · [English guide](https://github.com/HZXJason/Locus/blob/v0.4.5/README.en.md)

# Locus v0.4.4

[English](#english)

## 中文

### MT5 快速报价、Pine 指标与凭据保护

- **连接 MT5**　在 Mac 或 Windows 上启动 MT5 并登录，在 Locus 的行情连接中选择 MT5，连接当前账户并刷新品种。搜索时选「MT5」查看市场报价里的可见品种。Locus 只读取行情，重启后尝试恢复同一账户。
- **报价刷新**　图表和交易计划约每 80 毫秒读取一次本机报价，仅在自选中可见的品种约每 240 毫秒读取一次。价格线可以先于新 K 线更新。快照可能跳过中间变化，逐笔成交与盘口取决于经纪商和品种权限。
- **Pine 指标**　在「技术指标 → 自定义 → 新建自编公式」粘贴带版本声明的 Pine v5 或 v6 指标，例如双均线。可预览、查看译文并保留原文。支持部分语法，跨周期计算请核对数据范围和交易时段。
- **本地凭据**　行情 API 密钥和推送配置在本机加密保存，密钥由系统凭据库保管。请保持系统凭据库可用。另改进了指标回放、跨周期加载及 Windows 字体显示。

**Linux 预览版**　适用于 Ubuntu 24.04 x86_64 桌面。下载 [安装包](https://github.com/HZXJason/Locus/releases/download/v0.4.4/Locus_0.4.4_amd64.deb) 和 [校验文件](https://github.com/HZXJason/Locus/releases/download/v0.4.4/Locus_0.4.4_amd64.deb.sha256)，在下载目录运行 `sha256sum -c Locus_0.4.4_amd64.deb.sha256`，核对通过后运行 `sudo apt install ./Locus_0.4.4_amd64.deb`。更新需手动安装新包。保存凭据需要可用的 Secret Service（如 GNOME Keyring）。此版本暂不支持 MT5。

macOS 通用版支持 Apple 芯片和 Intel。Windows x64 请沿用现有安装格式（EXE 或 MSI）。Windows 安装包未加 Authenticode 签名，手动安装前请核对 SHA-256。应用内更新包有独立签名。

[下载与校验文件](https://github.com/HZXJason/Locus/releases/tag/v0.4.4) · [中文使用指南](https://github.com/HZXJason/Locus/blob/v0.4.4/README.zh-CN.md)

## English

### MT5 quotes, Pine indicators and credential protection

- **Connect MT5.** Sign in to MT5 on Mac or Windows, select MT5 in Market connections, connect the current account and refresh symbols. Filter search by MT5 to see visible Market Watch instruments. Locus reads market data only and tries to reconnect to the same account on restart.
- **Quote updates.** Charts and trade plans sample local MT5 quotes about every 80 ms. Watchlist-only rows use 240 ms. The price line can move before the next candle arrives. Snapshots may skip intermediate changes. Trade prints and depth depend on broker and instrument permissions.
- **Pine indicators.** Paste a supported Pine v5 or v6 indicator, such as a moving average crossover, into the custom formula editor. Include the version directive. Preview the result and inspect the translation while keeping the original. Check history coverage and sessions when comparing timeframes.
- **Local credentials.** Feed API keys and notification settings are encrypted locally with a key held in the system credential store. Keep that store available. This release also improves indicator replay, cross-timeframe loading and Windows typography.

**Linux preview.** For Ubuntu 24.04 x86_64 desktops, download the [installer](https://github.com/HZXJason/Locus/releases/download/v0.4.4/Locus_0.4.4_amd64.deb) and [checksum](https://github.com/HZXJason/Locus/releases/download/v0.4.4/Locus_0.4.4_amd64.deb.sha256). In the download directory, run `sha256sum -c Locus_0.4.4_amd64.deb.sha256`. If verification succeeds, run `sudo apt install ./Locus_0.4.4_amd64.deb`. Install updates manually. Saving credentials requires a Secret Service provider such as GNOME Keyring. MT5 is unavailable on Linux.

The universal macOS build supports Apple silicon and Intel. On Windows x64, keep your existing installer format (EXE or MSI). The Windows installers have no Authenticode signature. Check SHA-256 before installing manually. In-app update packages are signed separately.

[Downloads and checksums](https://github.com/HZXJason/Locus/releases/tag/v0.4.4) · [English guide](https://github.com/HZXJason/Locus/blob/v0.4.4/README.en.md)

---

# Locus v0.4.3

[English](#english-1)

## 中文

### 多屏行情、指标加载与交易计划

- **多屏加载**　同时打开多个周期时，部分周期可以共用同一次行情请求。临时超时或内存紧张时，图表会自动重试。添加指标遇到内存不足时，已加载的 MACD 等指标可以继续更新。
- **隐藏成交量**　在多屏布局里打开 **K 线设置 → 隐藏所有分屏的主图成交量**。新分屏会沿用当前图表的设置。独立添加的成交量副图保持原样。
- **A 股周线和月线**　使用新浪行情查看沪深个股时，图表会用日线补齐较早的历史。拼接前先核对重叠区间，复权图表按交易日调整价格后再合成周线和月线。
- **交易计划**　高级模式下，比较对象和目标的选项列表会留在窗口内。公式名较长时依然能看到输出名，悬停可查看全名。按 Esc 可以收起列表并继续编辑。

启动时，Locus 根据内存和处理器核心数设置计算上限。在配备 8 至 31 GiB 内存的 64 位电脑上，行情数据共享额度为 1 GiB，其中图表临时计算最多使用 512 MiB。内存按需使用。

macOS 通用版支持 Apple 芯片和 Intel。Windows x64 请沿用现有安装格式（EXE 或 MSI）。Windows 安装包未加 Authenticode 签名，手动安装前请核对 SHA-256。应用内更新包有独立签名。

[下载与校验文件](https://github.com/HZXJason/Locus/releases/tag/v0.4.3) · [中文使用指南](https://github.com/HZXJason/Locus/blob/v0.4.3/README.zh-CN.md)

## English

### Multi-chart data, indicator loading and trade plans

- **Multiple charts.** Charts on different timeframes can share identical data requests. Locus retries temporary timeouts and waits for memory when several charts load together. If adding a study runs into memory pressure, existing indicators such as MACD can keep updating.
- **Volume controls.** In a split layout, choose **Candlestick settings → Hide main chart volume in all panes**. New panes inherit the active chart’s setting. Separate volume indicators stay visible.
- **Weekly and monthly A-share history.** For supported Shanghai and Shenzhen stocks on the Sina feed, Locus checks overlapping candles before extending the chart with older daily data. For adjusted charts, it adjusts each trading day before grouping the candles.
- **Trade plans.** In the advanced editor, the comparison and target lists stay inside the dialog. Long formula names leave room for the output name. Hover for the full label or press Esc to close the list and keep editing.

Locus sets calculation limits at startup based on RAM and CPU cores. On a 64-bit computer with 8 to 31 GiB of RAM, charts can use up to 512 MiB for temporary calculations within a shared 1 GiB market data budget. Memory is allocated as needed.

The universal macOS build supports Apple silicon and Intel. On Windows x64, keep your existing installer format (EXE or MSI). The Windows installers have no Authenticode signature. Check SHA-256 before installing manually. In-app update packages are signed separately.

[Downloads and checksums](https://github.com/HZXJason/Locus/releases/tag/v0.4.3) · [English guide](https://github.com/HZXJason/Locus/blob/v0.4.3/README.en.md)

---

# Locus v0.4.2

[English](#english-1)

## 中文

### 平滑缩放与 Mac 高刷新率

滚动鼠标滚轮时，K 线会在约 150 毫秒内平滑放大或缩小。连续滚动可以接着缩放，反向滚动会立即改变方向。

- **看最新行情**　直接滚动，图表右端保持固定，方便对照最新几根 K 线。
- **看历史细节**　把光标移到目标 K 线上，按住 Windows 的 **Ctrl** 或 Mac 的 **⌘** 再滚动，缩放时就能盯住同一个时间点。
- **减少动态效果**　开启系统的“减少动态效果”后，滚轮缩放会直接到位。

**自选分组过多时**，按住任一分组标签或标签间的空隙，左右拖动整行即可查看被遮住的分组。松手后再点选，拖动不会切换分组或改变排序。

支持高刷新率的 Mac 默认启用高刷，主窗口和分离窗口都生效，无需设置。Windows 继续由 WebView2 调度图表刷新。实际帧率取决于屏幕、系统电源策略和图表负载。

在一台配备 120 Hz 内屏的 M1 Pro Mac 上，用 5,000 根 K 线、12 个指标和 50 次模拟滚轮输入进行对照测试。5 秒内图表重绘次数从 300 次提高到 600 次。该结果仅统计这台 Mac 的图表重绘，Windows 高刷屏尚未实测。

macOS 通用版支持 Apple 芯片和 Intel。Windows x64 请沿用现有安装格式（EXE 或 MSI）。Windows 安装包未加 Authenticode 签名，手动安装前请核对 SHA-256。应用内更新包有独立签名。

[下载与校验文件](https://github.com/HZXJason/Locus/releases/tag/v0.4.2) · [中文使用指南](https://github.com/HZXJason/Locus/blob/v0.4.2/README.zh-CN.md)

## English

### Smoother chart zoom and higher refresh rates on Mac

Each scroll of the mouse wheel zooms the chart over about 150 milliseconds. Keep scrolling to zoom further, or reverse the wheel to change direction immediately.

- **Follow the latest bars.** Scroll normally to keep the right edge in place.
- **Inspect a past move.** Point at a candle and hold **Ctrl** on Windows or **⌘** on Mac while scrolling to keep that time under the pointer.
- **Skip the transition.** Enable reduced motion in your system settings for instant wheel zoom.

**More watchlist groups than space?** Hold and drag any group tab or the gap between tabs to slide the row left or right. Release, then click the group you want. Dragging keeps your selection and sort order intact.

On supported Macs, the main window and detached charts use higher refresh rates automatically. Windows continues to use WebView2 for frame scheduling. Actual frame rates depend on the display, system power settings and chart workload.

On an M1 Pro Mac with a 120 Hz built-in display, a five-second test with 5,000 bars, 12 indicators and 50 simulated wheel events counted 600 chart redraws, up from 300 with the default WebKit settings. This measurement covers chart redraws on that Mac. We have not measured frame rates on a high-refresh Windows display.

The universal macOS build supports Apple silicon and Intel. On Windows x64, keep your existing installer format (EXE or MSI). The Windows installers have no Authenticode signature. Check SHA-256 before installing manually. In-app update packages are signed separately.

[Downloads and checksums](https://github.com/HZXJason/Locus/releases/tag/v0.4.2) · [English guide](https://github.com/HZXJason/Locus/blob/v0.4.2/README.en.md)

---

# Locus v0.4.1

[English](#english-2)

## 中文

应用内更新与自定义代理分流

### 盘中下载，收盘后再重启

在 **设置 → 软件更新** 中点击 **下载更新**。下载时可以继续看盘，关闭更新面板也能看到进度。Locus 验证更新包后会提示 **重启更新**，由你决定何时安装。重启前会保存工作区，重新打开后恢复标签页和图表布局。

- 已有用户可以手动开启 **在后台下载更新**。新安装默认开启。自动下载只在系统确认网络不计费时进行。
- 有交易计划正在监控时，重启前会提醒你确认。重启期间本地监控会暂停，可能错过价格提醒。若不方便中断，可以稍后再更新。
- 安装 0.4.1 后即可使用这套流程。升级到本版时，旧客户端仍显示原有的更新界面。

### 让 A 股直连，美股和加密行情走代理

打开 **行情连接 → 接口与代理**，填写 HTTP、HTTPS 或 SOCKS5 节点的域名或 IP、端口和可选登录信息。SOCKS5 默认由节点解析目标域名（SOCKS5h）。用 **测试连接** 分别查看更新服务和 Yahoo 实时连接的结果。

点 **A 股直连** 并保存，新浪 A 股、Tushare 和 BaoStock 会一起改为直连。新浪期货有单独的开关。原有代理默认沿用 **全部代理**，切换到 **自定义分流** 后还可以这样设置。

| 想怎么连接 | 在哪里设置 |
| --- | --- |
| 用代理获取 Yahoo 历史行情，直连 Finnhub 实时报价 | 在「海外行情」将 Yahoo 财经设为代理、Finnhub 设为直连。智能选源按实际使用的源分流。 |
| OKX 现货和永续使用不同线路 | 在「加密行情」分别设置。每个市场的历史、实时、订单流和盘口深度共用对应线路。 |
| 飞书直连、Telegram 走代理，更新单独选择 | 在「通知推送」按通道类型设置，在「更新与其他」选择更新检查与下载的线路。 |

本机回环接口始终直连，天勤和长桥行情 SDK 使用各自的连接。测试连接始终使用当前填写的代理节点。更改 Rithmic 线路后需要重新连接。

### 下载与安装

[macOS 通用版、Windows x64 EXE 和 MSI](https://github.com/HZXJason/Locus/releases/tag/v0.4.1) · [中文使用说明](https://github.com/HZXJason/Locus/blob/v0.4.1/README.md)

macOS 通用版支持 Apple 芯片和 Intel。Windows 用户请沿用现有的安装格式。Windows 安装包未签署 Authenticode，手动安装前请核对 SHA-256。应用内更新包另有签名。

## English

In-app updates and custom proxy routing

### Download during the session and restart when you're ready

Open **Settings → Software Updates** and select **Download update**. Keep watching your charts while the download runs. You can close the panel and still follow progress. Once Locus verifies the package, choose **Restart to update** when it suits you. Locus saves your workspace before restarting and restores your tabs and layouts afterward.

- Existing users can enable **Download in the background**. New installations enable it by default. Automatic downloads run only when the system confirms an unmetered connection.
- If Locus is monitoring trade plans, it asks for confirmation before restarting. Local monitoring pauses during the restart and you may miss alerts. You can defer the update.
- The new workflow becomes available after installing 0.4.1. Older versions still show their existing interface for this upgrade.

### Connect directly to A-shares and proxy US and crypto feeds

In **Market Connections → APIs & proxy**, enter your HTTP, HTTPS or SOCKS5 server, port and optional credentials. SOCKS5 uses remote DNS (SOCKS5h) by default. **Test connection** reports separate results for the update service and Yahoo WebSocket.

Select **Direct A-shares** and save to route Sina A-shares, Tushare and BaoStock directly. Sina futures has a separate rule. Existing proxy configurations keep **Proxy all** until you select **Custom**.

| Example | Setup |
| --- | --- |
| Proxy Yahoo history and connect directly to Finnhub | Under Global, set Yahoo Finance to Proxy and Finnhub to Direct. Smart routing follows the provider serving each request. |
| Use different routes for OKX spot and perpetuals | Configure each market under Crypto. History, live data, order flow and depth use that market's route. |
| Connect directly to Feishu, proxy Telegram and choose a separate route for updates | Set each service under Push and choose the App updates route under Updates & more. |

Loopback APIs stay direct. TqSdk and the Longbridge market data SDK manage their own connections. Test connection always uses the entered proxy. Reconnect Rithmic after changing its route.

### Downloads

[Universal macOS, Windows x64 EXE and MSI](https://github.com/HZXJason/Locus/releases/tag/v0.4.1) · [English guide](https://github.com/HZXJason/Locus/blob/v0.4.1/README.en.md)

The universal macOS build supports Apple silicon and Intel. On Windows, keep your existing installer format. Windows installers do not carry Authenticode signatures. Check SHA-256 before a manual installation. In-app update packages are signed separately.

---

# Locus v0.4.0

[English](#english-3)

## 中文

订单流、行情连接与 387 个内置公式

### 这根 K 线里，成交集中在哪个价位？

在 **设置 → 行情连接** 启用可用的 Binance 现货行情，打开 `BTCUSDT` 1 分钟图。在 **K 线设置** 中打开 **足迹图** 和 **成交量气泡**，先用自动价档和 Top 20，再放大一根 K 线查看细节。

| 想看什么 | 怎么看 |
| --- | --- |
| 哪个价位成交最多 | 足迹图的橙框标出成交量最大的价档（POC）。在 **订单流设置** 里切换卖量与买量、净量 Δ 或总成交量，悬停查看明细。 |
| 有没有单笔达到 5 BTC 的成交 | 把 **数据粒度** 改成 **原始逐笔**，按 **成交数量** 筛选，最小成交量填 `5`，显示范围选 **全部达标**。同价聚合的 5 BTC 可能来自多笔小额成交。 |
| 哪些价位挂单密集，挂单量如何变化 | 打开 **深度梯 DOM** 查看当前挂单，用 **流动性热力图** 追踪挂单量的变化。热力图只记录开启期间观察到的盘口，最多在本机保留 24 小时。挂单减少也可能是撤单。 |
| 一段走势中，成交最密集的区域有没有移动 | 在 **技术指标** 搜索 `VRVP`，平移图表观察可视范围的成交量分布。换成 `SVP` 可按交易日比较。也可以用画线工具框选固定区间，或从突破那一根开始锚定。 |

成交量分布按 K 线估算各价档的量。足迹和气泡使用行情源提供的成交记录，天勤使用快照增量估算。橙色短线提示数据不完整，缺口不能按零成交解读。回放时只展示已经走过的区间。

### 查清图上这笔报价来自哪里

点图表左上角的来源标签，进入 **当前标的**，分别查看图表来源和最新报价。点 **重新核对报价** 看上游时间。更换主源前，可以先查看受影响的提醒和交易计划，包括盘中触发、收盘确认和复权要求。

- **长桥与富途**　在 **设置 → 行情连接 → 添加连接** 中授权长桥，或连接本机富途 OpenD。可以分别给美股和沪深选择主源。比如用长桥看原有的 MSFT 自选，画线和计划仍跟随原代码。看盘外行情时，在长桥美股分钟图选 **ETH**，日线仍保留常规盘收盘价。获港股权限后可搜索 `00700`。
- **国内期货**　安装包内置天勤 TqSdk，用快期账号登录即可，无需另装 Python。登录时默认勾选保存到系统凭据库，临时使用可取消勾选。足迹按相邻快照的成交量差估算，一次增量可能包含多笔成交。
- **IBKR、MT5 和 Rithmic**　盈透需运行 TWS 或 IB Gateway。MT5 需在 MetaEditor 编译并挂载 LocusQuotes 2.00，再与 Locus 配对。Rithmic 仅接入 **Test** 环境，合约到期换月后需重新选择。

券商连接默认关闭，仅用于查看行情。报价、逐笔和盘口可能分别需要授权。长桥美股与 IBKR 的涨跌方向不能确定成交主动方。Locus 不会代你下单。

### 从内置指标开始研究自己的规则

**技术指标 → 内置** 新增 383 个从 Pine 移植的指标和 4 个缠论指标。可以搜 `ICT`、`Squeeze` 或「中枢」。点 **源码** 复制一份修改，原指标会保留。点 **研究** 则可挑选适合的输出，做分屏选股或本地回测。

例如，在连续交易的 1 分钟图上比较收盘价与最近三根完整 5 分钟 K 线的均价。在 **技术指标 → 自定义 → 新建自编公式** 中试试这段公式。

```text
基准: REQUEST("", "5", MA(C, 3));
上穿: CROSS(C, 基准), NODRAW;
下穿: CROSSDOWN(C, 基准), NODRAW;
```

用「上穿」和「下穿」作为回测的买入和卖出信号。五分钟柱收完才更新均线。研究时可选用本机实际收到收盘确认的时间，核对延迟对信号的影响。历史下载无法补出过去的实收时间。

编辑器支持右侧分屏和浮窗预览，每个公式最多 256 个输入参数。已有 Pine 脚本需先改写为 Locus 语法。

**核对模拟成交**　在 **组合与参数** 中，可为支持的股票设置交收、拆股和分红假设。对 Binance 现货，选择 **成交依据 → 逐笔成交**，用已结束的 UTC 日期下载并校验成交日包，比较同一个信号分几笔成交。所有标的合计最多 31 个日包，按整数基础币数量模拟撮合。

**自选列表** 支持拖动排序、单行显示和名称在前，导入时会列出未识别的标的或来源。

### 安装与升级

[下载 Locus v0.4.0](https://github.com/HZXJason/Locus/releases/tag/v0.4.0) 或在设置里检查更新。macOS 通用版支持 Apple 芯片和 Intel。Windows x64 提供 EXE 和 MSI，安装程序未使用 Authenticode 签名。两个平台的应用内更新包均有独立签名。手动下载可用同名 `.sha256` 文件核对。

[订单流](https://github.com/HZXJason/Locus/blob/v0.4.0/docs/crypto-orderflow.md) · [券商设置](https://github.com/HZXJason/Locus/blob/v0.4.0/docs/BROKER_QUOTES.md) · [函数速查](https://github.com/HZXJason/Locus/blob/v0.4.0/docs/formula-reference.md) · [策略回测](https://github.com/HZXJason/Locus/blob/v0.4.0/docs/formula-backtest.md)

---

## English

Order flow, market connections and 387 built-in formulas

### Where did volume trade inside a candle?

Enable the Binance spot feed in **Settings → Market Connections** where available. Open a one-minute `BTCUSDT` chart. In **Candlestick settings**, turn on **Footprint** and **Volume bubbles**. Start with automatic row sizing and Top 20, then zoom in on one candle.

| Question | What to try |
| --- | --- |
| Which price traded the most volume? | The orange outline marks the highest-volume row, or point of control (POC). In **Order flow settings**, switch between Bid × Ask, Delta and Volume. Hover for details. |
| Did any single fill reach 5 BTC? | Set **Stream** to **Individual fills**, size by **Quantity**, set **Min quantity** to `5` and choose **All matches**. A 5 BTC price aggregate can contain several smaller trades. |
| Where is liquidity building or disappearing? | Use the **DOM ladder** for current resting orders and the **Liquidity heatmap** for changes over time. The heatmap samples depth while enabled and keeps up to 24 hours of observations locally. A decrease can also reflect cancellations. |
| How did the busiest price area move? | Search **Indicators** for `VRVP` and pan to compare visible ranges. Use `SVP` to compare trading days, draw a fixed range around a move, or anchor a profile at the breakout candle. |

Profiles estimate volume by price from bars. Footprints and bubbles use trade records where available. TqSdk estimates volume changes from snapshots. Orange marks flag incomplete coverage. Treat gaps as missing data. Replay reveals only the interval played so far.

### Check the source and time of a quote

Click the source badge on the chart to open **Current symbol**. Compare the chart feed with the latest quote and click **Check quote** to see the provider timestamp. Before switching feeds, review the alerts and trade plans that depend on the current feed, including live triggers, close confirmation and price adjustments.

- **Longbridge and Futu** — Open **Settings → Market Connections → Add connection**. Authorize Longbridge or connect to a local Futu OpenD instance. Choose separate providers for US and mainland Chinese equities. For example, use Longbridge for MSFT in your existing watchlist and keep your drawings and plans. Choose **ETH** on an intraday US chart to include extended hours. Daily bars keep the regular-session close. With Hong Kong data access, search for `00700`.
- **Chinese futures** — The installer includes TqSdk. Sign in with your Shinny account. No separate Python installation is needed. Saving the login in the system credential store is selected by default. Clear it for a one-time session. A single volume change between snapshots can include multiple fills.
- **IBKR, MT5 and Rithmic** — Run TWS or IB Gateway for IBKR. For MT5, compile LocusQuotes 2.00 in MetaEditor, attach it to a chart and pair it with Locus. Only **Rithmic Test** is available. Select the next expiry when rolling contracts.

Broker connections are opt-in and read-only. Quotes, trades and depth can require separate permissions. Price direction on Longbridge US and IBKR feeds cannot identify the aggressor. Locus never places orders.

### Turn a built-in study into a rule you can test

Open **Indicators → Built-in** to browse 383 studies adapted from Pine and four Chanlun studies. Search for `ICT`, `Squeeze` or `Chanlun`. Choose **Source** to edit a copy while keeping the original. Choose **Research** to select suitable outputs for a screen or local backtest.

On a one-minute chart in a continuous market, compare the close with the average of the last three completed five-minute bars. Try this in **Indicators → Custom → New Formula**.

```text
Baseline: REQUEST("", "5", MA(C, 3));
Enter: CROSS(C, Baseline), NODRAW;
Leave: CROSSDOWN(C, Baseline), NODRAW;
```

Choose Enter and Leave as the buy and sell signals in a backtest. The average updates only after a five-minute bar closes. To see how delays affect the results, use the times your computer actually received bar confirmations. Historical downloads cannot reconstruct past receipt times.

Preview edits in a side pane or floating window. Each formula supports up to 256 inputs. Translate existing Pine scripts into Locus syntax before running them.

**Check simulated fills.** In **Portfolio & grid**, configure settlement, splits and dividends for supported equities. For Binance spot, select individual trades as the fill source and choose completed UTC dates. Locus downloads and verifies the daily archives so you can inspect partial fills. The model uses whole units of the base asset and a maximum of 31 daily archives across all symbols.

**Watchlists** now support drag reordering, single-row and name-first layouts, and a list of unrecognized symbols or venues during import.

### Installation and updates

[Download Locus v0.4.0](https://github.com/HZXJason/Locus/releases/tag/v0.4.0) or check for updates in Settings. The universal macOS app supports Apple silicon and Intel. Windows x64 installers are available as EXE and MSI files without Authenticode signatures. Both platforms have separately signed in-app updates. For manual downloads, check the matching `.sha256` file.

[Order flow guide](https://github.com/HZXJason/Locus/blob/v0.4.0/docs/crypto-orderflow.md#crypto-footprints-and-volume-bubbles) · [Pine migration](https://github.com/HZXJason/Locus/blob/v0.4.0/docs/CUSTOM_FORMULA_AI_GUIDE.md)

---

# Locus v0.3.1

[English](#english-4)

## 中文

### 自选与图表

- 拖动自选列表左边缘调整宽度。Locus 会记住上次的宽度，双击边缘可恢复默认值。
- 点击股票旁的旗标，在七种颜色中直接选色或清除标记。给同一组股票标上相同颜色，就可以按颜色筛选。
- 价格轴更窄，移除了悬浮加号。在价格轴上右键，选择 **添加价格警报**，即可带入所点的价位。
- K 线形态菜单新增分组、图标和说明。点星号收藏常用形态。保留原有六种形态和计算方式，包括蜡烛图、空心蜡烛、平均 K 线、线形图、面积图和高低价。

### 技术指标与江恩工具

**技术指标** 左栏分为 **收藏、内置、自定义**。搜索指标或公式，点名称旁的星号即可收藏。要自己写公式，打开 **技术指标 → 自定义 → 新建自编公式**。

新画的江恩方形可以分别设置分级、扇线和弧线。比如只想突出 1×1 扇线，可以单独调粗这条线，隐藏其余扇线。江恩箱的价格分级和时间分级也能分开调。已有图形保留原来的比例和联动方式，包括超出 0 到 1 范围的自定义比例。

### 交易计划的两种编辑方式

- **快速 · 固定价位** 适合直接填价格，例如「上穿 100」。
- **高级 · 指标、画线与组合** 可以写「上穿 20 周期均线」，也能比较画线或组合多个条件。

两种方式编辑同一套规则。切换时保留原条件，实时触发或收盘确认仍由计划单独控制。已有条件无法用单个固定价位表示时，界面会说明原因并保留高级编辑。删除前一个止盈目标后，后续目标也会保留各自的编号。

### 回放中切换周期

从 5 分钟切到 1 小时再切回来，回放会保留当前时点和模拟交易记录。尚未走完的 1 小时 K 线只显示已回放的部分，多图同步时也按同一时点显示。

### 下载与更新

[下载 Locus v0.3.1](https://github.com/HZXJason/Locus/releases/tag/v0.3.1) 或使用应用内更新。macOS 通用版支持 Apple 芯片和 Intel，应用已通过 Apple 公证。Windows x64 提供 EXE 和 MSI，安装程序未使用 Authenticode 签名。两个平台的应用内更新包均有独立签名，手动下载可用同名 `.sha256` 文件校验。

---

## English

### Watchlists and charts

- Drag the left edge of the watchlist to resize it. Locus remembers the width. Double-click the edge to reset it.
- Click the flag beside a symbol to pick one of seven colors or clear the flag. Assign the same color to related symbols and filter the list by that color.
- The price scale takes up less space. The floating plus button is gone. Right-click the scale and choose **Add price alert** to start at the price you clicked.
- The chart style menu groups the original six styles with icons and descriptions. Star the ones you use most. Candles, Hollow candles, Heikin Ashi, Line, Area and High-low keep their existing calculations.

### Indicators and Gann drawings

The **Indicators** sidebar has three tabs, **Favorites**, **Built-in** and **Custom**. Search for an indicator or formula and click the star beside its name. To write a formula, open **Indicators → Custom → New Formula**.

New Gann squares have separate controls for levels, fans and arcs. For example, make the 1×1 fan line thicker and hide the other fan lines. Gann boxes have separate price and time levels. Existing drawings keep their linked settings and custom ratios, including values outside the 0 to 1 range.

### Two ways to edit a trade plan

- Use **Quick · Fixed price** for a condition such as “crosses above 100.”
- Use **Advanced · Indicators & drawings** for “crosses above the 20-period moving average,” comparisons with a drawing or a combination of conditions.

Both editors work on the same rules. Switching editors preserves the conditions and leaves the choice of live or bar-close confirmation unchanged. If a condition needs more than a fixed price, Locus explains why it needs the advanced editor. Removing an earlier profit target also preserves the numbers of the remaining targets.

### Switching timeframes during replay

Switch from a 5-minute chart to an hourly chart and back without losing the replay time or paper trades. The unfinished hourly candle shows only the portion played so far. Synchronized charts follow the same point in time.

### Downloads and updates

[Download Locus v0.3.1](https://github.com/HZXJason/Locus/releases/tag/v0.3.1) or use the in-app updater. The Apple-notarized macOS app supports Apple silicon and Intel. Windows x64 installers are available in EXE and MSI formats without Authenticode signatures. In-app updates are signed on both platforms. For manual downloads, verify the installer against its matching `.sha256` file.

---

# Locus v0.3.0

[English](#english-5)

## 中文

### 美股智能路由，只有 Yahoo 也能用

以 Yahoo 报价为例。假设 NVDA 常规盘收在 **123.62**，夜盘最新成交到了 **123.87**。打开日线，右轴价格线、自选列表和图表顶部的最新价都能看到 **123.87**。当天的日线仍收在 **123.62**，夜盘涨幅单列为 **+0.20%**。这样，盯盘时能跟上夜盘，复盘时也能读到当天真实的常规收盘价。

进入 **设置 → 数据源管理 → 美股**，选中 **智能行情**。Locus 会根据你已启用的官方预设，分别选择最新价、实时 K 线和历史数据的来源。只开 Yahoo 就可以开始，无需 API 密钥。加上其他来源后，各自负责什么？

| 你启用的行情源 | 看盘时会发生什么 |
| --- | --- |
| 只有 Yahoo | 提供最新价、基础 K 线、历史和复权参考。夜盘报价先于下一根分时 K 线到达时，右轴可以先更新。 |
| Yahoo + Finnhub | 盘前、常规盘和盘后按每只股票的成交时间选价。比如 10:00:03 的成交先到，随后收到的 10:00:01 旧报价不会把价格拉回去。两路成交更新当前 1 分钟 K 线，Yahoo 确认开盘价、成交量和收线结果。 |
| 选配 Alpaca IEX | 主源暂时没有新成交时，IEX 可以补价。IEX 只覆盖一家交易所，其成交量不会叠加到 Yahoo 上。 |
| Yahoo + Alpaca IEX，且有延迟 SIP 权限 | 用全市场综合行情核对已收盘至少 15 分钟的分时 K 线。最近 15 分钟和未覆盖区间保留主源数据。校正历史不会补发过去的交易提醒。 |
| 独立启用 Alpaca 实时 SIP | 有相应授权时，智能模式优先使用实时 SIP 提供报价和 K 线。 |
| 连接 IBKR 并启用美股 | 美股和 ETF 的报价、K 线和盘中价格提醒只使用盈透行情。暂不支持盈透夜盘。临时掉线或权限不足时不会切换来源，手动断开或重启后恢复原偏好。 |

**怎么知道现在用的是哪一路？** 点图表顶部的「智能」标签，查看最新价来源。用 SIP 核对过分时历史后，还会显示已校正的根数和最近校正到的美东时间。再把十字光标移到一根分时 K 线上，查看那一根的数据来源。想固定使用一家时，切到「手动选源」。升级会保留已有手动偏好。

**推送名额有限，谁优先？** 同一标的在多个窗格、自选和热图中共用订阅。Finnhub 推送名额有限时，优先保留交易计划，其次是活动图表、自选和热图。超出名额的标的仍可按可用来源轮询。

[查看智能行情搭配、时段和历史校正规则](docs/us-smart-quotes.md)

### 从热图找到异动，点开就是 K 线

从新标签页打开热图。可以同时开两张美股热图，一张看常规盘，一张看夜盘。点一只股票会另开图表，回来时原来的筛选还在。

- **美股**可分开看盘前、常规盘、盘后和夜盘。日、周、月线的价格线跟随可用的盘外报价，K 线保留常规时段的开高低收。分时图只选常规时段时会过滤盘外报价。
- **沪深 A 股**可按成交量调整色块大小。启用新浪财经官方预设后，输入中文名、拼音首字母或部分代码就能搜索股票、指数和场内 ETF。
- **加密资产**可用同一报价币下的 24 小时成交额比较活跃度。股票和加密资产热图都可以只看自己的自选组。
- **国内期货**可按交易所筛选天勤主连，在成交量和持仓量之间切换。对比两张图，就能分开看哪些合约今天成交活跃、哪些合约持仓量大。

### 看期货时，先分清主连、交割月和交易日

**外盘黄金**　启用 Yahoo，在盈透连接设置里勾选「外盘期货」和 `GC`，再连接本机 TWS 或 IB Gateway。到「外盘期货」搜黄金，把 Yahoo 的 `GC=F` 和盈透指定交割月合约一起放入自选。Yahoo 标注为延迟行情，盈透显示实际行情状态。两者的图表和历史各自独立，交割月到期需手动切换。

**国内螺纹钢**　安装本机 TqSdk 并用快期账号连接后，搜 `RB0` 看主连、对应月份、昨结算和持仓量。周五夜盘可能和周一日盘属于同一交易日，日内 VWAP 按交易日累计，休市空档不补平盘 K 线。启用新浪财经长历史后，另搜 `RB0.SINA` 可看日、周、月线长历史，天勤实时图保持独立。

**计划金额**　按价差 × 手数 × 合约乘数计算。比如做多 2 手，每手每点 10 元，价格上涨 5 点，对应 100 元，未计费用、汇率和保证金。旧期货计划缺少乘数时，请先复核。

[外盘期货与 IBKR 连接指南](docs/us-futures.md) · [国内期货安装与交易时段](docs/cn-futures.md)

### 一张图同时看个股、指数 ETF 和不同周期

在 **技术指标 → 自编公式** 中打开编辑器，右侧 **函数速查 → 均线与平滑** 新增 **77 个 `REQUEST` 示例**。新建空白公式，点示例即可插入代码。可以先试这三个。

| 想看什么 | 选择示例 | 图上会出现什么 |
| --- | --- | --- |
| 5 分钟均线在收线前变了多少？ | 1 分钟图用 `REQUEST / Live` | 对照最近确认的均线和盘中预览。预览会变化，重载后可能不同。只想按收线提醒时，引用 `Stable`。 |
| 看 NVDA 时，QQQ 同期怎么走？ | 3 分钟图用 `REQUEST / Symbol` | 在副图查看 QQQ 已收盘的 1 分钟均线和前一根分钟收盘价。需要 QQQ 行情权限，无需额外打开 QQQ 图表。 |
| 一根 3 分钟 K 线内部发生了什么？ | 3 分钟图用 `REQUEST / Lower` | `REQUEST_LOWER` 取回已收到的 1 分钟数据，画出首尾收盘价及最后的均值。回放只看到当时已有的子周期数据。 |

还可以在公式里嵌套请求、指定交易时段或复权方式，试用 Renko、Kagi 和点数图计算示例。`TABLES / 320-bar heatmap` 把单个标的最近 320 根 K 线排成 20 × 16 的涨跌热图。表格支持合并单元格，绘图样式可以绑定到参数。单个公式运行出错时，其他公式、图表报价和独立价格条件继续工作。

[公式示例与计算边界](docs/formula-engine-capabilities.md#request) · [Pine 脚本迁移指南](docs/CUSTOM_FORMULA_AI_GUIDE.md)

### 仓位走到哪里，图上就画到哪里

多头、空头工具在价格触及入场位后，用斜虚线连接入场点与当前进度，底色深浅区分已经走过的部分。首次确认触及止盈或止损后，虚线停在那里。盈亏按初始风险的倍数 R 显示。若同一根 K 线触及两端、无法判断先后，图上标记「同柱双触」。

### 盈利也可能是止损离场

例如以 100 买入 4 股，最初止损设在 90，股价涨过 102 后将止损上移至 102。随后股价回落触发止损，4 股均按 102 记入日志。日志会同时保留 **盈利 8**、**退出原因「止损」**、原止损 90 和调整记录。导出 AI 复盘时，变更与成交明细也会一并带上。

- **持仓中调整计划**会保留已经发生的成交和原始计划。重新布防时可继续管理当前持仓、平仓后重新布防，或保留持仓另建计划。
- **复盘评分**区分合理调整、违反计划和待评估。合理调整计入遵守，待评估暂不进入遵守率分母。
- **图表与回放**支持按窗格设置标的水印、右侧留白和高低价图。倒计时在没有新报价时仍会推进，回放与实时行情分开。

### 升级提示

东方财富行情源已移除。沪深 A 股请在数据源管理中启用新浪财经或 Tushare Pro。已保存的北交所标的、画线和离线数据保留，当前没有内置北交所在线行情。

提供 macOS 通用版（Apple Silicon 和 Intel）以及 Windows x64 的 EXE 和 MSI。Windows 安装包未签署 Authenticode。应用内更新另附签名，下载文件提供 SHA-256。行情时效和覆盖取决于数据源及账户授权。Locus 仅在本机跟踪计划和记录成交，不代为下单。

---

## English

### Smart routing for US stocks, starting with Yahoo

Suppose Yahoo shows NVDA closing the regular session at **123.62** and trades at **123.87** overnight. The price line on the daily chart, the chart header and the watchlist can all show **123.87**. The daily candle still closes at **123.62**, with the overnight move shown separately as **+0.20%**. You can follow the overnight session and still read the regular close from the chart.

In **Settings → Data Sources**, select **Smart feeds** for US equities. Yahoo alone works without an API key. If you enable additional built-in feeds, Locus can use different sources for the latest trade, the current bar and historical checks.

| Enabled feed | What changes on the chart |
| --- | --- |
| Yahoo alone | Supplies quotes, bars, history and adjustment data. An overnight quote can move the price line before the next intraday bar arrives. |
| Yahoo + Finnhub | During pre-market, regular and after-hours trading, each symbol follows trade timestamps. If a 10:00:03 trade arrives before a 10:00:01 trade, the older quote cannot move the price back. Both feeds update the current one-minute bar. Yahoo confirms the open, volume and completed bar. |
| Optional Alpaca IEX | IEX can supply a fallback price when the primary feeds go quiet. It covers one exchange. Its volume stays separate from Yahoo volume. |
| Yahoo + Alpaca IEX with delayed SIP access | Locus checks intraday bars that closed at least 15 minutes ago against the consolidated tape. The most recent 15 minutes and gaps in coverage retain primary data. Historical corrections do not reissue old alerts. |
| Separate real-time Alpaca SIP feed | With the required entitlement, Locus prioritizes the enabled live SIP subscription for quotes and bars. |
| IBKR connected for US equities | IBKR exclusively supplies US stock and ETF quotes, bars and intraday price alerts. IBKR overnight trading hours are not supported. A dropped connection or missing permission does not trigger a switch. Disconnect manually or restart to restore your preferences. |

**Where did that price come from?** Click the Smart badge to see the latest price source. After a SIP check, it also shows how many bars were verified and through what time in New York. Move the crosshair to an intraday candle to check its individual source. Choose **Manual** to pin a provider. Existing manual preferences survive the upgrade.

**What happens when you open a large heatmap?** Charts, plans, watchlists and heatmaps share subscriptions for the same symbol. When Finnhub streaming slots are limited, trade plans take priority, followed by active charts, watchlists and heatmaps. Remaining symbols may still update through polling or other enabled feeds.

[Smart feeds, trading sessions and historical checks](docs/us-smart-quotes.md) (Chinese)

### From a market heatmap to an individual chart

Open two US heatmaps in separate tabs. Set one to the regular session and the other to overnight trading. Click a tile to open its chart in a new tab. Return to the heatmap with its filters intact.

- **US stocks** can be viewed by pre-market, regular, after-hours or overnight session. Daily, weekly and monthly price lines follow eligible extended-hours quotes while candles retain regular-session OHLC. Regular-only intraday views filter out extended-hours quotes.
- **Shanghai and Shenzhen A-shares** can be sized by volume. Enable the built-in Sina preset to search stocks, indices and exchange-traded ETFs by Chinese name, pinyin initials or partial code.
- **Crypto** tiles can be sized by 24-hour turnover within a common quote currency. Stock and crypto heatmaps also support your watchlist groups.
- **Chinese futures** can be filtered by exchange. Switch continuous contracts between trading volume and open interest to compare today's activity with outstanding positions.

### Futures by contract and trading day

**Gold** — Enable Yahoo and select US futures and `GC` in the IBKR settings before connecting to local TWS or IB Gateway. In the futures tab, search for gold and add both Yahoo's delayed `GC=F` and a specific IBKR contract month. Each instrument keeps its own chart and history. Switch IBKR contracts manually at expiry.

**Chinese rebar** — Install TqSdk locally and sign in with a Shinny account. Search for `RB0` to see the underlying contract month, previous settlement and open interest. Friday night and Monday's day session can share a trading day. Intraday VWAP follows that trading day, and session breaks stay empty. Enable Sina history and open `RB0.SINA` for a separate daily, weekly or monthly chart alongside the live TqSdk chart.

**Plan amounts** — Multiply the price change by the contract count and multiplier. Two long contracts gaining five points at 10 per point each show a gain of 100 before fees. This calculation excludes currency conversion and margin. Review older futures plans that lack a multiplier.

[US futures and IBKR](docs/us-futures.md) · [Chinese futures setup and sessions](docs/cn-futures.md) (Chinese)

### Compare stocks, ETFs and timeframes in one formula

Open the custom formula editor and choose **Functions → Moving Averages**. The reference panel adds **77 clickable `REQUEST` examples**. Start with a blank formula and try one of these.

| Question | Example | What to look for |
| --- | --- | --- |
| How much does the five-minute average move before the bar closes? | `REQUEST / Live` on a one-minute chart | Compare the confirmed average with the developing preview. The preview can change after reload. Use `Stable` for alerts based on confirmed values. |
| What was QQQ doing while I watched NVDA? | `REQUEST / Symbol` on a three-minute chart | Plot QQQ's confirmed one-minute average and previous one-minute close in a separate pane. You need QQQ data access, but no additional chart. |
| What happened inside each three-minute bar? | `REQUEST / Lower` on a three-minute chart | `REQUEST_LOWER` retrieves available one-minute data. Plot the first and last closes and the final average. Replay includes only the intrabars available at that point. |

Formulas can nest requests and specify sessions and price adjustments. Explore Renko, Kagi and Point & Figure calculations, or try `TABLES / 320-bar heatmap` to lay out one symbol's last 320 bars in a 20 × 16 grid. Tables support merged cells and plot styles can follow inputs. If one formula fails at runtime, other formulas, quotes and independent price conditions keep working.

[Formula examples and limits](docs/formula-engine-capabilities.md#request) (Chinese) · [Pine Script conversion guide](docs/CUSTOM_FORMULA_AI_GUIDE.md)

### Follow a position from entry to exit

Once price touches entry, long and short drawings track progress with a dashed diagonal and shaded background. The line stops at the first confirmed target or stop. P&L is measured in multiples of initial risk (R). If one candle touches both levels and the order is unknown, the label reads **TP & SL**.

### A stop can close a profitable trade

Suppose you buy four shares at 100. Once the price rises above 102, you raise the stop from 90 to 102. A pullback triggers the stop and you record all four shares exiting at 102. The journal records **a gain of 8**, **a stop-loss exit**, the original stop at 90 and the amendment. AI review exports include the changes and execution details.

- **Amending an open plan** preserves the original plan and existing fills. When rearming, keep managing the current position, record a close and rearm, or retain the position and create a separate plan.
- **Plan adherence** distinguishes justified adjustments, violations and pending reviews. Justified adjustments count toward adherence. Pending reviews stay out of the denominator.
- **Charts and replay** support per-pane symbol watermarks, right margins and high-low charts. The countdown keeps running between quotes. Live updates stay separate from replay.

### Upgrading

EastMoney has been removed. Choose Sina or Tushare Pro for Shanghai and Shenzhen A-shares. Saved Beijing Stock Exchange symbols, drawings and offline data remain available. There is currently no built-in online Beijing feed.

Available for macOS Universal (Apple Silicon and Intel) and Windows x64 (EXE and MSI). Windows installers lack Authenticode signatures. In-app updates are signed separately and downloads include SHA-256 checksums. Data coverage and delays depend on your providers and entitlements. Locus tracks plans and records fills locally. It does not place orders.

---

# Locus v0.2.9

## 中文

### 自编公式与绘图

- 单个公式支持 128 个输入参数、256 KiB 源码和 4,096 条语句。编辑器显示参数和输出用量。将鼠标悬停在编译结果上，可查看优化前指令数和集合容量。
- 列表、映射和记录池可按需扩容。用 `LIST(FLOAT)` 保存滚动收盘价，再用 `NEWPOLYLINE` 绘制最多 10,000 个点的折线。编辑器内提供示例。

### 单标的回测

- 开始交易前的 K 线用原始报价预热公式。早期报价单位与当前最小价位不同，也能保留这段历史。
- 最小价位须大于 0，最多 10 位小数。输入不符合要求时，编辑器会标明字段并提供恢复选项。
- 在支持的美股和沪市主板图表上，最小价位为 `0.01` 时可勾选 **修正分位报价的浮点误差**。只修正本次回测使用的副本。数据与性能页面及导出的 JSON 会列出修正数量和最大偏差。超出容差的报价仍会停止回测。

提供 macOS 通用版（Apple Silicon 和 Intel）和 Windows x64（EXE 和 MSI）。Windows 安装包未签署 Authenticode。应用内更新包另附签名，下载文件附 SHA-256 校验值。回测仅模拟成交。

## English

### Custom formulas and drawings

- A formula can use up to 128 inputs, 256 KiB of source and 4,096 statements. The editor shows input and output usage. Hover over the compilation result to see the instruction count before optimization and the planned collection capacity.
- Lists, maps and record pools can grow on demand. The editor includes an example that stores rolling closes in `LIST(FLOAT)` and uses `NEWPOLYLINE` to plot up to 10,000 points per line.

### Single-symbol backtests

- Bars before the first eligible decision warm up the formula at their original prices, even if the historical tick size differed from the current one.
- Tick size must be positive and have at most 10 decimal places. The editor flags invalid entries and offers to restore the default.
- With a tick size of `0.01`, supported US and Shanghai main-board stocks offer optional cent quote correction. It only affects the copy used for this run. Data & performance and the exported JSON show how many quotes changed and the largest correction. Quotes outside the tolerance still stop the run.

Available for macOS Universal (Apple Silicon and Intel) and Windows x64 (EXE and MSI). Windows installers lack Authenticode signatures. In-app updates are signed separately. SHA-256 checksums accompany the downloads. All backtest fills are simulated.

---

# Locus v0.2.8

## 中文

### 公式引擎

- **自编指标与绘图**。Rust 引擎在本机运行公式。用自定义函数、循环、集合和跨 K 线状态跟踪走势，在主图或副图绘制通道、区域、标签和表格。
- **信号与选股**。同一套公式可以标记买卖点、设置交易计划提醒，也可以在当前标签页选定的分屏中筛选标的并按信号强度排序。
- **策略回测**。草稿可以直接回测。单标的回测可引用其他标的或周期的已确认数据。组合回测支持共享资金、佣金与滑点，可批量比较不同参数的期末权益和最大回撤，并核对信号、委托与模拟成交。

### 界面与行情

- **界面缩放**。在设置中选择 90%、100%、115%、125% 或 150%，下次启动沿用上次的比例。按住 ⌘ 或 Ctrl，再按 `+`、`-` 或 `0` 即可放大、缩小或恢复 100%。窄窗口也能访问周期和画线工具。
- 最新价提醒随报价更新，收盘确认条件继续等待对应周期结束。改进美股和 A 股实时图表。

**升级提示**　已移除 Python Bridge。原有研究数据保留，旧桥接图表可重新选择标的。策略回测仅模拟成交。

提供 macOS 通用版（Apple Silicon 和 Intel）与 Windows x64（EXE 和 MSI）。Windows 安装包未签署 Authenticode。应用内更新包另附签名，下载文件附 SHA-256 校验值。

## English

### Formula engine

- **Custom indicators and drawings.** Run formulas locally in Rust. Use functions, loops, collections and state across bars to track a trend, then draw channels, zones, labels and tables on the chart or in a separate pane.
- **Signals and screening.** Use the same formula to mark entries and exits, set trade plan alerts, and rank symbols by signal strength across selected panes in the current tab.
- **Backtesting.** Test a draft directly in the editor. A single-symbol test can use confirmed data from other symbols or timeframes. Portfolio tests support shared cash, commissions and slippage. Compare final equity and maximum drawdown across parameter sets, then inspect signals, orders and simulated fills.

### Interface and market data

- **Page zoom.** Choose 90%, 100%, 115%, 125% or 150% in Settings. Locus remembers the setting. Hold ⌘ or Ctrl and press `+`, `-` or `0` to zoom in, zoom out or reset. Timeframes and drawing tools stay within reach in narrow windows.
- Last-price alerts follow incoming quotes. Close-confirmed conditions wait for the bar to close. Live charts for US and Chinese equities have also been updated.

**Upgrade note**　Python Bridge has been removed. Saved research data remains available. Select a new symbol for any former Bridge pane. Backtests simulate trades.

Available for macOS Universal (Apple Silicon and Intel) and Windows x64 (EXE and MSI). Windows installers lack Authenticode signatures. In-app updates are signed separately. SHA-256 checksums accompany the downloads.

---

# Locus v0.2.7

## 中文

- 改进美股实时 K 线：当前分钟随实时价格更新，历史校准按数据时间合并，减少迟到数据造成的尾柱回退。
- 区分未知成交量和已知部分成交量，改进分钟与较大周期的尾柱补齐和切换体验。
- 修复小时图在缓存分页与后台刷新并发时停止加载更早历史的问题，取消的请求自动重试；移除左下角历史状态提示。
- 收线倒计时放在实时价格标签下，可在 K 线设置中开关。
- K 线回放新增模拟入场箭头：做多在柱下、做空在柱上，颜色随涨跌色设置变化；平仓后保留，重置账户或退出回放时清除。
- 改进 A 股行情、复权参考和图表交互。

数据范围与实时性取决于所选行情源。未知量不等于零量；实时预览不代表已经取得完整开盘、高低和成交量。历史源数据缺口仍可能限制连续回补。

下载：macOS Universal（Apple Silicon / Intel）；Windows x64 NSIS 安装程序及 MSI。Windows 安装程序未做 Authenticode 签名；应用内更新包另附更新签名。校验文件随安装包提供。

## English

- Keep US intraday candles moving with live prices and reconcile late history by data time.
- Distinguish unavailable volume from known partial volume; improve tail recovery and interval switching.
- Fix hourly history pagination stopping during concurrent cache and live snapshot updates; retry cancelled pages and remove lower-left history notices.
- Show the optional candle countdown below the live price label, controlled in candle settings.
- Add paper entry arrows to bar replay, using the configured up/down colors. Entries remain after closing a position and clear on account reset or replay exit.
- Improve A-share feeds, adjustment references and chart interactions.

Coverage and freshness depend on the selected provider. Live previews and partial volume do not imply complete OHLCV; provider history gaps can still limit continuous backfill.

Downloads: macOS Universal (Apple Silicon / Intel), Windows x64 NSIS and MSI. Windows installers are not Authenticode-signed; signed in-app updater artifacts and checksums are provided separately.

---

# Changelog / 更新日志

All notable changes to **Locus** are documented in this file.

## [0.2.1] - 2026-12-08

### Highlights / 核心升级

- **Native Rust Custom Formula Indicator Engine & In-App Editor / 原生 Rust 自定义公式指标引擎与内置编辑器**
  - Added a local Rust formula indicator parser and runtime (`sv-math`) supporting TongDaXin / Pine-style expressions, custom inputs, plotting directives (`DRAWICON`, `DRAWTEXT`, `NODRAW`), overlay & sub-pane rendering, SQLite persistence (auto-migrating to v27), and workspace backup/restore.
  - Added an in-app **Custom Indicator Editor** inside the Indicators modal for creating, editing, validating, and managing custom formulas directly on live charts.
- **Per-Indicator Scaling & Free Vertical Pan / 单指标独立缩放与自由垂直拖拽**
  - Added per-indicator scaling modes (`Follow Price`, `No Scale`, `Own Scale`), free vertical chart panning, decluttered chart overlays, and upgraded legend & indicator customization controls.
- **Charting & Workspace UX Improvements / 图表与工作区交互细节升级**
  - **Sticky Drawing Tool Settings / 画线工具样式记忆:** Each drawing tool automatically remembers your last-used style settings (color, stroke width, fill, etc.) for subsequent drawings.
  - **New-Tab Template Launcher / 新建标签页模板启动页:** Opening a new tab now lets you pick directly from your saved workspace templates or start with a blank layout.
  - **Optional Overlay Labels / 指标标签可选显示:** Added per-indicator and chart-level toggles to show or hide trailing/on-chart labels (`FVG`, `SMC`, `AVWAP`, `POC`, and markers) to avoid text clutter.
  - **Toolbar Clarity & Quick Watchlist Toggle / 工具栏文案与搜索快捷加自选:** Added explicit **Indicators / 技术指标** and **New Trade Plan / 新建交易计划** labels in the top toolbar, plus a direct star toggle on the right side of Symbol Search results.

## [0.2.0] - 2026-12-07

### Highlights / 核心升级

- **Multi-Leg Trade Plans & Pre-Trade Risk Calculator / 多腿交易计划与事前风控计算**
  - Upgraded trade plans to support initial position sizing, multi-leg conditional **Scale-Ins** (分批加仓), a unified protective **Stop-Loss**, and multi-tier **Take-Profit** targets (`PERCENT` / `SHARES` / `REMAINING`), with native Rust evaluation of weighted average cost, gap-down stop-loss priority, realized PnL, and MFE/MAE (`holdingHigh` / `holdingLow`).
  - Added a persisted **Account Equity & Max Risk %** benchmark profile and live pre-trade risk calculator comparing Initial vs. Full-Position scenarios, conservative R:R (exposing averaging-down asymmetry), max planned loss, full-position breakeven price, interactive price ladder, and risk warnings.
  - Added trade thesis and strategy tags directly in trade plans so pre-trade rationale flows seamlessly into the journal.
- **Leg-Level Trade Journal & AI Review Export / 逐腿执行复盘与 AI 复盘导出**
  - Rebuilt the Trade Journal with a full execution-leg reconciliation modal (`JournalDetailModal`) tracking planned vs. actual fills per leg, manual add/exit adjustments, automatic deviation detection (slippage, skipped scale-ins, unplanned adds, early exits, SL violations, size mismatches), net PnL, profit factor, R-multiples, and plan adherence rate.
  - Added **AI Review Export** (`locus.ai-review.v1` structured JSON + bilingual AI coaching prompt bundle for ChatGPT / Claude / Gemini) with time-range, status, and symbol filters plus one-click copy and JSON file download.

### Fixes / 修复内容

- **US Equities Live Feed Stability / 美股实时行情稳定性修复**
  - Hardened US market feed staleness detection across Yahoo Finance, Finnhub, and Alpaca streams, prevented quiet or disconnected WebSockets from freezing hybrid REST close updates inside forming candles, and added automatic WebSocket silence-timeout reconnection.

## [0.1.1] - 2026-12-04

### Fixes / 修复内容

- **US Equities Latest Daily / Weekly / Monthly K-Lines / 美股最新日线、周线与月线修复**
  - Recovered Yahoo Finance's latest trading-day bar when `indicators.quote[0].close` is temporarily `null` prior to overnight settlement using same-session `meta.regularMarket*` values, and merged duplicate same-day rows cleanly.
  - Triggered background delta sync for `DailyReference`-backed weekly (`1W`) and monthly (`1M`) caches whenever the underlying daily reference is ≥ 1 day stale.
- **US Overnight Intraday K-Lines / 美股夜盘分钟级与小时级 K 线支持**
  - Enabled live US overnight (`20:00–04:00 ET`, Sun–Thu nights) intraday candle rendering across `1m` / `5m` / `15m` / `30m` / `1H` / `4H` in Extended Hours (`ETH`) mode for Yahoo Finance (and Finnhub fallback), including immediate cold-start seeding from `meta.fulldayPrice`, real-time WebSocket tick aggregation across watchlist and chart streams, accurate `Overnight` session classification for `20:00–24:00 ET` ticks, and 20:00 ET bucket anchoring.
  - Prevented `subscribe_hybrid_us_bars` from rewinding a WebSocket-synthesized newer bar backwards when REST calibration lags.
- **EastMoney US Direct Adapter / 东方财富美股适配器修复**
  - Fixed intraday timestamp timezone parsing and pagination cutoff (`Asia/Shanghai` for `klt < 100`, `America/New_York` for daily+) so latest-session US intraday bars are no longer shifted or truncated.
  - Added weekly-volume holiday verification (`verified_daily_link`) and `candle_close_time` so US daily history seamlessly bridges exchange holidays such as Thanksgiving.

## [0.1.0] - 2026-12-03

### Highlights / 核心发布内容

- **Multi-Market Direct Feeds / 多市场零中转直连**
  - Crypto: Binance (Spot, USDⓈ-M & COIN-M Futures), OKX (Spot, Perpetual & Expiry), Bitget (Spot & Futures) over HTTPS REST & WSS WebSocket.
  - US Equities: Yahoo Finance real-time WebSocket (with Regular + Pre/Post/Overnight dual-line quote display), EastMoney US direct adapter, plus BYOK official **Finnhub** and **Alpaca IEX** real-time WebSocket adapters with built-in setup guides and Alpaca credential combiner.
  - China A-Shares: EastMoney direct feed with QFQ/HFQ adjustment-safe drawing coordinate anchoring.
  - Persisted in-app HTTP/WS proxy shared across market feeds, outbound push channels, and software update checks (loopback always bypassed).
- **Charting Workspace & Indicators / 专业图表与指标**
  - 1–8 tiled chart panes, workspace tabs, detached multi-screen windows with crosshair/symbol/timeframe/viewport sync, symbol comparison overlay, and Dark/Light themes.
  - 19+ native Rust indicators including **FVG (Fair Value Gap)**, **SMC (BOS/CHoCH, Order Blocks, Swings)**, SuperTrend, EMA Ribbon, VWAP, Session H/L, Donchian, Bollinger Bands, RS, MACD, RSI, KDJ, ATR, OBV, and ADX.
  - Expanded vector drawing tools with templates, magnet snap, adjustment-safe anchors, and chart image annotations.
  - Full-timeframe synchronized local Bar Replay with paper practice and one-click PNG snapshots.
- **Trade Plans, Mobile Push, Journal & Python Bridge / 交易计划、推送、复盘与 Python 桥接**
  - Local condition-based Entry/SL/TP trade plans with system tray background monitoring (including macOS Dock reopen support).
  - 7 direct push channels (Telegram, Feishu/Lark, DingTalk, WeCom, Discord, Bark, Custom JSON Webhook) with built-in bilingual setup guides.
  - Trade journal with R-multiples, notes, and embedded snapshots; native local JSON backup & restore (strictly excluding API keys and push tokens).
  - Localhost Python Bridge (`/bars`, `/symbols`, `/studies`) with one-click starter script export inside the app.
- **Updates, Security & Legal Compliance / 更新检测、安全与合规**
  - In-app GitHub Releases update checker (manual + toggleable 24h silent launch check, zero telemetry).
  - Global UI ErrorBoundary, hardened Tauri CSP, clean `com.locus.terminal` / `locus.sqlite` branding, and complete bilingual offline legal & third-party notices.
