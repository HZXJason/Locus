<div align="center">

<img src="assets/locus-icon.png" alt="Locus" width="80" height="80" />

# Locus

**Chart markets, build indicators and test strategies on your desktop**

US equities · China A-shares · Crypto　｜　Free to use, no account required

[简体中文](README.md) · **English**

[Download for macOS Universal and Windows x64](https://github.com/HZXJason/Locus/releases/latest) · [v0.2.8 release notes](CHANGELOG.md) · [Website](https://locuschart.com/)

</div>

## The formula engine in v0.2.8

Use one rule for charting, alerts, screening and backtesting. For example, mark every close above the high of the previous 20 bars. Find matching symbols, then compare 20, 30 and 60 bars while keeping the exit rule fixed.

- **Custom indicators.** Start from a template in the built-in editor and adjust the inputs. The Rust engine compiles and runs formulas locally. Define functions, use loops and carry state across bars. Workspace backups include your formulas.
- **Live drawings.** Plot trend lines, channels and support zones on the price chart or in a separate pane. Color key bars and display the latest signals in labels and tables that update with the market.
- **Alerts and screening.** Use a formula signal as a trade plan alert. Screen selected panes in the current tab and rank symbols by your own score.
- **Backtesting.** Run a draft directly in the editor. A single-symbol test can use confirmed data from other symbols or timeframes. Test a portfolio with shared cash, commissions and slippage. Compare final equity and maximum drawdown across parameter sets, then inspect individual simulated fills.

## Page zoom

Choose **90%, 100%, 115%, 125% or 150%** in Settings. Fit more charts on a small screen or enlarge text and controls on a high-resolution display. Hold ⌘ or Ctrl and press `+`, `-` or `0` to zoom in, zoom out or reset. Locus remembers your setting.

![Locus showing multiple markets side by side with simulated data](assets/hero-workspace.png)

[Terms](docs/legal/TERMS.md) · [License](LICENSE) · [Privacy](docs/legal/PRIVACY.md) · [Data sources](docs/legal/DATA_SOURCES.md) · [Risk disclosures](docs/legal/RISK.md) · [Third-party notices](THIRD_PARTY_NOTICES.md) · [Feedback](https://github.com/HZXJason/Locus/issues)
