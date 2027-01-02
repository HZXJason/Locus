<div align="center">

<img src="assets/locus-icon.png" alt="Locus Logo" width="88" height="88" />

# Locus

**The local-first desktop charting terminal for crypto, US equities, China A-shares and futures.**

Multi-pane charts · Order flow & volume profiles · Native Rust formula engine · Multi-leg trade plans & AI review export · Full-timeframe bar replay · 7-channel direct push<br />
**Free · Native performance · No Locus account · Zero ads · Zero relay**

[简体中文](README.md) · **English**

<p>
  <a href="https://github.com/HZXJason/Locus/releases/latest">
    <img src="https://img.shields.io/github/v/release/HZXJason/Locus?style=flat-square&color=10b981&label=Download" alt="Latest Release" />
  </a>
  <a href="https://github.com/HZXJason/Locus/releases/latest">
    <img src="https://img.shields.io/badge/macOS-Apple%20Silicon%20%C2%B7%20Notarized-0f172a?style=flat-square&logo=apple&logoColor=white" alt="macOS Apple Silicon" />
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
  <a href="https://github.com/HZXJason/Locus/releases/latest">⬇️ Download for macOS &amp; Windows + Linux preview</a>
  &nbsp;&nbsp;·&nbsp;&nbsp;
  <a href="#highlights">✨ What's New in v0.5.6</a>
  &nbsp;&nbsp;·&nbsp;&nbsp;
  <a href="CHANGELOG.md">📋 Changelog</a>
  &nbsp;&nbsp;·&nbsp;&nbsp;
  <a href="https://github.com/HZXJason/Locus/discussions">💬 Discussions</a>
  &nbsp;&nbsp;·&nbsp;&nbsp;
  <a href="https://locuschart.com/">Website</a>
</h3>

<p>
  <strong>QQ group</strong> <code>1140331555</code>
  &nbsp;&nbsp;·&nbsp;&nbsp;
  <a href="https://t.me/+YIHaOd-o5bphNzNl">Telegram</a>
  &nbsp;&nbsp;·&nbsp;&nbsp;
  <a href="https://discord.gg/uD2xf4rhFG">Discord</a>
</p>

<br />

<img src="assets/hero-workspace.png" alt="Locus demo with simulated data, multi-market 2x2 charting workspace with BTCUSDT SMC/FVG, NVDA, 600519, and SPY" width="100%" />

</div>

<br />

<a id="highlights"></a>

## ✨ v0.5.6 · Symbol search, trading calendars and the futures tape

- **Symbol search** Search opens and highlights rows more smoothly in large symbol lists.
- **Historical data** Fixed a one-day shift in US daily CSV imports. Aligned trading days across charts, replay and indicators for selected FX and CFD feeds. Reimport affected date-only files. Explicit timestamps are preserved.
- **Charts** Fixed Pine signal markers compressing panes such as KDJ and clipping labels. Try two new three-chart layouts, drag settings windows and right-click to finish drawing.
- **Futures tape** View volume changes between quotes for supported futures contracts. A single snapshot can include several trades. Opening and closing activity is estimated from changes in open interest and trade direction.
- **Large trades** Enable “Show large trades” and set a minimum lot count per contract or a multiple of the prior trading day’s average volume change. The average uses locally cached snapshots and may reflect an incomplete session.
- **Order flow** Enable sound alerts to follow changes in order flow while looking elsewhere on the chart.
- **Intervals and imports** MT5 supports two-minute bars. Import your own one-minute and five-minute mainland futures CSVs. Supply a preassembled continuous series when needed. Offline bars stay separate from live data.
- **Watchlists and analysis** Added watchlist categories, turnover where supplied by the feed, Range RSI, filtered IIO, Fibonacci alert templates and bulk plan deletion.

## v0.5.4 · Footprint CVD, moving cost distribution and replay by date

- **Order flow** Add Footprint CVD to a regular candlestick chart to track the net volume of buys and sells. It starts at the visible range and resets after gaps. The feed must supply trade direction. An ≈ marks estimates or partial data. On a footprint chart, drag the Σ Δ heading to move the volume profile to the other side.
- **Moving cost distribution** Add CYQ and move the crosshair to see estimated costs and the share in profit at that bar. The estimate uses loaded prices and volume and assumes long positions. On a continuous futures chart, you can start at the first session after a roll.
- **Bar replay** Jump to a date or load earlier bars while choosing your replay starting point. On a 5-minute chart, choose Go to date and click a candle on that day. History depends on your feed. Replay keeps the existing data if it cannot verify the source or price adjustment.
- **Offline history** Paste multiple symbols into Download history or choose a watchlist. Pick intervals for mainland Chinese stocks, US stocks and Binance spot separately. Check the stored dates before selecting a library for your chart. Enable Yahoo Finance first for US stocks.
- **Feeds and workspace** Added read-only biquote, Gate CFD and Gate Stocks feeds with price and volume limitations shown for each. Gate Stocks uses live data only. Browse indicators by group and use saved chart settings in replay practice.
- **Formulas and backtests** Improved Pine input previews, array handling and TDX debugging. Preview and save a separate v5 copy of supported simple Pine v4 moving averages. Backtests handle fractional lots and partial fills more accurately. A reversal entry below the minimum tradable size no longer closes an existing position.

## v0.5.3 · Pine array compatibility and replay trading improvements

- Fixed cases where Pine scripts read the wrong array slice inside a loop.
- Improved drawing array copies and editor hints for diagnosing script errors.
- Improved indicator handling in replay trading and when restoring workspaces.

## v0.5.2 · Custom interval history and backtests (Apple silicon required on Mac)

