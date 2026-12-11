<div align="center">

<img src="assets/locus-icon.png" alt="Locus Logo" width="88" height="88" />

# Locus

**The local-first desktop charting terminal for Crypto, US Equities, and China A-Shares.**

Unlimited multi-pane layouts · Native Rust custom formula engine · Multi-leg trade plans & AI review export · Full-timeframe bar replay · 7-channel direct push<br />
**Free · Native performance · Zero account · Zero ads · Zero relay**

[简体中文](README.md) · **English**

<p>
  <a href="https://github.com/HZXJason/Locus/releases/latest">
    <img src="https://img.shields.io/github/v/release/HZXJason/Locus?style=flat-square&color=10b981&label=Download" alt="Latest Release" />
  </a>
  <a href="https://github.com/HZXJason/Locus/releases/latest">
    <img src="https://img.shields.io/badge/macOS-Universal%20%C2%B7%20Notarized-0f172a?style=flat-square&logo=apple&logoColor=white" alt="macOS Universal" />
  </a>
  <a href="https://github.com/HZXJason/Locus/releases/latest">
    <img src="https://img.shields.io/badge/Windows-x64%20(NSIS%20%2F%20MSI)-1d4ed8?style=flat-square&logo=windows11&logoColor=white" alt="Windows x64" />
  </a>
  <a href="docs/legal/PRIVACY.md">
    <img src="https://img.shields.io/badge/Local--First-Zero%20Account%20%C2%B7%20Zero%20Telemetry-0284c7?style=flat-square" alt="Local-First" />
  </a>
  <a href="LICENSE">
    <img src="https://img.shields.io/badge/License-Free%20Proprietary%20Binary-475569?style=flat-square" alt="License" />
  </a>
</p>

<h3>
  <a href="https://github.com/HZXJason/Locus/releases/latest">⬇️ Download for macOS &amp; Windows</a>
  &nbsp;&nbsp;·&nbsp;&nbsp;
  <a href="#highlights">✨ What's New in v0.2.7</a>
  &nbsp;&nbsp;·&nbsp;&nbsp;
  <a href="CHANGELOG.md">📋 Changelog</a>
  &nbsp;&nbsp;·&nbsp;&nbsp;
  <a href="https://github.com/HZXJason/Locus/discussions">💬 Discussions</a>
</h3>

<br />

<img src="assets/hero-workspace.png" alt="Locus multi-market 2x2 charting workspace with BTCUSDT SMC/FVG, NVDA, 600519, and SPY" width="100%" />

</div>

<br />

<a id="highlights"></a>

## ✨ What's New in v0.2.7

