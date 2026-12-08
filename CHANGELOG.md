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
