# Locus Market Data & Third-Party Services Notice

**Version:** 2026-12-03.1  
**Effective Date:** 2026-12-03  
**Publisher:** Jason (China) · [zixuan_hui@foxmail.com](mailto:zixuan_hui@foxmail.com)

---

## 1. Supported Data Sources & Direct Connectivity

1. **Market Configuration & Format Detection:** During first-run onboarding or in **Settings → Data Sources**, you can configure feeds independently for **Crypto**, **US Equities**, and **China A-Shares**, or supply a custom API base URL with an optional Bearer token. When submitting a custom URL, Locus sends sample requests directly to that address to identify a compatible wire format (compatible gateways may use custom domains and base paths).
2. **Supported Protocols & Adapters:**
   - **Crypto:** Supports Binance (Spot, USDⓈ-M, and COIN-M futures), OKX (Spot, Perpetual, and Expiry futures), and Bitget (Spot, USDT/USDC/Coin futures) formats. Each venue and contract type can be toggled independently, subject to active exchange listings. Official public presets connect directly over HTTPS REST and WSS WebSocket.
   - **US Equities:** Supports Yahoo Finance (HTTPS REST and WSS streaming), EastMoney US (HTTPS REST), Finnhub (requires your own free/paid API key for official WSS live trades paired with historical bars), and Alpaca (requires your own free/paid Key ID & Secret for official IEX historical bars and WSS streaming), including RTH/ETH/overnight session controls and corporate-action adjustment references.
   - **China A-Shares:** Sina Finance is the preferred preset for Shanghai and Shenzhen listings. The EastMoney compatible format (HTTPS REST) is selectable in Data Sources, using separate history, search, and quote service endpoints. Beijing listings default to EastMoney. With either official preset, Locus can cache earlier unadjusted daily and intraday history from BaoStock and verify the overlap before extending a chart.
   - **Localhost Bridge:** Each market independently supports a local loopback bridge (e.g., `http://127.0.0.1:8787`) for market bars (`/bars`), symbol catalogs (`/symbols`), and custom user-computed chart overlays and markers (`/studies`).
   - **Optional In-App Network Proxy:** You may configure an optional HTTP/HTTPS proxy URL (e.g., `http://127.0.0.1:7890`) in **Data Sources**. When set, outbound market requests, push/webhook channels, and release update checks route through that proxy, while loopback targets (`127.0.0.1`, `localhost`, `::1`) always bypass it.
3. **Zero-Relay Routing & Credential Isolation:** All enabled feeds are queried directly from your device (or via a proxy you configure). **Locus operates no market-data relay or proxy server and grants no market-data redistribution rights.** When switching between saved endpoints, prior addresses and their tokens remain stored locally for reuse, and each token is strictly scoped to its configured address.

---

## 2. Default Presets, Authorization & Geographic Compliance

1. **Disabled by Default:** On a fresh installation, built-in address presets for Binance, OKX, Bitget, Yahoo Finance, EastMoney, Sina Finance, Finnhub, and Alpaca are disabled until you explicitly enable them via onboarding or **Data Sources**. Prefilled endpoints are offered solely for convenience; you may skip presets, disable any source at any time, or connect your own licensed API gateway or localhost bridge.
2. **Authorization & Licensing Requirements:** **Enable an API preset or bridge only where permitted by law in your jurisdiction and only with all automated-access and market-data permissions required by the service operator and underlying exchange/data rights holders.**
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

1. **No Affiliation:** Locus is **not endorsed by, affiliated with, sponsored by, or authorized by** Binance, OKX, Bitget, Yahoo, EastMoney, Sina Finance, Finnhub, Alpaca, Telegram, Feishu/Lark, DingTalk, WeCom, Discord, Bark, or any exchange or brokerage. All third-party names and trademarks belong to their respective owners and are used strictly to identify compatible protocols or channels.
2. **Official Provider Terms:** Review the current terms and privacy policies published by the operator of the exact endpoint you configure. For built-in preset formats, consult:
   - **Binance:** [Binance Terms of Use](https://www.binance.com/en/terms) · [Binance Privacy Notice](https://www.binance.com/en/privacy)
   - **Yahoo Finance:** [Yahoo Terms of Service](https://legal.yahoo.com/us/en/yahoo/terms/otos/index.html)
   - **OKX:** [OKX API Agreement (Section 9.4)](https://www.okx.com/help/okx-api-agreement)
   - **Bitget:** [Bitget API Terms (Section 3)](https://www.bitget.com/support/articles/12560603797947)
   - **EastMoney:** [EastMoney Legal Notice (Section 10)](https://about.eastmoney.com/home/legal)
   - **Finnhub:** [Finnhub Terms of Service](https://finnhub.io/terms-of-service)
   - **Alpaca:** [Alpaca Market Data FAQ](https://docs.alpaca.markets/docs/market-data-faq)

---

## 6. Reporting Data, Attribution or Rights Concerns

To report data accuracy issues, attribution requests, or rights-holder notices regarding a data-source integration, email [zixuan_hui@foxmail.com](mailto:zixuan_hui@foxmail.com) with the provider name and a non-sensitive description of the concern. **Never post API keys, webhook tokens, or private account records in a public GitHub issue.**
