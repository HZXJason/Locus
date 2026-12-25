# Locus Privacy Policy

**Version:** 2026-12-25.1\
**Effective Date:** 2026-12-25\
**Publisher & Privacy Contact:** Jason (Individual Developer, China)  
**Email:** [zixuan_hui@foxmail.com](mailto:zixuan_hui@foxmail.com)  
**Official Repository:** [https://github.com/HZXJason/Locus](https://github.com/HZXJason/Locus)

> **Executive Summary**
>
> Official Locus desktop builds follow a **local-first architecture**. Locus has **no user account system, no publisher-operated cloud sync of personal workspaces or market-data relay, no advertising SDK, no usage analytics or telemetry upload, and no automatic crash-report submission**. Your research assets and settings remain on your device by default.
>
> **Important Notice:** Local-first does not mean completely offline. Whenever you enable a market data source, configure an outbound push/webhook channel, test a proxy, check for or download updates, use online features of Locus Hub, or open an external link, your device communicates with the selected services using your configured route. **The system credential store protects the key used to encrypt saved market API keys and push configurations.** Please review this Policy carefully before using Locus.

---

## 1. Scope & Definitions

1. **Scope:** This Privacy Policy governs the official **Locus desktop application** (application identifier: `com.locus.terminal`), the Publisher’s optional Locus Hub distribution and submission services, bundled offline legal notices, and voluntary user-support communications sent to the Publisher.
2. **Exclusions:** This Policy does not govern data processing conducted independently by market data providers you connect to, third-party messaging or webhook platforms, cloud storage providers you use for backups, code-hosting platforms, or your operating system. Those services are governed by their own terms and privacy policies.
3. **Browser Development Previews:** Browser-based development previews may use synthetic data and browser storage and do not reflect the connectivity or storage behavior of official desktop releases.

---

## 2. Data Stored & Processed Locally on Your Device

Locus processes and stores the following categories of data locally on your device to render charts, restore workspaces, evaluate trade-plan alerts, record trade reviews, and remember preferences. Catalog sync does not send these records to the Publisher. Section 3.6 describes voluntary submissions and status checks.

### 2.1 Market Data Caches & Metadata (Local SQLite)

- Cached historical and live OHLCV candles, corporate actions (dividends and splits), instrument directories and metadata, observed trading sessions, and adjustment-anchor histories for drawings.
- **Purpose:** Fast symbol switching, incremental history synchronization, local price-adjustment calculations (QFQ/HFQ), and offline viewing of cached charts.

### 2.2 Research Assets & Trade Journal (Local SQLite)

- **Watchlists & Layouts:** Watchlist groups and symbols, section tags and color flags, and multi-pane tiling layouts.
- **Charts & Drawings:** Vector drawings, indicator templates, drawing style templates, and local image annotations you insert onto charts (PNG/JPEG/WebP stored as SHA-256-keyed BLOBs in local SQLite; legacy IndexedDB images migrate automatically upon read, and unreferenced image blobs are pruned on startup).
- **Trade Plans & Alert Logs:** User-configured trade-plan conditions, execution coverage logs, and triggered alert history.
- **Trade Journal:** Plan-linked or manual trade reviews, including planned/actual entry, exit, stop-loss, and take-profit levels, R-multiples, custom tags, free-text notes, and optional chart snapshots (Base64 images).
- **Local File Imports:** Watchlist `.txt` / `.csv` files or pasted text imported via Watchlist Import are parsed exclusively on-device and are never uploaded to the Publisher.

### 2.3 Interface Preferences & Legal Acknowledgement (WebView Storage)

- Stored in desktop WebView `localStorage`: display language, dark/light theme, price-color convention, timeframe favorites, drawing toolbar favorites and position, workspace tabs, market-onboarding dismissal state, and update-check preferences (auto-check toggle, skipped version, and last-check timestamp under `locus.updates.prefs.v1`).
- **Notice Acknowledgement:** When you acknowledge these notices on first launch or after a material version update, Locus records only the **notice version and timestamp** locally (`locus.legal.acknowledgement`) to avoid repeating the prompt. This record never leaves your device and does not constitute blanket consent to any unrelated data processing.

### 2.4 Data-Source, Proxy & Push-Channel Credentials (Local SQLite) — Security Disclosure

- Market API base URLs, optional bearer tokens saved in **Data Sources** (`provider_configs`, `saved_market_endpoints`), optional proxy type, host, port and routing rules (`app_settings`), together with Telegram Bot Tokens, Chat IDs, Webhook URLs (which may embed `access_token` or `key` parameters), and custom Webhook Bearer secrets saved in **Push & Webhooks** (`notification_channels`), are stored in your local SQLite database.

- Newly saved proxy usernames and passwords use the system credential store. At startup, Locus tries to migrate older proxy URLs containing credentials. An unavailable credential store leaves the old record in place. Migration does not change copies in existing backups. Clearing the proxy deletes its saved credentials.

> **Security Limitation & Mandatory Precaution:**
> Locus encrypts market API key fields, including those for previously used endpoints, and the full push configuration in SQLite. The system credential store holds a random key for each database. Market and proxy addresses and channel names remain readable. Keep secrets out of these fields. Locus migrates older plaintext records at startup. If the credential store is unavailable, old records may remain in plaintext and affected connections and push deliveries may fail. Unlock the credential store and reopen Locus. Losing the encryption key prevents recovery of encrypted values. Migration does not erase previous copies or backups.
> - Configure market data sources using **read-only market-data credentials only**;
> - **Never enter order-execution or withdrawal API keys, brokerage passwords, wallet private keys, or seed/recovery phrases anywhere in Locus.**

### 2.5 Local Workspace Backup & Restore (`.json`)

- Exporting via **Settings → Backup & Restore** bundles your watchlists, drawings, trade plans, journal entries (optionally including chart snapshots), indicator templates, drawing templates, workspace layouts, and selected frontend layout/watchlist preferences into a local `.json` file.
- **Credential Exclusion Safeguard:** Backup export **strictly excludes all market data source configurations (including API keys) and all push channel configurations (including Webhook URLs, Bot Tokens, and secrets)**. Restoring a backup merges workspace assets without reading, altering, or overwriting your local credentials or push channels.
- **Plaintext Notice:** Exported `.json` files are **unencrypted plaintext** and may contain personal watchlists, trading strategy conditions, journal notes, and chart snapshots. If you store backup files in iCloud, Dropbox, Git repositories, or share them externally, protect them appropriately under your chosen storage service's terms.

### 2.6 Community indicators and submission receipts

- Local SQLite holds installed source and versions, revoked digests and publication history, including `hub_installs`, `hub_revocations` and `hub_coordinates`. The `hub.head.v1.*` folder beside the database caches verified catalogs, source and previews. Workspace backups may include installed source and version metadata.
- `app_settings` stores sync preferences, catalog progress and a random receipt credential per submission (`hub.receipt.*`). This credential grants status access and has no separate encryption in the local database. Keep the database private. WebView storage under `locus.hub.*` holds favorites, read and withdrawal acknowledgements, submission IDs, brief metadata and review feedback. The submission journal excludes source code and receipt credentials.

---

## 3. Direct Outbound Connections & Third-Party Services

Locus does not transmit your research assets without your configuration or action. The following features connect to their respective services according to your choices.

### 3.1 Market Data Providers

- **When triggered:** When you enable a preset feed during onboarding or in **Data Sources** or submit a custom API endpoint, Locus connects directly to detect compatible formats, refresh instrument directories, fetch historical/live prices and corporate actions, and evaluate active trade plans.
- **Protocols & Routing:**
  - Official crypto presets (Binance, OKX, Bitget) use encrypted HTTPS REST and WSS WebSocket streams, including periodic WebSocket health pings (`locus-health`);
  - US equity presets use HTTPS and WebSocket connections to Yahoo Finance, Finnhub and Alpaca. In smart mode, enabled Finnhub and Alpaca IEX presets can receive requested symbols for backup trades. The enabled Alpaca IEX preset can also send the symbol, interval and time range with your Alpaca credentials to request delayed SIP or BOATS history. Manual Finnhub can use Yahoo for daily references, corporate actions and historical bars only while that preset is enabled.
  - When the official Sina A-share preset is enabled, searches across all markets or in A-shares send nonempty search terms to `suggest3.sinajs.cn` for suggestions. Locus keeps Shanghai and Shenzhen listing names, codes, exchanges and market metadata on this device for offline search, including after the preset is disabled. The Sina A-share preset sends stock codes to quotes.sina.cn for candles, hq.sinajs.cn for quotes, and finance.sina.com.cn for adjustment factors. When Sina is enabled, supported charts may send the equity code, interval and date range to public-api.baostock.com over TCP port 10030 for earlier history.
  - Longbridge sign-in opens your browser. If you leave Client ID blank, Locus registers a public client with Longbridge and saves its public ID locally. The SDK holds tokens in memory for the session. OAuth uses a loopback callback on port 60355. The SDK sends authentication and market requests, including symbols and time ranges, to Longbridge.
  - For Futu, Locus connects to OpenD on 127.0.0.1 and uses the login identifier from its handshake only for the current connection and account checks.
  - Opening the MT5 connection panel or reconnecting checks local terminal folders. Locus can use the current account. For manual sign-in, a local worker checks the running terminal and data directory before receiving the broker server, numeric login and investor password over a private pipe. The local MT5 terminal signs in with your broker. On Mac the worker uses the Wine environment supplied by the official MT5 app. Signing in may switch terminal accounts. Canceling or disconnecting leaves MT5 signed in. Its own credential settings apply.
  - To reconnect to the same account, Locus stores a fingerprint of the account, server and trading permission, the terminal identifier and the selected time zone locally. If you picked a folder, Locus also saves its path and a hash of the executable path in mt5-terminal.json in the local application data directory. Disconnecting or stopping automatic reconnection clears the reconnect settings and removes this file. If deletion fails, you can remove it manually from the macOS data directory in section 6.1 or from %LOCALAPPDATA%\com.locus.terminal\ on Windows.
  - The MT5 API returns account information to the local worker, which may include balance and equity. Locus uses only the login, server and trading permission for session checks, displays a masked login and never requests positions or submits orders. Locus does not save the login or password or send these credentials to the publisher. Broker favorites, the last successful terminal identifier and server, visible symbols, charts and cached prices may remain on this computer. Market data can include quotes, bars and authorized trades and depth.
  - If you sign in to Rithmic Test, Locus sends your test user ID and password over TLS to `rituz00100.rithmic.com` to open market data and history sessions, with the application name and version, requested contracts and time ranges. Locus does not save this login. Recent prints and depth stay in session memory. Chart history, symbols and layouts may remain on this device after disconnecting.
  - When you enable IBKR, Locus sends the client ID, symbol search terms, contract descriptions and market data requests to TWS or IB Gateway on the specified port at 127.0.0.1. The IBKR client handles sign-in and may return account identifiers during the handshake. Locus does not store these identifiers in its application database or send them to the publisher. The port, client ID, market and product selections apply only to the session. Watchlists, charts and cached market data may remain on your device.
  - When you connect mainland futures, Locus passes your Shinny login to TqSdk in a local process. TqSdk connects directly to its provider for authentication and requests such as symbols and date ranges. This connection bypasses the in-app proxy. Locus excludes these credentials from SQLite and backups. You can save your login in the system credential store to reconnect on startup. Switching TqSdk off removes the saved login. Cached market data stays on your device. Footprints and bubbles use a local volume change cache separated by a hash of your account name. Cache writes periodically remove records older than about 30 days of market data. With historical access and backfill enabled, a separate local TqSdk process uses the same login to request missing snapshots.
  - When you enable and open Sina Finance futures history, Locus requests the continuous contract code over HTTPS from `stock2.finance.sina.com.cn` using the app’s network settings. These requests do not contain your Shinny credentials.
  - If you configure an HTTP, HTTPS, SOCKS5 or SOCKS5h proxy in **Data Sources**, supported market-data requests, push/webhook alerts, update checks, downloads and Locus Hub requests use it by default. Custom routing can send selected feeds and services directly to their destinations, which then see your direct outbound IP. Mainland futures SDKs, the Longbridge SDK and local broker terminals retain their own network settings. Loopback addresses (`127.0.0.1`, `localhost`, `[::1]`) always bypass it.
  - **Test connection** ignores routing rules and always uses the draft proxy for the update manifest at `dl.locuschart.com` and a WebSocket handshake with `streamer.finance.yahoo.com`. It does not save the draft or send market account tokens. SOCKS5 resolves target names locally and SOCKS5h resolves them at the proxy. The proxy sees the destination. Use a trusted connection because HTTP and SOCKS5 proxy authentication is unencrypted.
  - Remote custom market APIs enforce `https://`; loopback addresses (`127.0.0.1`, `localhost`, `[::1]`) may use `http://`;
  - Submitting a new endpoint sends format-detection sample requests carrying the entered bearer token to that endpoint only; switching between saved endpoints isolates each token to its original address; automatic HTTP redirects are disabled.
- **Information Received by Providers:** Your outbound IP address, requested symbols and intervals, request timing, application User-Agent (such as `Locus/0.1`), and any required authentication token.
- **Independent Relationship:** Technical compatibility or disabled default presets do not make any provider a data processor acting on Jason's behalf, nor do they imply endorsement or affiliation. See [Market Data & Third-Party Services](DATA_SOURCES.md) and each provider's privacy policy.

### 3.2 Outbound Push & Webhook Alert Channels

- **When triggered:** Only when you configure and enable a channel in **Settings → Push & Webhooks** and either a trade plan fires or you click **Test**, your device sends a direct HTTP POST request to the configured service (automatic redirects disabled).
- **Supported Channels:** Telegram Bot API (`https://api.telegram.org`), Feishu / Lark Webhook, DingTalk Webhook, WeCom Webhook, Discord Webhook, Bark (iOS Push), and custom JSON Webhooks.
- **Information Transmitted:** Your outbound IP address, application User-Agent (`Locus-Alerts/0.1`), channel authentication credentials (Bot Token, Chat ID, Webhook URL, or optional Bearer secret), and alert payload (plan name, direction, symbol, exchange, timeframe, trigger price or threshold, plus the full structured `signal` JSON object for custom JSON Webhooks).
- **Transport Security Notice:** Push channels accept both `https://` and `http://` to accommodate local or private-network receivers. **Always use `https://` for any non-local webhook endpoint** to prevent interception of alerts or credentials in transit.

### 3.3 Operating-System Notifications & Background Execution

- Triggered trade plans invoke native desktop notifications (requesting notification authorization on macOS). Notifications can display the **symbol, plan name, direction, and trigger price**.
- Your operating system may display or retain notifications in the notification center or on the lock screen according to your OS settings. Adjust lock-screen visibility in system settings if desired.
- While active trade plans exist, closing the main window may hide Locus to the system tray to maintain local monitoring until you explicitly quit the application.

### 3.4 Software updates

- **Settings → Software Updates** offers manual checks and controls for automatic checks and background downloads. When enabled, the main window checks at launch, on resume and during extended sessions. Successful checks are spaced 24 hours apart. Failed requests may be retried with a delay.
- Locus requests release metadata and matching update files from `dl.locuschart.com` over HTTPS. Fallbacks include GitHub Releases, its API and asset hosting services. Update checks and downloads share the App updates routing rule. Hosts may receive the outbound IP, time, request headers and requested version and platform filename. Locus sends no account, unique device ID, trading plans, workspace or usage analytics.
- New installations default to background downloads only on connections the system identifies as unmetered and unrestricted. Existing users can opt in. When network cost is unknown, downloads require user action. Release metadata, update packages, preferences, reminder times and temporary session and monitoring recovery records stay on the device. Installation and restart require user action.

### 3.5 External Links & Local Diagnostics

- **External Links:** Clicking a GitHub repository, release, provider legal document, or `mailto:` link opens your system's browser or email client. GitHub and your email provider govern data processed on their platforms. **Public GitHub issues are visible to everyone.**
- **Diagnostics:** Technical errors may write to local process stderr or OS diagnostic logs; Locus never uploads logs automatically. If you voluntarily share logs, screenshots, backup files, or database copies for troubleshooting, **redact all API keys, push/webhook tokens, personal financial holdings, and unrelated sensitive information beforehand**.

### 3.6 Community indicators (Locus Hub)

**Sync is off by default.** Sync once requests the signed catalog and its update information. With automatic sync enabled, the main window checks freshness at startup and when you open Community. It requests updates about six hours after the last successful sync while running and may retry failures. Turn off automatic sync in Community. Viewing details, reading source or installing a version may request its preview or source. Search and favorites stay local. Sync excludes positions, trades, charts, accounts, market API keys and the list of installed indicators.

Requests follow the Community indicators rule in Network Proxy. Distribution hosts, configured read-only fallback sites, proxies and hosting providers may see connection details such as IP address, time and requested resources. Download requests may identify the indicator, version, digest and cache validator. Opening a link connects your browser to the destination.

**Submission requires separate confirmation.** Local checks, synthetic previews and package export keep your submission on your device. Submit for review sends the reviewed source and comments, manifest (including IDs, public byline, GitHub login, license and provenance), documentation, changelog, synthetic tests, optional preview and a random receipt credential to the Publisher’s intake service. A status check sends only the submission ID and that credential. The service retains a credential digest to check receipts and temporarily counts requests by source to limit abuse. Submission and status requests stay off distribution mirrors. Check each file for personal information, secrets and unauthorized material.

Reviewers may check authorship, calculation results and permissions. Material authorized for publication may appear in public code repositories, websites and mirrors. Others may retain and redistribute copies under the applicable license. Removing a listing may leave commit history, downloads and third-party copies intact.

---

## 4. Information You Voluntarily Provide When Contacting the Publisher

1. **What We Receive:** When you email [zixuan_hui@foxmail.com](mailto:zixuan_hui@foxmail.com) or post in the official repository, Jason receives your sender address, message body, attachments, and any context you choose to include. Do not share personal data of third parties unless you are lawfully authorized to do so.
2. **Purposes:** Used strictly to respond to your inquiry, investigate and resolve reported bugs, address software licensing questions, fulfill privacy or rights requests, and meet applicable legal obligations.
3. **Legal Bases:** Where applicable law requires identifying a lawful basis for processing voluntary support correspondence, processing relies on one or more of the following depending on context and jurisdiction:
   - **Performance of requested assistance or relevant contractual relationship** (e.g., technical support or licensing inquiries);
   - **Compliance with legal obligations** (e.g., responding to statutory rights or regulatory requests);
   - **Explicit separate consent**, where specifically required by applicable law;
   - **Legitimate interests** (where EU/UK GDPR applies, limited to resolving your voluntary inquiry without overriding your fundamental rights and freedoms; you may object at any time).
   - No single legal basis is claimed to govern every jurisdiction or activity, and first-run acknowledgement does not substitute for separate consent where required by law.

---

## 5. International Data Transfers

1. **User-Initiated Third-Party Connections:** Enabling market data feeds, overseas push/webhook platforms (such as Telegram or Discord), or remote custom gateways outside your country causes your device to communicate directly across borders with those third-party operators. Such transfers are initiated solely by your local configuration and are governed by the chosen provider's location, terms, and privacy policy. The Publisher does not relay these requests and makes no representation regarding a third-party provider's transfer safeguards; accepting these terms is not blanket consent to third-party international transfers.
2. **Support Communications:** The Publisher is based in the People's Republic of China. If you contact the Publisher from outside mainland China by email or GitHub, the correspondence you voluntarily send will be received and processed in China solely to handle your request.

3. Community distribution, review, code hosting and mirrors may operate outside your country. Online use transfers the data in section 3.6 to the relevant services. Published works may be accessed worldwide.

---

## 6. Retention, Storage Locations & Complete Deletion

### 6.1 Local Device Data

- **Retention:** Local records remain on your device until deleted or overwritten via the app, backup operations, or your operating system. Aside from startup cleanup of unreferenced drawing image blobs and older dated price-basis cache vintages, Locus does not promise fixed automatic expiry for all local caches or records.
- **Credential Removal Limits:** Clearing an API key in Data Sources or deleting a push channel removes the active SQLite record locally, but **does not revoke the credential or webhook with its issuer** and cannot guarantee secure erasure from filesystem journals, SQLite WAL files, or OS/cloud backups. Always revoke and rotate compromised credentials directly with the issuing service.
- **Complete Removal Paths:** Uninstalling the application binary may leave user data behind. To erase all local Locus data, **fully quit Locus**, back up anything you wish to keep, and delete the application data directory (`locus.sqlite`, `-wal`, `-shm`) plus associated WebView storage:
  - **macOS:** `~/Library/Application Support/com.locus.terminal/` (and WebKit/Caches storage for `com.locus.terminal`)
  - **Windows:** `%APPDATA%\com.locus.terminal\` (and WebView2 user data under `com.locus.terminal`)
  - **Linux:** `~/.local/share/com.locus.terminal/` (or `$XDG_DATA_HOME/com.locus.terminal/`) and associated WebKitGTK storage
- Deleting only `locus.sqlite` does not clear WebView preferences or exported `.json` backup files. The Publisher cannot remotely access or delete files on your device or logs held by third-party providers.

### 6.2 Support Correspondence

- Emails and correspondence are retained only for as long as necessary to resolve your request, comply with applicable legal obligations, or address disputes, after which they are manually deleted (no automated scheduled deletion is promised).
- You may request deletion at [zixuan_hui@foxmail.com](mailto:zixuan_hui@foxmail.com). Underlying email hosts and backups may retain copies temporarily under their own policies.

### 6.3 Clearing community data

Uninstall unreferenced versions in Community. In My submissions, remove local records for unsent, returned or declined packages. The app attempts to clear the local receipt credential when it detects publication. Uninstalling preserves withdrawal and version-integrity records. For full local removal follow section 6.1 and check separate exports and backups. Deleting a local record leaves submitted files with the reviewer.

The intake queue removes package files when a submission is returned, declined or closed by a maintainer after publication. At cleanup, unresolved manual reviews are returned once 30 days have elapsed since submission. Compact receipts and feedback are normally kept for up to 30 days after closure and may be cleared sooner for capacity reasons. This schedule applies to the intake queue only. For earlier removal, public history or other review copies, contact the Publisher at the address above with the submission ID. Keep your receipt credential private.

---

## 7. Your Choices & Statutory Rights

1. **In-App Controls:** You may disable or remove market data sources, clear saved API keys, pause or delete push channels, edit or delete watchlists, drawings, trade plans, and journal entries, export local backups, and manage OS notification permissions at any time.
2. **Statutory Data-Subject Rights:** Regarding personal information actually held by the Publisher (such as support correspondence), and to the extent granted by applicable law (including PRC PIPL, EU/UK GDPR, CCPA/CPRA, or comparable laws), you may request:
   - Access to, copies of, or portability of your personal information;
   - Rectification or completion of inaccurate or incomplete information;
   - Deletion or restriction of processing;
   - Objection to processing based on legitimate interests, or withdrawal of consent (without affecting prior lawful processing);
   - Lodging a complaint with your competent data-protection authority.
3. **Exercising Rights:** Submit requests to [zixuan_hui@foxmail.com](mailto:zixuan_hui@foxmail.com). Requests are handled within statutory deadlines where applicable, with identity verification limited to what is reasonably necessary. The Publisher cannot access or erase records held solely on your device or independently by third-party services.
4. **No Sale or Behavioral Advertising:** Locus does not sell personal information, does not share personal information for cross-context behavioral advertising, and uses no advertising cookies or telemetry opt-ins.

---

## 8. Children & Minors

Locus is a financial-market analysis tool intended for adults and is **not directed at children or minors below the applicable statutory minimum age** (e.g., under 14 under PRC PIPL or under 13/16 under applicable international laws). Do not submit minors' personal information via email or public issues. If you believe such information has been sent without required guardian consent, contact [zixuan_hui@foxmail.com](mailto:zixuan_hui@foxmail.com) for prompt review and deletion.

---

## 9. Policy Updates & Contact

1. **Changes:** Material updates to this Policy will receive a new version number and effective date and will trigger an in-app notice upon your next launch. Where new processing legally requires separate consent, such consent will be sought prior to that processing.
2. **Preservation of Rights:** Nothing in this Policy limits rights granted to you under mandatory applicable law.
3. **Contact:** For questions, concerns, or privacy requests:
   - **Publisher & Privacy Contact:** Jason (China)
   - **Email:** [zixuan_hui@foxmail.com](mailto:zixuan_hui@foxmail.com)
   - **Related Legal Documents:** [Terms of Use & Software License](TERMS.md) · [Investment & Alert Risk Disclosure](RISK.md) · [Market Data & Third-Party Services](DATA_SOURCES.md)
