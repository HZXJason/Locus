<div align="center">

<img src="assets/locus-icon.png" alt="Locus Logo" width="88" height="88" />

# Locus

**本地优先的跨市场桌面看盘终端 · 一站覆盖 加密资产 · 美股 · A 股**

无限多窗格平铺 · Rust 原生自定义公式指标引擎 · 多腿风控计划与 AI 复盘导出 · 全周期同步回放 · 7 路直连推送<br />
**免费 · 原生高性能 · 零账号 · 零广告 · 零中转**

**简体中文** · [English](README.en.md)

<p>
  <a href="https://github.com/HZXJason/Locus/releases/latest">
    <img src="https://img.shields.io/github/v/release/HZXJason/Locus?style=flat-square&color=10b981&label=%E6%9C%80%E6%96%B0%E7%89%88%E6%9C%AC" alt="最新版本" />
  </a>
  <a href="https://github.com/HZXJason/Locus/releases/latest">
    <img src="https://img.shields.io/badge/macOS-Universal%20%C2%B7%20Apple%20%E5%85%AC%E8%AF%81-0f172a?style=flat-square&logo=apple&logoColor=white" alt="macOS Universal" />
  </a>
  <a href="https://github.com/HZXJason/Locus/releases/latest">
    <img src="https://img.shields.io/badge/Windows-x64%20(NSIS%20%2F%20MSI)-1d4ed8?style=flat-square&logo=windows11&logoColor=white" alt="Windows x64" />
  </a>
  <a href="docs/legal/PRIVACY.zh-CN.md">
    <img src="https://img.shields.io/badge/%E6%9C%AC%E5%9C%B0%E4%BC%98%E5%85%88-%E9%9B%B6%E8%B4%A6%E5%8F%B7%20%C2%B7%20%E9%9B%B6%E9%81%A5%E6%B5%8B-0284c7?style=flat-square" alt="本地优先" />
  </a>
  <a href="LICENSE">
    <img src="https://img.shields.io/badge/%E8%AE%B8%E5%8F%AF-%E5%AE%98%E6%96%B9%E5%AE%89%E8%A3%85%E5%8C%85%E5%85%8D%E8%B4%B9%E4%BD%BF%E7%94%A8-475569?style=flat-square" alt="许可协议" />
  </a>
</p>

<h3>
  <a href="https://github.com/HZXJason/Locus/releases/latest">⬇️ 下载 macOS / Windows 正式版</a>
  &nbsp;&nbsp;·&nbsp;&nbsp;
  <a href="#highlights">✨ v0.2.7 亮点</a>
  &nbsp;&nbsp;·&nbsp;&nbsp;
  <a href="CHANGELOG.md">📋 更新日志</a>
  &nbsp;&nbsp;·&nbsp;&nbsp;
  <a href="https://github.com/HZXJason/Locus/discussions">💬 社区交流</a>
</h3>

<br />

<img src="assets/hero-workspace.png" alt="Locus 多市场 2x2 看盘工作台：BTCUSDT SMC/FVG、NVDA、贵州茅台 600519 与 SPY" width="100%" />

</div>

<br />

<a id="highlights"></a>

## ✨ v0.2.7 最新版本亮点