> [!TIP]
> **Locus v0.2.7 is out now for macOS Universal (Apple-notarized) and Windows x64 (NSIS / MSI)** — [Download from GitHub Releases](https://github.com/HZXJason/Locus/releases/tag/v0.2.7)

### New in 0.2.7

Live intraday candle updates, more reliable hourly history pagination, an optional countdown below the price label, and paper entry arrows in replay that follow your candle colors. Unknown or partial volume remains distinct from complete volume; history availability depends on the provider.

<table>
  <tr>
    <td width="50%" valign="top">
      <h4>🧮 Native Rust Custom Formula Engine</h4>
      Write and run TongDaXin / Pine-style custom indicators natively inside Locus with an in-app editor, custom inputs, <code>DRAWICON</code> / <code>DRAWTEXT</code> / <code>NODRAW</code> directives, overlay &amp; sub-pane plotting, and SQLite backup persistence.
    </td>
    <td width="50%" valign="top">
      <h4>📐 Per-Indicator Scaling &amp; Free Vertical Pan</h4>
      Set each indicator's scale mode independently (Follow Price / No Scale / Own Scale), pan vertically freely across the canvas, and toggle on-chart overlay text labels (<code>FVG</code> / <code>SMC</code> / <code>AVWAP</code> / <code>POC</code>) to stay clutter-free.
    </td>
  </tr>
  <tr>
    <td width="50%" valign="top">
      <h4>🎯 Multi-Leg Trade Plans &amp; AI Review Export</h4>
      Plan initial sizing, conditional scale-ins, unified stop-loss, and tiered take-profits with live R:R &amp; price-ladder risk checks; reconcile per-leg fills and export ready-to-paste ChatGPT / Claude / Gemini coaching bundles.
    </td>
    <td width="50%" valign="top">
      <h4>⚡️ Everyday Charting &amp; Workspace Polish</h4>
      Sticky per-tool drawing styles, a TradingView-style New-Tab workspace template launcher, labeled topbar actions for Indicators &amp; New Trade Plan, and a one-click watchlist star inside Symbol Search.
    </td>
  </tr>
</table>

---

## Why Locus?

Most traders juggle four tools at once — paying monthly subscriptions for split panes, extra indicators, intraday bar replay, custom scripts, or webhook alerts. **Locus combines Crypto, US equities, and China A-shares into one fast, native Rust + Tauri desktop terminal with zero artificial paywalls.**

| Capability | TradingView (Free Tier) | Broker / Exchange Web UI | **Locus (Free Desktop)** |
| :--- | :---: | :---: | :---: |
| **Desktop Platforms** | Browser / web wrapper | Vendor-locked | **macOS Universal (Notarized) + Windows x64 Native** |
| **Multi-Pane &amp; Multi-Screen Sync** | 1 chart only (paid splits) | Siloed by venue | **1–8 tiled panes + template tabs + detached window sync** |
| **Indicators &amp; Independent Scales** | Max 2 | Limited built-ins | **Unlimited (19+ built-ins incl. FVG, SMC + per-indicator scale)** |
| **Custom Formulas &amp; Quant Bridge** | Closed Pine Script | Not extensible | **Built-in Rust Formula Editor + Python Localhost Bridge** |
| **Intraday Bar Replay** | Paid subscription | Rarely supported | **All timeframes + multi-pane sync + paper practice** |
| **Trade Plans, Push &amp; Journal** | 1–2 alerts; webhooks paid | Proprietary app only | **Multi-leg risk plans + 7 direct push channels + AI review export** |
| **Cross-Market Coverage** | Delayed/paid equity feeds | Single market | **Crypto + US (Pre/Post/Overnight) + CN (Adjustment-safe)** |
| **Account, Ads &amp; Privacy** | Login required + ad banners | Login + tracking | **Zero account · Zero ads · Zero relay · 100% local SQLite** |

---

## Core Capabilities

### 1. Multi-Market Direct Feeds — Zero Relay, Built-in Proxy

- **Crypto (24/7 WebSocket):** **Binance** (Spot, USDⓈ-M & COIN-M Futures), **OKX** (Spot, Perpetual & Expiry), and **Bitget** (Spot & Futures), independently toggleable per venue.
- **US Equities (Live WS + Extended & Overnight Sessions):** Yahoo Finance real-time WebSocket, EastMoney US direct fast route, plus official **Finnhub** and **Alpaca IEX** free-tier WebSocket adapters with built-in setup guides and an Alpaca key combiner. Supports dual-line Regular + Pre/Post/Overnight quotes and overnight intraday bars.
- **China A-Shares (Adjustment-Safe Drawings):** EastMoney direct feed with QFQ/HFQ adjustments where vector drawing anchors stay accurate across splits and dividends.
- **In-App HTTP/WS Proxy:** One-click presets for Clash (`:7890`), Surge (`:6152`), and v2rayN (`:10809`) shared across feeds, push alerts, and update checks while always bypassing `localhost`.

<div align="center">
  <img src="assets/data-sources-and-bridge.png" alt="Locus Data Sources manager and Python Localhost Bridge" width="96%" />
</div>

### 2. Native Rust Performance — Custom Formulas, SMC / FVG &amp; Synchronized Replay

- **In-App Custom Formula Editor:** Author TongDaXin / Pine-style studies executed natively in Rust (`sv-math`), with custom parameters, plotting directives (`DRAWICON`, `DRAWTEXT`, `NODRAW`), live chart binding, and backup persistence.
- **19+ Built-in Indicators &amp; Flexible Scaling:** SMA, EMA, WMA, Bollinger Bands, VWAP / AVWAP, SuperTrend, EMA Ribbon, Session H/L, Donchian, **Fair Value Gap (FVG)**, **Smart Money Concepts (SMC: BOS/CHoCH, Order Blocks, Swings)**, Volume, MACD, RSI, RS, KDJ, ATR, OBV, and ADX — with independent per-indicator scaling and optional on-chart text labels.
- **Full-Timeframe Local Bar Replay:** Step or play across synchronized panes from any historical bar, practice with a built-in paper account, and capture crisp snapshots (`⌘⇧S` / `Ctrl+Shift+S`).

<div align="center">
  <img src="assets/replay-and-journal.gif" alt="Locus synchronized Bar Replay and interactive charting demo" width="96%" />
</div>

### 3. Multi-Leg Trade Plans, Pre-Trade Risk, 7-Channel Push &amp; AI Review Export

- **Multi-Leg Trade Plans &amp; Risk Calculator:** Combine initial sizing, multiple conditional **Scale-In** legs, a unified protective **Stop-Loss**, and tiered **Take-Profit** targets; benchmark against your persisted **Account Equity &amp; Max Risk %** with conservative R:R, full-position breakeven, and an interactive price ladder before saving.
- **Background Tray + 7 Direct Push Channels:** Active plans continue monitoring in the system tray after closing the main window, delivering alerts straight from your machine to **Telegram Bot**, **Feishu / Lark**, **DingTalk**, **WeCom**, **Discord**, **Bark (iOS)**, or any **Custom JSON Webhook**.
- **Leg-Level Trade Journal &amp; AI Review Export:** Reconcile planned vs. actual fills per leg with automatic deviation tracking (slippage, skipped scale-ins, early exits, SL violations, R-multiples), then copy a bilingual coaching prompt bundle for ChatGPT / Claude / Gemini or export structured JSON (`locus.ai-review.v1`).

<div align="center">
  <img src="assets/alerts-and-push.png" alt="Locus Trade Plans, Push Channels, and Journal" width="96%" />
</div>

### 4. Python Localhost Bridge — Stream Quant Signals to 120fps Charts

Beyond the built-in formula engine, connect any local Python service on `http://127.0.0.1:8787` implementing `/bars`, `/symbols`, and `/studies` to stream Pandas, TA-Lib, AkShare, or DuckDB overlays and Buy/Sell markers onto Locus charts. Export the zero-dependency starter script from **Settings → Data Sources → Local Bridge** or inspect [docs/examples/locus_bridge_example.py](docs/examples/locus_bridge_example.py).

### 5. Refined Workspace Ergonomics &amp; Dark / Light Themes

- **High-Frequency Details:** Per-tool sticky drawing styles, New-Tab saved workspace template launcher, one-click watchlist star inside Symbol Search, and free vertical chart panning.
- **Themes &amp; In-App Updates:** Switch effortlessly between Dark/Light themes, Chinese/English UI, and Red-Up/Green-Up color schemes; check official releases anytime via **Settings → Check for Updates** (zero telemetry).

<div align="center">
  <img src="assets/light-theme.png" alt="Locus Light Theme single-pane workspace" width="96%" />
</div>

---

<a id="download"></a>

## ⬇️ Download &amp; Installation

Get the latest official installer from [GitHub Releases](https://github.com/HZXJason/Locus/releases/latest):

| Platform | Recommended Installer | System Requirements | Signing &amp; Verification |
| :--- | :--- | :--- | :--- |
| **macOS Universal** | `Locus_x.y.z_universal.dmg` | Apple Silicon (M1–M4) &amp; Intel Macs | **Apple Developer ID signed &amp; notarized** — drag **Locus.app** to **Applications** and launch directly |
| **Windows x64** | `Locus_x.y.z_x64-setup.exe` (recommended)<br />`Locus_x.y.z_x64_en-US.msi` | Windows 10 / 11 64-bit (uses system WebView2) | Currently unsigned; if SmartScreen prompts, verify the release `SHA-256` and choose **More info → Run anyway** |

> [!NOTE]
> **Seamless Upgrades:** Replacing your previous installation preserves all local drawings, custom formula indicators, workspace templates, trade plans, journal entries, and settings automatically (SQLite migrates seamlessly).

---

## Privacy &amp; Security Principles

- **Local-First by Default:** No Locus account, no publisher cloud sync, no market-data relay server, no ad SDK, no telemetry, and no automatic crash uploads.
- **Non-Execution Boundary:** Locus **never** executes, routes, or modifies orders and never holds funds. Trade plan alerts are informational only.
- **Credential Hygiene:** API keys, optional proxy URLs, and push tokens are currently stored in local SQLite (`locus.sqlite`) without application-layer encryption. **Use read-only market data keys only — never enter trading, withdrawal, or wallet private keys.**
- **Backup Isolation:** Exported workspace `.json` backups automatically exclude all API keys and push webhook tokens.

---

## Roadmap

- [x] **v0.1.0:** macOS Universal release, 3-market direct feeds, 19+ indicators (FVG/SMC), Bar Replay, 7-channel Push, Trade Journal, Python Bridge, and in-app Update Checker.
- [x] **v0.1.1:** US overnight intraday K-lines, US daily/weekly/monthly bar recovery, and EastMoney US timezone/holiday fixes.
- [x] **v0.2.0:** **Official Windows x64 installers (NSIS / MSI)**, multi-leg trade plans &amp; pre-trade risk calculator, leg-level journal reconciliation, and one-click **AI Review Export**.
- [x] **v0.2.7:** **Native Rust custom formula indicator engine &amp; in-app editor**, per-indicator scaling, free vertical pan, sticky drawing styles, new-tab template launcher, optional overlay labels, and quick watchlist star in search.
- [ ] **Next:** Official Linux CI builds and installers.
- [ ] **Next:** OS Keychain / Windows Credential Manager integration for local secrets.
- [ ] **Ongoing:** Community-driven formula functions, indicators, drawing tools, and market adapters.

> Enjoying Locus? Click **⭐ Star** and **Watch → Custom → Releases** to get notified whenever new versions drop!

---

## Legal, License &amp; Support

[Terms of Use &amp; Software License](docs/legal/TERMS.md) · [Proprietary License](LICENSE) · [Investment &amp; Alert Risk Disclosure](docs/legal/RISK.md) · [Privacy Policy](docs/legal/PRIVACY.md) · [Market Data &amp; Third-Party Services](docs/legal/DATA_SOURCES.md) · [Third-Party Software Notices](THIRD_PARTY_NOTICES.md)

Official binaries are free to use under the [proprietary license](LICENSE). Original source code is copyright © 2026 Jason (all rights reserved, not open source). Third-party components retain their own licenses.

Publisher: **Jason** (China) · Email: [zixuan_hui@foxmail.com](mailto:zixuan_hui@foxmail.com)  
Please do **not** post API keys, webhook tokens, private account records, or unredacted logs in public GitHub issues.
