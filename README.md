<div align="center">

<img src="assets/locus-icon.png" alt="Locus Logo" width="88" height="88" />

# Locus

**本地优先的跨市场桌面看盘终端 · 加密资产 · 美股 · A 股 · 期货**

多窗格平铺 · 订单流与成交量分布 · Rust 原生公式引擎 · 多腿风控计划与 AI 复盘导出 · 全周期同步回放 · 7 路直连推送<br />
**免费 · 原生高性能 · 免 Locus 账号 · 零广告 · 零中转**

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
  <a href="#highlights">✨ v0.4.0 亮点</a>
  &nbsp;&nbsp;·&nbsp;&nbsp;
  <a href="CHANGELOG.md">📋 更新日志</a>
  &nbsp;&nbsp;·&nbsp;&nbsp;
  <a href="https://github.com/HZXJason/Locus/discussions">💬 GitHub 讨论区</a>
  &nbsp;&nbsp;·&nbsp;&nbsp;
  <a href="https://locuschart.com/">官网</a>
</h3>

<p>
  <strong>QQ 群</strong> <code>1140331555</code>
  &nbsp;&nbsp;·&nbsp;&nbsp;
  <a href="https://t.me/+YIHaOd-o5bphNzNl">Telegram</a>
  &nbsp;&nbsp;·&nbsp;&nbsp;
  <a href="https://discord.gg/uD2xf4rhFG">Discord</a>
</p>

<br />

<img src="assets/hero-workspace.png" alt="Locus 模拟行情演示 · 多市场 2x2 看盘工作台：BTCUSDT SMC/FVG、NVDA、贵州茅台 600519 与 SPY" width="100%" />

</div>

<br />

<a id="highlights"></a>

## ✨ v0.4.0 · 订单流、行情连接与 387 个内置公式

### 这根 K 线里，成交集中在哪个价位？

在 **设置 → 行情连接** 启用可用的 Binance 现货行情，打开 `BTCUSDT` 1 分钟图。在 **K 线设置** 中打开 **足迹图** 和 **成交量气泡**，先用自动价档和 Top 20，再放大一根 K 线查看细节。

| 想看什么 | 怎么看 |
| --- | --- |
| 哪个价位成交最多 | 足迹图的橙框标出成交量最大的价档（POC）。在 **订单流设置** 里切换卖量与买量、净量 Δ 或总成交量，悬停查看明细。 |
| 有没有单笔达到 5 BTC 的成交 | 把 **数据粒度** 改成 **原始逐笔**，按 **成交数量** 筛选，最小成交量填 `5`，显示范围选 **全部达标**。同价聚合的 5 BTC 可能来自多笔小额成交。 |
| 哪些价位挂单密集，挂单量如何变化 | 打开 **深度梯 DOM** 查看当前挂单，用 **流动性热力图** 追踪挂单量的变化。热力图只记录开启期间观察到的盘口，最多在本机保留 24 小时。挂单减少也可能是撤单。 |
| 一段走势中，成交最密集的区域有没有移动 | 在 **技术指标** 搜索 `VRVP`，平移图表观察可视范围的成交量分布。换成 `SVP` 可按交易日比较。也可以用画线工具框选固定区间，或从突破那一根开始锚定。 |

成交量分布按 K 线估算各价档的量。足迹和气泡使用行情源提供的成交记录，天勤使用快照增量估算。橙色短线提示数据不完整，缺口不能按零成交解读。回放时只展示已经走过的区间。

### 查清图上这笔报价来自哪里

点图表左上角的来源标签，进入 **当前标的**，分别查看图表来源和最新报价。点 **重新核对报价** 看上游时间。更换主源前，可以先查看受影响的提醒和交易计划，包括盘中触发、收盘确认和复权要求。

- **长桥与富途**　在 **设置 → 行情连接 → 添加连接** 中授权长桥，或连接本机富途 OpenD。可以分别给美股和沪深选择主源。比如用长桥看原有的 MSFT 自选，画线和计划仍跟随原代码。看盘外行情时，在长桥美股分钟图选 **ETH**，日线仍保留常规盘收盘价。获港股权限后可搜索 `00700`。
- **国内期货**　安装包内置天勤 TqSdk，用快期账号登录即可，无需另装 Python。登录时默认勾选保存到系统凭据库，临时使用可取消勾选。足迹按相邻快照的成交量差估算，一次增量可能包含多笔成交。
- **IBKR、MT5 和 Rithmic**　盈透需运行 TWS 或 IB Gateway。MT5 需在 MetaEditor 编译并挂载 LocusQuotes 2.00，再与 Locus 配对。Rithmic 仅接入 **Test** 环境，合约到期换月后需重新选择。

