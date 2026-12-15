# Locus v0.3.0

## 中文

### 市场热图与期货

- 从新标签页打开美股、沪深 A 股、加密资产或国内期货热图。美股可切换常规盘、盘前、盘后和夜盘。国内期货主连可按成交量或持仓量调整色块面积。点击色块即可打开图表。
- 外盘期货可分别查看 Yahoo 延迟行情和 IBKR 交割月合约。通过本机 TWS 或 IB Gateway 还可连接美股和 ETF。启用 IBKR 美股后，报价、K 线和提醒只使用盈透行情，断开后恢复原选源设置。
- 国内期货通过本机天勤 TqSdk 连接，需自行安装 SDK 并使用快期账号。可另开新浪主连长历史图表。交易计划按手数和合约乘数计算金额。

### 报价、K 线与交易计划

- 美股智能行情可单独使用 Yahoo。选配 Finnhub 后按成交时间更新最新价，Alpaca IEX 可在主源停顿时补价。分时历史可按权限使用延迟 SIP 校正。
- 美股日线、周线和月线的右轴价格线跟随有效盘前、盘后和夜盘报价，K 线保留常规交易时段的开高低收。修复 Yahoo 夜盘报价先于分时 K 线到达时价格线停滞的问题。
- 多空仓位用斜虚线和深浅底色标出从入场到当前价格或首次触及止盈、止损的区间，并显示盈亏的 R 倍数。若同一根 K 线触及止盈和止损且无法判断先后，则标记为「同柱双触」。
- 持仓后调整计划可在复盘日志查看变更记录，区分合理调整、违反计划和待评估记录。改进旧版持仓升级恢复、分批成交统计和提醒订阅优先级。

### 自编公式

- 在分钟图用 `REQUEST` 读取另一标的或周期的均线，用 `REQUEST_LOWER` 获取一根 K 线内可用的子周期数据。编辑器新增跨周期、Renko、Kagi 等示例。
- 支持合并表格单元格、按参数调整绘图样式。单个公式运行出错时，图表继续接收行情。

### 升级提示

东方财富行情源已移除。沪深 A 股可在「设置 → 数据源管理」启用新浪财经或 Tushare Pro。旧北交所标的和画线保留，当前没有内置北交所在线行情。缺少合约乘数的旧期货交易计划需要复核后再启用。

[美股智能行情](docs/us-smart-quotes.md) · [外盘期货与 IBKR](docs/us-futures.md) · [国内期货](docs/cn-futures.md) · [公式示例](docs/formula-engine-capabilities.md)

提供 macOS 通用版（Apple Silicon 和 Intel）和 Windows x64（EXE 和 MSI）。Windows 安装包未签署 Authenticode。应用内更新包另附签名，下载文件附 SHA-256 校验值。行情时效与覆盖范围取决于来源和授权。Locus 不执行交易。

## English

### Market heatmaps and futures

- Open a heatmap for US stocks, Shanghai and Shenzhen A-shares, crypto or Chinese futures in a new tab. Compare US sessions or size Chinese futures tiles by volume or open interest. Select a tile to open its chart.
- View delayed Yahoo futures quotes and individual IBKR contract months separately. Connect to TWS or IB Gateway for US stocks and ETFs. While connected for equities, IBKR supplies their quotes, bars and alerts exclusively. Disconnect to restore your preferred feed.
- Chinese futures require a local TqSdk installation and a Shinny account. Optional Sina continuous-contract history opens in separate charts. Futures plans use contract counts and multipliers to calculate amounts.

### Quotes, charts and trade plans

- US smart feeds work with Yahoo alone. Add Finnhub to compare trades by exchange time or Alpaca IEX for backup prices. Eligible subscriptions can use delayed SIP data to correct intraday history.
- The price line on daily, weekly and monthly US equity charts follows available pre-market, after-hours and overnight quotes. Bars retain regular-session OHLC. Fixed a stalled price line when Yahoo overnight quotes arrived ahead of intraday bars.
- Long and short drawings use a dashed diagonal and shading to show progress from entry to the current price or the first target or stop reached. Profit and loss appear in multiples of initial risk (R). When both levels are touched on one bar and their order is unclear, the label reads “TP & SL”.
- Review plan changes after entry and distinguish adjustments, violations and pending reviews. Improved recovery of older open positions, partial-fill accounting and subscription priority for alerts.

### Custom formulas

- Use `REQUEST` to calculate a moving average on another symbol or timeframe and `REQUEST_LOWER` to read available intrabars. The editor includes examples for multiple timeframes, Renko and Kagi.
- Merge table cells and adjust plot styles through inputs. Charts keep receiving quotes if an individual formula encounters a runtime error.

### Upgrading

The EastMoney feed has been removed. Select Sina or Tushare Pro in data source settings for Shanghai and Shenzhen A-shares. Existing Beijing Stock Exchange symbols and drawings are retained. No built-in online feed currently covers Beijing. Review older futures trade plans with missing contract multipliers before reactivating them.

[US smart feeds](docs/us-smart-quotes.md) · [US futures and IBKR](docs/us-futures.md) · [Chinese futures](docs/cn-futures.md) · [Formula examples](docs/formula-engine-capabilities.md) (guides in Chinese)

Available for macOS Universal (Apple Silicon and Intel) and Windows x64 (EXE and MSI). Windows installers lack Authenticode signatures. In-app updates are signed separately. SHA-256 checksums accompany the downloads. Market data coverage and delays depend on the provider and your subscriptions. Locus does not place orders.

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