> [!TIP]
> **v0.2.7 现已正式发布（macOS Universal 已公证 + Windows x64 NSIS / MSI）** — [立即前往 GitHub Releases 下载](https://github.com/HZXJason/Locus/releases/tag/v0.2.7)

### 0.2.7 本次更新

改进实时分钟 K 线与小时历史续页；收线倒计时可在 K 线设置中开关；回放做多、做空新增随涨跌配色变化的入场箭头。未知成交量、部分成交量与完整数据保持区分，历史覆盖取决于所选行情源。

<table>
  <tr>
    <td width="50%" valign="top">
      <h4>🧮 原生 Rust 自定义公式指标引擎</h4>
      内置类通达信 / Pine 风格公式解析与执行引擎与编辑器，支持自定义参数、<code>DRAWICON</code> / <code>DRAWTEXT</code> / <code>NODRAW</code>、主副图叠加与 SQLite 持久化备份，零外部依赖即时生效。
    </td>
    <td width="50%" valign="top">
      <h4>📐 单指标独立坐标轴 & 自由垂直拖拽</h4>
      每个指标可独立选择「跟随主图 / 无坐标 / 独立坐标」，支持画布自由垂直拖拽与叠加文字标签（<code>FVG</code> / <code>SMC</code> / <code>AVWAP</code> / <code>POC</code>）按需开关，多指标叠加清爽不挤压。
    </td>
  </tr>
  <tr>
    <td width="50%" valign="top">
      <h4>🎯 多腿交易计划 & 一键 AI 复盘导出</h4>
      支持首仓 + 多条分批加仓 + 统一止损 + 多档止盈，事前实时计算保守盈亏比与价格阶梯；复盘支持逐腿偏差核对，一键导出 ChatGPT / Claude / Gemini 复盘提示词包。
    </td>
    <td width="50%" valign="top">
      <h4>⚡️ 高频看盘与工作区交互打磨</h4>
      画线工具自动记忆上次样式；新建标签页直达工作区模板启动页；顶部栏新增「技术指标」「新建交易计划」快捷入口；代码搜索右侧一键星标加自选。
    </td>
  </tr>
</table>

---

## 为什么选择 Locus？

很多交易者每天要在 4 个软件之间来回切换——想要多图同屏、多指标叠加、日内回放、自定义公式或 Webhook 推送，动辄需要昂贵的按月订阅。**Locus 基于 Rust + Tauri 打造原生桌面级看盘体验，把加密资产、美股与 A 股放进一个完全免费、无人工限制的本地终端。**

| 核心能力 | TradingView 免费版 | 传统券商 / 交易所网页端 | **Locus（免费桌面版）** |
| :--- | :---: | :---: | :---: |
| **桌面平台支持** | 浏览器 / 网页套壳 | 仅限自家生态 | **macOS Universal（Apple 公证）+ Windows x64 原生应用** |
| **多图平铺 & 多屏联动** | 仅限单图（分屏付费） | 各市场割裂 | **1–8 窗格自由平铺 + 模板标签页 + 独立副屏同步** |
| **技术指标与独立坐标** | 最多叠加 2 个 | 内置有限 | **无数量限制（19+ 内置指标含 FVG / SMC + 独立坐标轴）** |
| **自定义公式 & 量化扩展** | 封闭 Pine Script | 几乎不可扩展 | **内置 Rust 公式编辑器 + Python Localhost Bridge** |
| **全周期 K 线回放** | 日线以下需订阅 | 多数不支持 | **全周期本地同步回放 + 模拟盘练习 + 高清快照** |
| **交易计划、推送与复盘** | 1–2 条，Webhook 付费 | 仅限自家 App | **多腿风控计划 + 7 路免费直连推送 + AI 复盘导出** |
| **跨市场行情覆盖** | 美股/A 股延迟或受限 | 单一市场 | **加密 + 美股（盘前/盘后/夜盘）+ A 股（复权画线不飘移）** |
| **账号、广告与隐私** | 强制登录 + 弹窗广告 | 强登录 + 信息流干扰 | **零账号 · 零广告 · 零中转 · 数据 100% 存本机 SQLite** |

---

## 核心功能全景

### 1. 三市场零中转直连 · 对国内网络深度优化

- **加密资产（24/7 实时 WebSocket）**：支持 **Binance**（现货、U 本位/币本位合约）、**OKX**（现货、永续、交割）、**Bitget**（现货与合约），按交易所独立开关。
- **美股（实时 WS + 盘前 / 盘后 / 夜盘全时段）**：内置 Yahoo Finance 实时 WS、**东方财富美股（免代理高速直连）**，以及 **Finnhub / Alpaca IEX** 免费官方逐笔 WS 适配器（应用内附图文申请教程与 Alpaca 密钥本地拼接器），支持盘前/盘后/夜盘 K 线与双行报价。
- **A 股（前后复权画线自动锚定）**：直连东方财富，切换前复权/后复权或跨除权除息日期后，趋势线与支撑阻力位自动锚定不飘移。
- **内置应用级 HTTP/WS 代理**：一键填入 Clash（`:7890`）、Surge（`:6152`）、v2rayN（`:10809`），行情、推送通道与更新检测统一走代理，`127.0.0.1` 自动直连绕过。

<div align="center">
  <img src="assets/data-sources-and-bridge.png" alt="Locus 数据源管理与本机 Python 桥接" width="96%" />
</div>

### 2. Rust 原生算力 · 自定义公式、SMC / FVG 与全周期同步回放

- **内置 Rust 自定义公式编辑器**：支持类通达信 / Pine 风格指标编写、自定义输入参数、常用技术函数与 `DRAWICON` / `DRAWTEXT` / `NODRAW` 绘图指令，在应用内即可校验、绑定图表并随工作区备份。
- **19+ 内置高速指标 & 独立缩放**：SMA、EMA、WMA、布林带、VWAP / AVWAP、SuperTrend、EMA Ribbon、时段高低点、唐奇安通道、**失衡区 FVG**、**聪明钱结构 SMC（BOS/CHoCH、订单块 Order Block、波段高低点）**、VOL、MACD、RSI、相对强弱 RS、KDJ、ATR、OBV、ADX；支持单指标独立坐标轴与图上标签按需开关。
- **全周期本地 K 线回放**：任意周期点选起始 K 线，支持多窗格同步推演、内置模拟盘练习，以及 `⌘⇧S` / `Ctrl+Shift+S` 一键高清快照。

<div align="center">
  <img src="assets/replay-and-journal.gif" alt="Locus 全周期 K 线回放与实时交互演示" width="96%" />
</div>

### 3. 多腿交易计划、事前风控计算、7 路直连推送与 AI 复盘导出

- **多腿交易计划与事前风控计算器**：在同一计划中配置首仓、多条条件触发**分批加仓（Scale-In）**、统一保护性**止损**与多档**分批止盈**（按比例 / 股数 / 剩余仓位）；结合持久化**账户净值与最大风险比例**基准，保存前实时预览首仓与满仓情景、保守盈亏比、满仓保本价与交互式价格阶梯。
- **托盘后台监控 + 7 路免费直连推送**：关闭主窗口后活跃计划自动驻留系统托盘持续监控；触发后由本机直发 **飞书 / Lark**、**钉钉**、**企业微信**、**Telegram Bot**、**Discord**、**Bark (iOS)** 或 **自定义 JSON Webhook**（内置每通道保姆级配置指南）。
- **逐腿复盘日志 & 一键 AI 复盘导出**：自动核对每条执行腿的计划价/量与实际成交，统计滑点、未执行加仓、提前止盈、止损偏离与 R 倍数；一键复制中英文复盘 Prompt 数据包（直贴 ChatGPT / Claude / Gemini）或导出标准结构化 JSON（`locus.ai-review.v1`）。

<div align="center">
  <img src="assets/alerts-and-push.png" alt="Locus 交易计划提醒、风控计算与手机推送配置" width="96%" />
</div>

### 4. Python Localhost Bridge — 把量化研究直接投屏到 120fps 图表

除内置公式引擎外，还可在 `http://127.0.0.1:8787` 启动本地 Python 服务（实现 `/bars`、`/symbols` 与 `/studies`），将 Pandas、AkShare、yfinance、TA-Lib 或 DuckDB 算出的因子曲线与买卖点信号实时叠加到 Locus 图表。在 **设置 → 数据源管理 → 本机桥接** 可一键导出零依赖模板脚本，或查看 [docs/examples/locus_bridge_example.py](docs/examples/locus_bridge_example.py)。

### 5. 高频效率工作区 · 深浅双色主题

- **顺手的日常看盘细节**：每个画线工具自动记忆上一次的颜色/线宽/填充样式；新建标签页优先展示已保存的工作区模板；代码搜索最右侧星标一键加自选；支持画布自由垂直拖拽。
- **主题与更新体验**：自由切换深色/浅色主题、中英文界面、红涨绿跌/绿涨红跌；内置 **设置 → 检查更新**（标准 GitHub Releases 公开元数据检测，零遥测）。

<div align="center">
  <img src="assets/light-theme.png" alt="Locus 浅色主题看盘界面" width="96%" />
</div>

---

<a id="download"></a>

## ⬇️ 下载与安装

前往 [GitHub Releases 最新版本页面](https://github.com/HZXJason/Locus/releases/latest) 获取对应系统的官方安装包：

| 平台 | 推荐安装包 | 系统要求 | 签名与校验说明 |
| :--- | :--- | :--- | :--- |
| **macOS（通用版）** | `Locus_x.y.z_universal.dmg` | Apple Silicon（M1–M4）与 Intel Mac | 已完成 **Apple Developer ID 签名与 Apple 公证**，拖入「应用程序」即可直接运行 |
| **Windows 64 位** | `Locus_x.y.z_x64-setup.exe`（推荐）<br />`Locus_x.y.z_x64_en-US.msi` | Windows 10 / 11 64 位（使用系统 WebView2） | 当前暂未购买代码签名证书；如遇 SmartScreen 提示，核对发布页 `SHA-256` 后点「更多信息 → 仍要运行」 |

> [!NOTE]
> **无损平滑升级**：覆盖安装新版本会自动保留全部本地画线、自定义指标公式、工作区模板、交易计划、复盘日志与数据源配置，SQLite 数据库将自动完成迁移。

---

## 隐私与安全原则

- **真正本地优先**：无 Locus 账号体系、无发布者云端同步或行情中转服务器、无广告 SDK、无使用遥测与自动崩溃日志上传。
- **绝不代为下单**：Locus 仅作本地看盘、分析与条件提醒，**绝不提交、修改或撤销交易订单，不托管任何资金**。
- **凭证安全边界**：本机 `locus.sqlite` 中的 API 密钥、代理地址与推送凭证当前未做应用层加密。**请仅使用只读行情权限凭证，严禁录入下单/提现密钥或钱包私钥。**
- **备份自动脱敏**：导出的本地 `.json` 工作区备份强制排除所有 API 密钥与推送 Token。

---

## 路线图（Roadmap）

- [x] **v0.1.0**：macOS Universal 正式版、三市场直连、19+ 内置指标（含 FVG/SMC）、全周期同步回放、7 路直连推送、交易复盘、Python Bridge 与应用内检查更新。
- [x] **v0.1.1**：美股夜盘分钟/小时级 K 线、美股最新日/周/月线修复与东方财富美股时区/节假日增强。
- [x] **v0.2.0**：**Windows x64 官方安装包（NSIS / MSI）**、多腿交易计划与事前风控计算器、逐腿复盘对账与一键 **AI 复盘导出**。
- [x] **v0.2.7**：**原生 Rust 自定义公式指标引擎与内置编辑器**、单指标独立坐标轴、自由垂直拖拽、画线样式记忆、新建标签页模板启动页、叠加标签开关与搜索快捷加自选。
- [ ] **近期**：Linux 官方构建与安装包发布。
- [ ] **近期**：接入操作系统钥匙串 / 凭据管理器（macOS Keychain / Windows Credential Manager）加密存储本地凭证。
- [ ] **持续**：根据社区反馈持续扩充公式函数库、内置指标、画线工具与数据源适配器。

> 觉得 Locus 好用？欢迎点击右上角 **⭐ Star** 并开启 **Watch → Custom → Releases**，第一时间收到新版本推送！

---

## 法律声明、许可与支持

[使用条款与软件许可](docs/legal/TERMS.zh-CN.md) · [专有软件许可](LICENSE) · [投资与提醒风险披露](docs/legal/RISK.zh-CN.md) · [隐私政策](docs/legal/PRIVACY.zh-CN.md) · [行情数据与第三方服务](docs/legal/DATA_SOURCES.zh-CN.md) · [第三方软件许可声明](THIRD_PARTY_NOTICES.md)

官方安装包依据 [专有软件许可](LICENSE) 免费使用；原创代码保留版权（© 2026 Jason），不属于开源软件；第三方组件适用各自开源协议。

发布者：**Jason**（中国） · 联系邮箱：[zixuan_hui@foxmail.com](mailto:zixuan_hui@foxmail.com)  
公开 Issue 对全网可见，**请勿提交 API 密钥、Webhook Token、个人账户资料或未脱敏日志**。
