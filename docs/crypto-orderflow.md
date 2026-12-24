# 加密货币足迹图与成交量气泡

[English](#crypto-footprints-and-volume-bubbles)

## 开始使用

1. 在桌面版的行情连接中，启用所在地区可用的 Binance、OKX 或 Bitget 官方公开行情。打开相应交易对。不同交易所、现货、合约和原始或聚合序列各自独立。
2. 从 **K 线设置** 开启 **足迹图** 或 **成交量气泡**。两项可以叠加，也可以在普通蜡烛上只看气泡。展开 **订单流设置** 调整本窗格的参数。
3. 先用 BTCUSDT 现货、1 分钟、自动价档和 Top 20。向右放大柱宽可以看数字，缩小时用颜色看密度。将鼠标移到价位、气泡或底栏查看明细。价格和数量精度由交易所的交易对规则决定。

### Rithmic Test 外盘期货

在[行情连接](BROKER_QUOTES.md)登录 Rithmic Test，选择实际到期合约，再从 **K 线设置** 开启足迹图或气泡。每个合约保留本次登录期间观察到的最近 32,768 笔，按张计量。退出登录后清除，不提供历史逐笔回补。方向未知的成交用灰色气泡表示，计入总量，相关柱的净量留空。

若历史服务断开、超时、拒绝请求或返回空页，受支持的 1 秒至 1 小时图可以用本次登录中保留的最近 100 笔实际成交和新推送生成价格预览。预览没有官方成交量。下文中的公开行情缓存和自动回补设置仅用于加密行情。

### 长桥美股

将长桥设为美股主源后可直接使用原有自选，也可通过 **搜索 → 券商** 打开已连接的美股主板证券，启用足迹或气泡。标记为 **涨跌方向** 时，左列显示下跌量，右列显示上涨量，中性成交显示为灰色。这些方向不能确认谁主动成交。每档填 100 表示 1 美分。只统计订阅后收到的普通成交、碎股和跨市扫盘成交。分钟和小时图选择 ETH 可查看盘前、盘后和夜盘，日线及以上只统计常规时段。推送可能只覆盖部分成交。[查看完整口径](crypto-live-trades.md#p7-长桥美股逐笔)

### 天勤、MT5 和 IBKR

在 **K 线设置** 分别打开足迹图、成交量气泡、深度梯和热力图。先看图例里的数据口径。成交、报价与盘口的权限可能不同。

| 图表 | 足迹和气泡的含义 | 盘口每侧上限 |
| --- | --- | --- |
| [天勤主连及月份合约](cn-futures.md) | 两次快照间的成交量差归入最新价。每条增量可能包含多笔成交，方向为估算。首次请求最多 10,000 条快照。切换周期时复用已记录的增量 | 上期所和能源中心 5 档，其余 4 所 1 档 |
| [MT5](BROKER_QUOTES.md#mt5) | 通过 Windows x64 或官方 Mac 版 MT5 读取带有数量的真实成交和券商方向标记。只有报价的品种无法提供足迹，K 线 Tick 数不能代替手数 | 10 档 |
| [IBKR 美股和月份期货](us-futures.md) | 对比相邻成交价，按下跌和上涨分列。首笔、平价、迟到和长间隔后的成交归为中性。美股按股、期货按张计算 | 10 档 |

每个标的在内存中最多保留 32,768 条记录，退出登录即停止读取。天勤另有同一账号的本机缓存。选择 **天勤专业版回补** 可按授权请求可见范围内缺失的历史快照，默认最多 3 天，上限 30 天。选择 **实时和本地缓存** 可停止发起新请求。MT5 和 IBKR 仅提供本次登录的记录。天勤估算与 IBKR 涨跌方向不支持扫单推断。新浪历史、Yahoo 连续期货和其他美股源不会借用这些订阅。

### 同时看盘口

在 **K 线设置** 中可独立开启 **深度梯 DOM** 和 **流动性热力图**。DOM 显示当前各价位的挂单量，气泡显示已经成交的数量。热力图在本机按秒采样，只覆盖开启期间实际观察到的盘口，最多可查最近 24 小时。空白不代表没有挂单。详见[盘口来源与缓存](crypto-live-trades.md#p3-本地订单簿和-dom)。

币安合约显示 **历史受限** 时，可从实时 K 线开始，足迹只统计实际收到的聚合成交。显示 **规格待确认** 时，U 本位按基础资产数量、币本位按张数统计。请使用自动价档和按数量筛选的气泡，固定跳数、金额筛选和历史回补暂不可用。盘口标明 **最多 20 档** 时，选择 50 档也只显示收到的档位。窗口隐藏后该窗口暂停记录，历史受限时可能留下缺口。详见[币安合约实时行情](crypto-live-trades.md#p41-币安合约实时行情)。

### 怎么读足迹

- **卖 × 买** 的左列统计卖方主动成交，右列统计买方主动成交。颜色跟随图表的涨跌配色。Binance 根据买方是否挂单判断，OKX 和 Bitget 使用来源给出的方向。Bitget 的买卖标签表示交易所报告的方向。
- **净量 Δ** 为买量减卖量，**总量 Σ** 为成交量之和。底栏可关闭。悬浮可看净量在柱内的最低值和最高值。CVD 从可见窗口内首根连续完整柱开始累计，遇到缺口中断。平移可能改变起点。
- **POC** 用橙框标出成交量最高的显示价档，相同取低价档。70% 价值区从 POC 起，逐次纳入上下相邻有成交价档中量较大的一档。相同取下方，直至覆盖至少 70% 的量。
- **对角失衡** 比较某档买量和下一低档卖量。两边都成交且较大值达到倍数与最小量时标记。相同方向连续达到设定档数显示粗边。零分母和跳空会打断序列。
- **每档跳数** 为 0 时自动选择可读档宽，顶部显示实际价格跨度。手动填 100，最小跳动 0.01 的市场每档即 1 个报价单位。固定档宽不随缩放改变。超出 48,000 个非空价位格时会提示加宽价档。

### 怎么读气泡

气泡大小按成交数量或报价币种的名义金额排序。数量单位见状态栏提示或悬浮详情。比如 OKX 合约可按张计量，金额按合约面值及计价方式换算。不同币种的金额没有汇率换算。

- 筛选方向和最低值后，再在请求的可见区间取最大 N 条。**全部达标** 最多显示最大的 1,500 条，超限会提示。重叠的同向标记在屏幕上合并，圆内数字表示记录数，详情显示最大一条和合计量。聚类不修改底层成交。
- Binance 现货默认使用同价聚合，保留原始撮合的首尾编号。若要找单笔至少 5 BTC 的撮合，把数据粒度切到 **原始逐笔**，大小选数量，最小成交量填 5，显示范围选全部达标。聚合成交达到 5 BTC 时，组内可能没有任何一笔达到 5 BTC。
- **推测扫单** 默认关闭。开启后，只在一根柱内将限定时间内同方向、价格单调推进或持平、未穿越已知缺口的记录归组。它不能识别真实订单身份。价格变化用首末价格表示，气泡画在末价。

## 数据覆盖与本地缓存

| 来源 | 数据口径 | 补数范围 |
| --- | --- | --- |
| Binance 现货 | 同价聚合或原始撮合 | 聚合按编号补页。原始撮合盘中只能回查最近 1,000 笔，旧缺口可在官方日包发布后重新补齐 |
| Binance U 本位和币本位 | 合约聚合成交 | 分市场按聚合编号和对应日包恢复。笔数按聚合记录计，接口可能有地区限制 |
| OKX 现货、永续和交割 | 逐笔，衍生品以张为单位 | 按交易所历史成交接口向前翻页，受历史范围、频率和具体合约可用性限制 |
| Bitget 现货、USDT 和 USDC 合约 | 交易所报告的成交和方向 | 按成交编号向前翻页，交易对须在对应市场挂牌且接口可用 |
| Bitget 币本位合约 | 交易所报告的成交和方向，数量按美元面值 | 公开接口只能补最近 100 笔 |

橙色短线标记未完整的足迹柱，包括正在形成的柱。只开气泡时，图表底边的橙线标记已结束但未完整的区间。**部分数据 15/95** 表示可见的 95 根已结束的柱中，只有 15 根数据完整。回放时按已揭示区间统计。缺口不能当成零成交。没有逐笔时保留普通 K 线，不会从 OHLCV 推算买卖量。回放时只统计已揭示区间，结束时刻不包含在内。

两项默认关闭。启用后按可见范围请求公开行情，自动回补默认最多 3 个 UTC 日期，最多可选 30 天。选择 **仅实时** 停止新历史请求，已缓存的数据仍可读取。同一序列的窗格共用连接和回补任务，其他窗格仍可能请求历史。自定义代理服务器作为网络传输设置可用，自定义行情端点和携带密钥的行情配置不接入该公开数据通道。

相同来源、品种和粒度的主图、价格提醒、足迹图和气泡共用成交流。Binance 现货主图用原始逐笔，足迹和气泡默认用同价聚合。切换为 **原始逐笔** 即可与主图共用连接。聚合数据和逐笔数据分开保存，成交量不会相加。详情见[逐笔预览与盘中提醒](crypto-live-trades.md)。

缓存独立于 K 线和策略数据。近期成交使用 SQLite 写前日志，全局最多约 400 万条。已封存的压缩分段按使用时间回收，目标配额 2 GiB。数据库、写前日志及下载中的临时文件另占空间。官方日包按天下载，会消耗流量。切换品种、粒度、合约或精度后，各自按对应缓存读取。


# Crypto footprints and volume bubbles

## Getting started

1. In the desktop app, enable an available official public Binance, OKX or Bitget feed in Data sources. Open a supported instrument on that feed.
2. Open **Candlestick settings**. Turn on **Footprint**, **Volume bubbles**, or both. Expand **Order flow settings** to adjust this pane.
3. Try one-minute BTCUSDT spot bars, automatic price steps and Top 20. Zoom in for numbers or out for a heatmap. Hover over a cell, a bubble or the footer for details.

### Rithmic Test futures

Sign in to Rithmic Test in **Data sources**, select a specific expiry and enable footprints or bubbles in **Candlestick settings**. Each contract keeps up to 32,768 observed trades in memory during the current login. Quantities are in contracts. Signing out clears the trades. Grey bubbles mark unclassified trades. Their size counts toward total volume and the affected bar has no delta.

When history is unavailable or empty, supported intervals from one second to one hour can preview prices from up to 100 retained trades in this login and new trades as they arrive. Preview candles have no official volume. The public cache and backfill options described below apply only to crypto feeds.

### Longbridge US stocks

Select Longbridge as your US stock feed or open a connected US main board listing from **Search → Brokers**. Enable footprints or bubbles. **Price direction** shows down volume on the left and up volume on the right. Grey marks represent neutral trades. These directions do not establish the aggressor. Set the row multiple to 100 for one-cent rows. Only received regular sales, odd lots and intermarket sweeps count. Intraday ETH includes pre-market, post-market and overnight sessions. Daily and longer bars include regular hours only. Coverage may be partial. No trade history is backfilled.

### TqSdk, MT5 and IBKR

Footprints, volume bubbles, DOM and liquidity heatmaps can be enabled separately in **Candlestick settings**. Availability depends on the instrument and permissions.

- **TqSdk** groups the increase in cumulative volume at the latest price. One change can cover multiple fills and prices. The initial request covers up to 10,000 snapshots. Switching intervals reuses recorded volume changes. Side, delta and CVD are estimates. SHFE and INE display up to five levels per side. The other four mainland futures venues show the best bid and ask. Sina history has no live streams.
- **MT5** connects to the current account in the local Windows x64 terminal or the official Mac app. Manual sign-in requires an investor password. Footprints require actual trades with size. Direction comes from broker flags. Bar tick volume cannot substitute for trades. The ladder displays up to ten levels per side.
- **IBKR** US equities and dated futures use changes between consecutive trade prices. First, unchanged, late or widely separated prints are neutral. Equities use shares and futures use contracts. The ladder displays up to ten levels per side.

Each instrument keeps at most 32,768 records in memory. Signing out revokes access. TqSdk also saves volume changes locally for the same Shinny account. **TqSdk Pro backfill** requests missing sessions in view when authorized. The default is three days and the maximum is 30. Choose **Live and cached** to stop new historical requests from this chart. MT5 and IBKR keep only the current login’s records. TqSdk and IBKR do not infer sweeps.

### Viewing market depth

In **Candlestick settings**, enable **DOM ladder** or **Liquidity heatmap** independently. The ladder shows resting sizes at each price. The bubbles show trades. While enabled, the heatmap records up to one observation per second locally and can show up to 24 hours of available history. Blank periods may lack observations. The live book is hidden during replay.

On Binance futures, **Limited history** means the chart can start with live candles. Footprints count only observed aggregate trades. While contract specifications are unverified, use automatic price grouping and size filters. USDⓈ-M sizes are in base units and COIN-M sizes are in contracts. Fixed ticks, notional filters and trade backfill require verified specifications. When the ladder says **Live · up to 20**, selecting 50 levels still shows at most 20 per side. A hidden window pauses its subscriptions, which can leave gaps when historical data is unavailable.

### Reading the footprint

- **Bid × Ask** shows sales on the left and purchases on the right, using the chart's down and up colors. Binance uses the buyer-maker flag. OKX and Bitget use the reported side. Treat Bitget side labels as venue-reported.
- **Delta** is buy volume minus sell volume. The optional footer shows delta and total volume. Hover to see intrabar delta extrema. CVD starts at the first continuously covered bar in view and resets across gaps. Panning can change its starting point.
- The orange **POC** outline marks the highest-volume displayed price row. The 70% value area expands from the POC toward the higher-volume neighboring occupied row until it includes at least 70% of the bar's volume. Ties favor the lower row.
- **Diagonal imbalance** compares buy volume with sell volume one step below. Both must be positive. The dominant value must meet the ratio and size thresholds. Consecutive imbalances on the same side form a thicker edge. A missing row or zero denominator breaks the run.
- Leave **Ticks per row** at 0 for automatic sizing. The chart shows the actual price step. A setting of 100 ticks with a 0.01 tick size gives a fixed step of 1. If the footprint exceeds 48,000 populated cells, increase the step.

### Reading bubbles

Choose quantity or quote notional. Hover for the unit. OKX derivatives can be measured in contracts, with quote notional calculated using the instrument's contract value and denomination. Amounts are not converted between currencies.

- The side and minimum filters apply before the viewport's Top N ranking. **All matches** displays up to the largest 1,500 qualifying records and indicates truncation. Nearby marks on the same side are grouped on screen. A number in a circle counts overlapping marks. Hover for the largest record and the group's total.
- Binance spot defaults to price aggregates with the first and last fill IDs. To find individual trades of 5 BTC or more, select **Individual fills**, **Quantity**, a minimum of 5 and **All matches**. A 5 BTC aggregate can consist entirely of smaller fills.
- **Inferred sweeps** are off by default. They combine consecutive same-side records within the selected time window and one candle, allowing flat or advancing prices in the side's direction. Known gaps break a run. The bubble is drawn at the last price. A run cannot establish that the records came from one order.

## Coverage and local storage

| Feed | Records | Recovery |
| --- | --- | --- |
| Binance spot | Price aggregates or individual fills | Aggregates support ID pagination. Intraday raw recovery covers only the most recent 1,000 fills. Older gaps may be repaired after daily files become available |
| Binance USDⓈ-M and COIN-M | Derivative aggregates counted as records | Separate aggregate IDs and daily files per market. Regional restrictions may apply |
| OKX spot, swaps and futures | Trades, with derivative quantities in contracts | Historical pages subject to retention, rate limits and instrument availability |
| Bitget spot, USDT and USDC futures | Venue-reported trades and sides | Older pages by trade ID, subject to listing and endpoint availability |
| Bitget coin-margined futures | Venue-reported trades and sides, sized in USD face value | Only the latest 100 trades are available for public backfill |

An orange dash marks a footprint bar with incomplete coverage, including the open bar. On a bubble-only chart, orange marks along the bottom edge identify incomplete closed bars. **Partial 15/95** means 15 of 95 closed bars in view are fully covered. Replay counts the revealed intervals. Only known executions are counted. Missing data can leave a regular candle in place. Order flow is never inferred from OHLCV. Replay excludes trades at or beyond the revealed interval's end.

Both displays are off by default. Backfill works on the visible range and defaults to at most three UTC dates, configurable up to 30. **Live only** stops new historical requests for this pane. Cached data remains available. Other panes sharing the same series may still request history. The app's network proxy applies. The public trade feed requires an official preset without credentials or a custom market endpoint.

Charts, price alerts, footprints and bubbles share an execution stream when the provider, symbol and granularity match. On Binance Spot the chart follows individual trades. Footprints and bubbles default to venue aggregates. Select the individual trade stream to share the chart connection. The two series have separate IDs and their volumes are never added together.

The cache is separate from candle archives and strategy records. The recent SQLite write-ahead log and tables retain up to about four million executions across series. Sealed segments use a 2 GiB cache with eviction based on recent use. Database files, logs and temporary downloads use additional space. Daily files can consume significant bandwidth. Product, source, granularity and precision changes select separate series.

## Exchange references

[Binance spot trade history](https://github.com/binance/binance-spot-api-docs/blob/master/rest-api.md#recent-trades-list) · [Binance daily files](https://github.com/binance/binance-public-data) · [OKX trade history](https://www.okx.com/docs-v5/en/#order-book-trading-market-data-get-trades-history) · [Bitget public trades](https://www.bitget.com/legacy-docs/classic/spot/market/Get-Market-Trades)
