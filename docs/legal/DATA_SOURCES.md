# Locus Market Data & Third-Party Services Notice

**Version:** 2026-12-13.1\
**Effective Date:** 2026-12-13\
**Publisher:** Jason (China) · [zixuan_hui@foxmail.com](mailto:zixuan_hui@foxmail.com)

---

## 1. Supported Data Sources & Direct Connectivity

1. **Market Configuration & Format Detection:** During first-run onboarding or in **Settings → Data Sources**, you can configure feeds independently for **Crypto**, **US Equities**, **China A-Shares**, **Mainland China futures**, and **US futures**, or supply a custom API base URL with an optional Bearer token. When submitting a custom URL, Locus sends sample requests directly to that address to identify a compatible wire format (compatible gateways may use custom domains and base paths).
2. **Supported Protocols & Adapters:**
   - **Crypto:** Supports Binance (Spot, USDⓈ-M, and COIN-M futures), OKX (Spot, Perpetual, and Expiry futures), and Bitget (Spot, USDT/USDC/Coin futures) formats. Each venue and contract type can be toggled independently, subject to active exchange listings. Official public presets connect directly over HTTPS REST and WSS WebSocket.
   - **US equities** use Yahoo Finance for base charts in smart mode. With your enabled credentials, Finnhub and Alpaca IEX can provide backup trades. Alpaca may supply consolidated SIP history at least 15 minutes after bar close and separate BOATS overnight history, subject to account access. IEX is a single venue. Real-time SIP requires its own authorization. Manual Finnhub may use the enabled Yahoo preset for history and adjustment references.
   - **China A-shares** use Sina Finance or Tushare Pro for Shanghai and Shenzhen. The official Sina preset searches for listed shares, indices and exchange-traded funds on demand and keeps listing details locally for offline search. The Sina preset can cache earlier unadjusted BaoStock history and verify the overlap before extending a chart. Beijing listings have no built-in online provider.
   - **US futures** share the Yahoo US equities connection for delayed quotes. Series from different providers remain separate and may differ in prices, volume and roll dates.
   - **Longbridge and Futu OpenD** are optional, read-only sessions. Use [Longbridge OAuth](https://github.com/longbridge/openapi/blob/main/rust/README.md) in your browser or sign in to [OpenD](https://openapi.futunn.com/futu-api-doc/en/opend/opend-intro.html) on this computer. Locus requests quotes and unadjusted regular-session bars for selected US, Hong Kong and mainland stocks. Enabling footprints or volume bubbles for eligible Longbridge US stocks also subscribes to [trade reports](https://open.longbridge.com/docs/quote/push/trade). Locus holds those reports in memory for the login session. Account entitlements and historical request quotas apply. Quotes may be delayed. [OpenD permissions](https://openapi.futunn.com/futu-api-doc/en/intro/authority.html).
   - **MetaTrader 5** connects to the current account in your local Windows x64 terminal or the official Mac app. Manual sign-in requires an investor password and can switch terminal accounts. Disconnecting leaves MT5 signed in. The broker determines instruments, available history, chart prices and access to trades and depth. Locus converts timestamps to UTC using the selected server time zone. An incorrect setting can shift quotes and candle times. Bar volume represents tick counts. CFD prices may differ from the underlying asset.
   - **Rithmic Test** is an optional, read-only development feed for selected US futures. A product code resolves to a specific contract when you sign in. Charts keep that expiry. Test data may be simulated, stale or unavailable. Depth and history require separate service availability and permissions. Production systems and order entry are disabled.
   - **Interactive Brokers (IBKR)** is disabled by default. After signing in to local TWS or IB Gateway, you can independently enable US stocks and ETFs or US futures by expiry on one read-only connection. While IBKR is selected for equities, quotes and bars use IBKR exclusively, even during outages or permission errors. Disconnect to restore your previous source settings. Check your [API market data permissions](https://www.interactivebrokers.com/docs/market-data/requirements) and fees. Locus uses the reported data type and trade timestamps for each instrument. A connection alone does not establish live access. Choose a new expiry when a contract expires.
   - **Mainland China futures** are off by default. The bundled TqSdk process uses your Shinny account to access the contract directory, trading calendar, live quotes and recent bars. TqSdk continuous series follow the dated contracts it selects each trading day and retain price gaps on rolls. Footprints and bubbles use locally cached changes in snapshot volume and estimated trade directions. Historical snapshots depend on the account’s permissions. Use authorized market data accounts and review the [TqSdk disclaimer](https://www.shinnytech.com/blog/disclaimer/).
   - Optional Sina Finance futures charts use the TqSdk contract directory and calendar. They have separate symbols such as `RB0.SINA`. They show closed daily bars and complete weekly and monthly periods. Roll choices, volume and historical prices may differ from TqSdk. Missing dates are omitted.
   - **Optional In-App Network Proxy:** You may configure HTTP, HTTPS or SOCKS5 with optional remote DNS (SOCKS5h) in **Market Connections → APIs & proxy**. By default the proxy handles supported market requests, push channels, update checks and downloads. Custom routing lets you connect directly to selected feeds or services. Each request follows the rule for the actual provider, including after a fallback. Loopback targets (`127.0.0.1`, `localhost`, `::1`) always bypass the proxy. Mainland futures SDKs, the Longbridge SDK and local broker terminals retain their own networking.
3. **Zero-Relay Routing & Credential Isolation:** All enabled feeds are queried directly from your device (or via a proxy you configure). **Locus operates no market-data relay or proxy server and grants no market-data redistribution rights.** When switching between saved endpoints, prior addresses and their tokens remain stored locally for reuse, and each token is strictly scoped to its configured address.

---

## 2. Default Presets, Authorization & Geographic Compliance

1. **Disabled by Default:** On a fresh installation, built-in address presets for Binance, OKX, Bitget, Yahoo Finance, Sina Finance, Finnhub, and Alpaca are disabled until you explicitly enable them via onboarding or **Data Sources**. Prefilled endpoints are offered solely for convenience; you may skip presets, disable any source at any time, or connect your own licensed API gateway.
2. **Authorization & Licensing Requirements:** **Enable an API preset or custom gateway only where permitted by law in your jurisdiction and only with all automated-access and market-data permissions required by the service operator and underlying exchange/data rights holders.**
   - A public endpoint, free access tier, direct local connection, your own API key, or the absence of a Locus relay **does not by itself authorize automated access, long-term caching, commercial use, or redistribution**.
   - The Publisher's software license covers Locus only and does not sublicense third-party market data. The Publisher separately remains responsible for obligations applicable to its own software integrations.
3. **Provider Terms & Restrictions:** Providers may impose subscription requirements, exchange entitlements, attribution rules, rate limits, retention limits, or geographic/IP restrictions. Comply with the terms governing your account and use, and **do not use Locus to bypass access controls, paywalls, or geographic restrictions**.

---

## 3. Third-Party Push & Webhook Services

In addition to market data providers, if you configure channels in **Settings → Push & Webhooks**—such as **Telegram Bot**, **Feishu / Lark**, **DingTalk**, **WeCom**, **Discord**, **Bark**, or a custom JSON Webhook—your device transmits alert payloads directly to the selected service or receiver endpoint.

You are responsible for ensuring your bot tokens, webhook URLs, and alert frequency comply with each platform's terms of service, developer policies, and anti-spam rules. The Publisher is not responsible for third-party push platform availability, moderation policies, or data handling. See the [Privacy Policy](PRIVACY.md) for transmitted fields.

---

## 4. Data Quality, Latency & Environment Limits

1. **Delays & Discrepancies:** Prices, volumes, and candles may be delayed, incomplete, stale, retroactively corrected, inconsistent across venues, or temporarily unavailable. HTTP polling is not equivalent to an exchange tick feed. Local caching, timeframe resampling, corporate-action adjustments, and session filters may produce values that differ from a provider's website or a broker's executable quote.
2. **Health-Indicator Scope:** Provider outages, rate limits (HTTP 429/418), or upstream schema changes may disrupt charts and trade-plan alerts. A healthy connection status or latency metric reflects connectivity checks only and does not certify data accuracy or uninterrupted delivery.
3. **Development Preview Data:** Synthetic data shown in browser development previews is for UI testing only and does not verify live market connectivity or real quotes.
4. **Independent Verification:** Always check the active source, timestamp, and connection status, and confirm quotes on your live trading platform before making decisions. See the [Investment & Alert Risk Disclosure](RISK.md).

---

## 5. Independent Trademarks, No Endorsement & Provider Terms

1. **No Affiliation:** Locus is **not endorsed by, affiliated with, sponsored by, or authorized by** Binance, OKX, Bitget, Yahoo, Sina Finance, Finnhub, Alpaca, Telegram, Feishu/Lark, DingTalk, WeCom, Discord, Bark, or any exchange or brokerage. All third-party names and trademarks belong to their respective owners and are used strictly to identify compatible protocols or channels.
2. **Official Provider Terms:** Review the current terms and privacy policies published by the operator of the exact endpoint you configure. For built-in preset formats, consult:
   - **Binance:** [Binance Terms of Use](https://www.binance.com/en/terms) · [Binance Privacy Notice](https://www.binance.com/en/privacy)
   - **Yahoo Finance:** [Yahoo Terms of Service](https://legal.yahoo.com/us/en/yahoo/terms/otos/index.html)
   - **OKX:** [OKX API Agreement (Section 9.4)](https://www.okx.com/help/okx-api-agreement)
   - **Bitget:** [Bitget API Terms (Section 3)](https://www.bitget.com/support/articles/12560603797947)
   - **Finnhub:** [Finnhub Terms of Service](https://finnhub.io/terms-of-service)
   - **Alpaca:** [Alpaca Market Data FAQ](https://docs.alpaca.markets/docs/market-data-faq)

---

## 6. Reporting Data, Attribution or Rights Concerns

To report data accuracy issues, attribution requests, or rights-holder notices regarding a data-source integration, email [zixuan_hui@foxmail.com](mailto:zixuan_hui@foxmail.com) with the provider name and a non-sensitive description of the concern. **Never post API keys, webhook tokens, or private account records in a public GitHub issue.**