券商连接默认关闭，仅用于查看行情。报价、逐笔和盘口可能分别需要授权。长桥美股与 IBKR 的涨跌方向不能确定成交主动方。Locus 不会代你下单。

### 从内置指标开始研究自己的规则

**技术指标 → 内置** 新增 383 个从 Pine 移植的指标和 4 个缠论指标。可以搜 `ICT`、`Squeeze` 或「中枢」。点 **源码** 复制一份修改，原指标会保留。点 **研究** 则可挑选适合的输出，做分屏选股或本地回测。

例如，在连续交易的 1 分钟图上比较收盘价与最近三根完整 5 分钟 K 线的均价。在 **技术指标 → 自定义 → 新建自编公式** 中试试这段公式。

```text
基准: REQUEST("", "5", MA(C, 3));
上穿: CROSS(C, 基准), NODRAW;
下穿: CROSSDOWN(C, 基准), NODRAW;
```

用「上穿」和「下穿」作为回测的买入和卖出信号。五分钟柱收完才更新均线。研究时可选用本机实际收到收盘确认的时间，核对延迟对信号的影响。历史下载无法补出过去的实收时间。

编辑器支持右侧分屏和浮窗预览，每个公式最多 256 个输入参数。已有 Pine 脚本需先改写为 Locus 语法。

**核对模拟成交**　在 **组合与参数** 中，可为支持的股票设置交收、拆股和分红假设。对 Binance 现货，选择 **成交依据 → 逐笔成交**，用已结束的 UTC 日期下载并校验成交日包，比较同一个信号分几笔成交。所有标的合计最多 31 个日包，按整数基础币数量模拟撮合。

**自选列表** 支持拖动排序、单行显示和名称在前，导入时会列出未识别的标的或来源。

