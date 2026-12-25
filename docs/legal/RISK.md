# Locus Investment & Trade Alert Risk Disclosure

**Version:** 2026-12-25.1\
**Effective Date:** 2026-12-25\
**Publisher:** Jason (China) · [zixuan_hui@foxmail.com](mailto:zixuan_hui@foxmail.com)

> **Key Risk Warning**
>
> **Trading financial instruments—including equities, ETFs, and spot or derivative crypto assets—carries a high level of volatility and risk of capital loss, including the potential loss of all invested funds or losses exceeding margin in leveraged products. Locus is solely a local market-charting, analytical, and condition-alerting tool. It does not provide investment advice and never executes trades on your behalf.**

---

## 1. Non-Advisory Tool & Independent Judgment

1. **Analytical Purpose:** Charts, technical indicators, drawing tools, journal statistics (such as win rate and R-multiples), sample symbols, default parameters, and rule-evaluation outputs are provided solely to assist your own research and technical workflow.
2. **Not Investment Advice:** Nothing in Locus constitutes a personalized recommendation to buy, sell, or hold any asset, an offer or solicitation of any financial product, or a promise of investment performance. Locus does not assess your financial circumstances, investment objectives, or risk tolerance.
3. **No Guarantee of Future Results:** Historical prices, replay simulations, technical patterns, and past alert triggers do not predict or guarantee future market outcomes. Consult an appropriately qualified financial, tax, or legal professional before making decisions tailored to your circumstances.

---

## 2. Alerts Do Not Execute Orders

1. **Condition Monitoring Only:** Trade plans evaluate price, indicator, or drawing conditions that you configure locally.
2. **Meaning of Labels:** Labels such as **Entry**, **Stop-Loss (SL)**, and **Take-Profit (TP)** describe alert conditions only. **Locus never submits, modifies, cancels, or confirms orders with any broker, exchange, or on-chain protocol, and cannot guarantee an execution price, prevent slippage, or cap trading losses.**
3. **Independent Order Management:** Always place protective orders and verify execution status directly on your brokerage or exchange platform. Do not rely on Locus alerts as a substitute for live exchange-side risk controls.

---

## 3. Local Background Monitoring & Push-Delivery Risks

1. **Process Dependency:** Monitoring runs solely on your device while the Locus process remains active. Closing an individual chart pane does not necessarily stop a plan. When active plans exist, closing the main window may hide Locus to the system tray to continue monitoring; **fully quitting the application stops all monitoring immediately**. Explicitly pause or delete plans you no longer wish to evaluate.
2. **Desktop Notification & Interruption Risks:** Evaluation or delivery can be delayed, reordered, duplicated, or missed due to:
   - Device sleep, power-saving throttling, battery loss, or shutdown;
   - Local network disruption, proxy misconfiguration, or firewall blocks;
   - Upstream provider downtime, maintenance, rate limits (e.g., HTTP 429/418), WebSocket disconnects, or missing/corrupted quotes;
   - Application crashes, revoked OS notification permissions, or Focus / Do Not Disturb modes.
3. **Third-Party Push & Webhook Risks:** If you enable Telegram, Feishu/Lark, DingTalk, WeCom, Discord, Bark, or custom Webhook delivery, reliability and latency also depend on cross-border connectivity, platform throttling, API changes, revoked credentials, and receiver outages. **No push channel guarantees 100% real-time delivery.**
4. **Restart Recovery Limits:** After a restart, Locus resumes monitoring from saved state where available; do not assume every intrabar touch or event occurring during downtime or offline periods will be replayed or delivered retroactively.

---

## 4. Data Accuracy, Adjustments & Custom Indicators

1. **Calculation Variance:** Corporate-action adjustments (QFQ/HFQ), trading-session filters (RTH / ETH / overnight), time-zone alignment, timeframe resampling, missing historical bars, and provider methodology differences can cause charts, drawing coordinates, or indicator values to differ from your broker or exchange display.
2. **Custom Indicators:** If you use custom formulas or signal markers, you and the script author bear sole responsibility for calculation correctness, look-ahead bias, and stability.
3. **Cached & Preview Data:** Locally cached bars and synthetic data in browser development previews must never be treated as executable quotes. Verify data source, timestamp, connection status, and live exchange order books before taking action.

**Community indicator risks** include errors in third-party formulas. Signatures and digests check publication origin and file integrity. Sample reviews cover limited inputs. Intrabar changes, historical revisions and parameter choices can alter results. Check source, version, inputs and close-confirmation rules. Existing charts, trade plans and alerts may retain older versions after upgrades. Offline use or failed sync may delay safety withdrawals. Disabling a version can interrupt calculations or alerts. Check editable copies separately.

---

## 5. Local Data & Credential Security Risks

1. **Local credentials** — Locus encrypts new market API keys and push configurations using a key in the system credential store. Old records remain readable until migration succeeds. Device theft, shared accounts, or local malware could expose them. Use read-only market-data keys exclusively and never enter trading or withdrawal credentials.
2. **Plaintext Local Backups:** While exported `.json` backup files exclude API keys and push tokens, they store watchlists, trade plans, strategy notes, and optional chart snapshots in plaintext. Protect backup files accordingly.

---

## 6. Statutory Rights & Contact

This Disclosure explains the software's technical boundaries and trading risks. It does not waive mandatory consumer rights, excuse unlawful conduct, or replace legal obligations applicable to the Publisher.

Questions: [zixuan_hui@foxmail.com](mailto:zixuan_hui@foxmail.com). See also [Terms of Use & Software License](TERMS.md), [Privacy Policy](PRIVACY.md), and [Market Data & Third-Party Services](DATA_SOURCES.md).
