<div align="center">

<img src="assets/locus-icon.png" alt="Locus Logo" width="84" height="84" />

# Locus

**本地优先的跨市场桌面看盘终端——一站覆盖加密资产、美股与 A 股。**  
无限多窗格平铺、无限技术指标（内置 FVG / SMC）、全周期本地 K 线回放、7 路手机/Webhook 直连提醒、Python 自定义指标桥接——**免费、原生高性能、零广告、无订阅付费墙。**

[简体中文](README.zh-CN.md) · [English](README.md)

[![Latest Release](https://img.shields.io/github/v/release/HZXJason/Locus?style=flat-square&color=22c55e&label=%E7%AB%8B%E5%8D%B3%E4%B8%8B%E8%BD%BD)](https://github.com/HZXJason/Locus/releases/latest)
[![Platform](https://img.shields.io/badge/macOS-Universal%20(Apple%20Silicon%20%2B%20Intel)-0f172a?style=flat-square&logo=apple)](https://github.com/HZXJason/Locus/releases/latest)
[![Architecture](https://img.shields.io/badge/%E6%9C%AC%E5%9C%B0%E4%BC%98%E5%85%88-%E9%9B%B6%E8%B4%A6%E5%8F%B7%20%C2%B7%20%E9%9B%B6%E9%81%A5%E6%B5%8B-0284c7?style=flat-square)](docs/legal/PRIVACY.zh-CN.md)
[![License](https://img.shields.io/badge/%E8%AE%B8%E5%8F%AF-%E5%AE%98%E6%96%B9%E5%AE%89%E8%A3%85%E5%8C%85%E5%85%8D%E8%B4%B9%E4%BD%BF%E7%94%A8-475569?style=flat-square)](LICENSE)

<h3>
  <a href="https://github.com/HZXJason/Locus/releases/latest">⬇️ 下载 macOS 正式版（Universal DMG）</a>
  &nbsp;·&nbsp;
  <a href="CHANGELOG.md">📋 更新日志</a>
  &nbsp;·&nbsp;
  <a href="https://github.com/HZXJason/Locus/discussions">💬 社区交流</a>
</h3>

<br />

<img src="assets/hero-workspace.png" alt="Locus 多市场 2x2 看盘工作台：BTCUSDT SMC/FVG、NVDA、贵州茅台 600519 与 SPY" width="100%" />

</div>

---

## 为什么选择 Locus？

很多交易者每天要在 4 个软件之间来回切换——想要多图同屏、多指标叠加、日内回放或 Webhook 推送，动辄要付昂贵的月度订阅费。**Locus 用 Rust + Tauri 打造原生桌面级看盘体验，把加密资产、美股和 A 股放进一个完全免费、无限制的本地终端。**

| 核心能力 | TradingView 免费版 | 传统券商 / 交易所网页端 | **Locus（免费桌面版）** |
| :--- | :---: | :---: | :---: |
| **多图平铺 & 多屏联动** | 仅限单图（分屏需付费） | 各市场割裂 | **1–8 窗格自由平铺 + 多标签 + 独立副屏同步** |
| **单图指标叠加数量** | 最多 2 个 | 受限于平台内置 | **无数量限制（内置 19+ 指标，含 FVG / SMC / VWAP / RS）** |
| **全周期 K 线回放** | 日线以下需订阅付费 | 多数不支持 | **全周期本地回放 + 多图同步 + 模拟盘练习** |
| **交易计划与手机推送** | 仅 1–2 条，Webhook 付费 | 仅限自家 App | **本地无限交易计划 + 7 大通道免费直连推送** |
| **跨市场一站看盘** | 美股/A 股受限或延迟 | 单一市场 | **加密 + 美股（盘前/盘后/夜盘）+ A 股（复权画线不飘移）** |
| **自定义指标与策略** | 需学封闭 Pine Script | 几乎不可扩展 | **Python Localhost Bridge（直接用 Pandas / AkShare / TA-Lib）** |
| **账号、广告与隐私** | 强制登录 + 弹窗广告 | 强登录 + 信息流干扰 | **零账号 · 零广告 · 零中转 · 数据 100% 存本机 SQLite** |

---

## 核心优势一览

### 1. 三市场零中转直连 · 对国内网络深度优化
- **加密资产（24/7 实时 WebSocket）**：支持 Binance（现货、U 本位/币本位合约）、OKX（现货、永续、交割）、Bitget（现货与合约），按交易所独立开关。
- **美股（实时 WS + 盘前/盘后/夜盘双行报价）**：内置 Yahoo Finance 实时 WS、**东方财富美股（免代理高速直连）**，以及 **Finnhub / Alpaca** 免费官方逐笔 WS 适配器（应用内自带图文申请教程与 Alpaca 双密钥本地拼接工具）。
- **A 股（前后复权画线自动锚定）**：直连东方财富，切换前复权/后复权或跨除权除息日期后，趋势线与支撑阻力位自动锚定不飘移。
- **内置应用级 HTTP/WS 代理**：一键填入 Clash（`:7890`）、Surge（`:6152`）、v2rayN（`:10809`），行情、推送通道与更新检测统一走代理，`127.0.0.1` 自动直连绕过。

<div align="center">
  <img src="assets/data-sources-and-bridge.png" alt="Locus 数据源管理与本机 Python 桥接" width="96%" />
</div>

### 2. Rust 原生算力、SMC / FVG 与多图同步全周期回放
- **19+ 内置技术指标**：SMA、EMA、WMA、布林带、VWAP、SuperTrend、EMA Ribbon、时段高低点、唐奇安通道、**失衡区 FVG**、**聪明钱结构 SMC（BOS/CHoCH、订单块 Order Block、波段高低点）**、VOL、MACD、RSI、相对强弱 RS、KDJ、ATR、OBV、ADX——全部由 Rust `sv-math` 引擎高速计算。
- **全周期本地 K 线回放**：任意周期点选起始 K 线，支持多窗格同步推演、内置模拟盘下单练习，以及 `⌘⇧S` 一键高清图表快照。

<div align="center">
  <img src="assets/replay-and-journal.gif" alt="Locus 全周期 K 线回放与实时交互演示" width="96%" />
</div>

### 3. 本地后台交易计划、7 路手机推送与交易复盘日志
- **托盘后台持续监控**：支持基于价格、技术指标、矢量画线组合条件创建入场（Entry）、止损（SL）、止盈（TP）计划；有活跃计划时关闭主窗口自动驻留系统托盘监控，点击 Dock 图标随时一键唤回。
- **7 大手机 / Webhook 免费直连推送**：无需中转服务器，触发后由本机直发 **飞书 / Lark**、**钉钉**、**企业微信**、**Telegram Bot**、**Discord**、**Bark (iOS)** 或 **自定义 JSON Webhook**，并内置每一种通道的保姆级配置教程。
- **复盘日志与无密钥本地备份**：记录计划/实盘成交价、R 倍数、标签、复盘笔记与图表截图；支持一键导出本地 `.json` 备份迁移（强制隔离排除所有 API 密钥与推送 Token）。

<div align="center">
  <img src="assets/alerts-and-push.png" alt="Locus 交易计划提醒与手机推送配置" width="96%" />
</div>

### 4. 不用学 Pine Script——用 Python 把量化信号画到 120fps 图表上
在 `http://127.0.0.1:8787` 启动你的本地 Python 服务（实现 `/bars`、`/symbols` 与 `/studies`），即可把 Pandas、AkShare、yfinance、TA-Lib 或本地数据库算出的指标曲线和买卖点直接投影到 Locus 图表上。可在 **设置 → 数据源管理 → 本机桥接** 一键导出零依赖示例脚本，或直接查看 [docs/examples/locus_bridge_example.py](docs/examples/locus_bridge_example.py)。

### 5. 深浅双色主题 + 应用内一键检查更新
支持深色/浅色主题、中英文界面、红涨绿跌/绿涨红跌自由切换；可在 **设置 → 检查更新** 随时检测 GitHub Releases 新版本（支持关闭启动静默检测，零遥测）。

<div align="center">
  <img src="assets/light-theme.png" alt="Locus 浅色主题看盘界面" width="96%" />
</div>

---

## 下载与安装

1. 前往 [GitHub Releases](https://github.com/HZXJason/Locus/releases/latest) 下载最新的 **macOS Universal DMG**（同时原生支持 Apple Silicon M 系列与 Intel Mac）。
2. 双击 `.dmg`，将 **Locus.app** 拖入「应用程序（Applications）」目录。
3. 打开 Locus，阅览离线法律与隐私要点后，在首次市场引导中勾选要看盘的市场即可立即开始。

> [!NOTE]
> **平台支持说明**：首个正式版优先提供 **macOS Universal** 官方安装包（已完成 Apple Developer ID 签名与公证）；Windows 与 Linux 官方安装包已在路线图中。

---

## 隐私与安全承诺

- **真正本地优先**：无 Locus 账户、无发布者云端同步或行情中转服务器、无广告 SDK、无使用遥测与自动崩溃日志上传。
- **绝不代为下单**：Locus 仅作本地看盘、分析与条件提醒，**绝不提交、修改或撤销交易订单，不托管任何资金**。
- **凭证安全提醒**：当前保存在本机 `locus.sqlite` 中的 API 密钥、可选代理地址与推送凭证未进行应用层加密。**请仅使用具备只读行情权限的凭证，严禁录入下单/提现密钥或钱包私钥。**
- **备份凭证隔离**：导出的本地 `.json` 工作区备份强制排除所有 API 密钥与推送通道凭证。

---

## 路线图（Roadmap）

- [x] **v0.1.0**：macOS Universal 正式版、三市场直连、19+ 指标（含 FVG/SMC）、全周期回放、7 路直连推送、交易复盘、Python Bridge 及应用内检查更新。
- [ ] **近期**：Windows / Linux 官方自动化构建与安装包发布。
- [ ] **近期**：接入操作系统凭证保险库（macOS Keychain / Windows 凭据管理器）加密存储本地密钥。
- [ ] **持续**：根据社区高票反馈扩展指标、画线工具与数据源适配器。

> 觉得好用？欢迎点击右上角 **⭐ Star** 并开启 **Watch → Custom → Releases**，第一时间获取新版本与 Windows/Linux 版发布通知！

---

## 法律声明、许可与联系

- [使用条款与软件许可协议](docs/legal/TERMS.zh-CN.md) · [专有软件许可](LICENSE)
- [投资与交易提醒风险披露声明](docs/legal/RISK.zh-CN.md)
- [隐私政策](docs/legal/PRIVACY.zh-CN.md)
- [行情数据与第三方服务说明](docs/legal/DATA_SOURCES.zh-CN.md)
- [第三方软件许可声明](THIRD_PARTY_NOTICES.md)

官方安装包依据[专有软件许可](LICENSE)免费使用；原创代码保留版权（© 2026 Jason），不属于开源软件；第三方组件适用各自开源协议。

发布者：**Jason**（中国） · 联系邮箱：[zixuan_hui@foxmail.com](mailto:zixuan_hui@foxmail.com)  
公开 Issue 对全网可见，**请勿提交 API 密钥、Webhook Token、个人账户资料或未脱敏日志**。