[版本说明与下载](https://github.com/HZXJason/Locus/releases/tag/v0.4.0) · [订单流入门](docs/crypto-orderflow.md) · [券商连接](docs/BROKER_QUOTES.md) · [国内期货](docs/cn-futures.md) · [公式示例](docs/formula-engine-capabilities.md) · [函数速查](docs/formula-reference.md) · [策略回测](docs/formula-backtest.md)

<details>
<summary>v0.3.1 自选、图表与回放</summary>

- **自选列表**　拖动左边缘调整宽度，双击恢复默认。点击旗标即可从七种颜色中选一种，再按颜色筛选股票。
- **图表**　K 线菜单用图标和说明展示原有六种形态，可收藏常用形态。价格轴更窄，在轴上右键即可添加价格警报。
- **技术指标**　左栏分为收藏、内置和自定义。进入 **自定义 → 新建自编公式** 编写公式，点星号加入收藏。
- **江恩工具**　新画的江恩方形可以分别设置分级、扇线与弧线。旧图保留原来的比例与联动方式。
- **交易计划**　固定价位用快速编辑，均线、画线或组合条件用高级编辑。切换时保留原规则。
- **回放**　切换周期时保留回放时点和模拟交易记录。未走完的 K 线只显示已回放的部分。

[版本说明与下载](https://github.com/HZXJason/Locus/releases/tag/v0.3.1) · [公式示例](docs/formula-engine-capabilities.md)

</details>

<details>
<summary>v0.3.0 · 美股智能路由、市场热图、期货与跨周期公式</summary>

### 美股智能路由，只有 Yahoo 也能用

假设 NVDA 常规盘收在 **123.62**，夜盘成交到了 **123.87**。自选、图表顶部和日线右轴跟到 **123.87**，夜盘单列 **+0.20%**。日线蜡烛仍收在 **123.62**，保留常规时段的开高低收。

在 **设置 → 行情连接 → 美股 → 智能行情** 中，只需启用 Yahoo 官方预设。额外接入的行情源各有分工。

| 你想解决的问题 | 可以怎么配 |
| --- | --- |
| 先看最新价、K 线和复权历史 | **Yahoo** 免密钥。夜盘报价先到时，价格线可以先动。 |
| 两路报价到达顺序不同 | **加 Finnhub**，按成交时间取更新的一笔。两路更新当前 1 分钟 K 线，Yahoo 确认开盘价、成交量和最终 K 线。 |
| 主源暂时没有新成交 | **加 Alpaca IEX** 作为备用报价。IEX 只覆盖一个交易所，成交量不叠加。 |
| 想核对较早的分时走势 | **Yahoo + Alpaca IEX** 有延迟 SIP 权限时，可校正收线已满 15 分钟的分时历史。校正不会补发交易提醒。 |

点击图表的 **「智能」** 标签查最新价来源。有 SIP 校正记录时，还能看历史核对到了几点。移动十字光标，还能看单根分时 K 线的来源。已有独立实时 SIP 授权可启用对应预设。连接并启用 IBKR 美股后，股票和 ETF 只使用盈透行情，手动断开或重启后恢复原设置。

[查看智能选源和手动选源的区别](docs/us-smart-quotes.md)

### 从找机会到复盘，这些功能可以直接试

- **开两张热图对照看**　同一组美股，一张看常规盘，一张看夜盘。点色块另开 K 线，回来时筛选还在。沪深 A 股、加密资产和国内期货也有热图。
- **分开看期货合约**　在盈透中勾选 `GC` 后搜黄金，对照 [Yahoo 延迟报价和 IBKR 指定交割月](docs/us-futures.md)。[国内期货](docs/cn-futures.md)支持天勤主连与月份合约，可另开新浪长历史。计划金额按手数和合约乘数计算。
- **在个股图上看 QQQ**　函数速查新增 77 个 `REQUEST` 示例。有 QQQ 行情权限时，在 NVDA 3 分钟图试 [`REQUEST / Symbol`](docs/formula-engine-capabilities.md#request-symbol)，直接画出 QQQ 的 1 分钟均线。用 `REQUEST / Live` 对比确认值与盘中预览。
- **看仓位进度**　多空绘图用斜虚线和深浅底色显示从入场到当前价或首次确认止盈、止损的进度，按初始风险显示盈亏 R 倍数。两端同柱触及且先后不明时标记「同柱双触」。
- **复盘移动止损**　日志保留原计划、持仓中的每次调整和分批成交。止损离场也能记录为盈利。合理调整、违反计划和待评估分开统计。
- **自定义图表**　分窗格设置标的水印、右侧留白和高低价图。单个公式运行报错时，报价和其他公式继续更新。

**升级提示**　东方财富行情源已移除。沪深 A 股可用新浪财经或 Tushare Pro。新浪支持中文名、拼音首字母和代码搜索。旧北交所标的和画线保留，暂无内置北交所在线行情。缺少合约乘数的旧期货计划需先复核。

[完整版本说明与下载](https://github.com/HZXJason/Locus/releases/tag/v0.3.0) · [公式示例](docs/formula-engine-capabilities.md)

</details>

<details>
<summary>v0.2.9 · 公式引擎、策略回测与界面缩放</summary>

- **自编公式**　从双均线模板开始，设置买卖信号，在主图或副图绘制通道、区域和标签。Rust 引擎在本机运行，每个公式最多支持 128 个输入参数，每条折线最多可绘制 10,000 个点。编辑器会显示参数和输出用量。
- **选股与回测**　用同一组信号设置提醒、筛选分屏中的标的，或直接回测草稿。单标的回测保留预热期的原始报价，支持修正股票分位报价的浮点误差。组合回测可用同一笔资金比较不同参数的期末权益与最大回撤，再逐笔核对信号和模拟成交。
- **界面缩放**　在设置中选择 90%、100%、115%、125% 或 150%。按住 ⌘ 或 Ctrl，再按 `+`、`-` 或 `0` 即可放大、缩小或恢复原始大小。下次启动沿用上次的比例。
- **实时提醒**　最新价提醒随报价更新，收盘确认条件在对应周期收线后判断。

[v0.2.9 版本说明](https://github.com/HZXJason/Locus/releases/tag/v0.2.9)

</details>

[完整更新日志与历史版本](CHANGELOG.md)

## 产品亮点

<table>
  <tr>
    <td width="50%" valign="top">
      <h4>🧮 原生 Rust 自定义公式指标引擎</h4>
      从模板起步，调整参数后直接在主图或副图查看效果。Rust 引擎在本机运行，支持自定义函数、循环和跨 K 线保存状态。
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

很多交易者每天要在 4 个软件之间来回切换——想要多图同屏、多指标叠加、日内回放、自定义公式或 Webhook 推送，动辄需要昂贵的按月订阅。**Locus 基于 Rust + Tauri 打造原生桌面级看盘体验，把加密资产、美股、A 股与期货放进一个完全免费、无人工限制的本地终端。**

| 核心能力 | TradingView 免费版 | 传统券商 / 交易所网页端 | **Locus（免费桌面版）** |
| :--- | :---: | :---: | :---: |
| **桌面平台支持** | 浏览器 / 网页套壳 | 仅限自家生态 | **macOS Universal（Apple 公证）+ Windows x64 原生应用** |
| **多图平铺 & 多屏联动** | 仅限单图（分屏付费） | 各市场割裂 | **1–8 窗格自由平铺 + 模板标签页 + 独立副屏同步** |
| **技术指标与独立坐标** | 最多叠加 2 个 | 内置有限 | **原生指标、387 个内置公式与独立坐标轴** |
| **自定义公式与策略回测** | 封闭 Pine Script | 几乎不可扩展 | **Rust 公式编辑器 + 分屏选股 + 组合回测** |
| **全周期 K 线回放** | 日线以下需订阅 | 多数不支持 | **全周期本地同步回放 + 模拟盘练习 + 高清快照** |
| **交易计划、推送与复盘** | 1–2 条，Webhook 付费 | 仅限自家 App | **多腿风控计划 + 7 路免费直连推送 + AI 复盘导出** |
| **跨市场行情覆盖** | 美股/A 股延迟或受限 | 单一市场 | **加密 + 美股（扩展时段依行情源而定）+ A 股（复权画线不飘移）+ 期货** |
| **账号、广告与隐私** | 强制登录 + 弹窗广告 | 强登录 + 信息流干扰 | **免 Locus 账号 · 无广告 · 行情直连 · 本地存储** |

---

## 核心功能全景

### 1. 多市场零中转直连 · 对国内网络深度优化

- **加密资产（24/7 实时 WebSocket）**：支持 **Binance**（现货、U 本位/币本位合约）、**OKX**（现货、永续、交割）、**Bitget**（现货与合约），按交易所独立开关。
- **[美股智能行情](docs/us-smart-quotes.md)**　启用 Yahoo 即可使用实时 K 线和历史复权。选配 Finnhub 或 Alpaca IEX 可补充最新价，Alpaca 还可按权限用延迟 SIP 校正分时历史。支持手动选源、独立 SIP 订阅和 IBKR 美股会话。双行报价可同时查看常规盘与扩展时段价格，夜盘报价和历史 K 线的覆盖范围取决于行情源及权限。
- **沪深 A 股**　新浪财经提供原价、前复权和后复权，支持画线锚定。可选 Tushare Pro 原价行情和经过交界核对的 BaoStock 历史补充。
- **[外盘期货](docs/us-futures.md)与[国内期货](docs/cn-futures.md)**　Yahoo 与 IBKR 合约独立显示，行情时效取决于来源及权限。国内期货内置天勤 TqSdk，使用快期账号登录，可将凭证存入系统凭据库，启动时自动重连。
- **内置应用级 HTTP/WS 代理**：一键填入 Clash（`:7890`）、Surge（`:6152`）、v2rayN（`:10809`），可用于支持的行情源、推送通道与更新检测。天勤和本机 IBKR 连接不使用应用内代理。

<div align="center">
  <img src="assets/data-sources-and-bridge.png" alt="Locus 旧版数据源管理界面" width="96%" />
  <br /><sub>旧版数据源界面。Python Bridge 和东方财富行情源均已移除。</sub>
</div>

### 2. Rust 原生算力 · 自定义公式、SMC / FVG 与全周期同步回放

- **内置 Rust 自定义公式编辑器**　支持自定义参数、技术函数和集合。用 `DRAWICON`、`DRAWTEXT` 标记买卖点，也可用 `NODRAW` 隐藏曲线、保留提醒信号。公式可在应用内校验、绑定图表并随工作区备份。
- **原生指标与独立缩放**：SMA、EMA、WMA、布林带、VWAP / AVWAP、SuperTrend、EMA Ribbon、时段高低点、唐奇安通道、**失衡区 FVG**、**聪明钱结构 SMC（BOS/CHoCH、订单块 Order Block、波段高低点）**、VOL、MACD、RSI、相对强弱 RS、KDJ、ATR、OBV、ADX；支持单指标独立坐标轴与图上标签按需开关。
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

### 4. 公式选股与策略回测

以「收盘价突破前 20 根 K 线的最高价」为例，在图上标出突破点，用同一信号设置交易计划提醒，还能在当前标签页选择多个分屏，筛选符合条件的标的，按自定义分数排序。

- **单标的回测**　直接在编辑器里测试草稿，可引用其他标的或周期的已确认数据，逐根查看信号，核对委托与模拟成交。
- **组合回测**　多个标的共用资金，计入佣金和滑点。保持卖出规则不变，比较 20、30、60 根 K 线三种突破周期对应的期末权益和最大回撤。

[策略回测指南](docs/formula-backtest.md) · [Pine Script 转换指南（英文）](docs/CUSTOM_FORMULA_AI_GUIDE.md)

### 5. 高频效率工作区 · 深浅双色主题

- **顺手的日常看盘细节**：每个画线工具自动记忆上一次的颜色/线宽/填充样式；新建标签页优先展示已保存的工作区模板；代码搜索最右侧星标一键加自选；支持画布自由垂直拖拽。
- **主题与更新体验**：自由切换深色/浅色主题、中英文界面、红涨绿跌/绿涨红跌；内置 **设置 → 检查更新**。

<div align="center">
  <img src="assets/light-theme.png" alt="Locus 浅色主题看盘界面" width="96%" />
</div>

---

<a id="download"></a>

## ⬇️ 下载与安装

前往 [GitHub Releases 最新版本页面](https://github.com/HZXJason/Locus/releases/latest) 获取对应系统的官方安装包：

| 平台 | 推荐安装包 | 系统要求 | 签名与校验说明 |
| :--- | :--- | :--- | :--- |
| **macOS（通用版）** | `Locus_x.y.z_universal.dmg` | Apple Silicon 与 Intel Mac | 已完成 **Apple Developer ID 签名与 Apple 公证**，拖入「应用程序」即可直接运行 |
| **Windows 64 位** | `Locus_x.y.z_x64-setup.exe`（推荐）<br />`Locus_x.y.z_x64_en-US.msi` | Windows 10 / 11 64 位（使用系统 WebView2） | 安装包未签署 Authenticode。安装前请核对发布页的 `SHA-256`。应用内更新包另有签名。 |

> [!NOTE]
> **升级说明**　升级后保留本地画线、自编公式、工作区模板、交易计划和复盘日志。原来使用 [旧版 Python Bridge](https://github.com/HZXJason/Locus/blob/v0.2.7/README.md) 的图表可重新选择标的。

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
- [x] **v0.2.1**：**原生 Rust 自定义公式指标引擎与内置编辑器**、单指标独立坐标轴、自由垂直拖拽、画线样式记忆、新建标签页模板启动页、叠加标签开关与搜索快捷加自选。
- [x] **v0.2.7**　实时分钟 K 线与小时历史续页改进、可选收线倒计时、随涨跌配色变化的回放入场箭头。
- [x] **v0.2.9**　128 个公式输入参数、万点折线、分屏选股、单标的与组合回测、参数比较和界面缩放。
- [x] **v0.3.0**　市场热图、国内与外盘期货、IBKR 美股与 ETF、美股智能行情、跨标的与跨周期公式、持仓后计划变更记录。
- [x] **v0.3.1**　自选栏调宽和选色、指标收藏、江恩线条设置、交易计划编辑与跨周期回放。
- [x] **v0.4.0**　订单流、四种成交量分布工具、券商行情连接、内置天勤和 387 个公式指标。
- [ ] **近期**：Linux 官方构建与安装包发布。
- [ ] **近期**：将系统凭据库支持扩展到更多本地凭证。
- [ ] **持续**：根据社区反馈持续扩充公式函数库、内置指标、画线工具与数据源适配器。

> 觉得 Locus 好用？欢迎点击右上角 **⭐ Star** 并开启 **Watch → Custom → Releases**，第一时间收到新版本推送！

---

## 法律声明、许可与支持

[使用条款与软件许可](docs/legal/TERMS.zh-CN.md) · [专有软件许可](LICENSE) · [投资与提醒风险披露](docs/legal/RISK.zh-CN.md) · [隐私政策](docs/legal/PRIVACY.zh-CN.md) · [行情数据与第三方服务](docs/legal/DATA_SOURCES.zh-CN.md) · [第三方软件许可声明](THIRD_PARTY_NOTICES.md)

官方安装包依据 [专有软件许可](LICENSE) 免费使用；原创代码保留版权（© 2026 Jason），不属于开源软件；第三方组件适用各自开源协议。

发布者：**Jason**（中国） · 联系邮箱：[zixuan_hui@foxmail.com](mailto:zixuan_hui@foxmail.com)<br />
公开 Issue 对全网可见，**请勿提交 API 密钥、Webhook Token、个人账户资料或未脱敏日志**。
