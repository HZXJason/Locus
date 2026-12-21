# 外盘期货行情与 IBKR 美股接入

## 选择标的

在「行情连接 → 外盘期货」管理连接。Yahoo 复用美股的 Yahoo 连接，IBKR 通过本机盈透客户端接入，[Rithmic Test](BROKER_QUOTES.md) 使用独立的测试会话。在标的搜索中选择「外盘期货」，按来源筛选，也可以直接搜黄金、GC、NQ 或原油。

| 黄金示例 | 标的 ID | 时效 |
| --- | --- | --- |
| Yahoo 的 GC=F | `US:COMEX:GC=F` | 默认延迟 30 分钟 |
| IBKR 的 GC 月份合约 | `US:IBFUT:GC.YYYYMM.conId`（格式示例） | 由盈透返回的行情类型和成交时间决定 |
| Rithmic Test 的 GC 月份合约 | `US:RITHMIC:GCJ7`（格式示例） | 仅测试环境，登录快照不触发盘中价格提醒 |

同一品种可分别加入自选。图表、历史和自选按完整标的 ID 区分。断开后保留用户的选择，各来源之间没有自动替换或拼接。换月、成交量和价格可能不同。导入时可以使用完整 ID、`IBFUT:GC.YYYYMM.conId` 或 `RITHMIC:GCJ7`。请使用客户端实际返回的合约。裸代码 `GC` 仍按原来的美股规则处理。

## 期货计划金额

期货交易计划以手为单位。可用时从 IBKR 读取每手每点的合约乘数，缺失时在计划中填写正整数。填写前请核对合约和报价单位。金额预览不含手续费、汇率换算和保证金计算。计划快照会保留乘数，已建立的持仓不能直接更改乘数。旧计划缺少乘数时需要复核，纯价格提醒不受影响。

## 连接盈透 TWS 或 IB Gateway