- **Custom intervals.** Scroll back across trading days on 4-minute charts and other custom intervals. This also works for newly added symbols. Locus builds candles from the same feed and respects session breaks, market closes and trading day boundaries. How far back you can go depends on the history your feed provides and the data stored locally.
- **Chart backtests.** Run a strategy template on a chart, inspect individual trades and compare parameter settings. Backtests use historical data and never send orders to your broker.
- **macOS.** Starting with 0.5.2, Locus requires an Apple M-series chip on macOS. Intel Mac users can stay on [0.5.1](https://github.com/HZXJason/Locus/releases/tag/v0.5.1).
- **Market connections.** Sign-in and reconnection are improved for Futu OpenD and Longbridge. Find Hong Kong stocks by code, Chinese name or English name.
- **Charts.** Customize order flow trade bubbles. Comparison symbols align more closely in time, and switching intervals during replay preserves the replay cutoff.

**Linux preview.** For Ubuntu 24.04 x86_64 desktops, download the [installer](https://github.com/HZXJason/Locus/releases/download/v0.5.2/Locus_0.5.2_amd64.deb) and [checksum](https://github.com/HZXJason/Locus/releases/download/v0.5.2/Locus_0.5.2_amd64.deb.sha256). In the download directory, run `sha256sum -c Locus_0.5.2_amd64.deb.sha256`. If verification succeeds, run `sudo apt install ./Locus_0.5.2_amd64.deb`. Install updates manually. Saving credentials requires a Secret Service provider such as GNOME Keyring. MT5 is unavailable on Linux.

## v0.5.1 · Faster chart switching, local paper trading and market connections

- **Chart tabs.** Your five most recent chart tabs can keep receiving quotes and retain their zoom and indicators. Background charts pause drawing. When you open a sixth chart or resources run low, Locus releases the least recently viewed background chart first. If you leave a chart during Bar Replay, it reloads market data when you return.
- **Paper trading.** Open “Trade → Paper Trading” to practice placing, changing and canceling orders on your chart. Each settlement currency starts with 100,000 in virtual funds. The local simulator uses the latest valid trade price and 1× net positions, with no fees or queue simulation. Disconnecting or quitting preserves positions and orders. Matching resumes with fresh quotes only. Orders never reach a broker.
- **Market connections.** Manage data accounts and compare crypto, US stock and A-share feeds in “Market Connections”. The time in milliseconds measures the connection check. Quote delays depend on your provider and data permissions. Find custom API and proxy settings under “APIs & proxy”.
- **Replay.** The toolbar now has one Replay menu. Choose “Bar Replay” to pick a starting candle on the chart, or “Replay trading” to start or resume a historical practice session. Replay records stay separate from your paper trading account.
- **Watchlists.** Choose which columns to show and create alerts for symbols with live feeds across a watchlist group. Keep Locus running for local monitoring. Sleep or network outages can interrupt alerts.

**Linux preview.** For Ubuntu 24.04 x86_64 desktops, download the [installer](https://github.com/HZXJason/Locus/releases/download/v0.5.1/Locus_0.5.1_amd64.deb) and [checksum](https://github.com/HZXJason/Locus/releases/download/v0.5.1/Locus_0.5.1_amd64.deb.sha256). In the download directory, run `sha256sum -c Locus_0.5.1_amd64.deb.sha256`. If verification succeeds, run `sudo apt install ./Locus_0.5.1_amd64.deb`. Install updates manually. Saving credentials requires a Secret Service provider such as GNOME Keyring. MT5 is unavailable on Linux.

The universal macOS build supports Apple silicon and Intel. On Windows x64, keep your existing installer format (EXE or MSI). The Windows installers have no Authenticode signature. Check SHA-256 before installing manually. In-app update packages are signed separately.

## v0.5.0 · Replay trading, TongDaXin formulas and custom stock screens

- **Replay trading.** Practice entries, partial exits and blind sessions on historical candles. Open “Bar Replay → Replay trading”. Start at the cursor, pick a time or draw a random sample from a watchlist group. Hide the symbol, pause and resume, then review fills, net P&L and drawdown. Sessions stay on this device, outside regular backups. Simulated orders never reach a broker.
- **TongDaXin formulas.** Paste plain-text TDX formulas, set parameters and plot studies on the chart or in a separate pane. Open “Indicators → Custom → New Formula”, choose “TongDaXin” and try the KDJ example. Supported features include selected drawing functions, confirmed higher-timeframe data and local studies. A linked study is a snapshot. Link it again to pick up changes. Encrypted files and some functions that use future data are unsupported.
- **Formula screens.** Screen stocks with TongDaXin or Locus formulas and see which symbols were skipped and why. In “Stock Screener → Formula screen”, select “TongDaXin → Screen” and try `XG:C>MA(C,20);` to find closes above the 20-day moving average. The screen uses cached, closed, unadjusted daily bars. “Fetch bars and run” draws on your provider quota. Enable TongDaXin under “Connections → A shares” for the Shanghai and Shenzhen catalog. Daily bars still come from your chosen feed.
- **Fills and results.** Check the currency, tick size, quantity step, multiplier, flat fee per fill and slippage before starting. The simulation uses single-currency linear P&L and a 1× net position. Market orders fill at the next execution bar’s open. If a bar hits both protective levels on an existing position, the stop takes priority. Rewinding is read-only. Open positions are marked at the current close when you finish. Drawdown uses closing equity on each execution bar and can miss intrabar moves.
- **Alerts.** Edit conditions, expiration, cooldown and notification channels. Fixed an off-by-one error in indicator movement alerts when a quote arrives outside the session. Rearm completed alerts and confirm the price basis if prompted. Local monitoring requires Locus to stay open. Sleep, network outages and notification permissions can interrupt alerts.
- **Connections and options.** Set up TqSdk under “Market Connections → CN Futures” and search for commodity options by product or month, for example `期权 甲醇` for methanol. Coverage depends on the provider and account permissions. Improved connection diagnostics and HTTP and WebSocket proxy handling. Allow about two seconds for system proxy changes to reach new connections. Reconnect existing sessions. PAC scripts are unsupported.
- **Charts and updates.** Long and short position drawings now set the entry on release. Transparent histogram bars no longer displace labels. Improved watchlist group dragging and Windows window controls. The update window can show release highlights and a developer announcement. Save edits before updating.

**Linux preview.** For Ubuntu 24.04 x86_64 desktops, download the [installer](https://github.com/HZXJason/Locus/releases/download/v0.5.0/Locus_0.5.0_amd64.deb) and [checksum](https://github.com/HZXJason/Locus/releases/download/v0.5.0/Locus_0.5.0_amd64.deb.sha256). In the download directory, run `sha256sum -c Locus_0.5.0_amd64.deb.sha256`. If verification succeeds, run `sudo apt install ./Locus_0.5.0_amd64.deb`. Install updates manually. Saving credentials requires a Secret Service provider such as GNOME Keyring. MT5 is unavailable on Linux.

The universal macOS build supports Apple silicon and Intel. On Windows x64, keep your existing installer format (EXE or MSI). The Windows installers have no Authenticode signature. Check SHA-256 before installing manually. In-app update packages are signed separately.

## v0.4.10 · Smoother live charts, more accurate formula replay and better update recovery

- **Live quotes.** The last price moves smoothly on the chart. When quotes arrive in bursts, Locus skips stale frames. Indicators and alerts still use actual quotes. Fixed a case where an open candle could stop updating after a brief interruption.
- **Smart label placement.** In the settings for a custom indicator that draws labels, set “Smart label placement” to “On”. For example, a swing-high label can move clear of candles and the indicator’s lines, dots and other labels while keeping the same time and price. Choose “Follow formula” to restore the script’s setting.
- **Formulas and replay.** Improved conditional data requests, drawing loops and long-history replay for Pine formulas. For example, supported multi-timeframe calculations follow the replay cursor when switching from 5-minute to 15-minute bars. Data availability, per-frame drawing limits and memory budgets still apply. Deleting a draft now works even when another draft fails to save at the same time.
- **Trading hours and history.** Corrected the Hong Kong replay clock for the final hour of regular trading and some exceptional sessions. You can select China Futures & Options separately during setup. Improved night sessions and the loading of older minute bars from TongDaXin. More intervals and indicators have Chinese names in the Chinese interface.
- **Updates and workspaces.** Improved recovery of tabs, detached windows and monitors. If a window fails to reopen after an update, retry from the update prompt. When importing a backup, a failed tab check now leaves existing interface preferences intact. Save your work before updating. Local alerts pause while Locus is closed.
- **Connect AI.** If the desktop app does not respond to MCP initialization, the connection reports a timeout after about five seconds. Check that Locus is running and review the Connect AI settings.

**Linux preview.** For Ubuntu 24.04 x86_64 desktops, download the [installer](https://github.com/HZXJason/Locus/releases/download/v0.4.10/Locus_0.4.10_amd64.deb) and [checksum](https://github.com/HZXJason/Locus/releases/download/v0.4.10/Locus_0.4.10_amd64.deb.sha256). In the download directory, run `sha256sum -c Locus_0.4.10_amd64.deb.sha256`. If verification succeeds, run `sudo apt install ./Locus_0.4.10_amd64.deb`. Install updates manually. Saving credentials requires a Secret Service provider such as GNOME Keyring. MT5 is unavailable on Linux.

The universal macOS build supports Apple silicon and Intel. On Windows x64, keep your existing installer format (EXE or MSI). The Windows installers have no Authenticode signature. Check SHA-256 before installing manually. In-app update packages are signed separately.

## v0.4.8 · Fixes for footprint charts, futures sessions and position drawings

- **Footprint charts.** Switching timeframes and reopening a chart now prioritizes visible price levels and reuses recent trades. Footprints also refresh when historical candle times are corrected. The first load and gaps in trade history may still require a download from your provider.
- **Chinese futures.** Improved TongDaXin contract search, continuous series selection and trading dates for night sessions. For example, search for `AL0` and choose Weighted to find the aluminum series. Choose GFEX spreads to view calendar spread bids and asks, then select a month to open that contract. Coverage depends on the feed.
- **Position drawings.** Long and short positions now offer Show labels only on hover. Changing label visibility while replaying bars before entry now preserves saved stop adjustments.

**Linux preview.** For Ubuntu 24.04 x86_64 desktops, download the [installer](https://github.com/HZXJason/Locus/releases/download/v0.4.8/Locus_0.4.8_amd64.deb) and [checksum](https://github.com/HZXJason/Locus/releases/download/v0.4.8/Locus_0.4.8_amd64.deb.sha256). In the download directory, run `sha256sum -c Locus_0.4.8_amd64.deb.sha256`. If verification succeeds, run `sudo apt install ./Locus_0.4.8_amd64.deb`. Install updates manually. Saving credentials requires a Secret Service provider such as GNOME Keyring. MT5 is unavailable on Linux.

The universal macOS build supports Apple silicon and Intel. On Windows x64, keep your existing installer format (EXE or MSI). The Windows installers have no Authenticode signature. Check SHA-256 before installing manually. In-app update packages are signed separately.

## v0.4.7 · More market data, AI connections and chart drawing controls

- **Market data and search.** Configure TongDaXin for mainland China quotes and fund flows, or TqSdk for Chinese commodity options chains. Search for BTC/USDT and filter by exchange and instrument type. Depth, latency, historical coverage and available options depend on your provider and account permissions.
- **Connect an AI client.** In MCP settings, choose a client, enable the market data and analysis tools you need, and follow the connection instructions. For example, ask your client to compare candles across timeframes. Authorize only trusted clients. External AI services process the data you share with them.
- **Drawings.** Click the active tool group again to see its tools. Fib Time Zone measures two points and projects intervals of 0, 1, 2, 3, 5, 8 and beyond from the first point. Trend-Based Fib Time uses a third point as its origin. Adjust bands, baselines and labels separately. Setting background opacity to zero keeps the lines visible.
- **Charts and watchlists.** Customize candle colors and workspace appearance, jump to a time and use compact legends in tiled charts. Drag a main chart indicator handle or a manually ordered watchlist row to preview its destination. Press Esc to cancel. Watchlist transfers preserve symbols and sections.
- **Analysis.** Try the RSI divergence indicator. This release also improves formula execution, replay, position drawings, order book display and hourly history handling.

**Linux preview.** For Ubuntu 24.04 x86_64 desktops, download the [installer](https://github.com/HZXJason/Locus/releases/download/v0.4.7/Locus_0.4.7_amd64.deb) and [checksum](https://github.com/HZXJason/Locus/releases/download/v0.4.7/Locus_0.4.7_amd64.deb.sha256). In the download directory, run `sha256sum -c Locus_0.4.7_amd64.deb.sha256`. If verification succeeds, run `sudo apt install ./Locus_0.4.7_amd64.deb`. Install updates manually. Saving credentials requires a Secret Service provider such as GNOME Keyring. MT5 is unavailable on Linux.

The universal macOS build supports Apple silicon and Intel. On Windows x64, keep your existing installer format (EXE or MSI). The Windows installers have no Authenticode signature. Check SHA-256 before installing manually. In-app update packages are signed separately.

## v0.4.6 · Locus Hub community indicators, legend sorting and timeframe scrolling

- **Browse and install.** Open Indicators → Community and choose Sync once or Sync every 6 hours. Explore 11 open-source indicators without signing in. Search for `hzxjason/atr-rails`, inspect the synthetic chart and source, then install it and add it to a chart. [Browse all indicators](https://locuschart.com/en/hub/)
- **Manage versions.** Locus verifies the signed catalog and downloaded files locally. Installed indicators work offline. Updates preserve versions already in use on charts. Compare versions or edit a copy. A successful sync disables revoked versions. Offline devices learn of revocations when they next sync.
- **Share formulas.** Choose Share to Locus Hub in the formula editor’s script menu, check and preview the files, then export a package and follow the [GitHub contribution guide](https://github.com/HZXJason/Locus-Hub/blob/main/CONTRIBUTING.md). Exporting keeps the files on your device. Direct in-app submission is not available yet.
- **Organize charts.** Drag legend handles to reorder indicators within a pane. Scroll the timeframe bar with the wheel when it overflows. The selected interval stays in view. Adjust line visibility independently of background opacity to keep a shaded area without its outline.

**Linux preview.** For Ubuntu 24.04 x86_64 desktops, download the [installer](https://github.com/HZXJason/Locus/releases/download/v0.4.6/Locus_0.4.6_amd64.deb) and [checksum](https://github.com/HZXJason/Locus/releases/download/v0.4.6/Locus_0.4.6_amd64.deb.sha256). In the download directory, run `sha256sum -c Locus_0.4.6_amd64.deb.sha256`. If verification succeeds, run `sudo apt install ./Locus_0.4.6_amd64.deb`. Install updates manually. Saving credentials requires a Secret Service provider such as GNOME Keyring. MT5 is unavailable on Linux.

The universal macOS build supports Apple silicon and Intel. On Windows x64, keep your existing installer format (EXE or MSI). The Windows installers have no Authenticode signature. Check SHA-256 before installing manually. In-app update packages are signed separately.

[Release notes and downloads](https://github.com/HZXJason/Locus/releases/tag/v0.4.6)

## v0.4.5 · Stock screening, quick alerts and indicator styling

- **Screen stocks.** Filter a watchlist using quote snapshots or daily technicals. For example, look for stocks closing above their 20-day moving average. Connect Longbridge or Futu OpenD to use broker screens, subject to market permissions and rate limits.
- **Quick alerts.** Pick a chart price and set an upper alert, a lower alert or both. Hold Shift and drag to measure a move. Trade plans can use conditions from different timeframes.
- **Indicator styling.** Set Bollinger fill opacity to 0% to keep only the lines. Adjust custom indicator strokes independently of fills. This release also corrects Chan pen extensions.
- **Pine libraries.** Open Pine libraries from the formula editor’s script menu to inspect built-in versions or install local source. Saved indicators retain their local dependencies. Only a subset of Pine syntax and libraries is supported. No code is downloaded automatically.
- **Background monitoring.** Keep active plans and alerts running when the main window closes. On Windows, request that the PC stay awake on AC power. Locus can try to reconnect to the same MT5 account after wake. Monitoring stops during sleep or when you quit.

**Linux preview.** For Ubuntu 24.04 x86_64 desktops, download the [installer](https://github.com/HZXJason/Locus/releases/download/v0.4.5/Locus_0.4.5_amd64.deb) and [checksum](https://github.com/HZXJason/Locus/releases/download/v0.4.5/Locus_0.4.5_amd64.deb.sha256). In the download directory, run `sha256sum -c Locus_0.4.5_amd64.deb.sha256`. If verification succeeds, run `sudo apt install ./Locus_0.4.5_amd64.deb`. Install updates manually. Saving credentials requires a Secret Service provider such as GNOME Keyring. MT5 is unavailable on Linux.

[Release notes and downloads](https://github.com/HZXJason/Locus/releases/tag/v0.4.5)

## v0.4.4 · MT5 quotes, Pine indicators and credential protection

- **Connect MT5.** Sign in to MT5 on Mac or Windows, select MT5 in Market connections, connect the current account and refresh symbols. Filter search by MT5 to see visible Market Watch instruments. Locus reads market data only and tries to reconnect to the same account on restart.
- **Quote updates.** Charts and trade plans sample local MT5 quotes about every 80 ms. Watchlist-only rows use 240 ms. The price line can move before the next candle arrives. Snapshots may skip intermediate changes. Trade prints and depth depend on broker and instrument permissions.
- **[Pine indicators](docs/pine-input.md)** Paste a supported Pine v5 or v6 indicator, such as a moving average crossover, into the custom formula editor. Include the version directive. Preview the result and inspect the translation while keeping the original. Check history coverage and sessions when comparing timeframes.
- **Local credentials.** Feed API keys and notification settings are encrypted locally with a key held in the system credential store. Keep that store available. This release also improves indicator replay, cross-timeframe loading and Windows typography.

**Linux preview.** For Ubuntu 24.04 x86_64 desktops, download the [installer](https://github.com/HZXJason/Locus/releases/download/v0.4.4/Locus_0.4.4_amd64.deb) and [checksum](https://github.com/HZXJason/Locus/releases/download/v0.4.4/Locus_0.4.4_amd64.deb.sha256). In the download directory, run `sha256sum -c Locus_0.4.4_amd64.deb.sha256`. If verification succeeds, run `sudo apt install ./Locus_0.4.4_amd64.deb`. Install updates manually. Saving credentials requires a Secret Service provider such as GNOME Keyring. MT5 is unavailable on Linux.

[Release notes and downloads](https://github.com/HZXJason/Locus/releases/tag/v0.4.4)

## ✨ v0.4.3 · Multi-chart data, indicator loading and trade plans

- **Multiple charts.** Charts on different timeframes can share identical data requests. Locus retries temporary timeouts and waits for memory when several charts load together. If adding a study runs into memory pressure, existing indicators such as MACD can keep updating.
- **Volume controls.** In a split layout, choose **Candlestick settings → Hide main chart volume in all panes**. New panes inherit the active chart’s setting. Separate volume indicators stay visible.
- **Weekly and monthly A-share history.** For supported Shanghai and Shenzhen stocks on the Sina feed, Locus checks overlapping candles before extending the chart with older daily data. For adjusted charts, it adjusts each trading day before grouping the candles.
- **Trade plans.** In the advanced editor, the comparison and target lists stay inside the dialog. Long formula names leave room for the output name. Hover for the full label or press Esc to close the list and keep editing.

[Release notes and downloads](https://github.com/HZXJason/Locus/releases/tag/v0.4.3)

## v0.4.2 · Smoother chart zoom and higher refresh rates on Mac

Each scroll of the mouse wheel zooms the chart over about 150 milliseconds. Keep scrolling to zoom further, or reverse the wheel to change direction immediately.

- **Follow the latest bars.** Scroll normally to keep the right edge in place.
- **Inspect a past move.** Point at a candle and hold **Ctrl** on Windows or **⌘** on Mac while scrolling to keep that time under the pointer.
- **Skip the transition.** Enable reduced motion in your system settings for instant wheel zoom.

**More watchlist groups than space?** Hold and drag any group tab or the gap between tabs to slide the row left or right. Release, then click the group you want. Dragging keeps your selection and sort order intact.

On supported Macs, the main window and detached charts use higher refresh rates automatically. Windows continues to use WebView2 for frame scheduling. Actual frame rates depend on the display, system power settings and chart workload.

[Release notes and downloads](https://github.com/HZXJason/Locus/releases/tag/v0.4.2)

## v0.4.1 · In-app updates and custom proxy routing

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

[Release notes and downloads](https://github.com/HZXJason/Locus/releases/tag/v0.4.1)

## v0.4.0 · Order flow, market connections and 387 built-in formulas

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
- **IBKR, MT5 and Rithmic** — Run TWS or IB Gateway for IBKR. Connect to the signed-in MT5 desktop terminal. Only **Rithmic Test** is available. Select the next expiry when rolling contracts.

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

Preview edits in a side pane or floating window. Each formula supports up to 256 inputs. Paste supported Pine v5 and v6 indicators directly.

**Check simulated fills.** In **Portfolio & grid**, configure settlement, splits and dividends for supported equities. For Binance spot, select individual trades as the fill source and choose completed UTC dates. Locus downloads and verifies the daily archives so you can inspect partial fills. The model uses whole units of the base asset and a maximum of 31 daily archives across all symbols.

**Watchlists** now support drag reordering, single-row and name-first layouts, and a list of unrecognized symbols or venues during import.

[Release notes and downloads](https://github.com/HZXJason/Locus/releases/tag/v0.4.0) · [Order flow guide](docs/crypto-orderflow.md#crypto-footprints-and-volume-bubbles) · [Broker setup](docs/BROKER_QUOTES.md) (Chinese) · [Pine migration](docs/CUSTOM_FORMULA_AI_GUIDE.md) · [Formula reference](docs/formula-reference.md) (Chinese) · [Backtesting](docs/formula-backtest.md) (Chinese)

<details>
<summary>What's new in v0.3.1</summary>

- **Watchlists** — Drag the left edge to resize, or double-click to reset. Click a flag to pick one of seven colors and filter symbols by color.
- **Charts** — Browse the six existing styles with icons and descriptions, and star favorites. Right-click the slimmer price scale to add a price alert.
- **Indicators** — Browse Favorites, Built-in and Custom. Open **Custom → New Formula** to write a formula, then click the star to save it to Favorites.
- **Gann tools** — Style levels, fans and arcs independently in new Gann squares. Existing drawings keep their linked settings and ratios.
- **Trade plans** — Use quick editing for fixed prices and advanced editing for indicators, drawings or combined conditions. Switching editors keeps your rules.
- **Replay** — Switch timeframes without losing the replay time or paper trades. An unfinished bar shows only the portion played so far.

[Release notes and downloads](https://github.com/HZXJason/Locus/releases/tag/v0.3.1) · [Formula examples](docs/formula-engine-capabilities.md) (Chinese)

</details>

<details>
<summary>v0.3.0 · Smart US feeds, heatmaps, futures and multi-timeframe formulas</summary>

### Smart routing for US stocks works with Yahoo alone

Suppose NVDA closes at **123.62** and trades at **123.87** overnight. The watchlist, chart header and daily price line follow **123.87**, with the overnight move shown separately as **+0.20%**. The daily candle retains its regular-session close of **123.62**.

In **Settings → Market Connections**, select **Smart feeds** for US equities. Start with the built-in Yahoo preset and add feeds as needed.

| What you need | How to set it up |
| --- | --- |
| Quotes, bars and adjustment history | Enable **Yahoo** without an API key. An overnight quote can move the price line before a bar arrives. |
| Keep older trades from moving the price back | **Add Finnhub**. Trades are compared by timestamp. Both feeds update the current one-minute bar. Yahoo confirms the open, volume and final bar. |
| Backup quotes during a pause | **Add Alpaca IEX**. This single-venue feed can supply a fallback price. Its volume stays separate. |
| Check earlier intraday bars | With **Yahoo and Alpaca IEX** enabled and delayed SIP access, Locus can verify bars closed at least 15 minutes ago. Corrections do not reissue alerts. |

Click the **Smart** badge to see the price source and any SIP checks. Move the crosshair to inspect a specific bar. A separate live SIP subscription takes priority when enabled. An active IBKR equity connection supplies all US stock and ETF data until you manually disconnect or restart.

[Smart feeds and manual selection](docs/us-smart-quotes.md) (Chinese)

### What to try in v0.3.0

- **Compare two heatmaps.** Open regular and overnight sessions for the same US watchlist. A tile opens its chart in a new tab, preserving your filters. Heatmaps also cover Shanghai and Shenzhen A-shares, crypto and Chinese futures.
- **Compare futures contracts.** Enable `GC` in IBKR, then search for gold to see [delayed Yahoo quotes and individual IBKR expiries](docs/us-futures.md). [Chinese futures](docs/cn-futures.md) include TqSdk continuous and dated contracts with separate Sina history. Plans use contract counts and multipliers.
- **View QQQ alongside NVDA.** The formula reference adds 77 `REQUEST` examples. Try [`REQUEST / Symbol`](docs/formula-engine-capabilities.md#request-symbol) for QQQ's one-minute moving average on a three-minute NVDA chart, or `REQUEST / Live` to compare developing and confirmed averages.
- **Follow position progress.** Long and short drawings show a dashed line and shading from entry to the latest price or first confirmed exit level. P&L appears in multiples of risk (R). An ambiguous bar touching both levels is marked **TP & SL**.
- **Review a stop adjustment.** The journal retains original plans, amendments and partial fills. A stop can close a profitable trade. Justified adjustments, violations and pending reviews are tracked separately.
- **Customize each pane.** Set a symbol watermark, right margin or high-low chart. Other formulas and quotes stay live when one formula fails.

**Upgrading** — EastMoney has been removed. Choose Sina or Tushare Pro for Shanghai and Shenzhen. Sina supports Chinese names, pinyin initials and codes. Existing Beijing symbols and drawings are retained without a built-in online Beijing feed. Review older futures plans that lack multipliers.

[Full release notes and downloads](https://github.com/HZXJason/Locus/releases/tag/v0.3.0) · [Formula examples](docs/formula-engine-capabilities.md) (Chinese)

</details>

<details>
<summary>v0.2.9 · Formulas, backtesting and page zoom</summary>

- **Custom formulas** — Start with the dual moving average template, mark entries and exits, and draw channels, zones and labels on the chart or in a separate pane. The local Rust engine supports up to 128 inputs per formula and 10,000 points per polyline. The editor shows input and output usage.
- **Screening and backtesting** — Use the same signals for alerts, screening across panes and testing a draft. Single-symbol backtests keep original prices during warmup and offer optional cent quote correction for stocks. Compare final equity and maximum drawdown across parameter sets in a shared-cash portfolio, then inspect individual signals and simulated fills.
- **Page zoom** — Choose 90%, 100%, 115%, 125% or 150% in Settings. Hold ⌘ or Ctrl and press `+`, `-` or `0` to zoom in, zoom out or reset. Locus remembers your setting.
- **Live alerts** — Last-price alerts follow incoming quotes. Close-confirmed conditions wait for the bar to close.

[v0.2.9 release notes](https://github.com/HZXJason/Locus/releases/tag/v0.2.9)

</details>

[Full changelog and earlier releases](CHANGELOG.md)

## Product Highlights

<table>
  <tr>
    <td width="50%" valign="top">
      <h4>🧮 Native Rust Custom Formula Engine</h4>
      Start from a template, adjust inputs and plot the result on the price chart or in a separate pane. The Rust engine runs locally and supports custom functions, loops and state across bars.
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

Most traders juggle four tools at once — paying monthly subscriptions for split panes, extra indicators, intraday bar replay, custom scripts, or webhook alerts. **Locus combines crypto, US equities, China A-shares and futures into one fast, native Rust + Tauri desktop terminal with zero artificial paywalls.**

| Capability | TradingView (Free Tier) | Broker / Exchange Web UI | **Locus (Free Desktop)** |
| :--- | :---: | :---: | :---: |
| **Desktop Platforms** | Browser / web wrapper | Vendor-locked | **macOS Apple silicon (Notarized) + Windows x64 Native** |
| **Multi-Pane &amp; Multi-Screen Sync** | 1 chart only (paid splits) | Siloed by venue | **1–8 tiled panes + template tabs + detached window sync** |
| **Indicators &amp; Independent Scales** | Max 2 | Limited built-ins | **Native indicators, 387 bundled formulas and independent scales** |
| **Custom Formulas &amp; Backtesting** | Closed Pine Script | Not extensible | **Rust formula editor + screening + portfolio backtests** |
| **Intraday Bar Replay** | Paid subscription | Rarely supported | **All timeframes + multi-pane sync + paper practice** |
| **Trade Plans, Push &amp; Journal** | 1–2 alerts; webhooks paid | Proprietary app only | **Multi-leg risk plans + 7 direct push channels + AI review export** |
| **Cross-Market Coverage** | Delayed/paid equity feeds | Single market | **Crypto + US (extended hours by provider) + CN (Adjustment-safe) + futures** |
| **Account, Ads &amp; Privacy** | Login required + ad banners | Login + tracking | **No Locus account · No ads · Direct feeds · Local storage** |

---

## Core Capabilities

### 1. Multi-Market Direct Feeds — Zero Relay, Built-in Proxy

- **Crypto (24/7 WebSocket):** **Binance** (Spot, USDⓈ-M & COIN-M Futures), **OKX** (Spot, Perpetual & Expiry), and **Bitget** (Spot & Futures), independently toggleable per venue.
- **[US smart feeds](docs/us-smart-quotes.md)** start with Yahoo live bars and adjustment history. Optionally add Finnhub or Alpaca IEX for backup trades and eligible Alpaca accounts for delayed SIP intraday corrections. Manual selection, a separate live SIP subscription and local IBKR stock sessions are supported. View regular and extended sessions side by side. Overnight quotes and historical bars depend on the provider and your data access.
- **Shanghai and Shenzhen A-shares** support Sina raw and adjusted prices with adjustment-safe drawing anchors, optional Tushare Pro raw prices and verified BaoStock history extensions.
- **[US futures](docs/us-futures.md) and [Chinese futures](docs/cn-futures.md)** — Yahoo and IBKR instruments stay separate. Data delays depend on the provider and subscription. Chinese futures use the bundled TqSdk. Sign in with your Shinny account. Save the login in the system credential store to reconnect at startup.
- **In-app proxy**　In **Market Connections → APIs & proxy**, choose HTTP, HTTPS or SOCKS5. Enter a hostname or IP, a port and optional credentials. SOCKS5 uses remote DNS (SOCKS5h) by default. Test connection always probes the update service and Yahoo WebSocket through the entered proxy. **Proxy all** is the default. Choose **Custom** to set individual routes for feeds, push services and updates. Select **Direct A-shares** and save to bypass the proxy for Sina A-shares, Tushare and BaoStock. Sina futures has a separate rule. Local APIs, TqSdk and the Longbridge SDK keep their own routes. Local presets include Clash (`:7890`), Surge (`:6152`) and v2rayN (`:10809`).

<div align="center">
  <img src="assets/data-sources-and-bridge.png" alt="Earlier data source settings in Locus" width="96%" />
  <br /><sub>Earlier interface. Python Bridge and the EastMoney feed have been removed.</sub>
</div>

### 2. Native Rust Performance — Custom Formulas, SMC / FVG &amp; Synchronized Replay

- **Built-in formula editor** — Define inputs, use technical functions and collections, and plot signals with `DRAWICON` or `DRAWTEXT`. Keep outputs available for alerts with `NODRAW`. Validate and apply formulas to live charts, then back them up with your workspace.
- **Native Indicators &amp; Flexible Scaling** — SMA, EMA, WMA, Bollinger Bands, VWAP / AVWAP, SuperTrend, EMA Ribbon, Session H/L, Donchian, **Fair Value Gap (FVG)**, **Smart Money Concepts (SMC: BOS/CHoCH, Order Blocks, Swings)**, Volume, MACD, RSI, RS, KDJ, ATR, OBV, and ADX — with independent per-indicator scaling and optional on-chart text labels.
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

### 4. Formula Screening &amp; Strategy Backtesting

For a breakout study, mark each close above the high of the previous 20 bars. Set a trade plan alert with the same signal, then screen selected panes in the current tab and rank the matches by your own score.

- **Single symbol** — Test a draft with confirmed data from other symbols or timeframes. Inspect each bar’s signal, the resulting order and the simulated fill.
- **Portfolio** — Share cash across symbols and include commissions and slippage. Keep the exit rule fixed and compare final equity and maximum drawdown over 20, 30 and 60-bar lookbacks.

[Backtesting guide (Chinese)](docs/formula-backtest.md) · [Pine Script conversion guide](docs/CUSTOM_FORMULA_AI_GUIDE.md)

### 5. Refined Workspace Ergonomics &amp; Dark / Light Themes

- **High-Frequency Details:** Per-tool sticky drawing styles, New-Tab saved workspace template launcher, one-click watchlist star inside Symbol Search, and free vertical chart panning.
- **Themes &amp; In-App Updates:** Switch effortlessly between Dark/Light themes, Chinese/English UI, and Red-Up/Green-Up color schemes; manage checks and background downloads in **Settings → Software Updates**. Existing users can opt in. Once the package has been verified, choose **Restart to update** to reopen your workspace. Local monitoring pauses during restart and alerts may be missed.

<div align="center">
  <img src="assets/light-theme.png" alt="Locus Light Theme single-pane workspace" width="96%" />
</div>

---

<a id="download"></a>

## ⬇️ Download &amp; Installation

Get the latest official installer from [GitHub Releases](https://github.com/HZXJason/Locus/releases/latest):

| Platform | Recommended Installer | System Requirements | Signing &amp; Verification |
| :--- | :--- | :--- | :--- |
| **macOS · Apple silicon** | `Locus_x.y.z_universal.dmg` | Apple M-series chips only. The `universal` suffix is a legacy filename. Use 0.5.1 on Intel Macs. | **Apple Developer ID signed &amp; notarized** — drag **Locus.app** to **Applications** and launch directly |
| **Windows x64** | `Locus_x.y.z_x64-setup.exe` (recommended)<br />`Locus_x.y.z_x64_en-US.msi` | Windows 10 / 11 64-bit (uses system WebView2) | Installers are unsigned. Check the release SHA-256 before installing. In-app updates are signed separately. |
| **Linux preview** | `Locus_x.y.z_amd64.deb` | Ubuntu 24.04 x86_64 desktop | Check SHA-256 and install manually. MT5 is unavailable. |

> [!NOTE]
> **Upgrading** — Locus keeps local drawings, custom formulas, workspace templates, trade plans and journal entries. For panes that used [Python Bridge in v0.2.7](https://github.com/HZXJason/Locus/blob/v0.2.7/README.en.md), select a new symbol after upgrading.

---

## Privacy &amp; Security Principles

- **Local-First by Default:** No Locus account, no publisher cloud sync, no market-data relay server, no ad SDK, no telemetry, and no automatic crash uploads.
- **Non-Execution Boundary:** Locus **never** executes, routes, or modifies orders and never holds funds. Trade plan alerts are informational only.
- **Credential Hygiene:** Proxy credentials use the system credential store. Market API keys and push configurations are encrypted locally using a key in the system credential store. Keep secrets out of market and proxy addresses, which remain readable. **Use read-only market data keys only — never enter trading, withdrawal, or wallet private keys.**
- **Backup Isolation:** Exported workspace `.json` backups automatically exclude all API keys and push webhook tokens.

---

## Roadmap

- [x] **v0.1.0:** macOS Universal release, 3-market direct feeds, 19+ indicators (FVG/SMC), Bar Replay, 7-channel Push, Trade Journal, Python Bridge, and in-app Update Checker.
- [x] **v0.1.1:** US overnight intraday K-lines, US daily/weekly/monthly bar recovery, and EastMoney US timezone/holiday fixes.
- [x] **v0.2.0:** **Official Windows x64 installers (NSIS / MSI)**, multi-leg trade plans &amp; pre-trade risk calculator, leg-level journal reconciliation, and one-click **AI Review Export**.
- [x] **v0.2.1:** **Native Rust custom formula indicator engine &amp; in-app editor**, per-indicator scaling, free vertical pan, sticky drawing styles, new-tab template launcher, optional overlay labels, and quick watchlist star in search.
- [x] **v0.2.7** — Live candle updates, hourly history pagination, an optional bar countdown and replay entry arrows that follow chart colors.
- [x] **v0.2.9** — Up to 128 formula inputs, 10,000-point polylines, screening, single-symbol and portfolio backtests, parameter comparisons and page zoom.
- [x] **v0.3.0** — Heatmaps, Chinese and US futures, IBKR equities, smart US feeds, cross-symbol and multi-timeframe formulas, and plan change history.
- [x] **v0.3.1** — Watchlist resizing and flag colors, indicator favorites, Gann settings, clearer trade plan editors and replay across timeframes.
- [x] **v0.4.0** — Order flow, four volume profile tools, broker connections, bundled TqSdk and 387 formula studies.
- [x] **v0.4.1** — In-app downloads and restart, SOCKS5 and custom routing by feed and service.
- [x] **v0.4.2** — Smooth wheel zoom, draggable watchlist group tabs and automatic high refresh rates on Mac.
- [x] **v0.5.6** — Symbol search, trading calendars and the futures tape
- [x] **v0.5.4** — Footprint CVD, moving cost distribution and replay by date
- [x] **v0.5.3** — Pine array compatibility and replay trading improvements
- [x] **v0.5.2** — Custom interval history and backtests (Apple silicon required on Mac)
- [x] **v0.5.1** — Faster chart switching, local paper trading and market connections
- [x] **v0.5.0** — Replay trading, TongDaXin formulas and custom stock screens
- [x] **v0.4.10** — Smoother live charts, more accurate formula replay and better update recovery
- [x] **v0.4.8** — Fixes for footprint charts, futures sessions and position drawings
- [x] **v0.4.7** — More market data, AI connections and chart drawing controls
- [x] **v0.4.6** — Locus Hub community indicators, legend sorting and timeframe scrolling
- [x] **v0.4.5** — Stock screening, quick alerts and indicator styling
- [x] **v0.4.4** — MT5 quotes, Pine indicators and credential protection
- [x] **v0.4.3** — Multi-chart loading, volume controls across panes, longer A-share history and trade plan menus.
- [ ] **Next:** Official Linux CI builds and installers.
- [ ] Extend system credential storage to more local secrets.
- [ ] **Ongoing:** Community-driven formula functions, indicators, drawing tools, and market adapters.

> Enjoying Locus? Click **⭐ Star** and **Watch → Custom → Releases** to get notified whenever new versions drop!

---

## Legal, License &amp; Support

[Terms of Use &amp; Software License](docs/legal/TERMS.md) · [Proprietary License](LICENSE) · [Investment &amp; Alert Risk Disclosure](docs/legal/RISK.md) · [Privacy Policy](docs/legal/PRIVACY.md) · [Market Data &amp; Third-Party Services](docs/legal/DATA_SOURCES.md) · [Third-Party Software Notices](THIRD_PARTY_NOTICES.md)

Official binaries are free to use under the [proprietary license](LICENSE). Original source code is copyright © 2026 Jason (all rights reserved, not open source). Third-party components retain their own licenses.

Publisher: **Jason** (China) · Email: [zixuan_hui@foxmail.com](mailto:zixuan_hui@foxmail.com)<br />
Please do **not** post API keys, webhook tokens, private account records, or unredacted logs in public GitHub issues.
