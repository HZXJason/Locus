<div align="center">

<img src="assets/locus-icon.png" alt="Locus Logo" width="84" height="84" />

# Locus

**The local-first desktop charting terminal for Crypto, US Equities, and China A-Shares.**  
Unlimited multi-pane layouts, technical indicators (including FVG & SMC), full-timeframe bar replay, direct mobile/webhook alerts, and a Python indicator bridge — **free, native, zero ads, zero subscription walls.**

[English](README.md) · [简体中文](README.zh-CN.md)

[![Latest Release](https://img.shields.io/github/v/release/HZXJason/Locus?style=flat-square&color=22c55e&label=Download)](https://github.com/HZXJason/Locus/releases/latest)
[![Platform](https://img.shields.io/badge/macOS-Universal%20(Apple%20Silicon%20%2B%20Intel)-0f172a?style=flat-square&logo=apple)](https://github.com/HZXJason/Locus/releases/latest)
[![Architecture](https://img.shields.io/badge/Local--First-Zero%20Account%20%C2%B7%20Zero%20Telemetry-0284c7?style=flat-square)](docs/legal/PRIVACY.md)
[![License](https://img.shields.io/badge/License-Free%20Proprietary%20Binary-475569?style=flat-square)](LICENSE)

<h3>
  <a href="https://github.com/HZXJason/Locus/releases/latest">⬇️ Download for macOS (Universal DMG)</a>
  &nbsp;·&nbsp;
  <a href="CHANGELOG.md">📋 Changelog</a>
  &nbsp;·&nbsp;
  <a href="https://github.com/HZXJason/Locus/discussions">💬 Discussions</a>
</h3>

<br />

<img src="assets/hero-workspace.png" alt="Locus multi-market 2x2 charting workspace with BTCUSDT SMC/FVG, NVDA, 600519, and SPY" width="100%" />

</div>

---

## Why Locus?

Most traders end up juggling 4 apps at once — paying monthly subscriptions to unlock basic indicators, multi-pane splits, bar replay, or webhook alerts. **Locus puts Crypto, US equities, and China A-shares into one native Rust + Tauri desktop workspace with zero artificial paywalls.**

| Capability | TradingView (Free Tier) | Broker / Exchange Web UI | **Locus (Free Desktop)** |
| :--- | :---: | :---: | :---: |
| **Multi-Pane & Multi-Screen Sync** | 1 chart only (paid for splits) | Siloed by venue | **1–8 tiled panes + tabs + detached window sync** |
| **Indicators per Chart** | Max 2 | Limited built-ins | **Unlimited (19+ built-ins incl. FVG, SMC, VWAP, RS)** |
| **Intraday Bar Replay** | Paid subscription | Rarely supported | **All timeframes + multi-pane sync + paper practice** |
| **Condition Alerts & Push** | 1–2 alerts; webhooks paid | Proprietary app only | **Unlimited local plans + 7 direct push/webhook channels** |
| **Cross-Market Coverage** | Delayed/paid equity feeds | Single market | **Crypto + US (Pre/Post/Overnight) + CN (Adjusted)** |
| **Custom Indicators & Signals** | Closed Pine Script | Not extensible | **Python Localhost Bridge (Pandas / TA-Lib / AkShare)** |
| **Account, Ads & Privacy** | Login required + ad banners | Login + tracking | **Zero account · Zero ads · Zero relay · 100% local SQLite** |

---

## Core Highlights

### 1. Multi-Market Direct Feeds — Zero Relay, Built-in Proxy
- **Crypto (24/7 WebSocket):** Binance (Spot, USDⓈ-M & COIN-M Futures), OKX (Spot, Perpetual & Expiry), and Bitget (Spot & Futures) — independently toggleable per venue.
- **US Equities (Live WS + Extended Hours):** Yahoo Finance real-time WebSocket, EastMoney US (direct fast route), plus official **Finnhub** and **Alpaca IEX** free-tier WebSocket adapters with built-in step-by-step setup guides and an interactive Alpaca key combiner. Displays dual-line regular + pre/post/overnight moves.
- **China A-Shares (Adjustment-Safe Drawings):** EastMoney direct feed with QFQ/HFQ adjustments where vector drawing coordinates stay anchored cleanly across splits and dividends.
- **In-App HTTP/WS Proxy:** One-click presets for Clash (`:7890`), Surge (`:6152`), and v2rayN (`:10809`) shared across market feeds, push alerts, and update checks while always bypassing `localhost`.

<div align="center">
  <img src="assets/data-sources-and-bridge.png" alt="Locus Data Sources manager and Python Localhost Bridge" width="96%" />
</div>

### 2. High-FPS Charting, SMC / FVG & Synchronized Bar Replay
- **19+ Native Rust Indicators:** SMA, EMA, WMA, Bollinger Bands, VWAP, SuperTrend, EMA Ribbon, Session H/L, Donchian, **Fair Value Gap (FVG)**, **Smart Money Concepts (SMC: BOS/CHoCH, Order Blocks, Swings)**, Volume, MACD, RSI, Relative Strength (RS), KDJ, ATR, OBV, and ADX — computed in Rust (`sv-math`) with zero-copy binary transfer.
- **Full-Timeframe Local Bar Replay:** Pick any historical bar, step or play forward across synchronized panes, practice with a built-in paper trading account, and copy crisp snapshots (`⌘⇧S`).

<div align="center">
  <img src="assets/replay-and-journal.gif" alt="Locus synchronized Bar Replay and interactive charting demo" width="96%" />
</div>

### 3. Local Trade Plans, 7-Channel Direct Push & Trade Journal
- **Background Tray Monitoring:** Build multi-condition Entry, Stop-Loss, and Take-Profit plans anchored to prices, indicators, or drawings. Closing the main window keeps active plans running quietly in the system tray.
- **Direct Mobile & Webhook Delivery (No Relay Server):** Send alerts straight from your device to **Telegram Bot**, **Feishu / Lark**, **DingTalk**, **WeCom**, **Discord**, **Bark (iOS)**, or any **Custom JSON Webhook** — complete with an offline setup guide for every channel.
- **Built-in Trade Journal & Portable Backups:** Record R-multiples, tags, notes, and embedded chart snapshots; export/restore portable local `.json` backups (API keys and push tokens are strictly excluded by design).

<div align="center">
  <img src="assets/alerts-and-push.png" alt="Locus Trade Plans, Push Channels, and Journal" width="96%" />
</div>

### 4. Skip Pine Script — Stream Python Studies Directly to 120fps Charts
Connect any local Python script on `http://127.0.0.1:8787` implementing `/bars`, `/symbols`, and `/studies` to overlay custom Pandas, TA-Lib, AkShare, or DuckDB signals and Buy/Sell markers onto Locus charts. Export the zero-dependency starter script directly inside **Settings → Data Sources → Local Bridge** or inspect [docs/examples/locus_bridge_example.py](docs/examples/locus_bridge_example.py).

### 5. Dark & Light Themes + In-App Update Checks
Switch seamlessly between Dark and Light themes, Chinese and English UI, and Red-Up / Green-Up conventions. Check for new official releases anytime inside **Settings → Check for Updates** (standard GitHub Releases metadata check, zero telemetry, optional silent launch check).

<div align="center">
  <img src="assets/light-theme.png" alt="Locus Light Theme single-pane workspace" width="96%" />
</div>

---

## Download & Installation

1. Download the latest **macOS Universal DMG** (supports both Apple Silicon M1–M4 and Intel Macs) from [GitHub Releases](https://github.com/HZXJason/Locus/releases/latest).
2. Open the `.dmg` and drag **Locus.app** into **Applications**.
3. Launch Locus, review the offline legal & privacy overview, select your markets in the 1-step onboarding dialog, and start charting.

> [!NOTE]
> **Platform Availability:** Official prebuilt binaries currently ship for **macOS Universal** (Apple Developer ID signed & notarized). Official Windows and Linux installers are on the roadmap.

---

## Privacy & Security Principles

- **Local-First by Default:** No Locus account, no publisher cloud sync, no market-data relay server, no ad SDK, no telemetry, and no automatic crash uploads.
- **Non-Execution Boundary:** Locus **never** executes, routes, or modifies orders and never holds funds. Entry/SL/TP alerts are informational notifications only.
- **Credential Hygiene:** API keys, optional proxy URLs, and push tokens are currently stored in local SQLite (`locus.sqlite`) without application-layer encryption. **Use read-only market data keys only — never enter trading, withdrawal, or wallet private keys.**
- **Backup Isolation:** Exported workspace `.json` backups automatically exclude all API keys and push webhook tokens.

---

## Roadmap

- [x] **v0.1.0:** macOS Universal release, 3-market direct feeds, 19+ indicators (FVG/SMC), Bar Replay, 7-channel Push, Trade Journal, Python Bridge, and in-app Update Checker.
- [ ] **Next:** Windows & Linux official installers (CI release pipeline).
- [ ] **Next:** OS Keychain / Credential Manager integration for API keys and push tokens.
- [ ] **Next:** Community-voted indicators, drawing tools, and additional market adapters.

> Enjoying Locus? Click **⭐ Star** and **Watch → Custom → Releases** to get notified when new versions and Windows/Linux builds drop!

---

## Legal, License & Support

- [Terms of Use & Software License](docs/legal/TERMS.md) · [Proprietary License](LICENSE)
- [Investment & Alert Risk Disclosure](docs/legal/RISK.md)
- [Privacy Policy](docs/legal/PRIVACY.md)
- [Market Data & Third-Party Services](docs/legal/DATA_SOURCES.md)
- [Third-Party Software Notices](THIRD_PARTY_NOTICES.md)

Official binaries are free to use under the [proprietary license](LICENSE). Original source code is copyright © 2026 Jason (all rights reserved, not open source). Third-party components retain their own licenses.

Publisher: **Jason** (China) · Email: [zixuan_hui@foxmail.com](mailto:zixuan_hui@foxmail.com)  
Please do **not** post API keys, webhook tokens, private account records, or unredacted logs in public GitHub issues.
