# Changelog / 更新日志

All notable changes to **Locus** are documented in this file.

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