1. 在本机登录 TWS 或 IB Gateway。打开 API 设置，启用 Socket 客户端，保留「Read-Only API」并核对 Socket 端口。盈透提供[客户端设置说明](https://www.interactivebrokers.com/campus/trading-lessons/installing-configuring-tws-for-the-api/)和[默认端口表](https://www.interactivebrokers.com/docs/tws-api/sync-doc/connect-start-connection)。
2. 在「行情连接 → 美股」或「行情连接 → 外盘期货」的 IBKR 卡片中选择对应的客户端和端口。TWS 模拟端口为 `7497`，实盘为 `7496`。IB Gateway 模拟为 `4002`，实盘为 `4001`。端口可修改，预设不会切换账户。Client ID 默认为 `37`，如有其他程序占用请更换为未使用的正整数。
3. 勾选「美股与 ETF」「外盘期货」中的一项或两项，点击「下一步 · 核对行情」。两项共用同一本机连接。仅启用美股时无需选择期货品种。期货优先预选当前图表对应的品种，否则预选 ES 和 NQ。另可选 MES、MNQ、YM、MYM、GC、MGC、SI、CL、MCL、NG。
4. 查看待抽查的代码，点击「检查行情权限」。系统临时连接本机客户端，按当前图表、启用中的提醒与计划、当前自选组的顺序最多抽查 12 只美股。没有合适的股票时用 AAPL。每个期货品种抽查一个实际交割月，优先匹配已有合约。检查结束时释放连接，原行情、图表缓存和提醒保持不变。实时、延迟、冻结与未确认均按本次样本显示，历史权限需另行核对。
5. 展开检查受影响的计划，选择要启用的市场再确认。比如 NQ 月份合约有实时成交、美股只有延迟报价时，可以取消「美股与 ETF」，点「仅连接所选期货」。原有 NQ=F 和美股图表继续使用之前的来源。
6. 连接成功后，在主窗口选择交割月，点「新标签页看图」。也可以在搜索中选「外盘期货 → IBKR · 交割月」，选择盈透返回的[期货合约](https://www.interactivebrokers.com/docs/tws-api/contracts/futures)。应用保留品种、交割月及 `conId`。到期需手动更换合约。刷新月份或更改品种时先断开再连接。

IBKR 默认关闭。本次运行中只连接 `127.0.0.1`，登录由盈透客户端处理。Locus 不请求交易指令。断开时停止订阅，图表、自选及本机 K 线缓存保留。当前使用 `ibapi 6.2.0`，若接口协议早于 213，请更新 TWS 或 IB Gateway。

### 美股与 ETF 的来源切换

- 在「美股」中搜索股票或 ETF。沿用已有标的代码（如 `US:NASDAQ:NVDA`、`US:ARCA:SPY`）、自选和画线。请求使用 [STK、SMART 和主上市交易所](https://www.interactivebrokers.com/docs/tws-api/contracts/stocks)，覆盖 NASDAQ、NYSE、ARCA、AMEX 的美元标的。内置目录以外的标的通过[盈透搜索](https://www.interactivebrokers.com/docs/tws-api/doc/contracts/stock-symbol-search)匹配。
- 成功连接后，所选美股的报价、图表和盘中价格提醒仅使用 IBKR。免费源可保持启用，已保存的首选和离线归档选择不变。本次连接期间跳过相应归档。权限不足、无报价或临时断线时不回退。手动断开或重启后，恢复按原设置选择可用来源。只勾选期货时，美股来源保持不变。
- 美股图表使用 IBKR 的 TRADES 数据，不拼接其他源的历史或复权因子。日内线分盘前、常规和盘后，日线及以上使用常规盘。暂不提供 IBKR 夜盘。依赖前复权或后复权的原有规则不会自动转换成原价规则。
- Yahoo 连续期货和 IBKR 月份合约使用不同的标的代码。连接 IBKR 不会替换已有的 Yahoo 期货。

### IBKR 足迹、气泡和盘口

在由 IBKR 提供行情的普通美股或具体期货月份图上，打开 **K 线设置**。只连接期货不会改变原有美股图表。Yahoo 连续合约无法使用 IBKR 月份合约的成交。

- 足迹和气泡使用 [Tick-by-Tick Last](https://www.interactivebrokers.com/docs/tws-api/doc/md/live-ticks)。美股按股、期货按张统计。对比相邻成交价显示下跌量和上涨量，首笔、平价、迟到或间隔超过 30 秒的记录按中性处理。不能由此判断主动买卖，扫单推断关闭。
- 统计从订阅后收到的成交。多个窗格共享同一标的的订阅。关闭后迅速重开时，可能需要等满同一标的两次逐笔请求的 15 秒间隔。达到账号的并发上限时会提示请求受限。
- 深度梯和热力图独立请求[市场深度](https://www.interactivebrokers.com/docs/tws-api/doc/md/market-depth)。美股使用 SMART 深度，期货使用具体合约所在交易所。每侧最多显示 10 个价位。拥有报价权限也可能缺少逐笔或盘口权限，请按实际交易所订阅核对。重置时清空原盘口并等待新数据。

### 时效与排查

- 每个标的的[API 行情权限](https://www.interactivebrokers.com/docs/market-data/requirements)独立于连接状态。请在盈透客户端门户检查交易所订阅和 Market Data API Acknowledgement。Locus 不代购行情，也不发起付费监管快照请求。
- 按盈透的[行情类型](https://www.interactivebrokers.com/docs/tws-api/doc/md/delayed-data)，只有收到类型 1 的最新成交推送、成交与接收时间都在 60 秒内、接收时落后不超过 10 秒且交易时段有效，才显示「实时」。类型 2、3、4 分别显示「冻结」「延迟」「延迟冻结」。类型不明或无有效成交时间时不作实时判断。只有合格的实时报价进入盘中价格提醒。
- 报价使用 [reqMktData](https://www.interactivebrokers.com/docs/tws-api/doc/md/streaming-data) 订阅最近成交数据。K 线使用 [TRADES 历史和持续更新](https://www.interactivebrokers.com/docs/tws-api/doc/md/historical-bars)。支持 1、2、3、5、10、15、20、30 分钟，1、2、3、4、8 小时，以及日、周、月线。
- 326 提示更换 Client ID。354、10089 等提示检查该交易所的 API 权限。10197 提示检查是否有冲突的会话。详见[盈透消息表](https://www.interactivebrokers.com/docs/tws-api/doc/error/codes)。为防止原始报文落盘，启用了 `IBAPI_RAW_CAPTURE_DIR` 或 `IBAPI_RECORDING_DIR` 时无法建立连接。

### 接口许可与行情使用范围

[rust-ibapi](https://github.com/wboayue/rust-ibapi/blob/main/LICENSE) 的 MIT 声明已纳入第三方清单。上游的 [protobuf 生成工具](https://github.com/wboayue/rust-ibapi/blob/2dd48dfa2307d92b9687b9a098f28dbb1cb282fe/tools/proto-gen/src/main.rs) 使用盈透定义。商业分发前需向盈透确认第三方客户端和生成代码适用的[商业许可](https://www.interactivebrokers.com/support/faq/content/tws-api-free-download-29091390)，以及相应的行情使用范围。当前设计由用户本机直连，未提供行情转发服务。

## Yahoo 行情时效

- 按 [Yahoo 交易所延迟表](https://help.yahoo.com/kb/finance/article-exchanges-data-delays-sln2310.html)，CME 和 CBOT 默认 10 分钟，COMEX、NYMEX 和 ICE 美国默认 30 分钟。行情接口另行返回正延迟分钟数时，报价使用返回值。休市时若分钟序列为空，可使用同代码、同交易所且有原始时间的最后成交价。
