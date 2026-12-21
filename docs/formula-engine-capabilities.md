# Locus 公式引擎现有能力

本文对应 Locus 桌面版 v0.4.0。打开 **技术指标 → 内置**，在 383 个移植指标和 4 个缠论指标旁选择 **源码**，可以把公式复制到编辑器，保留原版。选 **研究** 可以带入本地回测与分屏选股。

每份公式支持 256 个输入参数，每条折线最多 10,000 个点。见[执行方式和常用上限](#执行方式和常用上限)及[函数速查](formula-reference.md)。

移植脚本时，建议先核对以下计算差异。

- `ta.rsi(C, 14)` 在 Pine v5 / v6 模式下只累计相邻两根均有效的价差。缺值当根及其后一根不输出，保留已累计的 Wilder 均值。原有 `RSI` 的缺值和数值容差规则保留。`ta.stoch(C, H, L, 9)` 可以使用已到达的部分窗口，极差为零时返回缺值。
- `str.replace(S, A, B, 0)` 替换第一处匹配，计数从零开始。省略序号时默认第一处，`str.replace_all` 替换所有不重叠的匹配。`str.tostring(C, format.mintick)` 使用当前标的的最小价格步长，半格向正方向取整。缺少可靠元数据时返回缺值。
- 单标的回测和分屏选股可在[已确认主图上合成目标周期](formula-backtest.md#同一标的的跨周期信号)。独立行情仍须显式提供。不能把不同周期的时间戳对齐当作在目标周期执行指标。

Locus 在本机用 Rust 编译和执行自编公式。可以用几行表达式写均线、通道和信号，也可以用函数、跨 K 线状态、集合和绘图对象写波段结构、动态支撑区间或行情面板。已有 Pine 脚本需要先翻译成 Locus 语法。依赖跨周期计算、外部数据或策略下单的脚本，建议先看[迁移边界](#从-pine-迁移时先检查什么)。

| 想做的事 | 从哪里开始 | 当前能得到什么 |
| --- | --- | --- |
| 自编主图或副图指标 | 技术指标 → 自定义 → 新建自编公式 | 参数、曲线、填色、标记、绘图对象和表格，随图表行情更新 |
| 让公式参与预警 | 在公式中输出命名信号，再到交易计划中配置条件 | 计划可以引用数值输出，包括隐藏列 |
| 在 1 分钟图上画 5 分钟均线 | 自编公式 → 均线与平滑 → REQUEST / MA | [完整目标柱上的指标](#request)，可用于普通图表和预警 |
| 查看一根 K 线内部的每分钟数据 | 自编公式 → 均线与平滑 → REQUEST / Lower | [低周期列表](#request-lower)，支持遍历、历史引用和预警 |
| 在自编指标中读取另一标的 | 自编公式 → 均线与平滑 → REQUEST / Symbol | [在目标标的上先计算](#request-symbol)，再把已确认结果映射到主图 |
| 跨组保留最新三条线 | 自编公式 → 均线与平滑 → OBJALL / Keep last three levels | [按创建次序读取存活对象](#all-live-drawings)，收盘时更新，盘中延长 |
| 根据涨跌切换填色边界 | 自编公式 → 均线与平滑 → NEWFILL / Shade the active range | [在线组之间选择边界](#dynamic-linefill)，跟随行情更新填充 |
| 用表格画涨跌热图 | 自编公式 → 均线与平滑 → TABLES / 320-bar heatmap | [显示最近 320 根柱](#large-table-heatmap)，悬停查看收盘价 |
| 动态字号与色块 | 自编公式 → 均线与平滑 → TABLES / Price and change | [价格与涨跌幅面板](#table-fonts-swatches)，按涨跌幅换字号和颜色 |
| 在回测草稿中绑定外部字段 | 策略回测 → 单标的 → 添加序列 | 把其他图表的已确认数据对齐到主图后计算 |
| 筛选当前关注的图表 | 策略回测 → 选股 | 在勾选的分屏内过滤、按分数排序 |
| 检查买卖规则 | 策略回测 | 用两列信号模拟成交，查看逐根信号、委托、成交和组合结果 |

**策略回测** 位于自编公式编辑器内，可直接运行尚未保存的草稿。回测只模拟交易，不会向券商下单。

## 图表接口

本页也说明引擎如何接收外部数据。涉及宿主注入、订阅回调或 Rust 接口的段落用于解释计算条件，桌面版只会使用已接入且获得权限的数据。

可以用 `line.new`、`box.new`、`label.new`、`polyline.new`、`linefill.new` 和 `table.new` 直接画图。用 `VAR` 保留句柄，在后续柱上修改同一对象。无须专门加一条可见曲线。图形内部列不会出现在预警的可选信号中。[单矩形示例](CUSTOM_FORMULA_AI_GUIDE.md#implicit-drawing-collections)演示了跨柱更新。图表可选用 `sv_math::formula::scene::SceneTracker` 读取各柱的图形快照。

隐式表格池按最大行列数计算容量，上限为 9 张，共 100,000 格。例如 200 列、100 行时可保留 5 张。Rust 只为写入的页预留单元格内存，预览与已确认场景共享未改动的页。清空合并单元格后，`Table::cells()` 只列出活动格，`cell(x,y)` 可查合并范围。

### 版本与指标声明

在文件开头写 `MODE PINE_V6; INDICATOR("价差","差",true,format.price,3); ma:=C; MA:=O; diff:ma-MA;`，就能分别使用 `ma` 和 `MA`。预览和保存均按声明放到主图，显示三位小数。已有指标也会随 overlay 改变位置。有声明但省略 overlay 时使用副图。无声明的旧指标保留原窗格，新建时默认主图。名称与简称只在对应输入为空时从声明补全。`INDICATOR` 也可单独使用。动态历史深度可用 `max_bars_back` 指定，隐式图形池可设各自的数量上限。

`MODE PINE_V6` 要求布尔条件，并跳过 `AND/OR` 无须计算的右侧。`MODE PINE_V5` 允许数值条件和布尔缺值，并计算两侧。两者仍使用 Locus 语法。省略模式时，旧脚本沿用已有的大小写、窗口和求值规则。原有的 `COMPARISONS PINE_V6` 只切换比较规则。参见版本示例和 [v4 迁移注意事项](#从-pine-v4-迁移)。

### 参数与标的

`caption:=input.string("close"); src:=input.source(close); ink:=input.color(#ff000080); label.new(BAR_INDEX,src,caption,color:=ink);` 会把文字 close 画在所选价格上。改变第一个参数只改文字，改变第二个参数会让标签跟随另一条序列。支持带透明度的颜色、多行文本、整数、小数、价格、布尔、枚举、标的、周期、交易时段和 UTC 毫秒时间。共用脚本含 13 种声明、分组和预期引用。

每个文本参数上限 4,096 个 UTF-8 字节。显式版本模式保留参数名大小写。带类型的引用使用 `custom~…~v2~…`，有效负载上限 64 KiB，按名称保存枚举成员。旧数字和枚举脚本继续使用原引用。参数可以改变图上的文字、颜色和数值。若要用参数调整绘图次数，请给出固定上限，用条件决定是否绘制。

`syminfo.mintick` 读取当前标的的价格步长，`syminfo.pricescale` 读取价格精度对应的十进制比例，`syminfo.minmove` 对应整数跳数。`syminfo.pointvalue` 和 `syminfo.mincontract` 只在目录提供时有值。可用 `syminfo.type`、`syminfo.volumetype`、`syminfo.root` 和 `syminfo.description` 读取目录说明。在 `REQUEST` 表达式里这些字段来自目标标的。缺少目录或只有估算显示精度时应检查缺值。

标的、周期和交易时段的默认值、选项和保存值都会去除首尾空白，普通文字保留空白。多项已保存参数失效时，可以逐个修正。整组参数通过校验后才更新图表。

### 技术指标与多周期

在 1 分钟图表写 `MODE PINE_V6; INDICATOR("五分钟均线",timeframe:="5",timeframe_gaps:=false); value:ta.sma(C,2);`。每五根 1 分钟柱产生一个收盘样本。历史上第 10 根才有第一笔均线，盘中可以预览正在形成的 5 分钟柱。默认的 `timeframe_gaps:=true` 只在新值发布时输出。单独请求一条序列可用 `request.security`，取低周期子柱用 `request.security_lower_tf`。旧 `REQUEST` 的第四位仍是原来的模式参数。

`ta.ema`、`ta.rma`、`ta.atr`、`ta.stdev` 和穿越函数有独立样例。MACD、Supertrend、DMI、锚定 VWAP 支持拆分赋值。摆点等右侧确认后才出信号，即使把图上的点往左移动，回放也不会提前出现信号。参见[预热与缺值对照表](#技术指标的预热与缺值)和[迁移写法](CUSTOM_FORMULA_AI_GUIDE.md#technical-analysis-and-request-clocks-in-v040)。

v6 的跨周期布尔结果在缺口处为 `false`。若要区分“条件为假”和“还没有新结果”，可一起请求价格，例如 `[ok,price]:=request.security("","5",[C>O,C],barmerge.gaps_on);`，用 `NOT NA(price)` 判断是否已有本次发布的值。v5 保留布尔缺值。

### 库、预警与外部数据

图表可以用 `ALERTCONDITION(C>O,title:="阳线",message:="{{ticker}} {{close}}");` 定义一条隐藏信号。条件成立时为 1，否则为 0。保存公式后，在交易计划中选这条输出并设为大于 0，按计划的盘中或收盘设置通知。脚本不会自行创建预警。多周期趋势展示了如何只在五分钟收盘时取信号。

Rust 宿主显式订阅后，`ALERT` 与 `log.info / log.warning / log.error` 将消息放入独立队列。`alert.freq_all` 每次接受更新时生效，默认 `alert.freq_once_per_bar` 每柱首次生效，`alert.freq_once_per_bar_close` 只在收盘时生效。试算、历史、补数据和回放不通知。订阅方检查 `take_events()` 返回的丢弃计数和消息截断标记。同一标的重连时保留队列和去重记录。切换到独立数据流时应新建实例，或先调用 `unsubscribe_events()` 再重置和订阅。图表队列本身不发送系统通知。

回归通道引用本地公式库。宿主先用 `Catalog::link_imports` 固定依赖再保存，重开后可以离线运行。入口和全部依赖应使用同一语言模式，包括都省略模式的情况。直接粘贴尚未绑定的 `IMPORT` 会提示缺少依赖。参见[库版本和导入范围](CUSTOM_FORMULA_AI_GUIDE.md#libraries-events-and-host-feeds-in-v040)及宿主接入示例。

分红、拆股、盈利、财务报表、经济与自定义数据使用宿主注入的事件快照。例如 `eps:request.financial(syminfo.tickerid,"EPS","FQ",currency:="USD");` 需要宿主提供对应币种、字段和季度版本。只有在有效期开始且数据已发布后才能取值，修订在到达后可见。发布窗口包含本次收盘，排除上一次收盘。裁剪交易日历时可用 `book.with_previous_close(ms)?` 提供前收盘，避免重复发布或遗漏休市期间的公告。当前没有默认绑定的真实数据供应商。

## 在图表上运行第一条公式

1. 打开桌面端，进入 **技术指标 → 自定义 → 新建自编公式 → + 新建自编公式**。用 `INDICATOR("均线",overlay:=true);` 指定主图，副图用 false。
2. 从“双均线买卖点”“通道突破着色”等模板开始，或用下方任意一段完整代码替换编辑区内容。每个示例单独运行。
3. 看编辑器的校验结果。报错时按行列定位，通过后核对参数、输出和预热根数。历史不足时，部分曲线开头会留空。
4. 选择 **添加到图表**。只想留存源码可选 **仅保存**。编辑已挂载的公式时，可选 **更新图表**。自编公式保存在本机，并随工作区备份。

编辑源码时，图表预览和保存后的指标都保留仍有效的自定义参数。原来使用默认值的参数跟随新默认值。若删除了已选的选项、改变参数类型，或缩小了数值范围使原值越界，对应参数会恢复为新默认值。两个周期合起来超过新限制时，两者一起恢复默认值。此处理只用于图表实例，不会改写交易计划。

### 主图示例一　收盘突破前 20 根 K 线的高点

```text
N := INPUT(20, 2, 200, 1, "通道周期");
上沿: REF(HHV(H, N), 1), COLOR#0d9488;
下沿: REF(LLV(L, N), 1), COLOR#f59e0b;
FILL(上沿, 下沿, "#0d94881a", 1);
UP_BREAK: barstate.isconfirmed AND C > 上沿, NODRAW, LABEL("收盘突破");
DRAWICON(UP_BREAK, L, "突", COLORGREEN);
```

`:=` 定义或更新内部变量，`:` 声明可供图表和其他功能使用的输出。`NODRAW` 保留输出值并隐藏曲线。这里可以在参数面板修改周期，在交易计划中用 `UP_BREAK > 0.5` 判断信号。

`REF(..., 1)` 把整个窗口向前移一根，排除当前 K 线。假设前 20 根最高价为 100，当前价涨到 101，盘中信号仍为 0，收盘确认在 101 时信号变为 1，并在最低价处标出“突”。连续多根各自刷新高点时会重复标记。

### 副图示例二　用函数记录连阳根数

```text
FN 连阳(BOOL 收阳)
BEGIN
    VAR 根数 := 0;
    IF 收阳 THEN
        根数 += 1;
    ELSE
        根数 := 0;
    END;
    RETURN [根数, 根数 = 3];
END;

[连续, 到三根] := 连阳(C > O);
连阳数: 连续, COLOR#0d9488, LINETHICK2;
THIRD: 到三根 AND barstate.isconfirmed, NODRAW;
```

`VAR` 让函数保留上根 K 线的计数，`RETURN` 一次返回计数和布尔条件。`根数 = 3` 只在第三根成立。四根阳线后接一根平盘时，五根已确认 K 线的“连阳数”依次为 `1, 2, 3, 4, 0`，`THIRD` 依次为 `0, 0, 1, 0, 0`。

<a id="long-polyline"></a>

### 主图示例三　用一条长折线连接最近 120 个收盘价

```text
TYPE 锚点(INT Index, FLOAT Price);
N := INPUT(120, 2, 10000, 1, "路径长度");
VAR 收盘序列 := LIST(FLOAT, N);
收盘序列.PUSH(C);
轨迹 := POLYLINES(1, #0d9488, #00000000, 2);
IF barstate.islast AND LEN(收盘序列) >= 2 THEN
    坐标 := LIST(锚点);
    起点 := BAR_INDEX + 1 - LEN(收盘序列);
    RUNTIME FOR [I, 价格] IN 收盘序列 DO
        坐标.PUSH(锚点(起点 + I, 价格));
    END;
    NEWPOLYLINE(轨迹, 坐标, FALSE, FALSE, FORCE_OVERLAY := TRUE);
    坐标.CLEAR();
END;
路径数: OBJCOUNT(轨迹), NODRAW;
```

这条公式默认显示最近 120 根收盘价。“路径长度”可以调到 10,000。收盘序列逐根追加，满了就移除最早一项。这样能使用超过 2,000 根的窗口，也可用[长历史下标](#long-history)直接回看至多 10,000 根。

图表末端至少有两个点时，循环按时间顺序读取列表，再用坐标快照生成折线。`POLYLINES(1, …)` 只保留最新路径。清空坐标列表不会擦掉已经画出的线。

<a id="request"></a>

### 主图示例四　在 1 分钟图上画 5 分钟均线

进入自编公式编辑器，在「均线与平滑」里选 `REQUEST / MA`，或粘贴以下公式。保存并添加到 1 分钟图上。在交易计划里也可以引用输出 `Trend`。

```text
N := INPUT(3, 1, 200, "Period");
Trend: REQUEST("", "5", MA(C, N)), #0d9488;
```

第一个参数留空表示当前标的，第二个参数 `"5"` 表示 5 分钟。均线的周期数按 5 分钟柱计。假设三根完整目标柱依次收在 10、20 和 30，第三根收盘后曲线才首次显示 20。下一根 5 分钟柱盘中即使价格跳动，均值仍然是 20。只想在每次目标收盘时输出，写成 `REQUEST("", "5", MA(C, N), TRUE)`，其余时间返回 `NA`。

- 可以使用数值、布尔、颜色、枚举、固定或动态字符串以及已定义的变量和函数。`REQUEST("", "5", C[1])` 取前一根 **5 分钟柱** 的收盘价。把 `[1]` 移到请求外会变成前一根主图柱读到的结果。
- 能从同标的主图合成时，图表优先用已有行情。支持同周期，以及能用主图柱完整拼出的较高周期。股票按常规交易时段合成，最高到日线。连续交易的加密品种还可合成周线、月线。缺少必要的主图柱时跳过对应的目标柱。实际可用深度取决于已加载的行情。
- 每条公式最多 16 个独立上下文、64 个请求结果列。同一标的和周期的确认与盘中模式分别计算。按行情生成目标见[示例七十九](#request-history-targets)，跨标的盘中更新需要独立行情。移植前应确认原作者希望何时看到结果。

<a id="request-symbol"></a>

### 示例五　在 3 分钟图上看 QQQ 的 1 分钟均线

在有 QQQ 行情权限的桌面环境里，选用一个 3 分钟图，在自编公式里粘贴下例或选 `REQUEST / Symbol`。两个输出都以目标标的的价格为单位，建议放在副图。

```text
N := INPUT(2, 1, 200, "Period");
Peer: REQUEST("US:NASDAQ:QQQ", "1", MA(C, N));
Prev: REQUEST("US:NASDAQ:QQQ", "1", C[1]);
```

如果三个目标收盘价依次为 10、20、30，且主图收盘时均已可用，`Peer` 显示后两根的平均值 25，`Prev` 是 20。只有前两根可用时结果分别为 15 和 10。最后一根的盘中报价不参与。无需先打开 QQQ 图表。把 `Peer` 用作交易计划的预警条件时沿用相同的计算规则。

- 优先使用完整的 `市场:交易所:代码`。仅填 `交易所:代码` 时沿用主图市场，只填代码时还会沿用主图交易所。周期填 `""` 沿用主图周期。
- 跨标的或无法本地合成时，应用按指定周期从行情中心获取历史并订阅后续收盘。要求数据源可用，目标股票默认按常规时段和主图复权模式计算，连续交易加密品种不复权。无法验证日历的定制场所和期货目标尚未接入。离线归档不会混入在线行情。
- 每根主图收盘读取当时可用的最新目标结果。对低周期使用 `REQUEST` 时，每个表达式返回最后一个可用结果。需要全部子柱时用 [REQUEST_LOWER](#request-lower)。已确认历史按计划收盘与数据源标称延迟推算可用时间。新到数据按实际接收时间生效。重载后的历史可能包含修订，无法据此还原当时每一笔到达顺序。
- 独立行情以 5,000 根为基础，按主图历史跨度、目标周期和窗口预热量分批向前补齐，每路最多 50,000 根。数据源可用深度、交易日历和内存预算会影响实际覆盖。每路保留最近 8,192 次后续收盘或修订。发生不可恢复的缺口、复权基准失效或旧回放超出队列时，受影响的输出可能为 `NA`，需重新加载。

<a id="request-tuple"></a>

### 主图示例六　一次请求取回多个值

在 1 分钟图上选 `REQUEST / Tuple`，同时画 5 分钟均线和上根 5 分钟收盘价。隐藏输出 `Rising` 可配置为大于零时预警。

```text
[Avg5, Prior5, Rising5] := REQUEST("", "5", [MA(C, 3), C[1], C > C[1]]);
Trend: Avg5, #0d9488;
Prior: Prior5, #64748b;
Rising: Rising5, NODRAW;
```

三个值都在同一根目标柱收盘时更新，各自按需要等待足够的历史。第二根 5 分钟柱收盘时已经能比较涨跌，第三根才有三根均线。各项可以是数值、布尔、颜色、枚举或固定或动态字符串。绘图或预警时可将非数值结果先转换成信号。第四参数 `TRUE` 对整组生效。

也可以让一个函数返回多个值。下例中 `*` 表示丢弃第二项，左侧位置数仍需与返回值数量一致。这里每个成员都计入 64 个跨周期请求结果的上限。局部元组可有 [128 项](#wide-functions)。

```text
FN Fields(X) := [MA(X, 3), X[1], X > X[1]];
[Avg5, *, Rising5] := REQUEST("", "5", Fields(C));
Trend: Avg5, #0d9488;
Rising: Rising5, NODRAW;
```

<a id="request-live"></a>

### 主图示例七　对照确认值和盘中值

在 1 分钟图选择 `REQUEST / Live`。灰线等到每根 5 分钟柱收盘才更新，绿线使用已经收到的本轮行情实时试算。

```text
Stable: REQUEST("", "5", MA(C, 2)), #64748b;
Preview: REQUEST("", "5", MA(C, 2), "LIVE"), #0d9488;
```

例如上一根 5 分钟柱收在 20，本轮盘中价格先到 60 再回到 30，绿线从 40 变到 25。反复收到同一分钟的报价会替换当前分钟的行情，成交量不会重复累加。目标周期收盘后两条均线重新一致。

**注意重绘**　实时记录的绿线会随行情变化，重新加载历史时使用确认值，盘中出现过的预警信号可能消失。若要求预警只用完整的 5 分钟柱，请引用 `Stable`。本例从主图合成 5 分钟柱。[示例二十三](#request-peer-live)说明独立行情的盘中更新。

<a id="request-lower"></a>

### 主图示例八　读取一根 K 线中的每分钟数据

在有 1 分钟行情的 **3 分钟图** 上选 `REQUEST / Lower`。灰线和绿线分别画出该柱内第一根和最后一根可用的 1 分钟收盘价，橙线画出最后一个两分钟均值。隐藏输出 `Count1` 可供预警读取。

```text
[Closes, Means] := REQUEST_LOWER("", "1", [C, MA(C, 2)]);
Count1: LEN(Closes), NODRAW;
First1: Closes.FIRST(), #64748b;
Last1: Closes.LAST(), #0d9488;
LastMA: Means.LAST(), #f59e0b;
```

假设三个子柱先后收在 10、20 和 30。第二分钟刚结束时，列表里只有 10 和 20，均值为 15。第三分钟结束后，绿线为 30，橙线为 25。若下一根主图柱的第一个子柱收在 40，均值为 35。分钟均线会接着算，每根主图柱的列表则从空开始。

- 目标周期可以等于主图或更低。第一个参数也可填完整标的代码。数据来自独立行情时需要相应权限和历史。返回值为普通列表，可以 `GET(Closes, 0)`、遍历或修改。支持数值、布尔、颜色、固定或动态字符串和枚举，也可用多返回值函数。
- `REQUEST_LOWER("", "1", C[1])` 对每个子柱取上一分钟柱的收盘价。`Closes[1]` 则保留前一根主图柱结束时的整个列表。没有可用子柱时长度为零，首尾值为 `NA`。不能据此判断一定没有成交。
- 仅收集本根主图柱内已确认且当时可用的子柱，按时间排序，同一子柱的修订替换旧值。迟到的数据可影响后续分钟均线，不能改写已收盘主图柱，也不会挪到下一柱。盘中和回放只看已到达的部分。另可返回[标量字段的记录](#request-intrabar)，受列表及公式总预算限制。

<a id="request-nested"></a>

### 主图示例九　让同一表达式使用不同周期

在 1 分钟图选择 `REQUEST / Nested`。以下公式将同一段“取上根收盘价”的逻辑用于两个周期。

```text
Prior := REQUEST("", "", C[1]);
[Prev5, Mean5] := REQUEST("", "5", [Prior, MA(Prior, 2)]);
Prev1: Prior, #64748b;
Last5: Prev5, #0d9488;
Avg5: Mean5, #f59e0b;
```

`Prior` 的标的和周期留空，分别继承调用它的那一层。`Prev1` 取上一根 1 分钟收盘，`Last5` 在每根 5 分钟柱确认时取它的上一根 5 分钟收盘。假设从第一个完整周期开始，每分钟收盘依次为 1 到 15。第 15 分钟收盘时，三条线分别为 14、10 和 7.5。

也可以写 `N: REQUEST("", "5", LEN(REQUEST_LOWER("", "1", C)));` 统计每根已确认 5 分钟柱中的可用分钟数。内层周期按直接调用它的周期校验。各层按自己的时钟推进，外层只在收盘时运行会限制内层更新。跨标的建议写完整代码，避免交易所歧义。每条公式最多 16 个独立上下文，嵌套层内的独立计算也计入。

<a id="request-inputs"></a>

### 主图示例十　在参数面板切换标的和周期

在 1 分钟图选择 `REQUEST / Inputs`。保存后在参数面板将 `Minutes` 从 5 改到 15 或 60，公式会改用所选周期的两根均线。

```text
ENUM Frame(Five = "5", Fifteen = "15", Hour = "60");
Interval := INPUT(Frame.Five, "Minutes");
FN TrendAt(SIMPLE STRING Period) := REQUEST("", Period, MA(C, 2));
Trend: TrendAt(STRING(Interval)), #0d9488;
```

传入枚举时使用成员标题。`REQUEST("", Interval, MA(C, 2))` 也能直接使用上述选项。周期还可填写正整数分钟或由参数计算出的固定字符串。用布尔表达式作第四项时，例如 `GapSwitch = 1`，该表达式应当只依赖固定设置。

若需选择标的，可在有对应行情权限时另试以下公式。只有选中的标的会绑定行情。图表与已保存预警各自保留选择，修改公式时请保留成员名。

```text
ENUM Stock(Apple="US:NASDAQ:AAPL", Nvidia="US:NASDAQ:NVDA");
Peer := INPUT(Stock.Apple, "Instrument");
Price: REQUEST(Peer, "", C);
```

两个参数也可传入 `REQUEST_LOWER`。目前下拉框使用公式作者列出的选项，尚未接入自由搜索标的。

<a id="request-dynamic"></a>

### 主图示例十一　按行情切换计算周期

在 1 分钟图选择 `REQUEST / Dynamic`。本根收盘价不低于开盘价时使用 5 分钟数据，否则使用 15 分钟数据。绿线为选中周期的两根均线，灰线为选中周期的前收盘。

```text
Period := C >= O ? "5" : "15";
[Avg, Prior] := REQUEST("", Period, [MA(C, 2), C[1]]);
Trend: Avg, #0d9488;
Previous: Prior, #64748b;
```

两组计算都保持自己的历史，即使之前一直选 5 分钟，切到 15 分钟时也能立即读取已有的 15 分钟结果。盘中价格穿过开盘价会切换结果。只想按收盘情况预警时请用收盘确认。

条件、`SWITCH`、枚举和固定 `ARRAY` 都可提供候选项，也能选择 `REQUEST_LOWER` 的目标。选项为空值时不会误选第一项。程序会提前准备列出的所有候选，标的和周期都变化时会准备两者的全部组合。默认每种组合都需要可用的行情，并计入上下文、结果列和集合预算。可选标的见[示例三十三](#request-symbol-optional)。公式运行中不能临时拼出新行情代码。只需手动切换时，[示例十](#request-inputs)会只加载选中的选项。

<a id="request-open"></a>

### 主图示例十二　固定开盘时已知的值

在 1 分钟图选择 `REQUEST / At open`。假设第一个 5 分钟周期从 09:30 开始，09:35 收在 100，第二个周期于 09:40 收在 110。

```text
AtClose: REQUEST("", "5", C), #64748b;
AtOpen: REQUEST("", "5", C, "AT_OPEN"), #0d9488;
New5: REQUEST("", "5", C, "AT_OPEN_GAPS"), NODRAW;
```

| 主图柱开盘时间 | 灰线 AtClose | 绿线 AtOpen | 隐藏输出 New5 |
| --- | --- | --- | --- |
| 09:34 | 100 | NA | NA |
| 09:35 | 100 | 100 | 100 |
| 09:39 | 110 | 100 | NA |
| 09:40 | 110 | 110 | 110 |

灰线在这一分钟结束时读取确认结果。绿线从这一分钟开盘起就固定，盘中与收盘都保持相同。表中假设此前没有历史，且每个结果在目标收盘时立即可用。同一结果即使价格没变，只要有新的一根目标柱确认，`New5` 也会在下一次主图开盘输出一次。

移植时，如果原公式在对齐的高周期上将表达式整体向前取一根，配合 `lookahead_on` 读取上根确认值，可使用 `"AT_OPEN"`，省去最外层那一次历史偏移。例如取上一根已完成的两期均线，写 `REQUEST("", "5", MA(C, 2), "AT_OPEN")`。不要再多取一次 `[1]`。该模式按主图开盘截取当时已发布的数据。交易时段错开或有数据延迟时必须另核对结果，无法提前取得未来收盘价。

<a id="request-optional"></a>

### 主图示例十三　切换主图周期时处理不适用的请求

选择 `REQUEST / Optional lower`。同一个指标加到不同周期的图表上，可能遇到目标周期比主图更高的情况。给 `REQUEST_LOWER` 添加第四参数 `TRUE`，即可在公式里自行处理。

```text
Parts := REQUEST_LOWER("", "5", C, TRUE);
Latest: VALID(Parts) ? Parts.LAST() : C, #0d9488;
Ready: VALID(Parts), NODRAW;
N: LEN(Parts), NODRAW;
```

- 在 1 分钟图上，5 分钟高于主图周期。此时跳过该请求，`Parts` 为缺失引用，`Ready` 为假，`N` 为 `NA`，曲线使用主图收盘价。
- 在 5 分钟或更大周期的图上，列表有效。没有可用子柱时 `Ready` 仍为真，`N` 为 0，曲线为空，收到子柱后画最后一个可用收盘价。
- 省略第四项或填 `FALSE` 时保留原有报错。也可传入按参数或调用柱计算的布尔值。嵌套时按直接调用方的周期判断。该选项不会掩盖周期格式错误、权限或有效请求的行情错误。普通 `REQUEST` 的第四项 `TRUE` 仍然表示仅在有新结果时输出。

<a id="request-depth"></a>

### 主图示例十四　检查长区间的子柱覆盖

在有足够分钟历史的 3 分钟图上运行下例。它会分别显示每根主图柱中可用的分钟数，以及第一个子柱的两根均值。

```text
[Q, Avg] := REQUEST_LOWER("", "1", [C, MA(C, 2)]);
N: LEN(Q), NODRAW;
First1: Q.FIRST(), #64748b;
FirstMA: Avg.FIRST(), #0d9488;
Last1: Q.LAST(), #f59e0b;
```

例如连续市场的 2,090 根完整 3 分钟柱需要 6,270 根分钟柱。要让第一个分钟均值也有值，还需更早的收盘价。图表和预警会据各自已载入的历史范围准备目标数据。多个表达式共用行情时，按所需深度最大的一项准备。

提前加载历史不会提前显示结果，每个子柱仍需在当时已经确认且可用。达到上限、行情商历史不足、停牌或数据迟到时，`N` 可能小于 3。请同时检查交易时段以及历史起点。若只想从最近几根开始计算，见[示例十六](#request-history-limit)。

<a id="request-loop"></a>

### 主图示例十五　在目标周期里循环计算

在 1 分钟图选 `REQUEST / Loop`。每收完一根 3 分钟柱，函数把收盘价放进自己的队列，最多保留三笔。由旧到新依次乘以 1、2、3，再除以实际使用的权重之和。`Count3` 可供预警判断样本是否已满。

```text
FN Weighted(X) BEGIN
    VAR Q:=LIST(FLOAT,3);
    PUSH(Q,X);
    Weight:=0;
    Total:=0.0;
    RUNTIME FOR Price IN Q DO
        Weight+=1;
        Total+=Weight*Price;
    END;
    RETURN [Total/(Weight*(Weight+1)/2), LEN(Q)];
END;
[W, Samples]:=REQUEST("", "3", Weighted(C));
Trend:W, #0d9488;
Count3:Samples, NODRAW;
```

假设前四根 3 分钟柱收在 3、6、9、12，折线会依次显示 3、5、7、10。若需在更长的主图周期内取每个子柱结果，可改用 `[Values, Counts]:=REQUEST_LOWER("", "3", Weighted(C));`，然后以 `Values.LAST()` 和 `Counts.LAST()` 取最后一笔。队列跟着目标时钟持续更新，跨主图柱也会保留。

请求函数可修改自己新建的独立集合。主图已有的计算可在目标周期重新执行，函数不能改写传入的主图集合、通过切片或条件别名写入，也不能在目标周期里绘图。请在主图读取返回的标量或集合后绘图。每份独立集合都计入公式的 8 MiB 集合预算。

<a id="request-history-limit"></a>

### 主图示例十六　只用最近几根目标柱初始化

在 1 分钟图选择 `REQUEST / History`。第五项可以是固定整数或参数。省略或传入 0 时使用可用的完整历史。要保留默认的第四项，请写 `FALSE`。

```text
BarsToUse:=INPUT(2,1,500,"Target bars");
[Px, Avg, Idx]:=REQUEST("", "3", [C, MA(C,2), BAR_INDEX], FALSE, BarsToUse);
Last3:Px, #64748b;
Mean3:Avg, #0d9488;
Index3:Idx, NODRAW;
```

假设加载时已经收完四根 3 分钟柱，收盘价依次是 3、6、9、12。默认设置只用最后两根启动，9 对应的序号是 0，均线为空。12 对应的序号是 1，均线是 10.5。之后新收一根 15，序号变为 2，均线变为 13.5。此时重新加载，启动区间会变为 12、15，序号从 0 重新开始。

- 计算根数按目标周期计算，仅统计启动时已确认且当时可用的柱。同一根的行情修订只算一根。作用于整个表达式，早期数据不会先替均线预热。若根数小于所需窗口，初始输出可能全为空。
- `Q:=REQUEST_LOWER("", "1", C, FALSE, 4);` 从最近四根可用的 1 分钟柱初始化。这个限制跨主图柱生效，切在一根主图柱内部时，该柱的列表可能只包含部分分钟。
- 指定根数不会突破行情商、实际历史覆盖和资源限制。主动回放从第一根可见主图柱开盘启动，之后逐根追加。回放到某个位置和在那里重新加载历史可能得到不同的初始状态。

<a id="request-text"></a>

### 主图示例十七　在目标周期生成动态标签

在 1 分钟图选 `REQUEST / Text`。3 分钟柱每次确认时，目标函数同时返回价格和带两位小数的文字。主图绘制价格线，更新同一个标签。隐藏输出 `Changed` 比较相邻主图柱的标签，可作为预警条件。只有文字发生变化时才会触发变化信号。

```text
[Px, Caption]:=REQUEST("", "3", [C, "3m "+TOSTRING(C,"0.00")]);
Trend:Px, #0d9488;
Changed:Caption<>Caption[1], NODRAW;
Marks:=LABELS(1,"3m",#0d9488);
PUTLABEL(Marks,NOT ISNULL(Px),1,BAR_TIME,Px,Caption);
```

例如收在 3 时会显示 `3m 3.00`。在 3 分钟图上写 `Q:=REQUEST_LOWER("", "1", TOSTRING(C));` 可以拿到每一分钟的收盘价文本列表。通过 `Q.JOIN(SEPARATOR:=",")` 合并后可用于表格和标签。普通预警仍读取数值或布尔输出，脚本主动发送动态消息留待后续阶段。动态字符串作为返回值不会自动获得新行情的订阅能力。

<a id="request-state"></a>

### 主图示例十八　判断目标柱是否刚开盘或已收盘

在 1 分钟图选择 `REQUEST / State`。运行时观察价格线和隐藏信号，也可在预警中引用 `Closed`。实时状态与收盘状态可以同时为真。

```text
[Price3, Start3, New3, Past3, Live3, Done3]:=REQUEST("", "3",
    [C, barstate.isfirst, barstate.isnew, barstate.ishistory,
     barstate.isrealtime, barstate.isconfirmed], "LIVE");
Price:Price3, #0d9488;
FirstBar:Start3, NODRAW;
Opening:New3, NODRAW;
Historical:Past3, NODRAW;
RealUpdate:Live3, NODRAW;
Closed:Done3, NODRAW;
```

- `FirstBar` 只在目标上下文的第一根柱成立。指定历史计算根数时按截取后的起点计算。
- `Opening` 对每根历史柱成立。实时模式下只对每根目标柱的首笔更新成立。只读试算不会消耗首笔。1 分钟主图开始下一分钟时，尚未完成的 3 分钟柱不会重新开盘。
- `Historical` 表示历史计算，`RealUpdate` 表示实时更新或实时收盘。历史修订沿用原柱的执行阶段。
- `Closed` 在目标柱确认后成立。去掉 `"LIVE"` 后只会收到已确认的目标结果，沿用的旧值也会继续显示已确认。若想只在收到新收盘时产生一次信号，用第四项 `TRUE` 使间隙为空。
- [TradingView 的 barstate 说明](https://www.tradingview.com/pine-script-docs/concepts/bar-states/)指出 `barstate.isconfirmed` 在 `request.security` 内不生效。这里的 `Done3` 是 Locus 提供的目标柱确认状态。移植时应先核对原作者想确认哪一层的柱。跨市场盘中未确认行情仍未接入。

<a id="request-boundary"></a>

### 主图示例十九　定位目标周期的历史末柱

在 1 分钟图选择 `REQUEST / Boundary`。这段公式返回目标柱的两个状态，标出最近一根已确认历史柱的收盘价。默认映射会在新结果发布前继续显示该价位。

```text
[End3, Last3, Price3]:=REQUEST("", "3",
    [barstate.islastconfirmedhistory, barstate.islast, C]);
Boundary:End3, NODRAW;
FinalBar:Last3, NODRAW;
Mark:End3 ? Price3 : NA, #0d9488;
```

假设从整点开始加载 7 根已确认的 1 分钟柱。前 6 根正好构成两根完整的 3 分钟柱。第 7 根只构成第三根的一部分。此时第二根 3 分钟柱的 `Boundary` 为真，`FinalBar` 为假。若封闭历史正好在第 6 分钟结束，两项都为真。实时更新时，当前目标柱的 `islast` 为真，`islastconfirmedhistory` 为假。要在收盘前看到本标的这两个实时值，请使用 `"LIVE"`。

独立行情按调用方快照结束时已确认、已发布的目标数据定位末柱。跨市场时这两个状态描述可见数据范围，不能据此判断另一家交易所是否正在交易。

<a id="request-branch"></a>

### 主图示例二十　按主图条件显示目标均线

在 1 分钟图选 `REQUEST / Branch`。只有当这一分钟的收盘价高于开盘价时才显示 3 分钟均线。即使前几分钟没有显示，均线和计数器依然每根 3 分钟柱更新一次。

```text
FN Window3(X) BEGIN
    VAR N:=0;
    N+=1;
    RETURN [MA(X,2), N];
END;
[Avg3, Seen3]:=IF C>O THEN
    REQUEST("", "3", Window3(C))
ELSE
    [NA, 0]
END;
Trend:Avg3, #0d9488;
Samples:Seen3, NODRAW;
```

假设前三根 3 分钟柱收在 3、6、9，第 9 分钟是主图第一次收涨。此时 `Trend` 为 7.5，`Samples` 为 3。在第三项里写条件则会改用目标周期判断。例如 `REQUEST("", "3", C>O ? MA(C,2) : NA)` 只在 3 分钟柱收涨时让这个均线窗口接收样本。两个写法的计算结果可能不同。

`IF`、`SWITCH`、三元表达式、短路运算和函数分支中均可使用请求，也能选择低周期列表。编译期能列出的行情会预先准备，分支未被选中时也可能需要相应的行情权限。若只打算使用一个固定选项，请用参数选择目标。

<a id="request-scan"></a>

### 主图示例二十一　循环扫描多个周期

在 1 分钟图选 `REQUEST / Scan`。用每个周期最近两根已收盘 K 线算均线，再把有结果的均线等权平均。`CountTF` 给出当前有几个周期参与。

```text
Frames:=ARRAY("1","3","5");
Total:=0.0;
Ready:=0;
RUNTIME FOR TF IN Frames DO
    Value:=REQUEST("", TF, MA(C,2));
    IF NOT ISNULL(Value) THEN
        Total+=Value;
        Ready+=1;
    END;
END;
Blend:Ready>0 ? Total/Ready : NA, #0d9488;
CountTF:Ready, NODRAW;
```

如果每分钟的收盘依次为 1 到 15，第 6 分钟有 1 分钟和 3 分钟均线，结果为 (5.5 + 4.5) / 2 = 5。到第 15 分钟三个周期都可用，结果为 (14.5 + 13.5 + 12.5) / 3 = 13.5。

也可以循环遍历 `ARRAY("NASDAQ:QQQ","NASDAQ:SPY")`，把循环变量放在 `REQUEST` 第一项。所选行情都需要数据来源。循环中的权重要在请求外乘，第三项不能依赖循环编号、遍历项或累加器。重复读取同一目标不会增加 K 线计数。需要扫描子柱时可用 `REQUEST_LOWER`，同一调用点的同一目标在本根主图柱内复用结果列表。

<a id="request-shared"></a>

### 主图示例二十二　共享主图函数的计数器

若主图函数里的变量需要跨轮次累计，把示例二十一的循环改用 `SHARED FOR`。下面的 `Calls` 记录主图上的调用次数。两个目标各自保留自己的均线历史。

```text
FN ReadFrame(T) BEGIN
    VAR Calls:=0;
    Calls+=1;
    Mean:=REQUEST("",T,MA(C,2));
    RETURN [Mean,Calls];
END;
Total:=0.0;
Visits:=0;
SHARED FOR TF IN ARRAY("1","3") DO
    [Value,Visits]:=ReadFrame(TF);
    Total+=Value;
END;
Blend:Total/2, #0d9488;
Seen:Visits, NODRAW;
```

仍用从 1 开始逐分钟加 1 的收盘数据。到第 6 分钟，函数调用 12 次，两个均线各为 5.5 和 4.5，输出 5。盘中试算不会把普通 `VAR` 的计数永久写回。若只要多个行情的计算结果，优先用示例二十一。`SHARED` 会按循环长度展开，每个展开位置分别占用请求结果列。

<a id="request-peer-live"></a>

### 主图示例二十三　另一只标的的盘中均线

在其他标的的 1 分钟图上选 `REQUEST / Peer Live`，并确认数据源支持 QQQ 的 3 分钟行情。两条线使用相同的均线算法。

```text
Peer: REQUEST("US:NASDAQ:QQQ","3", MA(C,2)), #64748b;
Developing: REQUEST("US:NASDAQ:QQQ","3", MA(C,2), "LIVE"), #0d9488;
```

假设上两根已确认目标柱收在 10、20，当前目标柱盘中到 30。主图再次计算时，灰线 `Peer` 仍为 15，绿线 `Developing` 可到 25。需要收盘确认的预警请引用灰线。如果绿线曾经触发预警，重新加载后信号可能消失。

- 主图每次计算时读取截至该时刻收到的完整 K 线更新。目标连续来了多笔时按接收顺序处理，重复刷新主图不会重复增加目标的 `VARIP` 计数。主图没有新事件时不会单独发起一次预警判定。
- `"LIVE"` 只消费数据源提供的盘中 K 线。仅有收盘事件时沿用确认值，不用分时快照拼出开高低收。重载历史、回放独立行情时只用截至游标可见的已确认事件。
- 每路启用盘中模式的外部行情另存最近 8,192 笔更新，与收盘队列分开。漏读、更新次序失效或下一目标柱开始后又收到上一柱的价格改写，盘中输出可能为 `NA`，需重载。真实数据商推送频率、收盘延迟和断线恢复仍需单独核对。

<a id="request-array"></a>

### 主图示例二十四　把整组均线带回主图

在 1 分钟图上使用下面的公式。函数在 3 分钟周期内一次计算收盘价、两根均线、三根均线和一个计数器。主图遍历定长数组，把当前可用的价格等权平均。

```text
FN Levels(X) BEGIN
    VAR CountBars:=0;
    CountBars+=1;
    RETURN [ARRAY(X,MA(X,2),MA(X,3)),CountBars];
END;
[Values3,Seen3]:=REQUEST("", "3", Levels(C));
Total:=0.0;
Ready:=0;
RUNTIME FOR Price IN Values3 DO
    IF ISNULL(Price) THEN CONTINUE; END;
    Total+=Price;
    Ready+=1;
END;
Blend:Ready>0 ? Total/Ready : NA, #0d9488;
Samples:Seen3, NODRAW;
```

若每分钟收盘从 1 开始递增，第 9 分钟数组为 9、7.5、6，均值为 7.5。计数器只更新了 3 次。固定数组的长度从编译时就已确定，目标未发布时每一项都是 `NA`。数组每项占一列请求结果，连同计数器共四列。`REQUEST_LOWER` 支持标量、嵌套记录及其元组。

<a id="request-list"></a>

### 主图示例二十五　取回目标周期的滚动列表

在 1 分钟图选 `REQUEST / List`。目标函数只保留最近三根已确认的 3 分钟收盘价。主图拿到列表后可以直接计算平均值、筛选、排序或读取历史。

```text
FN Recent(X) BEGIN
    VAR Q:=LIST(FLOAT,3);
    PUSH(Q,X);
    RETURN Q;
END;
Prices:=REQUEST("", "3", Recent(C));
Mean3:Prices.AVG(), #0d9488;
Size3:ISNULL(Prices) ? 0 : LEN(Prices), NODRAW;
```

若 3 分钟收盘依次为 3、6、9、12，第四根发布后列表里是 6、9、12，均值为 9。第一根发布之前，`ISNULL(Prices)` 为真。目标主动返回的空表则有一个有效引用，长度为 0。

- `REQUEST` 返回目标自己维护的列表快照。`REQUEST_LOWER` 根据当前主图柱内已确认的子柱组成列表。两者的起点、长度和更新时间不同。
- 主图改动快照不会回写目标。下一根主图柱重新取值，`Prices[1]` 保留上一根主图柱自己的结果。第四项 `TRUE` 使没有新发布的柱返回缺失引用。`"AT_OPEN"` 按开盘时点读取，`"LIVE"` 允许盘中变化。
- 支持数值、布尔、颜色、枚举和字符串列表，也可以和标量一起返回。一张列表占一个结果位置，目标、传递快照及主图存储均有容量预算。需要几项统计量时可以直接在目标内计算后返回。

<a id="request-map"></a>

### 主图示例二十六　矩阵和映射一起返回

在 1 分钟图把下面的公式粘到普通编辑器。每根 3 分钟柱形成一行两列的价格矩阵，映射则把均值和峰值按名称保存。主图可以直接用行列下标和键取值。

```text
FN FrameData(X) BEGIN
    Pairs:=MATRIX(FLOAT,1,2,X);
    Pairs.SET(0,1,X[1]);
    Stats:=MAP(STRING,FLOAT,2);
    Stats.PUT("avg",MA(X,2));
    Stats.PUT("peak",HHV(X,2));
    RETURN [Pairs,Stats];
END;
[Prices,Levels]:=REQUEST("", "3", FrameData(C));
Prior:Prices.GET(0,1), #64748b;
Mean:Levels.GET("avg"), #0d9488;
Peak:Levels.GET("peak"), #d97706;
```

若 3 分钟收盘依次为 3、6、9，第三次发布时上次收盘为 6，均值为 7.5，峰值为 9。矩阵保留行列数，映射保留键和值的插入顺序。主图修改任意一个快照都不会改变目标周期的计算。

矩阵占一个请求结果位置。映射中键和值分别占一个。元素须为标量，映射键也可以是动态字符串。请求返回的集合仍受类型、容量和总存储预算限制。

<a id="request-record"></a>

### 主图示例二十七　目标函数返回自定义记录

在 1 分钟图用 `REQUEST / Record` 插入下面的公式。每根 3 分钟柱收盘后，函数把收盘、两根均线、计数和说明打包为一条记录。图表和预警可以按字段取值。

```text
TYPE Reading(FLOAT LastValue, FLOAT Mean, INT Samples, STRING Caption);
FN Measure(X) BEGIN
    VAR Seen:=0;
    Seen+=1;
    RETURN Reading(X,MA(X,2),INT(Seen),"n="+TOSTRING(Seen));
END;
R:=REQUEST("", "3", Measure(C));
Trend:R.Mean, #0d9488;
Latest:R.LastValue, #64748b;
Count3:R.Samples, NODRAW;
```

当 3 分钟收盘依次为 3、6、9 时，最后一次发布的 `R.Mean` 为 7.5，`R.Samples` 为 3。主图修改记录或其中的集合只改变本地副本。`R.Mean[1]` 取上一根主图柱的均线，需要上一根目标柱的值时应在函数内取历史。

`ISNULL(R)` 可以区分未发布的记录和字段全部缺失的记录。记录本身占一个结果位置，另按字段累加。标量、标量列表和矩阵各占一个，标量映射占两个。还可以[返回记录集合](#request-levels)和[嵌套记录](#request-channel)。不支持传递绘图句柄。

<a id="request-intrabar"></a>

### 主图示例二十八　按时间读取子柱记录

在有分钟历史的 3 分钟图中使用 `REQUEST / Intrabar`。一根子柱对应一条记录，包含该分钟的收盘价、两根均线和说明。主图可以按下标读取，也可用 `RUNTIME FOR Item IN Parts DO` 逐根遍历。

```text
TYPE Minute(FLOAT Price, FLOAT Mean, STRING Caption);
FN Sample(X) := Minute(X,MA(X,2),TOSTRING(X));
Parts:=REQUEST_LOWER("", "1", Sample(C));
FirstPrice:Parts.FIRST().Price, #64748b;
LastMean:Parts.LAST().Mean, #0d9488;
Count1:LEN(Parts), NODRAW;
```

假定已确认的分钟收盘为 10 和 20，当前列表长度为 2，首个价格为 10，末尾均值为 15。若第二分钟后来修订为 22，均值改成 16，长度保持 2。第三分钟收在 30，均值为 26。下一根主图柱的第一个分钟收在 40，列表长度重回 1，均线继续算到 35。

- `MISSING(Minute)` 占用一个位置，可用 `ISNULL(Parts.GET(i))` 判断该项。没有子柱时返回空列表。忽略过高周期时，整个列表缺失。
- 可以把记录和标量放在同一元组里请求。每个标量字段占一列，记录另占一列存在标记。记录列表默认每根主图柱最多 10,000 项，超出时整张列表缺失。重建记录计入集合和循环预算。嵌套记录见[示例三十五](#request-ltf-tree)。集合字段见[示例三十六](#request-ltf-window)。子柱记录暂不支持绘图句柄。

<a id="request-levels"></a>

### 主图示例二十九　保留目标周期最近三个价位

把 `REQUEST / Levels` 插入 1 分钟图。目标函数在 3 分钟时钟上维护三条记录，每条含收盘、两根均线和文字。每次目标收盘时滚动一次，主图可以整组读取。

```text
TYPE Level(FLOAT Price, FLOAT Mean, STRING Stamp);
FN RecentLevels(X) BEGIN
    VAR Window:=LIST(Level,3);
    PUSH(Window,Level(X,MA(X,2),TOSTRING(X)));
    RETURN Window;
END;
Levels:=REQUEST("", "3", RecentLevels(C));
Oldest:Levels.FIRST().Price, #64748b;
LatestMean:Levels.LAST().Mean, #0d9488;
Count3:LEN(Levels), NODRAW;
```

3 分钟收盘依次为 3、6、9 和 12，列表最后保留 6、9、12。最早价格为 6，最新均线为 10.5。`Levels[1]` 可以读取上一根主图柱的快照。

- 支持标量字段记录组成的列表、矩阵和映射值。保留一张集合内的重复引用和缺失项。主图改写只影响本地对象。多组集合和单独返回的记录可共享对象，见[示例六十一](#request-indexed-levels)。
- 除各字段外，每个集合还需要一列区分引用，映射另需一列键。仅需计算统计量时，可以在目标函数里算完后返回数值。

<a id="request-channel"></a>

### 主图示例三十　用复合记录返回通道和价位历史

在 1 分钟图插入 `REQUEST / Channel`。每根 3 分钟柱确认后，目标函数一次返回上下轨和中心价历史。上下轨各自包含价格和文字，中心价列表保留最近三条记录。

```text
TYPE Pivot(FLOAT Price, STRING Caption);
TYPE Channel(Pivot Upper, Pivot Lower, LIST(Pivot,3) Centers);
FN Measure(X) BEGIN
    VAR Trail:=LIST(Pivot,3);
    PUSH(Trail,Pivot(X,TOSTRING(X)));
    RETURN Channel(Pivot(HHV(X,2),"high"),Pivot(LLV(X,2),"low"),Trail);
END;
Band:=REQUEST("", "3", Measure(C));
Ceiling3:Band.Upper.Price, #d97706;
Floor3:Band.Lower.Price, #0d9488;
Latest3:Band.Centers.LAST().Price, #64748b;
```

3 分钟收盘依次为 3、6、9、12 时，最后一次发布的上轨为 12，下轨为 9，中心价列表为 6、9、12。可在主图对 `Band[1]` 取上一根柱保存的整条记录。

- 同一次请求中，两个字段或元组成员引用同一个单独记录时，重建后修改其中一处，另一处也能看到。缺失子记录仍可用 `ISNULL` 检查。
- 每层记录都要计入结果列预算。记录中的集合允许标量或含子记录的记录。同一次请求内保留共享引用。暂不支持递归记录和绘图句柄。

<a id="request-capture"></a>

### 主图示例三十一　同一个计数器在两个位置请求

在 1 分钟图中用 `REQUEST / Capture` 加入下例。两次请求之间对同一变量加了 10。注意请求的位置会改变目标上的每根增量。

```text
VAR Count:=0;
Count+=1;
First3:REQUEST("", "3", Count), #0d9488;
Count+=10;
Second3:REQUEST("", "3", Count), #d97706;
ChartCount:Count, NODRAW;
```

到第 9 根主图柱收盘，三个计数器分别为 3、33 和 99。第一次请求只执行加 1，第二次请求执行加 1 和加 10。两次请求都在 3 分钟时钟上推进。主图则每分钟加 11。

标量和记录变量按调用处的绑定求值。用函数参数转交、读取子柱列表或使用 `VARIP` 同样适用。取值不同的调用可能分别占用执行上下文。集合的原地增删见[示例三十二](#request-capture-list)。

<a id="request-capture-list"></a>

### 主图示例三十二　主图清空列表后保留目标历史

在 1 分钟图插入 `REQUEST / Capture List`。目标周期读取两个不同位置的列表。主图在两次请求之后执行清空。

```text
VAR Prices:=LIST(FLOAT,3);
PUSH(Prices,C);
Mean3:REQUEST("", "3", Prices.AVG()), #0d9488;
PUSH(Prices,0);
Padded3:REQUEST("", "3", Prices.AVG()), #d97706;
Prices.CLEAR();
ChartSize:LEN(Prices), NODRAW;
```

当 3 分钟收盘依次为 3、6、9，第一次请求保留 3、6、9，均值为 6。第二次请求每根目标柱都在价格后面追加 0，第三次发布时保留 0、9、0，均值为 3。此时主图列表长度为 0。

矩阵、映射和通过条件选中的列表也按调用位置保留写入。移植时要保留请求和修改的先后关系。请求表达式仍然只能改写在其内部创建的私有集合。

<a id="request-symbol-optional"></a>

### 主图示例三十三　可选的参考标的

将 `REQUEST / Optional` 放入普通编辑器。示例故意在三段式标的代码 `US::DEMO` 中留空交易所，因此参考值缺失。公式自行选择用主图收盘价补位，`PeerMissing` 为真。使用时可换成有行情权限的完整代码。

```text
Peer:=REQUEST("US::DEMO", "", C, FALSE, 0, TRUE);
Reference:VALID(Peer) ? Peer : C, #0d9488;
PeerMissing:ISNULL(Peer), NODRAW;
```

- `REQUEST` 和 `REQUEST_LOWER` 的第六项接受固定布尔值，低周期请求还可传入逐柱布尔值。省略或填 `FALSE` 时保持严格报错。默认模式和历史长度可分别填 `FALSE`、`0`。
- 启用后，标的格式无效、行情源明确拒绝该标的时，返回缺失值。低周期返回缺失列表。有效且暂时没有子柱的列表长度为零。仅凭数值缺失不能判断标的无效，尚未发布的结果也会缺失。
- 目前只为 Binance 现货 K 线接入了明确的无效标的响应。其他源还需逐个接入。权限、缺少行情适配器、限流、断网和数据异常继续报错。控制字符、超长标的及错误周期仍拒绝。

<a id="request-first-ltf"></a>

### 主图示例三十四　历史首根与盘中最新子柱

在 3 分钟图选「均线与平滑 → REQUEST / First LTF」。前两条线显示历史上每根主图柱内第一根可用 1 分钟柱的收盘价和两期均线。第三条线取主图收盘时可用的最新确认值。

```text
[Early,Mean2]:=REQUEST("", "1", [C,MA(C,2)], "LTF_FIRST");
First1:Early, #008F83;
FirstMean:Mean2, #AD7B12;
Last1:REQUEST("", "1", C), #5370C4;
```

例如六根子柱的收盘价依次是 12、20、30、40、50、60。历史首根依次为 12 和 40，第二根主图柱上首根子柱的均线是 (30 + 40) / 2 = 35。主图收盘前同一子柱的修订会替换原值。空档沿用上一个选中结果，迟到的上一区间子柱仍参与目标计算。

移植低周期的 `lookahead_on` 时注意，`"LTF_FIRST"` 盘中跟随最新收到的子柱更新，回放未完成的主图柱只读游标前已确认的子柱。重载后按历史首根重算，结果可能变化。希望盘中也固定取第一根已确认子柱，可用 `REQUEST_LOWER` 并检查长度后调用 `FIRST()`。

`"LTF_FIRST_GAPS"` 只在主图收盘时取值，历史取首根，实时收盘取最新确认子柱，空档和盘中试算返回缺失。两种模式都拒绝高于调用方的周期。

<a id="request-ltf-tree"></a>

### 主图示例三十五　用嵌套记录读取多组成交区间

在 3 分钟图插入 `REQUEST / Nested LTF`。每分钟都返回一个区间和它的上沿。先在子柱时钟上构造对象，再按时间顺序形成两张列表。

```text
TYPE Level(FLOAT Price, STRING Caption);
TYPE Envelope(Level Top, Level Base);
FN Zone(X,Y) BEGIN
    Upper:=Level(X,"H"+TOSTRING(X));
    RETURN [Envelope(Upper,Level(Y,"L"+TOSTRING(Y))),Upper];
END;
[Bands,Tops]:=REQUEST_LOWER("", "1", Zone(H,L));
FirstHigh:Bands.FIRST().Top.Price, #D26742;
LastLow:Bands.LAST().Base.Price, #008F83;
LastHigh:Tops.LAST().Price, #AD7B12;
```

`Bands.GET(i).Top` 和 `Tops.GET(i)` 是同一个上沿对象。若在主图修改其中一处的价格，另一处也会同步。相邻分钟之间各自保留快照。缺失的父对象或子字段不会使后面的分钟错位。

一个元组的子柱记录列表共用其中最小的记录容量限制。每处记录出现时额外占一列身份标记，所有字段都计入请求结果列上限。递归类型和绘图句柄暂不支持。

<a id="request-ltf-window"></a>

### 主图示例三十六　保留每分钟当时的窗口

在 3 分钟图选 `REQUEST / Window LTF`。每根 1 分钟柱返回一个带最近两次收盘价的记录。主图可以同时读取首尾两个时点的窗口。

```text
TYPE Window1(LIST(FLOAT,2) Prices);
FN Rolling(X) BEGIN
    VAR Q:=LIST(FLOAT,2);
    PUSH(Q,X);
    RETURN Window1(Q);
END;
[Windows,Closes]:=REQUEST_LOWER("", "1", [Rolling(C),C]);
AtFirst:Windows.FIRST().Prices.AVG(), #008F83;
AtLast:Windows.LAST().Prices.AVG(), #AD7B12;
LastClose:Closes.LAST(), #5370C4;
```

若收盘依次是 10、22、30、40，前三个窗口为 [10]、[10,22]、[22,30]。第一根主图柱上首尾均值分别为 10 和 26。下一根主图柱的首个窗口仍包含上分钟的 30，均值为 35。

- 记录字段可以使用标量元素的 LIST、MATRIX 和 MAP。矩阵保留行列，映射保留键值顺序。主图修改只影响本地快照，缺失字段与空集合分开表示。修订只替换相应子柱。
- 记录列表可容纳的子柱数由字段宽度、引用数量及请求目标数共同限制，可能低于 10,000。窗口宽度宜与算法一致。超出时同组记录列表一起缺失。同一子柱可跨字段共享集合。集合内放记录见[示例七十四](#request-lower-record-collections)。请用记录字段包装集合，不能直接返回集合。

<a id="request-context"></a>

### 主图示例三十七　区分主图和目标行情

在 1 分钟图选 `REQUEST / Context`。每次 3 分钟收盘后，标签显示标的和两个周期，例如 `NASDAQ:AAPL 3 / 1`。切换图表后，代码和主图周期随图表更新。

```text
FN ReadFrame(X) BEGIN
    RETURN [X,syminfo.tickerid,timeframe.period,timeframe.main_period];
END;
[Px,Code,TargetTF,ChartTF]:=REQUEST(syminfo.tickerid,"3",ReadFrame(C));
Trend:Px, #008F83;
Aligned:ChartTF=timeframe.period AND Code=syminfo.tickerid, NODRAW;
Marks:=LABELS(1,"Interval",#008F83);
PUTLABEL(Marks,VALID(Px),1,BAR_TIME,Px,Code+" "+TargetTF+" / "+ChartTF);
```

- `syminfo.ticker` 是代码，`syminfo.prefix` 是交易所，`syminfo.tickerid` 返回「交易所:代码」。`syminfo.main_tickerid` 始终取主图。当前不带供应商额外修饰。请求第一个参数直接用 `syminfo.tickerid` 可继承本层完整标的。
- `timeframe.period` 随请求改变，`timeframe.main_period` 始终取主图。小时换算成分钟，例如 2 小时为 `"120"`。秒、日、周、月的表示为 `"1S"`、`"1D"`、`"1W"`、`"1M"`。移植旧版的裸单位比较时要补上数量。请求第二个参数直接用 `timeframe.period` 可继承当前周期。
- `timeframe.multiplier` 返回整数。还可用 `timeframe.isseconds`、`isminutes`、`isintraday`、`isdaily`、`isweekly`、`ismonthly`、`isdwm`、`isticks` 判断单位，后七个也需加 `timeframe.`。当前只有时间柱，`isticks` 为假。宿主已经归一的周期按实际绑定单位返回，例如 7 天可能已转成 1 周。

<a id="request-main-clock"></a>

### 主图示例三十八　从嵌套请求切回主图标的与周期

在 1 分钟图插入 `REQUEST / Main LTF`。外层按 3 分钟计算，内层切回主图标的和周期，收集这段时间内已确认的分钟收盘价。需要能读取对应的分钟历史。

```text
FN MainRange() BEGIN
    Prices:=REQUEST_LOWER(syminfo.main_tickerid,timeframe.main_period,C);
    RETURN [Prices.FIRST(),Prices.LAST(),LEN(Prices)];
END;
[Early,Late,Size1]:=REQUEST("", "3", MainRange());
FirstPrice:Early, #AD7B12;
LastPrice:Late, #008F83;
Seen:Size1, NODRAW;
```

例如分钟收盘依次为 1 至 6，第一次 3 分钟收盘时得到 1、3 和 3。第二次得到 4、6 和 3。若有延迟或缺失，实际数量以 `Seen` 为准。内层仍受调用方的可见时间限制。

`syminfo.main_tickerid` 和 `timeframe.main_period` 可以分别指向主图标的和主图周期。跨市场时保留主图的市场标识。空字符串、`syminfo.tickerid` 和 `timeframe.period` 继承当前层，目标也可由这些属性与固定值组合成有限候选。若主图周期高于外层，本例会报告低周期请求不成立。

<a id="request-scale"></a>

### 主图示例三十九　随主图周期调整均线

在 1 分钟图插入 `REQUEST / Scale TF`。倍率保持 3，主图就显示 3 分钟收盘价的两期均线。切到 5 分钟图后，目标改为 15 分钟。

```text
Factor:=INPUT(3,1,12,"Ratio");
TargetTF:=timeframe.from_seconds(INT(timeframe.in_seconds()*Factor));
[Avg2,Secs]:=REQUEST("",TargetTF,[MA(C,2),timeframe.in_seconds()]);
Trend:Avg2, #008F83;
TargetSeconds:Secs, NODRAW;
```

- `timeframe.in_seconds()` 读取当前层，传入空字符串效果相同。嵌套中用 `timeframe.in_seconds(timeframe.main_period)` 取主图周期。月线换算采用名义值 2,628,003 秒，实际交易时长要按开收盘时间计算。
- `timeframe.from_seconds()` 接受整数。61 秒向上取到 2 分钟。604,799 秒得到 `"7D"`，604,800 秒得到 `"1W"`。固定非法周期会报错，动态非法文本返回缺失。
- 请求所用的倍数可以来自输入和周期属性的数值运算。逐柱变化时可以选择完整字符串或拼接有限候选，例如 `C>O ? "3" : "5"`。转换能生成的周期还需宿主和行情源支持。

<a id="request-boundaries"></a>

### 主图示例四十　分清计划收盘和行情确认

在一分钟图使用。每组三分钟的第一根主图柱上，MinutesLeft 为 3，之后依次为 2、1。Confirmed 和 KnownEnd 始终取同一根已确认三分钟柱的价格和计划收盘时刻。

```text
NewBlock:=timeframe.change("3");
[LastPrice,LastEnd]:=REQUEST("","3",[C,time_close]);
Confirmed:LastPrice, #008F83;
NewPeriod:NewBlock, NODRAW;
MinutesLeft:(time_close("3")-time)/60000, NODRAW;
KnownEnd:LastEnd, NODRAW;
```

- `timenow` 表示本次计算的观测时间。图表和预警的盘中更新及实时收盘使用宿主实收时间，局部回放使用回放位置，已确认历史使用该交易时段的计划收盘。无日历且无实收时间时回退到开盘。晚到的收盘事件不会使目标周期提前看到后续数据。相同 OHLCV 的新实收时间只推进需要这一时钟的指标。
- 时间戳单位是毫秒。time 等同于 BAR_TIME，time_close 是计划收盘时间。time_tradingday 是这根柱最后一个交易日的 UTC 零点。写在 REQUEST 内就按目标柱计算。
- time(周期) 和 time_close(周期) 只读日历，无需另订行情。空字符串沿用当前周期，也可以按柱传入不同周期。非法常量编译报错，动态非法值返回缺失。
- timeframe.change(周期) 比较相邻两次观察的开盘时间。即使跳过了周期的第一分钟，也能识别切换。首根或任一时间缺失时返回假。计划收盘时间可提前知道，价格确认仍由行情事件决定。
- 当前覆盖连续 UTC 和中美股票常规时段，节假日以内置日历为准。自定义时段和时区见示例四十一。偏移参数见示例四十二。美股盘前盘后见示例四十三。期货、自定义场所及数据源特殊日程尚未覆盖。

<a id="request-sessions"></a>

### 主图示例四十一　指定交易时段和时区

在一分钟图运行。只标出纽约时间周一至周五 09:00 到 11:30 的行情。最后一个小时从 11 点开始，BlockMinutes 会从 60 变成 30。使用已有主图或目标柱，时段筛选不会生成缺失行情。

```text
Hours:="0900-1130:23456";
Zone:="America/New_York";
BlockStart:=time("60",Hours,Zone);
BlockEnd:=time_close("60",session:=Hours,timezone:=Zone);
Morning:VALID(BlockStart) ? C : NA, #008F83;
InSession:VALID(BlockStart), NODRAW;
BlockMinutes:(BlockEnd-BlockStart)/60000, NODRAW;
```

- 时段包含起点，结束时刻起返回缺失。用 VALID(time(...)) 判断是否在时段内。空时段沿用市场日历。星期从周日 1 到周六 7，省略时覆盖每天。
- 可写 "24x7"、"0930-1130,1300-1500:23456" 等。隔夜时段按结束日归属，例如 "1700-1700:23456" 的周一从周日下午五点开始。
- 省略时区时用当前层的 syminfo.timezone。中美股票按上海、纽约本地时间，连续加密行情按 Etc/UTC。地区名随夏令时调整，UTC-5、GMT+0530 等固定偏移全年不变。
- 周期、时段、时区都可以随柱变化。非法常量编译报错，动态非法值和不存在的本地起止时刻返回缺失。多段分别对齐。跨多段的整日合并和特殊数据源日程待核。

<a id="request-offsets"></a>

### 主图示例四十二　先回看主图，再移动目标周期

在一分钟图运行。PriorBlock 先找两根前的实际主图柱，再定位它所属的三分钟周期，最后取这个周期的前一根开盘时间。例如 10:07 的两根前是 10:05，它属于 10:03 开始的那根三分钟柱，最终返回 10:00。

```text
PriorStart:=time("3",bars_back:=2,timeframe_bars_back:=1);
NextOpen:=time("",bars_back:=-1);
[Last3,Next3]:=REQUEST("","3",[C,time("",bars_back:=-1)]);
Confirmed:Last3, #008F83;
BeforeBreak:NextOpen>time_close, NODRAW;
PriorBlock:PriorStart, NODRAW;
NextTarget:Next3, NODRAW;
```

- bars_back 的正值按实际历史取柱，历史不足返回缺失。负值按当前执行层日历推算开盘时间。timeframe_bars_back 再按指定周期日历移动，正数向过去，负数向未来。两者都接受 -500 到 5000 范围内的整数。常量越界编译报错，动态越界返回缺失。
- time 和 time_close 可省略时区。time("3","",2,1) 和 time("3","","UTC",2,1) 都使用市场日历。自定义时段在偏移后筛选。省略时段时推荐用命名参数。
- NextTarget 取已确认三分钟柱推算的下一根开盘。BeforeBreak 可在午休或周末前提示日程间隔。未来日程无法预知成交、临停或数据缺口，也不提供未来行情。

<a id="request-phases"></a>

### 主图示例四十三　识别盘前、常规和盘后首尾柱

用美股分钟图试用，切换是否包含盘前盘后。FirstSeen 是所选时段当天第一根实际出现的柱。CashOpen 专门标出常规时段首根。FinalSlot 和 CashEnd 分别对应全部所选时段与常规时段的末柱。

```text
RegularPrice:session.ismarket ? C : NA, #008F83;
Pre:session.ispremarket, NODRAW;
Post:session.ispostmarket, NODRAW;
FirstSeen:session.isfirstbar, NODRAW;
CashOpen:session.isfirstbar_regular, NODRAW;
CashEnd:session.islastbar_regular, NODRAW;
FinalSlot:session.islastbar, NODRAW;
WithExtended:syminfo.session=session.extended, NODRAW;
```

- 首分钟没有交易时，开盘信号可出现在第一根实际收到的柱上。收盘信号要求实际柱覆盖计划结束时刻，末柱缺失时不会追改更早的柱。A 股午休不重置开盘标记。
- 通过 syminfo.session 与 session.regular、session.extended 比较时段设置。相同周期的本地请求继承时段。股票本地向上聚合和独立股票行情默认取常规时段。显式选择盘前盘后见[示例四十九](#request-trading-hours)。预警按计划自己的时段筛选。
- 日线及以上和连续加密行情不区分盘前盘后。美股盘前盘后使用内置日历，尚未覆盖数据源例外、隔夜场次、期货和具名子时段。

<a id="request-composition"></a>

### 主图示例四十四　用数字和文本拼成请求目标

一分钟图上，收盘价不低于开盘价时看三分钟均线，其余时间看五分钟均线。两个周期一直独立计算，盘中反复切换不丢历史。

```text
Count1:=C>=O ? 3 : 5;
TargetTF:=TOSTRING(Count1)+"m";
[Avg,PeriodMins]:=REQUEST("",TargetTF,[MA(C,2),timeframe.multiplier]);
Trend:Avg, #008F83;
SelectedMinutes:PeriodMins, NODRAW;
```

- REQUEST 和 REQUEST_LOWER 都支持由有限候选拼成的标的和周期。例如 name1:="US:NASDAQ:"+(C>O ? "AAPL" : "MSFT")。可用 STRTRIM、STRUPPER、STRLOWER 清洗文本。
- 标的和周期需要成对切换时，先把同一个条件或数组下标赋给变量，再在两边复用。独立条件可能需要准备所有组合。总上限仍是 16 个上下文。
- RUNTIME FOR 可在固定菜单里拼接。数组下标越界时选中值缺失。直接把任意价格变成代码仍会被拒绝。

<a id="request-chart-text"></a>

### 主图示例四十五　用当前交易所、代码和周期生成目标

在一分钟图和五分钟图上分别加载，目标均线周期随之变为三分钟和十五分钟。这里用分钟图演示，日线等周期的 multiplier 单位不同。

```text
Here:=syminfo.prefix+":"+syminfo.ticker;
PeriodMins:=timeframe.multiplier*3;
TargetTF:=TOSTRING(PeriodMins)+"m";
[Trend1,Code1]:=REQUEST(Here,TargetTF,[MA(C,2),syminfo.tickerid]);
Trend:Trend1, #008F83;
SameCode:Code1=Here, NODRAW;
```

- 嵌套时读取调用层属性。例如 REQUEST("US:ARCA:DIA","5",REQUEST(syminfo.prefix+":SPY","15",C)) 内层取 ARCA 的 SPY。要明确指回原图，请用 syminfo.main_tickerid。
- 可直接传入 syminfo.ticker，省略交易所时沿用调用层。跨市场要写清市场前缀。目标在回填前解析，切换图表时重新绑定，仍需行情源提供相应代码、周期和权限。
- 只读图表属性按字典计入预算。接收跨时钟文字或动态生成文本需要可写字典。每个需要写入的时钟先为字典预留 256 KiB，再按需增长。计入快照后的字典预留上限仍为 12 MiB。单字典最多 16,384 项，文字合计最多 1 MiB，无需在公式中指定容量。应用共享预算不足时会报告运行错误。用价格拼出标的见[示例七十九](#request-history-targets)。

<a id="request-named"></a>

### 主图示例四十六　命名请求参数

在一分钟主图上看三分钟均线和目标周期的前收盘价。函数先写返回表达式，跳过第四项，直接指定三分钟历史最多取 100 根。Fresh 只在目标柱确认时输出。

```text
FN Channel(X) := REQUEST(expression := [MA(X, 2), X[1]],
    symbol := "", calc_bars_count := 100, timeframe := "3");
[Avg3, Prior3] := Channel(C);
Mean: Avg3, #0d9488;
Prior: Prior3, #64748b;
Fresh: REQUEST("", "3", C, mode := TRUE), NODRAW;
```

位置参数放在命名参数之前。两种请求都要提供 `symbol`、`timeframe`、`expression`，都能指定 `calc_bars_count` 和 `ignore_invalid_symbol`。普通请求的第四项叫 `mode`，低周期请求叫 `ignore_invalid_timeframe`。例如 `Parts := REQUEST_LOWER("", "1", C, ignore_invalid_symbol := TRUE);` 只忽略无效标的，仍检查周期。参数名不区分大小写，缺少必填项、重复或未知名称会报错。省略选项沿用 Locus 原有默认值。

<a id="request-barmerge"></a>

### 主图示例四十七　高周期历史偏移与盘中值

一分钟主图上，前两条线分别取上一根三分钟收盘价和当时的两期均线。第三条在盘中更新。Fresh 仅在确认时返回收盘价。

```text
FN Prior(X) := REQUEST("", "3", [X[1], MA(X, 2)[1]],
    lookahead := barmerge.lookahead_on);
[Prev3, Mean3] := Prior(C);
Previous: Prev3, #64748b;
Average: Mean3, #0d9488;
Developing: REQUEST("", "3", C, gaps := barmerge.gaps_off), #ca8a04;
Fresh: REQUEST("", "3", C, gaps := barmerge.gaps_on,
    lookahead := barmerge.lookahead_off), NODRAW;
```

`gaps` 和 `lookahead` 分别接收固定的同类 `barmerge` 枚举或对应的枚举 INPUT。指定其中一项时，另一项默认用 `gaps_off` 或 `lookahead_off`。两者都省略时三参数写法仍取确认值。不能与 `mode` 混用。

- `gaps_off` 在历史上延用已有值，实时接收盘中更新。`gaps_on` 在两次发布之间留空。`lookahead_off` 按当时可用的最新数据映射。
- `lookahead_on` 对同周期按正常时点取值。低周期历史取首根，盘中跟踪最新子柱。开启缺口时等待确认。
- 高周期的 `lookahead_on` 支持[开盘已知字段](#request-current-open)。其余会随盘中行情变化的输入需加固定正偏移，如 `C[1]`、`MA(C, 2)[1]` 或[历史组合表达式](#request-confirmed-expression)。引擎把其中一次偏移落实为开盘快照，其余偏移照算。绑定周期时会拒绝依赖尚未确定数据的路径。旧 `AT_OPEN` 写法已经手动去掉一次偏移，两种写法请勿混用。延迟、缺柱和交易时段错位仍需核对。

<a id="request-ticker"></a>

### 主图示例四十八　拆分和重建标的代码

在一分钟主图上拆出交易所和代码，重新构造三分钟请求。第二列在数据窗口核对返回标的。

```text
FN Rebuild(ID) := ticker.new(ticker := syminfo.ticker(ID),
    prefix := syminfo.prefix(symbol := ID));
Code := Rebuild(ticker.standard(syminfo.tickerid));
[Price3, Seen] := REQUEST(Code, "3", [C, syminfo.tickerid]);
Close3: Price3, #0d9488;
SameSymbol: Seen = Code, NODRAW;
```

`syminfo.prefix(ID)` 和 `syminfo.ticker(ID)` 也接受逐柱变化的文本。只有代码时，交易所为空。`ticker.new(交易所, 代码)` 生成相对于直接调用市场的两段标识。跨市场请直接指定完整的 `市场:交易所:代码`，或用 `ticker.standard(syminfo.main_tickerid)` 指向主图。`ticker.standard` 保留普通标识及已有的显式市场。用到外部供应商的专用标识或特殊合约时需核对映射。逐柱选择的请求仍限有限候选。

<a id="request-trading-hours"></a>

### 主图示例四十九　分时段请求同一标的

在支持盘前和盘后数据的美股一分钟图上试用。常规时段的第一根柱出现时，FullMean 可以用盘前最后一根收盘价，DayMean 的历史只含常规时段。

```text
AllHours := ticker.new(syminfo.prefix, syminfo.ticker, session.extended);
DayOnly := ticker.modify(AllHours, session := session.regular);
DayMean: REQUEST(DayOnly, "1", MA(C, 2)), #64748b;
FullMean: REQUEST(AllHours, "1", MA(C, 2)), #0d9488;
```

`ticker.new` 可用第三项设置时段，`ticker.modify` 可覆盖已有时段，`ticker.standard` 去掉时段修饰。时段可以从 `session.regular` 和 `session.extended` 中按条件选择。嵌套请求里的空标的继承外层所选时段。目标表达式可读 `syminfo.session`。

同一批图表或预警里，标的、周期、数据源和复权基准一致的时段请求从同一份历史和确认状态开始，之后各自筛选时段、维护均线和接收更新。

股票显式时段需要在线数据源。扩展时段只适用于可提供盘前盘后的美股日内行情，未接入隔夜和具名子时段。公式不会凭空补柱。图表和预警继续按主图时钟取值，隐藏的盘前柱可以影响开盘均线，不能单独唤醒主图预警。

<a id="request-follow-session"></a>

### 主图示例五十　跟随图表或预警时段

在有盘前盘后行情的美股图上，分别选择常规时段和全部时段。对比开盘时的一分钟均线，Extended 在数据窗口显示目标是否包含盘前盘后。

```text
FN Follow(ID) := ticker.modify(ID, session := syminfo.session);
Selected := Follow(syminfo.tickerid);
[Mean1, Hours1] := REQUEST(Selected, "1", [MA(C, 2), syminfo.session]);
Average: Mean1, #0d9488;
Extended: Hours1 = session.extended, NODRAW;
```

`ticker.new` 或 `ticker.modify` 的时段参数可写 `syminfo.session`。构造标的时读取直接调用层设置，返回表达式里的 `syminfo.session` 则描述目标行情。嵌套请求以外层目标为准。预警先取计划的时段设置再准备数据。单独选盘前或盘后时，此参数对应整个扩展时段，不能用来限定目标只含某一阶段。

<a id="request-inherit"></a>

### 主图示例五十一　给另一个标的沿用时段

在美股日内图上，让另一只股票沿用当前时段。可把示例标的改成自己数据源支持的代码。

```text
FN Compare(ID) := ticker.inherit(from_tickerid := syminfo.tickerid, symbol := ID);
Peer := Compare("US:NASDAQ:QQQ");
[Price1, Hours1] := REQUEST(Peer, "1", [C, syminfo.session]);
PeerClose: Price1, #0d9488;
WithExtended: Hours1 = session.extended, NODRAW;
```

`ticker.inherit` 第一项提供时段，第二项决定实际市场和代码。嵌套请求可从 `syminfo.tickerid` 取直接调用层设置，也可从 `syminfo.main_tickerid` 取原始主图设置。没有时段修饰的普通来源字符串保留目标原来的设置。请选用支持该时段的标的和数据源，也可传递平均 K 线柱型和显式复权设置，暂不传递币种。

<a id="request-heikin-ashi"></a>

### 主图示例五十二　在请求周期计算平均 K 线

放到一分钟图上，确认一根三分钟柱后画一根平均 K 线。MeanHA 在三分钟时钟里对平均 K 线的收盘价求两期均线。

```text
HA := ticker.heikinashi(syminfo.tickerid);
[HO, HH, HL, HC, Mid] := REQUEST(HA, "3", [O, H, L, C, MA(C, 2)],
    gaps := barmerge.gaps_on);
Tint := HC >= HO ? #0d9488 : #ef4444;
PLOTCANDLE(HO, HH, HL, HC, TITLE := "HA 3m", COLOR := Tint, BORDERCOLOR := Tint);
MeanHA: Mid, #ca8a04;
```

- 用 `ticker.heikinashi(ID)` 选择平均 K 线。用 `chart.is_standard` 和 `chart.is_heikinashi` 检查当前计算层的柱型。先按目标周期合成原始行情，再转换价格并执行公式，成交量和时间保持原值。`REQUEST_LOWER` 也可返回各子柱的合成结果。`ticker.inherit` 可传递柱型，嵌套取原始价用 `ticker.standard`。
- 首根合成开盘取实际开收盘的中点，后续取前一根合成开收盘的中点。合成收盘是原始开高低收的均值，高低点覆盖实际高低和合成实体。盘中更新只影响当前试算。可用历史的起点会影响初值，预警里请标清合成价格。

<a id="request-raw"></a>

### 主图示例五十三　显式未复权价格

在有在线行情的复权股票图上，比较同一标的同一周期的两条均线。拆股或分红前的历史数值可能不同。

```text
FN Raw(ID) := ticker.modify(ID, adjustment := adjustment.none);
Prices := Raw(syminfo.tickerid);
RawMean: REQUEST(Prices, "", MA(C, 2)), #0d9488;
ChartMean: MA(C, 2), #64748b;
```

- 用 `adjustment := adjustment.none` 指定数据源提供的未复权序列。也可放在 `ticker.new` 第四项或 `ticker.modify` 第三项，紧跟时段。直接修改 `syminfo.tickerid` 的复权设置会保留调用方时段。
- 普通标的不写复权设置时沿用主图基准。内层空标的和 `ticker.inherit` 继承显式设置，`ticker.standard` 去掉所有修饰。不同价格基准或显式股票时段需要独立在线数据，离线档案不会混入在线行情。供应商原始序列的口径仍需核对。

<a id="request-actions"></a>

### 主图示例五十四　分别计算拆股与分红调整后的价格

在支持日线原始成交价和公司行动记录的在线股票图上，分别画两条收盘价曲线。两条曲线在历史分红日前可能分开。

```text
FN Basis(Mode) := ticker.modify(syminfo.tickerid, adjustment := Mode);
SplitID := Basis(adjustment.splits);
CashID := Basis(adjustment.dividends);
[PriceS, VolumeS] := REQUEST(SplitID, "", [C, V]);
SplitClose: PriceS, #0d9488;
WithCash: REQUEST(CashID, "", C), #64748b;
Shares: VolumeS, NODRAW;
```

- `adjustment.splits` 只按拆股、并股比例调整历史价格和成交量。`adjustment.dividends` 还用前收与每股分红调整历史价格。两者都以目标序列最近一根行情为基准。周月线先逐日换算，再合成开高低收和成交量。
- 例如第一天收盘 100，次日一拆二后收盘 50，再下一日每股分红 2。第一天的两条线分别是 50 和 48，原始成交量 100 股换算为 200 股。
- `ticker.inherit` 可以传递显式复权选择，`ticker.modify` 可以替换它。股票源只提供成品复权价而缺少原始日线和公司行动资料时，公式会报错。加密货币维持原价。历史回放使用加载时的公司行动资料，无法还原当日已知的资料版本。实时基准或公司行动变更后需重载。

<a id="request-confirmed-expression"></a>

### 主图示例五十五　高周期开盘的组合表达式

在一分钟图上，按上一根三分钟柱的高低点计算中点，再根据最近两次三分钟收盘价的方向选择上沿或下沿。

```text
FN PriorMid() := (H[1] + L[1]) / 2;
[Mid3, Avg3, Edge3] := REQUEST("", "3",
    [PriorMid(), MA(C, 2)[1], C[1] > C[2] ? H[1] : L[1]],
    lookahead := barmerge.lookahead_on);
Midpoint: Mid3, #0d9488;
Average: Avg3, #64748b;
Edge: Edge3, #f59e0b;
```

- 高周期中收盘才能确定的输入都要经过固定正偏移。[开盘价和开盘时间](#request-current-open)可直接使用。可以整体写 `MA(C, 2)[1]`，也可让 `H[1]`、`L[1]` 先分别取历史值再组合。公式保留原来的偏移量。高周期开盘映射承担其中一次延迟，第一次发布前为缺失值。
- 条件和两个分支都会检查。例如 `C > 0 ? H[1] : L[1]` 仍然读了当前高周期收盘价，绑定时会报错。动态偏移或外层窗口无法证明安全时需人工核对。不能为消除报错擅自增加一根延迟。

<a id="request-historical-menu"></a>

### 主图示例五十六　用上一根的标的或周期选择结果

在一分钟图上，上一根阳线选择一分钟均线，否则选择三分钟均线。

```text
Choice := C > O ? "1" : "3";
Prior := Choice[1];
[Mean1, Minutes1] := REQUEST("", Prior, [MA(C, 2), timeframe.multiplier]);
SelectedMean: Mean1, #0d9488;
UsedMinutes: Minutes1, NODRAW;
```

- 选择结果的历史按主图计数，各均线按自己的周期计算。启动时缺少上一根的选择，输出为空。当前柱上涨或下跌不会改变本次选择。
- 有限标的、周期可用固定或动态 `[偏移]`、`VALUEWHEN(条件, 选择结果, 次序)`，数值周期可用 `NZ` 补默认值。也适用于 `REQUEST_LOWER`。同时选标的和周期时，使用同一条件变量和同一历史路径可以减少无效组合。两个偏移不同时会保留可能的交叉组合。仍需在计算前确定候选集合。

<a id="request-split-menu"></a>

### 主图示例五十七　把逗号清单用作请求目标

在一分钟图上把三个周期写成一段文本，循环读取各自的两期均线，再计算三个值的平均数。修改清单时同步修改除数。

```text
Periods := STRSPLIT("1, 3, 5", ",");
Total := 0.0;
RUNTIME FOR TF IN Periods DO
    Total += REQUEST("", STRTRIM(TF), MA(C, 2));
END;
MeanOfThree: Total / 3, #0d9488;
```

- 标的也可写成 `STRSPLIT("US:NASDAQ:AAPL,US:NYSE:IBM", ",")`。本例按固定文本和分隔符预先准备行情。动态拆分及写入见[示例八十三](#request-changing-lists)。支持 `RUNTIME FOR`、`GET`、`.GET`、`.FIRST` 和 `.LAST`。
- 配对标的和周期时，两份等长清单使用同一索引变量和读取方式。`.GET(-1)` 取末项。动态扫描最多 16 项，仍受整条公式上下文上限约束。分隔符之间的空项会保留，空标的或空周期表示沿用调用层，请留意多余的逗号。

<a id="request-seeded-menu"></a>

### 主图示例五十八　首根建表与加权组合

在一分钟图上，先将两个周期放入持久列表。循环里分别请求各周期均线，然后按主图列表中的权重相加。

```text
VAR Periods := LIST(STRING);
IF barstate.isfirst THEN
    PUSH(Periods, "1");
    PUSH(Periods, "3");
END;
Weights := LIST(FLOAT, 2, ARRAY(0.4, 0.6));
Total := 0.0;
RUNTIME FOR [I, TF] IN Periods DO
    Total += GET(Weights, I) * REQUEST("", TF, MA(C, 2));
END;
Weighted: Total, #0d9488;
```

- 可以把上面的首次填表换成 `VAR Periods := LIST(STRING, 2, ARRAY("1", "3"));`，也可使用整型分钟数。固定初值的列表支持逐项读取和方法负下标。
- 扫描多个标的时可用 `Names := LIST(STRING, 2, ARRAY("US:NASDAQ:AAPL", "US:NYSE:IBM"));`，遍历 `[I, Sym]`，在循环中写 `REQUEST(Sym, GET(Periods, I), MA(C, 2))`。用同一索引读取配对周期，权重放在请求外。首根写入的值需可预先确定。

<a id="request-edited-menu"></a>

### 主图示例五十九　按条件修改周期列表

在一分钟图上，每根阴线交换一次一分钟和三分钟均线的优先顺序，第一项决定显示哪一条。

```text
VAR Periods := LIST(STRING, 2, ARRAY("1", "3"));
IF C < O THEN
    Periods.REVERSE();
END;
TF := Periods.FIRST();
[Mean1, Minutes1] := REQUEST("", TF, [MA(C, 2), timeframe.multiplier]);
ActiveMean: Mean1, #0d9488;
UsedMinutes: Minutes1, NODRAW;
```

- 普通 LIST 在请求首次取值前可按条件追加、替换、清空、删除或反转。每个可写入的值都要能预先列举。修改后按实际内容选择，系统会准备可能的交叉组合，空列表和越界读取返回缺失。
- VAR 在同一根盘中的反复试算会回退未确认修改。请求后的写入和切片修改见[示例八十三](#request-changing-lists)。

<a id="request-aliased-lists"></a>

### 主图示例六十　从两处读写同一个跨周期列表

在一分钟图比较三分钟收盘均值和追加当前一分钟收盘价后的均值。窗口只留三项，填满后再写就会挤掉最旧的一项。

```text
TYPE Window3(LIST(FLOAT, 3) Prices);
FN Track3(X) BEGIN
    VAR Samples := LIST(FLOAT, 3);
    PUSH(Samples, X);
    RETURN [Window3(Samples), Samples];
END;
[Window, Local] := REQUEST("", "3", Track3(C));
Before: Window.Prices.AVG(), #64748b;
IF VALID(Local) THEN
    PUSH(Local, C);
END;
WithChart: Window.Prices.AVG(), #0d9488;
```

- Local 和 Window.Prices 是同一份主图快照。改 Local 后，第二条线会从 Window.Prices 读到新值。下一根主图仍从目标周期的原始数据开始。
- 一次请求的多个元组位置、记录字段可以指向同一份 LIST、MATRIX 或 MAP。内容一样的独立集合不会合并。运行时才确定的共享关系可能多占一列。低周期请求只在同一子柱内共享。需要独立副本可用 COPY()。

<a id="request-indexed-levels"></a>

### 主图示例六十一　按时间和名称访问同一条记录

在一分钟图上，三分钟周期的列表按顺序保留最近三条记录。映射用名称 latest 指向最新一条。第一条线读取原价，第二条线从列表读出按名称修改后的价格。

```text
TYPE PriceLevel(FLOAT Price);
FN IndexLevels(X) BEGIN
    VAR Recent := LIST(PriceLevel, 3);
    Current := PriceLevel(X);
    PUSH(Recent, Current);
    ByName := MAP(STRING, PriceLevel, 2);
    ByName.PUT("latest", Current);
    RETURN [Recent, ByName];
END;
[Levels, Lookup] := REQUEST("", "3", IndexLevels(C));
Original: Levels.LAST().Price, #64748b;
IF VALID(Lookup) THEN
    Selected := Lookup.GET("latest");
    Selected.Price := (Selected.Price + C) / 2;
END;
Blended: Levels.LAST().Price, #0d9488;
```

- 一次 REQUEST 内，同一个对象可独立返回、放在记录字段里，也可以同时出现在多个 LIST、MAP 或 MATRIX 中。主图只重建一次。两个值相同但独立创建的对象仍能分别修改。
- 不同请求的改动互相隔离。子柱间的隔离见[示例七十四](#request-lower-record-collections)。集合内的子记录见[示例七十五](#request-nested-channels)。

<a id="request-currency"></a>

### 主图示例六十二　显示目标标的和报价币种

在一分钟图上给已确认的三分钟收盘价加标签。例如 AAPL USD、600519 CNY 或 ETH/USDT。InUSD 可以作为预警条件。

```text
[Price3, Base3, Quote3] := REQUEST("", "3", [C, syminfo.basecurrency, syminfo.currency]);
Name3 := (Base3 = "" ? syminfo.ticker + " " : Base3 + "/") + Quote3;
Marks := LABELS(1, "Currency", #0d9488);
PUTLABEL(Marks, VALID(Price3) AND VALID(Quote3) AND VALID(Base3), 1, BAR_TIME, Price3, Name3);
Last3: Price3, #0d9488;
InUSD: Quote3 = currency.USD, NODRAW;
```

- syminfo.currency 是当前层标的的报价币种。syminfo.basecurrency 是交易对的基础币种，普通股票返回空字符串。主图、嵌套请求和低周期各自取值。
- 优先读本地标的目录。普通美股、内地股票缺报价币种时分别用 USD、CNY。加密交易对无目录时可识别中间有斜线、连字符或下划线的明确两段代码，无分隔符的未知交易对返回缺失。避免按后缀猜测。
- 固定基线的 56 个 currency 常量可作字符串比较或拼接。能在同一交易所找到对应交易对时，可用 syminfo.basecurrency + currency.USDT 作为目标。读取币种本身不会折算价格。

<a id="request-rate"></a>

### 主图示例六十三　用上一笔可用日汇率折算现货价格

在有标的目录的现货图表上试用，例如 ETH/USDT。把当前以 USDT 报价的价格，按主图本根开盘时已知的日汇率折回 ETH。日线前收为 200，当前价为 300 时，InBase 为 1.5。

```text
FN RateToBase() BEGIN
    RETURN request.currency_rate(syminfo.currency, syminfo.basecurrency, ignore_invalid_currency := TRUE);
END;
Rate1 := RateToBase();
InBase: C * Rate1, #0d9488;
DailyRate: Rate1, NODRAW;
```

- 可用 request.currency_rate 或 CURRENCY_RATE。前两项依次是来源和目标币种，支持有限候选和[逐柱字符串](#request-dynamic-pairs)，也可用 from、to 指定。相同币种返回 1。
- 当前层和主图的现货交易所可提供直接或反向交易对。只用本根开盘时已确认并收到的日线，迟到的收盘数据留到下一次可用开盘。首次日线未确认时缺失。
- 找不到匹配交易对默认报错，ignore_invalid_currency 为 TRUE 时返回缺失，可按柱切换。网络错误仍会报告。USDT 与 USD 不自动等同。尚无全市场报价源排名或专用外汇行情。

<a id="request-cross-rate"></a>

### 主图示例六十四　交叉汇率

在以 ETH 计价的图表上，把收盘价换算成 BTC。公式会先查找直接或反向交易对。

```text
Rate1 := CURRENCY_RATE(syminfo.currency, currency.BTC, TRUE);
InBTC: C * Rate1, #0d9488;
DailyRate: Rate1, NODRAW;
```

如果缺少 ETH/BTC 和 BTC/ETH，可用同一家现货交易所的 ETH/USDT 除以 BTC/USDT。引擎依次尝试以 USD、USDT、USDC、BTC、ETH 为中间币种，两条日线占两个请求上下文。只配对开盘、收盘和交易时段一致的已确认日线。某天只有一条报价先到时沿用上一组完整汇率，另一条也到达后的下次开盘才更新。此前没有完整报价或订阅失效时输出缺失。

<a id="request-currency"></a>

### 主图示例六十五　用目标周期的汇率换算价格

在一分钟 ETH/USDT 现货图上，把两根收盘价的均值和当前已确认子柱的价格换算成 ETH。

```text
[AvgPrice, Qty] := REQUEST("", "1", [MA(C, 2), V], currency := syminfo.basecurrency);
Prices := REQUEST_LOWER("", "1", C, currency := syminfo.basecurrency);
AvgInBase: AvgPrice, #0d9488;
LastInBase: Prices.LAST(), #2563eb;
OriginalVolume: Qty, NODRAW;
```

- REQUEST 和 REQUEST_LOWER 都接受命名参数 currency。可以写币种文本、币种常量、调用方的标的属性、有限候选或[逐柱字符串](#request-dynamic-pairs)。省略或使用 currency.NONE 保留原币种。
- 来源币种取目标标的的报价币种。每根目标柱先按原报价完成表达式，再用该柱开盘时可用的日汇率换算。若两根价格为 300 和 500，后一根开盘时已知 1 ETH 等于 200 USDT，则 AvgInBase 为 2，LastInBase 为 2.5。当前尚无已确认子柱时 LastInBase 缺失。
- 已支持开高低收、常见均线和价差。成交量、常数、布尔条件和价格比值保留原值。集合、自定义状态等难以推断单位时，在目标表达式内显式乘 CURRENCY_RATE 并省略 currency。高周期开盘映射见[示例六十六](#request-opening-currency)。

<a id="request-opening-currency"></a>

### 主图示例六十六　开盘时折算上根价格

在 ETH/USDT 一分钟图上，取上根三分钟柱的收盘价和成交量。新三分钟周期开盘时，用当时已知的日线汇率换算价格。

```text
[PrevPrice, PrevQty] := REQUEST("", "3", [C[1], V[1]],
    currency := syminfo.basecurrency, lookahead := barmerge.lookahead_on);
PrevInBase: PrevPrice, #0d9488;
PrevVolume: PrevQty, NODRAW;
```

假设上根价格为 600，开盘时日汇率为 200，显示 3。随后汇率修订为 400，本周期仍显示 3。下一根价格为 800 时，新周期显示 2。添加 gaps := barmerge.gaps_on 可只显示发布时的结果。

只有 currency 自动生成的换算在发布时进行。自己写入表达式的行情数据仍需逐条满足历史偏移要求。C[1] + H 会被拒绝，不能提前读取尚未完成的最高价。

<a id="request-line-break"></a>

### 主图示例六十七　突破柱与独立均线

放到普通时间图上。每次突破绘制一根实体，MeanLine 只对最近两根突破柱的收盘价求均值。

```text
Depth := INPUT(3, 1, 2000, 1, "Lines");
LB := ticker.linebreak(syminfo.tickerid, Depth);
[LO, LH, LL, LC, AvgLine] := REQUEST(LB, "", [O, H, L, C, MA(C, 2)],
    gaps := barmerge.gaps_on);
Ink := LC > LO ? #0d9488 : #ef4444;
PLOTCANDLE(LO, LH, LL, LC, TITLE := "Line break", COLOR := Ink, BORDERCOLOR := Ink);
MeanLine: AvgLine, #ca8a04;
```

- 参数为 1 至 2,000 的整数，可用固定参数或有限候选。首个目标收盘价作起点。后续收盘价严格高于最近几根突破柱的最高点或严格低于最低点时，才从前一根实体的上沿或下沿画到新收盘价。相等不出新柱。
- 例如依次收在 10、11、12、13、12.5、10、9，深度 3 时，12.5 和 10 都不会生成新柱。9 触发反转，从 12 开到 9，最近两根均价是 11。
- 在目标内用 chart.is_linebreak 判断类型。历史、均线、BAR_INDEX、子柱列表和计算根数都按生成的柱计数。图表和预警需要区分新突破时请开启 gaps。取原始标的可用 ticker.standard。
- 价格由请求周期的收盘价合成，时间和成交量取触发柱。历史起点、底层采样和行情修订可能造成与其他平台的差异。

<a id="request-live-line-break"></a>

### 主图示例六十八　突破后回落的逐笔状态

这条公式用逐笔变量和列表观察盘中突破。绿色价格线显示当前候选价格，Executions 和 Samples 可用来检查逐笔状态。

```text
FN WatchLine() BEGIN
    VARIP Seen := 0;
    VARIP Prices := LIST(FLOAT, 32);
    Seen += 1;
    PUSH(Prices, C);
    RETURN [C, Seen, LEN(Prices), barstate.isnew];
END;
LB := ticker.linebreak(syminfo.tickerid, 2);
[Price1, Count1, Size1, Fresh] := REQUEST(LB, "", WatchLine(), "LIVE");
PreviewLine: Price1, #0d9488;
Executions: Count1, NODRAW;
Samples: Size1, NODRAW;
FirstTick: Fresh, NODRAW;
```

- 只读预览不会保存新样本。真实更新接受的候选可能回到区间内，此时 LIVE 恢复上一根已确认的价格。如果收盘时仍未突破，下一根源柱从此前确认的状态继续。只有收盘数据时无法还原逐笔次数。
- 回放停在没有突破的位置，最近一根突破柱仍是该时钟的历史终点。向后继续播放时，试看的终点标记不会进入下一根柱的历史。

<a id="request-renko"></a>

### 主图示例六十九　固定砖高与逐砖均线

用普通时间图表的收盘价生成砖形图。砖高按价格单位填写，均线只对实际生成的砖计算。

```text
Size1 := INPUT(2, 0.01, 10000, 0.01, "Brick size");
ID := ticker.renko(syminfo.tickerid, "Traditional", Size1);
[RO, RC, Mid, Step] := REQUEST(ID, "", [O, C, MA(C, 3), BAR_INDEX]);
BrickClose: RC, #0d9488;
Mean3: Mid, #ca8a04;
BrickOpen: RO, NODRAW;
BrickIndex: Step, NODRAW;
```

- 若起点是 50，砖高 2，下一次收盘跳到 56，一次生成 52、54、56 三块砖。BrickIndex 为 2，Mean3 为 54。回到 54 不会反转，收在 52 才会从 54 向下生成一块砖。
- 第一根收盘价向下取整到砖高的整数倍作为起点。每块砖推进一次窗口、历史和索引。REQUEST 默认显示最后一块，REQUEST_LOWER 按顺序保留每块。相同来源的砖共用触发时间，均分触发柱成交量。用 chart.is_renko 判断柱型。
- 本例使用 Traditional、Close 和无影线。OHLC 与影线见[示例七十](#request-renko-wicks)。砖高可使用输入或有限候选。盘中试算可能回退，多块候选的逐笔状态尚未分别保存。单次超过 2,000 块时，该上下文失效直到重置。起点、采样粒度和成交量分配需要与原数据源核对。

<a id="request-renko-wicks"></a>

### 主图示例七十　砖的影线与行情来源

在普通图表上绘制每个时间段内最后一块新砖，用影线观察反方向的波动。

```text
R := ticker.renko(syminfo.tickerid, "Traditional", 2,
    request_wicks := TRUE, source := "OHLC");
[RO, RH, RL, RC] := REQUEST(R, "", [O, H, L, C], gaps := barmerge.gaps_on);
Shade := RC > RO ? #0d9488 : #ef4444;
PLOTCANDLE(RO, RH, RL, RC, TITLE := "Renko", COLOR := Shade, BORDERCOLOR := Shade);
NewClose: RC, NODRAW;
```

- request_wicks 接受布尔值，source 接受 Close 或 OHLC。两个设置都可以从有限候选中选择。Close 只记录收盘价的波动，OHLC 会使用开高低收。上涨砖只向下画影线，下跌砖只向上画影线。同向连续生成多块时，影线只属于起始的那块。
- 只有历史开高低收时，高低点的实际顺序未知。引擎从开盘出发，先到距离较近的极值，再到另一端，最后到收盘。等距时，收盘大于或等于开盘先走低点，否则先走高点。这是近似规则，可以缩小请求周期以减少歧义。
- 用 REQUEST_LOWER 取得单个时间段内的全部砖。修订会替换这一组砖，历史索引和均线按最终的顺序推进。

<a id="request-renko-atr"></a>

### 主图示例七十一　按已确认的波幅计算砖高

在编辑器中选择 REQUEST / ATR Renko。参数是原始周期上的 ATR 长度，可取 1 到 2,000 的整数。

```text
Period1 := INPUT(2, 1, 2000, 1, "ATR length");
ID := ticker.renko(syminfo.tickerid, "ATR", Period1);
[RO, RC, Mid, Step] := REQUEST(ID, "", [O, C, MA(C, 2), BAR_INDEX]);
BrickClose: RC, #0d9488;
Mean2: Mid, #ca8a04;
BrickOpen: RO, NODRAW;
BrickIndex: Step, NODRAW;
```

第一份已确认且为正的 ATR 用来定起点。此后每根源柱沿用上一次已确认的正值，顺势从上一块砖的收盘侧起步，反转从另一侧起步。一根源柱即使生成多块砖或完全没有新砖，收盘时也只更新一次 ATR。改动尚未最终确定的源柱会替换整组候选砖。

例如，上一根 ATR 为 2，当前价格从 50 涨到 56，依次生成收盘价 52、54、56 的三块砖。当前柱较大的真实波幅只影响下一根的砖高。这里不按市场最小跳动取整，历史 OHLC 也无法还原逐笔路径，和供应商图表的砖价与数量可能有差异。

<a id="request-kagi"></a>

### 主图示例七十二　确认 Kagi 反转线

选择编辑器 REQUEST / Kagi，输入反转幅度。每次确认反转后读取上一段的起点和终点，并计算最近两段终点的均值。

```text
Amount := INPUT(2, 0.1, 5000, 0.1, "Reversal");
ID := ticker.kagi(syminfo.tickerid, Amount);
[Start1, Tip, Avg2, Turns] := REQUEST(ID, "", [O, C, MA(C, 2), BAR_INDEX]);
SwingEnd: Tip, #0d9488;
SwingMean: Avg2, #ca8a04;
SwingStart: Start1, NODRAW;
SwingIndex: Turns, NODRAW;
```

收盘价依次为 50、53、56、55、54，反转幅度为 2。涨到 56 时，脚本还不能确定这一段已经结束。收盘跌到 54 后才输出 50 到 56 的这一段，反转柱本身的量归到新一段。继续创新高或新低只延长当前段，移动平均和历史索引不前进。

`ticker.kagi(ID, 2, "Traditional")` 等同于固定幅度写法。`ticker.kagi(ID, 14, "ATR")` 用源周期上次确认的正 ATR 作反转幅度。ID 应传入基础标的。目标上下文可读 `chart.is_kagi`。低周期列表只返回已经确认的段。LIVE 可以试算和撤回反转，尚未输出持续延伸中的整段轨迹。

<a id="request-point-figure"></a>

### 主图示例七十三　按格数确认点数图反转

在普通编辑器中选 REQUEST / Point & Figure。两个参数分别控制每格价格和反转需要的格数，移动平均和历史索引按已确认的列计算。

```text
Size1 := INPUT(2, 0.1, 5000, 0.1, "Box size");
Boxes := INPUT(3, 1, 100, 1, "Reversal boxes");
ID := ticker.pointfigure(syminfo.tickerid, "close", "Traditional", Size1, Boxes);
[FirstBox, LastBox, Avg2, Seq] := REQUEST(ID, "", [O, C, MA(C, 2), BAR_INDEX]);
Tip: LastBox, #0d9488;
MeanTip: Avg2, #ca8a04;
StartBox: FirstBox, NODRAW;
ColumnIndex: Seq, NODRAW;
```

假设从 50 起步，每格 2，反转需要 3 格。涨到 60 后回到 55 只走完两格。跌到 54 时才确认上一列，开盘值是第一格 52，收盘值是最后一格 60。一列只有一格时两个值相同。反转柱的成交量归到新列。

`ticker.pointfigure(syminfo.tickerid, "hl", "ATR", 14, 3)` 使用高低价和上次已确认的 14 周期 ATR。选 hl 时先看能否延续当前列，不能延续才用另一侧判断反转。每根源柱最多确认一列。目标内可读 `chart.is_pnf`，用 LIVE 可预览反转。尚未复现真实逐笔路径和供应商起点，未完成列不会回写历史。

<a id="request-lower-record-collections"></a>

### 主图示例七十四　每根子柱保留自己的价位列表

在三分钟图上使用编辑器 REQUEST / Lower record lists。每根一分钟柱保留最近三次收盘价和对应文字。算法本身使用三格滚动窗口，记录类型无须指定容量。

```text
TYPE Level1(FLOAT Price, STRING Caption);
TYPE Ladder1(LIST(Level1, 3) Levels);
FN MakeLadder(X) BEGIN
    VAR Q := LIST(Level1, 3);
    Newest := Level1(X, "P" + TOSTRING(X));
    PUSH(Q, Newest);
    RETURN [Ladder1(Q), Newest];
END;
[Books, Latest] := REQUEST_LOWER("", "1", MakeLadder(C));
Early: Books.FIRST().Levels.LAST().Price, #0d9488;
Recent: Books.LAST().Levels.LAST().Price, #ca8a04;
Count1: LEN(Latest), NODRAW;
```

假如前三根子柱依次收在 10、22 和 30，三份快照分别包含 [10]、[10,22]、[10,22,30]。修改第一份的最后一项时，同一子柱的 `Latest.FIRST()` 能看到新值，第二份的第一项仍为 10。子柱被更正时，原来的整份快照会被替换。

记录字段中的 LIST、MATRIX 以及 MAP 的值都能保存标量字段组成的记录。跨时钟传递时，每个字段与对象序号各占一列，映射另占一列键。缺失和空集合可以分别判断。元素中的子记录见[示例七十五](#request-nested-channels)。暂不支持绘图句柄、递归或再次嵌套集合。

<a id="request-nested-channels"></a>

### 主图示例七十五　通道列表中的共享端点

在一分钟图选择 REQUEST / Nested channels。三分钟周期独立维护最近两条通道，每条包含上、下两个端点对象。函数同时返回通道列表和最新上端点。

```text
TYPE Edge1(FLOAT Price, STRING Caption);
TYPE Band1(Edge1 Top, Edge1 Base);
FN Channels(X) BEGIN
    Upper1 := Edge1(X + 1, "H" + TOSTRING(X));
    Lower1 := Edge1(X - 1, "L" + TOSTRING(X));
    VAR Q := LIST(Band1, 2);
    PUSH(Q, Band1(Upper1, Lower1));
    RETURN [Q, Upper1];
END;
[Bands, Tip1] := REQUEST("", "3", Channels(C));
UpperLine: Bands.LAST().Top.Price, #0d9488;
LowerLine: Bands.LAST().Base.Price, #ca8a04;
UpperCaption: Tip1.Caption = Bands.LAST().Top.Caption, NODRAW;
```

在主图给 `Tip1.Price` 加 10，`Bands.LAST().Top.Price` 会同步增加 10。目标周期内部维护的通道不变。另一个同价端点保留独立身份，缺失的上级记录会让对应子记录也缺失。

列表、矩阵和映射值中的记录都可继续包含子记录，也可包装在低周期请求的外层记录中。每层记录使用一列对象序号，标量字段各占一列，映射另有一列键。全部请求合计不超过 64 列。暂不支持集合元素内部再持有集合、递归引用或绘图句柄。

<a id="request-runtime-error"></a>

### 主图示例七十六　检查均线参数并报告运行时错误

在普通编辑器中插入 `Runtime / Input guard`。默认参数绘制两条均线。把快线长度调到 25，慢线保持 20，第一根就会触发第 4 行的检查。

```text
FastLen := INPUT(5, 1, 500, 1, "Fast length");
SlowLen := INPUT(20, 1, 500, 1, "Slow length");
IF FastLen >= SlowLen THEN
    runtime.error("Fast length must be below " + TOSTRING(SlowLen));
END;
FastLine: MA(C, FastLen), #0d9488;
SlowLine: MA(C, SlowLen), #ca8a04;
```

`runtime.error` 是语句，消息可以拼接当前值，也可写成 `runtime.error(message := "说明")`。图例显示首次错误的行列和消息，悬停查看触发柱的索引和时间。触发前的数值保留，从错误所在柱起停止产生有效输出。修正参数或公式并重算即可恢复。单次试算中的错误不会写入正式状态。

将快线作为预警条件时，引用它的计划卡片会单独提示公式错误。打开计划可以查看公式 ID、源码位置、柱序号、时间和消息。出错输出按缺值处理，同一行情下其他公式和独立价格条件仍可继续工作。修正并保存公式后，预警重建历史，按新结果更新提示。

<a id="request-target-error"></a>

### 主图示例七十七　按目标周期检查数据

在一分钟图上，以下检查只看三分钟收盘。示例假定该品种的合法价格大于零。请按数据含义调整条件。

```text
FN CheckedPrice(X) BEGIN
    IF X <= 0 THEN runtime.error("Invalid close " + TOSTRING(X)); END;
    RETURN X;
END;
Safe3: NZ(REQUEST("", "3", CheckedPrice(C)), 0), #0d9488;
```

前两根还没有确认值，`NZ` 返回 0。若三分钟收盘价非正，错误会在确认时传给主图，保留目标柱的索引、时间和消息。`AT_OPEN` 在下一次主图开盘接收。分支和候选选择按主图条件执行，未选中的错误不会中断其他结果。低周期回放只报告截至游标已经可用的子柱错误。同一根主图 K 线内，回到出错子柱确认以前，图例里的错误提示会消失。退出回放时恢复之前的图表提示。

<a id="request-dynamic-flags"></a>

### 主图示例七十八　按柱处理无效请求

把示例加到三分钟图，读取最近一根已确认的一分钟收盘。再把周期改为 `"5"`，观察宽限期结束时的提示。

```text
GraceBars := INPUT(2, 0, 100, 1, "Grace bars");
Parts := REQUEST_LOWER("", "1", C, ignore_invalid_timeframe := BAR_INDEX < GraceBars);
Latest: VALID(Parts) ? Parts.LAST() : C, #0d9488;
Children: LEN(Parts), NODRAW;
```

- 五分钟超过调用周期。默认前两根忽略该错误，`Parts` 缺失，`Latest` 回退到主图收盘，第三根报告错误。合法周期暂时没有子柱时，列表存在，长度为 0。
- `REQUEST_LOWER` 的 `ignore_invalid_symbol` 同样可按调用柱计算。只检查当前分支选中的候选。普通 `REQUEST` 的标的开关仍要求固定布尔值。
- 汇率函数可写成 `Rate: request.currency_rate("BTC", "USDT", ignore_invalid_currency := BAR_INDEX < 2);`。找不到可核实的交易对时，前两根返回缺失，第三根报错。交易对有效但当日尚未发布汇率时，保持缺失。相同币种返回 1。权限和传输错误仍会报告。

<a id="request-history-targets"></a>

### 主图示例七十九　用历史序列发现请求目标

在一分钟主图上轮流读取一分钟和三分钟均线。收盘价依次为 1 到 6 时，第六根显示 4.5，来自两根三分钟柱的收盘价 3 和 6。

```text
Minutes := 1 + 2 * (BAR_INDEX % 2);
FrameName := TOSTRING(Minutes);
Remote: REQUEST("", FrameName, MA(C, 2)), #0d9488;
SelectedMinutes: Minutes, NODRAW;
```

- 标的或周期可以用主图价格、历史引用、函数、列表或循环计算。编译时无法列出候选的调用，会在图表和预警加载时先按已确认历史运行选择逻辑，只登记分支实际走到的标的与周期组合。固定菜单仍预先准备全部候选。
- 每组均线按自己的时钟连续计算，切换时不重新起算。参数缺失时跳过该次选择。盘中首次遇到未登记的组合会报错，回放不能借用后面才发现的组合。收盘后重新加载可以纳入新历史。补入更早的 K 线时会按完整窗口重新登记。例如一分钟图前三根收盘为 30、31、32，此后为 10、11、12，`X:REQUEST("",TOSTRING(INT(C/10)),C);` 会在补入前三根后自动纳入三分钟周期，第三根起显示 32、10、11、12。
- 每条公式最多 16 个上下文，仍需行情源提供相应数据。此处支持主图上的 REQUEST 和 REQUEST_LOWER。用其他请求选择目标见[示例八十](#request-chained-targets)。嵌套时钟的动态发现见[示例八十一](#request-nested-history)。绘图依赖尚未接入。

<a id="request-chained-targets"></a>

### 主图示例八十　用已确认的请求结果选择均线周期

在一分钟主图上，先等三分钟柱收盘，再用它的涨跌选择均线周期。上涨选一分钟，其他情况选三分钟。

```text
SideTF := REQUEST("", "3", C > O ? "1" : "3");
Adaptive: REQUEST("", SideTF, MA(C, 2)), #00796b;
```

- 第一根三分钟柱确认前，两列都缺失。若前六根收盘价为 1、2、3、6、5、4，前后三分钟柱的开盘价分别为 1 和 6，则第三根显示 2.5。第六根盘中仍读上次确认的一分钟均线 5.5，收盘后切到三分钟均线 3.5。
- 第一个请求可以换成其他标的。主图用已经映射回来的值选择下游标的或周期，支持连续多次选择。目标先后依赖的结果必须能从历史建立。若某个目标反过来取决于自身的结果，会报告循环依赖。
- 同一行情、时段和复权设置的请求可以共享历史和订阅，各自保持运算状态。按外层时钟选择目标见[示例八十一](#request-nested-history)。

<a id="request-nested-history"></a>

### 主图示例八十一　由外层收盘价决定内层周期

在一分钟主图上按三分钟收盘判断涨跌。若三分钟柱下跌，就读十五分钟柱序号。否则读三分钟柱序号。两种序号都从 0 开始。

```text
Nested: REQUEST("", "3",
    REQUEST("", TOSTRING(3 + 12 * INT(C < O)), BAR_INDEX)), #008577;
```

- 判断式中的 C 和 O 来自三分钟柱。即使三根一分钟柱各自都上涨，第三根的收盘价仍可能低于第一根的开盘价，此时就选十五分钟周期。
- 目标组合按外层确认历史登记。外层若换成其他标的，就按该标的自己的行情计算。外层历史根数、聚合方式和时段沿用原有请求设置。内层尚未确认时保留原先的缺失或确认值语义。
- 支持多个嵌套层级。每层可以先用历史发现外层目标。多个外层候选见[示例八十二](#request-parent-choices)。

<a id="request-parent-choices"></a>

### 主图示例八十二　多层周期分别登记自己的选择

在一分钟图上，外层交替读取一分钟和三分钟行情。每个外层时钟独立判断自己的涨跌，下跌时取三分钟序号，其他情况取一分钟序号。

```text
OuterTF := TOSTRING(1 + 2 * (BAR_INDEX % 2));
Result: REQUEST("", OuterTF,
    REQUEST("", TOSTRING(1 + 2 * INT(C < O)), BAR_INDEX)), #32836d;
```

如果每根一分钟柱都上涨，而各组三分钟柱都下跌，实际只使用“一分钟内读取一分钟”和“三分钟内读取三分钟”两组关系。后续第一根上涨的三分钟柱在盘中不能借用另一条路径已经登记的一分钟选择。多层嵌套同样按完整路径区分首次可用时间，所有外层和内层合计仍受 16 个上下文限制。

<a id="request-changing-lists"></a>

### 主图示例八十三　读取上一次的周期并写入下一次选择

在一分钟图上，Before 先按上次保存的周期取序号，第一根默认一分钟。下跌时选三分钟，其他时候选一分钟。Current 从本根生成的文字清单里取出周期，最后一行把选择留给下一根。

```text
VAR Periods := LIST(STRING, 2, ARRAY("1", "3"));
Before: REQUEST("", Periods.FIRST(), BAR_INDEX), #7081b6;
Parts := STRSPLIT(TOSTRING(1 + 2 * INT(C < O)) + ",1", ",");
Current: REQUEST("", Parts.FIRST(), BAR_INDEX), #008577;
Periods.SET(0, Parts.FIRST());
```

- 选择源可以是逐柱生成的文字，分隔符也可以变化。列表还可在请求后继续写入，或通过切片修改。读取时保留当时的内容，VAR 在盘中试算后会回退，收盘时才保留最终修改。
- 需要历史发现的读取按实际出现的组合登记。其他固定菜单仍可提前准备。列表容量和总上下文限制依然适用，盘中首次出现的组合不能临时新增订阅。

<a id="request-dynamic-pairs"></a>

### 主图示例八十四　按历史逐柱选择币种

在有日线现货行情的 BTC/USDT 一分钟图上试用。上涨时查询 BTC 换 USDT 的汇率，把收盘价换算成 BTC。平盘或下跌时查询反向汇率，价格保留 USDT。Converted 只在数值输出中显示。

```text
Codes := STRSPLIT(C > O ? "BTC,USDT" : "USDT,BTC", ",");
Rate1: request.currency_rate(Codes.FIRST(), Codes.LAST());
Converted: REQUEST("", "1", C, currency := Codes.FIRST()), NODRAW;
```

- 若当日开盘时已知 1 BTC 等于 250 USDT，上涨柱收盘价为 5，输出 250 和 0.02。下一根下跌柱收盘价为 10，输出 0.004 和 10。
- 动态字符串按调用方已确认历史登记。汇率函数同时记录来源和目的币种，REQUEST 和 REQUEST_LOWER 同时记录标的、周期及换算币种。嵌套和循环共用每处调用最多 16 个组合的限制。
- 每根目标柱或子柱使用自己开盘时已知的日汇率。汇率尚未发布时，换算结果缺失。盘中首次出现未登记的组合会提示上下文错误。

<a id="request-current-open"></a>

### 主图示例八十五　开盘价与已确认历史组合

放在普通一分钟图上。每根三分钟柱的第一根实际子柱一到，就能看到该三分钟柱的开盘价、相对上根收盘价的跳空、两根开盘价均线与开盘时间。

```text
[Px, Prev, First2, Stamp, Seq] := REQUEST("", "3", [O, C[1], MA(O, 2), TIME, BAR_INDEX], lookahead := barmerge.lookahead_on);
Open3: Px;
Gap3: Px - Prev, NODRAW;
Avg3: First2;
Time3: Stamp, NODRAW;
Index3: Seq, NODRAW;
Pulse: REQUEST("", "3", O, gaps := barmerge.gaps_on, lookahead := barmerge.lookahead_on), NODRAW;
```

- 如果两根三分钟柱分别开在 0.75 和 3.75，第一根收在 3，第二根开盘时 Gap3 为 0.75，Avg3 为 2.25。盘中价格变化不改写这两个结果。目标柱只在收盘时写入历史一次。
- Pulse 使用 gaps_on，只在每组三根的第一根显示。开头若缺第一根子柱，后续子柱不会冒充开盘。换汇按开盘时已知的日汇率锁定。
- 支持直接由图表子柱聚合的普通目标。开盘已知字段可以与已确认历史组合。条件和两个分支都要满足约束。MA(O, 2) 可以在开盘时求值，MA(C, 2) 需要等收盘。外部整柱行情和合成柱暂不支持本根开盘取值。

<a id="runtime-loop-local-history"></a>

### 主图示例八十六　循环中的局部历史

一分钟图和三分钟目标共用 PriorBand。循环依次计算收盘价上方 1%、2%、3% 的价格。下跌时跳过第三档。输出取上次收盘时最后算到的那一档。

```text
FN PriorBand(X) BEGIN
    Out1 := FLOAT(NA);
    RUNTIME FOR I := 1 TO 3 DO
        IF I = 3 AND X < O THEN CONTINUE; END;
        Level := X * (1 + I * 0.01);
        Out1 := Level[1];
    END;
    RETURN Out1;
END;
Prior1: PriorBand(C);
Prior3: REQUEST("", "3", PriorBand(C));
```

- 第一次收盘为 10 且收跌，下一根看到 10.2。若收涨或平盘，下一根看到 10.3。三分钟目标按自己的开收盘价作判断，只在确认时映射结果。
- 同一处 Level[1] 在一根柱中多次执行，读取同一份已提交历史。跳过整根时沿用上次值。下标可用动态整数。函数参数、文本和计数器也可保留历史。预算超限或盘中试算不写入收盘历史。
- 每根都要采样时，将计算放在外层。若每一档要独立的历史，使用按位置展开的有界循环。

<a id="runtime-rolling"></a>

### 主图示例八十七　每根柱只推进一次均线

在同一处调用两根均线。第一轮使用收盘价，第二轮使用最高价。下跌时跳过第二轮。ByClose 显示第一轮的结果，ByLast 显示最后执行的一轮。

```text
FN Smooth(X) := MA(X, 2);
First1 := FLOAT(NA);
Last1 := FLOAT(NA);
RUNTIME FOR [I, Price] IN ARRAY(C, H) DO
    IF I = 1 AND C < O THEN CONTINUE; END;
    Avg1 := Smooth(Price);
    IF I = 0 THEN First1 := Avg1; END;
    Last1 := Avg1;
END;
ByClose: First1;
ByLast: Last1;
```

- 首根上涨，收盘价 12、最高价 14。窗口只记下 14。下一根收跌至 8 时只执行第一轮，两条输出都为 11。第三根收涨至 10、最高价 14，两轮分别得到 9 和 11。
- 循环内同一处的窗口共用上次收盘状态。整根跳过、循环超限和盘中试算都不会推进窗口。条件取值、交叉和多参数平滑同样保存最后一次有效调用的输入。不同周期请求各自记录。
- 若每个位置需要独立窗口，仍使用按位置展开的有界 FOR。

<a id="runtime-loop-state"></a>

### 循环超限检查

使用 `INDICATOR("滚动统计", strict_loop_budget:=true)` 可以让公式在循环指令不够时报告运行错误。该选项属于 Locus，默认为关闭。每个计算时钟的一根柱共享 100 万条解释指令，多个循环会共同消耗额度。显式的 `LIMIT`、正常的 `BREAK` 和无效记录引用有各自的语义。

```text
INDICATOR("滚动统计", strict_loop_budget:=true);
S := 0.0;
RUNTIME FOR I := 0 TO MIN(BAR_INDEX, 50) DO
    S += C[I];
END;
Y: S;
```

只有实际执行的循环会检查额度。失败仍撤销该段集合改动。开启检查后，错误包含出错循环的源码位置和所在周期的柱索引、时间。临时试算失败不会写入已确认状态。目标周期失败随相应的目标值发布，使用同一目标时钟的计算共用该时钟的额度。选股和单标的回测看到错误时会停止。未开启时，超限段的结果仍返回缺值。

### 主图示例八十八　逐轮计数与盘中回滚

每根柱最多循环三次。收跌时跳过第三轮。ByBar 统计到本根为止各柱收盘时执行的总轮数。ByTick 还会累计盘中正式接收的更新。Hit 在第一次执行到第二轮时记下 2。

```text
Closes := 0;
Ticks := 0;
FirstMatch := 0;
RUNTIME FOR I := 1 TO 3 DO
    IF I = 3 AND C < O THEN CONTINUE; END;
    VAR N := INT(0);
    VARIP LiveN := INT(0);
    N += 1;
    LiveN += 1;
    Closes := N;
    Ticks := LiveN;
    ONCE I >= 2 DO FirstMatch := I; END;
END;
ByBar: Closes;
ByTick: Ticks;
Hit: FirstMatch, NODRAW;
```

- 只用历史柱时，第一根下跌，两项计数都是 2。第二根上涨，两项都变为 5，Hit 回到 0。
- 若第一根盘中先收到一次下跌、一次上涨，再收跌，ByBar 为 2，ByTick 为 7。单纯预览不增加计数。重载历史后无法仅凭收盘数据复原逐笔计数。
- 同一处变量在所有轮次间共享。函数内声明按调用位置隔离，动态初值取首次实际执行时的值。ONCE 在首次收盘命中后停用。循环超预算会撤销该段的更新。

<a id="runtime-persistent-storage"></a>

### 主图示例八十九　循环中的持久集合与记录

循环每根柱依次放入开盘价和收盘价。Samples 只创建一次。指定 4 是为了只看最近四个样本，需要自动扩容时可省略上限。

```text
Size1 := 0;
Mean1 := FLOAT(NA);
RUNTIME FOR Price IN ARRAY(O, C) DO
    VAR Samples := LIST(FLOAT, 4);
    Samples.PUSH(Price);
    Size1 := Samples.SIZE();
    Mean1 := Samples.AVG();
END;
Window: Mean1;
Used: Size1, NODRAW;
```

- 第一根开盘 10、收盘 12，均值为 11，样本数为 2。下一根从 10 收至 8，均值变成 10，样本数达到 4。第三根从 10 收至 16，最早两项被移出，均值变为 11。
- RUNTIME 内可直接声明 VAR 或 VARIP 列表、映射、矩阵和记录。首次实际执行时初始化，后续迭代共享内容。普通变量按收盘回滚，逐笔状态按既有 VARIP 类型和字段规则保留。循环失败会撤销该段对集合的修改。
- 每轮都要新建独立集合，或把持久集合变量切换到另一份存储时，暂用有界展开。

<a id="long-history"></a>

### 主图示例九十　按需分配长历史

把上一次阳线的收盘价与 3,000 根前的收盘价放在同一张图里。第三条线从首根收盘开始，满 5,000 根后随历史向前滚动。

```text
Look := INPUT(3000, 1, 10000, 1);
MAX_BARS_BACK(CLOSE, 6000);
Ago := BARSLAST(C > O);
Anchor: C[Ago];
Prior: C[Look];
Start: C[MIN(BAR_INDEX, 5000)];
```

- 固定下标、参数和能推算最大值的表达式可直接回看 0 至 10,000 根。给大于 2,000 的 INPUT 明写参数上限。只有历史读取需要缓冲，MA 等滚动窗口保留原上限。
- 对无法推算上界的下标，先写 MAX_BARS_BACK(CLOSE, 6000) 再读 C[Ago]。如需统一设置，公式开头可写 MAX_BARS_BACK(6000)。按变量的设置优先。深度须为 1 到 10,000 的常量整数。
- 若连续超过 6,000 根没有阳线，示例会报告越界。需要继续计算时可写 `Anchor: Ago<=6000 ? C[Ago] : NA;`。历史尚未形成时仍返回缺值。未声明且无法推算的标量与稳定引用沿用 2,000 根和越界缺值规则。记录和临时集合还要满足引用与存储预算。

<a id="wide-functions"></a>

### 主图示例九十一　把十二个周期传给同一个函数

同一函数接收价格和十二个周期。把第十二条均线的周期从 60 改为 65，其余保留默认值。星号丢弃第三个返回值，只画两条线。

```text
FN Ribbon(X, A1=3, A2=5, A3=8, A4=10, A5=12, A6=15,
          B1=30, B2=35, B3=40, B4=45, B5=50, B6=60) BEGIN
    Fast := (MA(X,A1)+MA(X,A2)+MA(X,A3)+MA(X,A4)+MA(X,A5)+MA(X,A6))/6;
    Slow := (MA(X,B1)+MA(X,B2)+MA(X,B3)+MA(X,B4)+MA(X,B5)+MA(X,B6))/6;
    RETURN [Fast, Slow, Fast-Slow];
END;
[F1, S1, *] := Ribbon(C, B6:=65);
ShortLine: F1;
LongLine: S1;
```

FN 和 METHOD 最多可用 128 个参数，方法的接收者占一个。局部元组最多 128 项。图表普通输出仍为 64 列。所有 REQUEST 共用 64 个请求结果位置，丢弃位也占用。跨周期只需要少量结果时，在目标函数内选好再返回。

<a id="drawing-procedure"></a>

### 主图示例九十二　让绘图函数只更新水平线

用一条水平线标记最近一根阳线的收盘价。方法负责画线，外层函数决定何时调用。两者都以 `RETURN;` 结束，不需要返回占位数字。

```text
METHOD LINES.Pin(G, FLOAT Price) BEGIN
    PUTLINE(G, TRUE, 1, BAR_TIME[1], Price, BAR_TIME, Price);
    RETURN;
END;
FN Update(LINES G, BOOL Signal) BEGIN
    IF Signal THEN
        CALL G.Pin(C);
    END;
    RETURN;
END;
Guide := LINES(1, #0d9488, 2);
CALL Update(Guide, BAR_INDEX>0 ANDTHEN C>O);
Level1: GETOBJ(Guide, 1, Y2), NODRAW;
```

- 从第二根开始，收盘价大于开盘价时重设 1 号线，否则沿用上次确认的位置。盘中出现的线在收盘条件失效时会撤回。Level1 是供预警读取的隐藏数值列。
- 顶层、函数、条件和循环内可以用 CALL 调用无返回值的 FN 或 METHOD。不能当数值、元组或 FOLD 回调使用。顶层直接写普通数值函数仍保留原来的输出行为。运行时循环也能[重复绘图](#runtime-drawing-levels)。

<a id="typed-declarations"></a>

### 主图示例九十三　用带类型的变量记录上一次阳线

Ago 在第一根阳线前是缺值，阳线当根为零，之后每根加一。即使用 NA 初始化，编译器也知道它是整数，可以直接作为历史下标。超过 5,000 根时隐藏锚价。

```text
CONST INT Limit1 := 5000;
VAR INT Ago := NA;
SERIES BOOL UpBar := C > O;
IF UpBar THEN
    Ago := 0;
ELSEIF VALID(Ago) THEN
    Ago += 1;
END;
FLOAT Base1 := Ago<=Limit1 ? C[MIN(Ago,Limit1)] : NA;
Anchor: Base1;
Distance: Ago, NODRAW;
```

- 支持 INT、FLOAT、BOOL、STRING 和 COLOR。普通声明前可加 CONST、SIMPLE 或 SERIES。CONST 仅接受编译期常量且禁止再次赋值。SIMPLE 可接收参数和稳定值。SERIES 保留逐根类型。
- VAR 和 VARIP 后可明确写类型。整数可以赋给浮点变量，反过来要显式用 INT 转换。布尔变量不能用 NA 初始化。
- 分支内重新写类型声明会创建同名局部变量。要更新外层值，只写变量名和赋值。后续赋值、复合赋值和元组赋值都会检查类型。旧的无类型写法保留原有行为。

<a id="runtime-drawing-levels"></a>

### 主图示例九十四　用运行时循环画多条水平线

最新一根 K 线的收盘价是中线，间距取本根振幅的四分之一。复制到普通自编公式编辑器，选择主图。中线为金色，另外四条为绿色。振幅为零时五条线会重合。

```text
Levels := LINES(5, #0d9488, 2, IDS:=AUTO, XLOC:=BAR_INDEX);
IF barstate.islast THEN
    CLEAROBJ(Levels, TRUE);
    RUNTIME FOR I:=1 TO 5 DO
        Price1 := C + (I-3)*(H-L)/4;
        Ref1 := NEWLINE(Levels, BAR_INDEX, Price1, BAR_INDEX+1, Price1);
        IF I=3 THEN
            SETOBJ(Levels, TRUE, Ref1, COLOR:=#ca8a04, WIDTH:=3);
        END;
    END;
END;
Middle: GETOBJ(Levels, OBJKEY(Levels,2), Y2), NODRAW;
```

- 在循环外声明对象池。循环每次调用 NEWLINE 都得到独立编号，同一轮就能改颜色、线宽或读回价格。循环还可调用绘图函数。这里的 CLEAROBJ 先清空上次的五档，再按当前价格重画。
- 每个含绘图的最外层 RUNTIME 循环只增加一列事件。上例循环体占两处绘图指令，运行时实际创建五次、修改一次。同一根 K 线内，所有此类循环合计最多执行 10,000 次有效绘图操作，事件最多 800,000 字节，长折线快照另计 800,000 字节。超过绘图预算会报运行时错误。历史每个稀疏列仍有 8 MiB 限制。
- 跳过的分支和被拒绝的修改不会改变对象。循环失败会撤销这段循环的绘图。只需要最新状态的图形可用 barstate.islast 限制绘制时机。

<a id="drawing-owner-sets"></a>

### 主图示例九十五　按条件切换不同组的线

两组线各保留一个起点。收盘价大于或等于开盘价时，红线的终点移到当前价，否则更新绿线。把公式放到主图，观察同一根 K 线盘中涨跌方向变化时两条线的位置。

```text
Upper := LINES(2, #ef4444, 2, IDS:=AUTO, XLOC:=BAR_INDEX);
Lower := LINES(2, #0d9488, 2, IDS:=AUTO, XLOC:=BAR_INDEX);
VAR TopRef := NEWLINE(Upper, BAR_INDEX, H, BAR_INDEX+1, H);
VAR LowRef := NEWLINE(Lower, BAR_INDEX, L, BAR_INDEX+1, L);
FN MoveEnd(LINE_ID R, FLOAT Price1) BEGIN
    SETOBJ(R, TRUE, X2:=BAR_INDEX+1, Y2:=Price1);
    RETURN GETOBJ(R, Y2);
END;
Selected := C>=O ? TopRef : LowRef;
Endpoint: MoveEnd(Selected, C), NODRAW;
TopValue: GETOBJ(TopRef, Y2), NODRAW;
LowValue: GETOBJ(LowRef, Y2), NODRAW;
```

- 选择不同组里的同类自动引用后，可以直接写 `GETOBJ(R, Y2)`、`LINEPRICE(R, BAR_INDEX)`、`SETOBJ(R, TRUE, Y2:=C)`、`DELOBJ(R, 条件)`。复制 `COPY(R)` 会在原组创建独立副本。表格可写 `TABLECELL(R, TRUE, 0, 0, "文字")`。
- 先声明对象池，再用 `LINE_ID`、`BOX_ID`、`LABEL_ID`、`POLYLINE_ID`、`LINEFILL_ID`、`TABLE_ID` 指代已声明的同类自动对象。可用 `VAR R:=LINE_ID(NA);` 暂存引用，或用 `LIST(LINE_ID,10)` 在同一个列表里保存多组线。
- 用组名当类型仍限定原组。手动编号必须指定集合。对象删除或被淘汰后，旧引用不会指向新对象，用 `OBJEXISTS(R)` 检查。引用不能存入 VARIP。新建关联填充时，边界仍需和声明的两组线对应。

<a id="all-live-drawings"></a>

### 主图示例九十六　跨组保留最近三条线

每根 K 线收盘后，按涨跌在两组中选一组画水平线。第四条出现时，删掉两组中最早创建且仍存在的一条。下根 K 线盘中更新时，只延长已有线。预警可读取存活数量、最早和最新两条线的价格。

```text
Up := LINES(3, #0d9488, 2, IDS:=AUTO, XLOC:=BAR_INDEX);
Down := LINES(3, #ef4444, 2, IDS:=AUTO, XLOC:=BAR_INDEX);
AllLines := OBJALL(LINE_ID);
IF barstate.isconfirmed THEN
    IF C>=O THEN
        NEWLINE(Up, BAR_INDEX, C, BAR_INDEX+1, C);
    ELSE
        NEWLINE(Down, BAR_INDEX, C, BAR_INDEX+1, C);
    END;
    IF AllLines.SIZE()>3 THEN
        DELOBJ(AllLines.FIRST(), TRUE);
    END;
END;
RUNTIME FOR R IN AllLines DO
    SETOBJ(R, TRUE, X2:=BAR_INDEX+1);
END;
Active: LEN(AllLines), NODRAW;
Oldest: GETOBJ(AllLines.FIRST(), Y2), NODRAW;
Newest: GETOBJ(AllLines.LAST(), Y2), NODRAW;
```

先声明所有自动编号的组。用 `OBJALL(LINE_ID)` 读取已声明的全部自动线，用 `OBJALL(Up)` 只读其中一组。框、标签、表格、折线和线间填充分别换成 `BOX_ID`、`LABEL_ID`、`TABLE_ID`、`POLYLINE_ID` 和 `LINEFILL_ID`。手动编号仍用 `OBJCOUNT`、`OBJKEY`。各组容量独立，上例用 `DELOBJ` 控制跨组总数。

列表从旧到新排列，创建、复制、替换、删除和淘汰会同步更新已有别名。删除边界线时，关联填充一并消失。列表只读，可以修改其中的对象。遍历时如需删除对象，先用 `COPY(AllLines)` 固定遍历范围。副本只复制引用，原对象删除后引用随之失效，可用 `OBJEXISTS` 判断。绘图列表留在主图上下文，不能传入 `REQUEST`。

<a id="dynamic-linefill"></a>

### 主图示例九十七　根据涨跌切换填色边界

上行时在开盘价与最高价之间填绿色，下行时切换为开盘价与最低价之间的红色。每根柱只创建选中的边界线和一条开盘线，保留最近 20 根柱的填充。

```text
Upper := LINES(20, #0d9488, IDS:=AUTO, XLOC:=BAR_INDEX);
Lower := LINES(20, #ef4444, IDS:=AUTO, XLOC:=BAR_INDEX);
Base := LINES(20, #64748b, IDS:=AUTO, XLOC:=BAR_INDEX);
Zone := LINEFILLS(20, LINE_ID, Base, #0d948833);
Mid := NEWLINE(Base, BAR_INDEX, O, BAR_INDEX+1, O);
Edge := C>=O ? NEWLINE(Upper, BAR_INDEX, H, BAR_INDEX+1, H)
             : NEWLINE(Lower, BAR_INDEX, L, BAR_INDEX+1, L);
Shade := NEWFILL(Zone, Edge, Mid, C>=O?#0d948833:#ef444433);
Boundary: GETOBJ(GETOBJ(Shade, LINE1), Y2), NODRAW;
Origin: GETOBJ(GETOBJ(Shade, LINE2), Y2), NODRAW;
Active: LEN(OBJALL(Zone)), NODRAW;
```

`LINEFILLS(20, LINE_ID, Base, #0d948833)` 允许第一条边界从此前声明的任意自动线组中选择，第二条限于 `Base` 组。两条边界都可变时用 `LINEFILLS(20, LINE_ID, #0d948833)`。同一对线只保留一个填充，反向重建也会换成新的编号。`LINE1` 和 `LINE2` 按最近一次创建时的传参顺序取值。删除任一边界，填充也被删除。

各填充组可用的线对不能重叠。需要多种颜色时，在 `NEWFILL` 的第四个参数传色。两条边界要画在同一面板，跨主图和副图的边界之间不会填色。

<a id="large-table-heatmap"></a>

### 主图示例九十八　320 根 K 线涨跌热图

表头占一行，下面 20 列、16 行，每格代表一根 K 线。左上最早，右下最新。绿色表示收盘不低于开盘，红色表示收盘低于开盘，灰色表示历史不足。悬停可看距当前的根数和收盘价。最新一格随盘中报价变化。

```text
Board := TABLES(1, TOP_RIGHT, 20, 17, #111827ee, #e2e8f0, #334155, 1, #111827, 1);
VAR Panel := NEWTABLE(Board);
TABLECELL(Panel, barstate.isfirst, 0, 0, "320 bars", TEXT_FORMATTING:="bold");
MERGECELLS(Panel, barstate.isfirst, 0, 0, 19, 0);
IF barstate.islast THEN
    RUNTIME FOR I:=0 TO 319 DO
        Lag := 319-I;
        Price1 := C[Lag];
        Paint := ISNULL(Price1) ? #334155 : (Price1>=O[Lag] ? #0d9488 : #ef4444);
        Tip := ISNULL(Price1) ? "" : TOSTRING(Lag) + " / " + TOSTRING(Price1, "0.00");
        TABLECELL(Panel, TRUE, INT(I%20), 1+INT(I/20), "",
            BGCOLOR:=Paint, WIDTH:=1.5, HEIGHT:=1.4, TOOLTIP:=Tip);
    END;
END;
LastPrice: C, NODRAW;
```

用 `VAR` 保留表格，在首根合并表头，在末根执行循环。表头宽度跟随下面 20 列。单元格的 `WIDTH` 和 `HEIGHT` 表示目标面板的百分比，允许小数，设为 0 时自动量取文字。合并区从左上格读取内容和提示。

单条公式最多预留 9 张表，合计 100,000 格。每组按表数上限 × 最大列数 × 最大行数计算。这个示例占 340 格。单元格内容按实际写入分配。整张大表可分次更新，运行时循环仍受每根柱 10,000 次有效绘图操作和 800,000 字节限制。

<a id="table-fonts-swatches"></a>

### 主图示例九十九　价格、涨跌幅和动态色块

左侧色块和右下的涨跌幅共用动态颜色。右上用等宽粗斜体显示收盘价，涨跌幅绝对值达到 2% 时放大下方文字。这里的涨跌幅以本根 K 线的开盘价计算。

```text
Board := TABLES(1, TOP_RIGHT, 2, 2, #111827eb, #e2e8f0);
VAR Panel := NEWTABLE(Board, POSITION:=TOP_RIGHT);
Delta := O=0 ? 0 : 100*(C-O)/O;
Ink := GRADIENT(Delta, -3, 3, #ef4444, #14b8a6);
IF barstate.islast THEN
    TABLECELL(Panel, TRUE, 0, 0, BGCOLOR:=Ink, WIDTH:=1);
    TABLECELL(Panel, TRUE, 1, 0, TOSTRING(C,"0.00"), TEXT_POINTS:=15,
        TEXT_FONT_FAMILY:=MONOSPACE, TEXT_HALIGN:=RIGHT, TEXT_FORMATTING:=BOLD+ITALIC);
    TABLECELL(Panel, TRUE, 0, 1, BGCOLOR:=Ink);
    TABLECELL(Panel, TRUE, 1, 1, TOSTRING(Delta,"0.00")+"%",
        TEXT_SIZE:=ABS(Delta)>=2 ? "large" : "small", TEXT_COLOR:=Ink, TEXT_HALIGN:=RIGHT);
END;
MovePct: Delta, NODRAW;
```

`TABLECELL` 可以省略文字，适合画色块。用 `TEXT_POINTS:=15` 指定 15 磅，用 `TEXT_SIZE:=15` 保留旧公式的 15 像素。一次调用只写其中一个。两种写法都接受预设名和动态字符串。`TINY`、`SMALL`、`NORMAL`、`LARGE`、`HUGE` 分别代表 8、10、14、20、36 磅。`AUTO` 或 0 会从 14 磅起按格子缩小。省略字号时沿用 12 像素默认值。

`SETCELL` 可以只改某项属性。字体与对齐可以直接写 `MONOSPACE`、`RIGHT` 等名字，动态选择时用字符串。用 `BOLD+ITALIC` 同时设置粗斜体。表格和线间填充都可以使用 `RGB`、`COLORNEW` 和 `GRADIENT` 逐根计算颜色。

<a id="shifted-paint"></a>

### 主图示例一百　移动阳线和背景，预警留在原柱

将下例作为主图公式插入。阳线及背景默认右移一根，只取最近 20 根作为来源。把 Shift 设成 −2，可观察到信号出现后，前两根位置被着色。回放时按当时已有的 K 线计算，不提前给出信号。

```text
Shift:=INPUT(1,-8,8,1,"Shift");
Tail:=INPUT(20,1,200,1,"Bars");
Enabled:=INPUT(1,0,1,1,"Show candles");
AllowEdit:=INPUT(1,0,1,1,"Edit background");
UpBar:=C>O;
Ink:=IF(UpBar,RGB(20,184,166),NA);
BARCOLOR(Ink,TITLE:="Up candle",OFFSET:=Shift,SHOW_LAST:=Tail,DISPLAY:=Enabled=1);
BGCOLOR(UpBar,#14b8a624,TITLE:="Up zone",OFFSET:=Shift,SHOW_LAST:=Tail,
    EDITABLE:=AllowEdit=1,FORCE_OVERLAY:=TRUE);
UpSignal:UpBar,NODRAW;
```

- `BARCOLOR(颜色)` 与 `BGCOLOR(COLOR:=颜色)` 按原透明度绘制。颜色为 `NA` 时让下层显示，信号为 0，有颜色时为 1。旧的双参数形式仍输出条件值，背景的三位和六位十六进制字面量仍默认按 10% 不透明度显示。
- `OFFSET` 可用固定整数、参数或 `timeframe.multiplier` 等当前图表属性。正数右移，负数左移。`SHOW_LAST` 是正整数，先选取回放范围末尾的柱，再移动图形。设置预警时可选 `UpSignal`，它始终跟随原始信号。
- `TITLE` 设置固定标题。`DISPLAY` 接受 `"ALL"`、`"NONE"` 或布尔开关。`EDITABLE` 接受布尔开关，锁定时忽略已存样式。开关可以依赖输入，不能逐根变化。样式页可切换显示与修改固定色，动态颜色由公式决定。
- K 线着色总在主图。背景默认留在公式所在窗格，副图公式可以用常量 `FORCE_OVERLAY:=TRUE` 把背景画到主图。

<a id="plot-input-options"></a>

### 主图示例一百零一　给同一个指标切换形状、读数和编辑权限

同一份源码可同时加载多次。主图试用时建议将涨跌幅绑定独立纵轴，或直接作为副图使用。

```text
Look:=INPUT(0,0,2,1,"0 Line  1 Columns  2 Circles");
ViewMode:=INPUT(0,0,2,1,"0 All  1 Values  2 Off");
Unlock:=INPUT(1,0,1,1,"Edit styles");
Weight:=INPUT(2,1,6,1,"Width");
ShapeName:=Look=0 ? "LINE" : (Look=1 ? "COLUMNS" : "CIRCLES");
Dest:=ViewMode=0 ? "ALL-DATA_WINDOW" : (ViewMode=1 ? "STATUS_LINE+DATA_WINDOW" : "NONE");
ChangePct:=100*(C/O-1);
PLOT(ChangePct,TITLE:="Change",COLOR:=#0d9488,STYLE:=ShapeName,LINEWIDTH:=Weight,
    LINESTYLE:=IF(Look=0,"DASHED","SOLID"),DISPLAY:=Dest,EDITABLE:=Unlock=1,
    FORMAT:=Look=1 ? "PRICE" : "PERCENT",PRECISION:=2);
Base:=HLINE(0,TITLE:="Zero",LINESTYLE:=Look=0 ? "DOTTED" : "SOLID",
    EDITABLE:=Unlock=1,DISPLAY:=ViewMode=0);
```

- Look 为 0 时画虚线，按百分比显示。1 改用柱状图和价格格式，2 改用圆点。Weight 调整宽度。水平零线随选择切换点线和实线。
- ViewMode 设为 0 时在图上绘制，价格轴和图例同步显示数值。设为 1 时只保留图例数值和悬停提示，设为 2 时全部隐藏。隐藏不影响预警或填充边界。
- `DISPLAY` 支持从左向右用 `+` 或 `|` 合并、用 `-` 去掉显示位置，也接受布尔开关。`EDITABLE` 关闭时，设置页不显示该输出的样式项，绘图采用公式指定的颜色和宽度。重新解锁可恢复实例已保存的修改。
- 这些样式可依赖输入，不能逐根变化。标题和强制主图叠加仍取常量。按 K 线变色请用 `COLOR`。

### 什么时候需要写容量

- **只关心数据内容**　用 `LIST(FLOAT)`、`LIST(锚点)` 或 `MAP(INT, FLOAT)`。标量列表默认最多 100,000 项，普通记录列表默认最多 10,000 个引用。映射按值类型采用同样的默认上限，键和值一起扩容。大列表和记录池随写入扩容。
- **算法要求固定窗口**　用 `LIST(FLOAT, N)`。`PUSH` 到达上限后滚动淘汰最早一项。示例三用 `N` 表达窗口长度。需要保存更多记录引用时也可以显式指定列表长度。
- **限制某类对象数量**　可给 `TYPE` 加 `CAPACITY(n)`。普通记录在运行时循环中也可省略，编译器先安排持久引用和历史，再为循环构造分配剩余额度。自引用类型省略时默认 32 行。显式池耗尽会返回缺失引用，可以用 `VALID` 检查。

悬停在编辑器的“Rust 编译通过”上可查看优化前指令数和集合容量规划。规划值是编译时按声明上限计算的空间，实际占用还取决于写入量、历史快照和试算缓冲区。

## 语言能表达什么

| 用途 | 可用写法和注意事项 |
| --- | --- |
| 行情和历史 | `O / H / L / C / V` 读取开、高、低、收、量。`BAR_INDEX` 从 0 开始，`BAR_TIME` 以毫秒表示。`C[1]` 取前收，`C[I]` 可用动态整数偏移 |
| 缺值与事件 | `NA` 表示缺值，`ISNAN` 判断，`NZ` 替换，`FIXNAN` 延用最近有效值。`VALUEWHEN` 读取某次条件成立时的值 |
| 参数和类型 | `INT`、`FLOAT`、`BOOL`、`STRING`、`COLOR` 和 `ENUM`。`INPUT` 支持数值范围、步长和枚举下拉选择 |
| 指标和统计 | `MA`、`EMA`、`RMA`、`SMA`、`RSI`、`ATR`、`HHV`、`LLV`、`LINREG` 等。标准差要区分样本 `STD` 和总体 `STDP` |
| 条件和信号 | `CROSS`、`CROSSDOWN`、`COUNT`、`EVERY`、`EXIST`、`BARSLAST`。分支可用 `IF / ELSEIF / ELSE`、`SWITCH` 和 `? :`。短路求值用 `ANDTHEN` 或 `ORELSE` |
| 函数与方法 | `FN`、`METHOD` 支持类型声明、默认参数、具名传参和重载。多返回值可解构，用 `_` 跳过不需要的值 |
| 自定义结构和集合 | `TYPE` 定义带字段的记录。记录赋值可共享引用。`ARRAY` 用于定长数据，`LIST` 用于增删和排序，`MAP` 用于按键查找，`MATRIX` 用于二维运算 |
| 递推和聚合 | `SCAN` 用上次提交的结果递推。`FOLD` 在每根 K 线上从初值重新归并 |

**同为均线，参数和初值会影响结果。** `SMA(C, 20)` 与 `MA(C, 20)` 都取简单平均，增加第三个参数的 `SMA(C, 20, 1)` 则按通达信方式递推。`EMA` 用首个有效样本启动，若要与图表内置 EMA 的初值一致，可用 `EMA_SMA`，它等到有足够样本后才用均值启动。

### 循环怎么选

- **固定次数或有明确上限**　用 `FOR` 或 `WHILE … LIMIT`。编译器展开循环，适合少量重复绘图，或让每次迭代拥有独立的函数状态。展开后的操作也占编译额度。
- **多次迭代需要更新同一个窗口**　用 `SHARED FOR` 或 `SHARED WHILE`。同一调用位置的持久状态和滚动窗口会在迭代间共享。详见[共享窗口](CUSTOM_FORMULA_AI_GUIDE.md#shared-rolling-windows)。
- **搜索、遍历长列表或动态决定结束位置**　用 `RUNTIME FOR` 或 `RUNTIME WHILE`。循环体只编译一次，支持嵌套、`BREAK`、`CONTINUE`、修改已有集合以及在预留容量内创建记录。[循环局部历史](#runtime-loop-local-history)可保留最后一次有效迭代。[滚动窗口](#runtime-rolling)每处调用在收盘只写一次。[标量状态](#runtime-loop-state)支持 VAR、VARIP 与 ONCE。循环内可[直接声明持久集合](#runtime-persistent-storage)。支持[循环内多次绘图](#runtime-drawing-levels)。每轮创建独立临时集合仍需有界展开。详见[运行时循环](CUSTOM_FORMULA_AI_GUIDE.md#runtime-loops)。

### 为什么盘中、收盘和回放可能不同

历史按 K 线顺序计算。实时行情中，同一根 K 线可能被多次更新。普通 `VAR` 在每次盘中试算前恢复到上次收盘的状态，收盘时再提交一次。因此示例二不会因一根阳线收到十次报价就累计十次。

需要记住本根内前一次实时更新时，可用 `VARIP`，按需在 `barstate.isnew` 时重置。`barstate.islast` 表示当前处在数据末端，盘中也能成立。只在收盘触发的条件要另加 `barstate.isconfirmed`。历史 OHLCV 无法还原盘中更新的顺序和次数，依赖这些信息的结果在重新加载或回放时可能不同。详见[逐次更新与状态标志](CUSTOM_FORMULA_AI_GUIDE.md#intrabar-state-and-bar-flags)。

## 图表能画什么

| 目标 | 主要写法 | 常见用途 |
| --- | --- | --- |
| 价格线、柱形和水平线 | `:`、`PLOT`、`HIST`、`HLINE`，配合 `COLORIF`、`COLORBY` 和线宽 | 趋势线、动量柱、超买超卖阈值 |
| 区间和 K 线着色 | `FILL`、`BGCOLOR`、`BARCOLOR`、`PLOTCANDLE`、`PLOTBAR` | 通道、渐变填充、行情阶段、自定义 K 线 |
| 事件标注 | `DRAWICON`、`DRAWTEXT`、`PLOTSHAPE`、`PLOTCHAR`、`PLOTARROW` | 突破、转折、背离 |
| 可更新的图形 | `LINES`、`BOXES`、`LABELS` 和线间填充 | 按柱序号或时间定位，移动端点、改色、更新文字和提示、删除失效区间 |
| 多点路径 | `POLYLINES`、`NEWPOLYLINE` | 波段连线、闭合区域。修改顶点时重建路径，可在对象池满后淘汰最旧路径 |
| 固定位置的面板 | [表格与动态单元格](CUSTOM_FORMULA_AI_GUIDE.md#market-overview-table) | 展示最后一根的数值、状态文字和颜色 |

逐根都有的值适合直接输出序列。需要以后移动或删除的图形，适合保留对象编号。只展示最新窗口时，可像示例三一样在 `barstate.islast` 分支中绘制，避免每根历史 K 线都创建新对象。

## 从 Pine 迁移时先检查什么

编辑器里的 **AI 转 TV 公式** 复制或下载中英文精简版和可选提示词。[完整迁移指南](CUSTOM_FORMULA_AI_GUIDE.md)另含函数映射、示例和验证说明。Locus 目前不能直接执行 Pine 源码，也还无法保证所有指标翻译后都等价。可先按下表判断一段脚本需要改动的地方。

v5、v6 按原版本先写 `MODE PINE_V5;` 或 `MODE PINE_V6;`，紧跟一条 `INDICATOR`。只用 `COMPARISONS PINE_V6;` 仍沿用旧模式的均线和求值规则，放在指标声明前还会让编译器把声明当成普通函数。以下是收盘价依次为 18、6、16 时的本地引擎对照。

| 模式 | `ta.ema(C,3)` 前三根 | `C>10 AND MA(C,2)>15` 第三根 |
| --- | --- | --- |
| 旧模式或只改比较规则 | 18、12、14 | 假 |
| MODE PINE_V5 | NA、NA、13.3333… | 假 |
| MODE PINE_V6 | NA、NA、13.3333… | 真，第二根跳过右侧，均值取 18 和 16 |

需要每根都更新的窗口应先求值再判断条件。对照使用相同标的、复权、时段、历史起点、参数和输入序列。依次检查首个有效值、缺值、逐柱数值、信号时点、盘中回滚、收盘确认、图形位置与消息。只有编译结果时应注明数值和显示未验证。

| 原脚本的依赖 | 在 Locus 中怎么处理 |
| --- | --- |
| 内置函数和条件求值 | 核对参数、缺值、初始化及窗口。`ta.barssince` 对应 `BARSLAST`，Locus 的 `BARSSINCE` 计算距**首次**成立的根数。v6 的 AND / OR 短路，v5 两侧都计算。旧模式显式短路用 `ANDTHEN / ORELSE` |
| [直接支持的 25 个 ta 函数](CUSTOM_FORMULA_AI_GUIDE.md#supported-ta-signatures) | 优先保留原名。`ta.tr` 需要前收，`ta.tr(true)` 可从首根起算。`ta.cross` 双向，`CROSS` 只判上穿。`ta.linreg` 接受绝对值至多 2000 的可折叠整数偏移。`ta.pivothigh` 和 `ta.pivotlow` 等右侧确认 |
| 跨周期参数 | `request.security` 第四项是 gaps，三参数 `REQUEST` 等确认，前者盘中可能重绘。`request.security_lower_tf` 第四项是 ignore_invalid_symbol，第六项是 ignore_invalid_timeframe。`REQUEST_LOWER` 的顺序不同。优先用具名参数。dynamic_requests 在 v6 默认开、v5 默认关。非空声明周期不能带绘图对象，投影和请求共用 64 个结果位 |
| `request.security`、低周期数组 | [示例四](#request)和[示例五](#request-symbol)支持同标的和跨标的已确认标量表达式，也可[一次取多个值](#request-tuple)。[示例七](#request-live)演示本标的盘中值。[示例八](#request-lower)收集低周期数组。[示例九](#request-nested)演示固定嵌套请求。可用[下拉选项](#request-inputs)或[逐柱选择](#request-dynamic)切换目标。[示例二十三](#request-peer-live)可读取外部盘中更新。尚未覆盖无限定的动态目标和全部行情来源。单标的回测草稿可另外绑定外部图表字段，取样方式见下文 |
| 画线与填充 | `PLOT(C,COLOR:=#26a69a);` 是顶层语句。填充所需的边界可用命名输出，如 `upper:H,STYLE("LINEBR"),LINEWIDTH(2),#26a69a;`。在分支中算值，顶层用 `NA` 控制显隐。见[通道示例](CUSTOM_FORMULA_AI_GUIDE.md#channel-example-and-submission-checks) |
| `alert`、`alertcondition` | 顶层 `ALERTCONDITION` 保留标题和消息，已生成可供启用的交易计划引用的隐藏 0/1 输出。其他信号按需使用 `NODRAW`。`ALERT` 保留动态图表消息和频率，历史、试算和回放不通知 |
| 自定义库或外部计算 | 回测草稿可以安装、启用本地版本化定义库和受限 Wasm 数值算子。纯 `FN` 库可展开为源码，解除外部依赖后再作为普通公式保存。库命名空间和导入语义仍有限制 |
| `strategy.*` | 回测入口可选择两列不同的买入和卖出信号，有限且非零时触发。当前支持现金做多模拟、组合和参数研究，完整策略下单语言仍待实现 |
| 交互和调试 | 数值参数、枚举下拉和行列报错已可用。依赖图上取点、参数动态启用、完整调试工具的脚本仍需调整 |

**跨图表取样示例**　在同一标签页打开 1 分钟主图和 3 分钟外部图表。在主图的 **策略回测 → 单标的 → 添加序列** 中，把外部收盘价绑定为 `bench`。假设零延迟、有效期 1 分钟，12:03 确认的外部收盘价在 12:02 还不可见，12:03 和 12:04 可读，12:05 过期后返回 `NA`。

因此 `MA(SERIES("bench"), 20)` 的窗口随主图前进，同一个外部值可能被采样多次。若原算法要求在外部图表上先算完 20 根均线，这个写法会改变结果。普通指标和预警不会继承草稿的外部绑定。选股也只处理当前勾选的分屏。操作细节见[跨图表输入、扩展与回测](formula-backtest.md)。

### 从 Pine v4 迁移

Locus 没有 `MODE PINE_V4`。可以先用 [v5 通道示例](CUSTOM_FORMULA_AI_GUIDE.md#channel-example-and-submission-checks)的声明和绘图写法，再逐项还原 v4 行为。迁移时要核对两个分支是否都要推进历史窗口，尤其是均线和跨周期请求。

| v4 写法 | 处理方法 |
| --- | --- |
| `study` | 替换成 `INDICATOR`。逐个确认标题、窗格、精度、历史深度和对象上限。命名参数用 `:=`。 |
| `iff(test, a, b)` | 保留 `IFF` 或提前计算两侧。收盘序列 8、−4、6，条件 `C>0`，真分支 `MA(C,2)`，假分支 0。末柱 `IFF` 为 1，三元式为 7。见 formula_modes。 |
| `ema`、`rma`、`stdev`、`cross` | 按源版本核对命名空间、参数、预热、缺值位置、方差分母和穿越时的等号。保留旧 Locus 函数的数值约定。 |
| `security`、`resolution`、`lookahead` | 先确认周期和首次可知时刻，再绑定目标时钟和映射选项。显式指定缺口处理。检查历史偏移所在的时钟。 |
| `input`、`transp`、旧整数样式常量 | 按声明类型转换参数，把透明度换算为颜色的 alpha。使用目标函数接受的命名样式。 |

### 在改写状态前取上一根的值

在 v5 和 v6 模式下，迁移递推变量时保留原稿的 `x[1]`。它读取上一根收盘时该变量的最终值。对标量使用 `REF(x,1)` 时，取的是上一根执行到这行时的值。若这行之后还会改写变量，两者可能差一根。

例如 `VAR INT x:=0;`，每根先读取这两项，再执行 `x:=x+1;`。前四根的 `x[1]` 依次为 NA、1、2、3，`REF(x,1)` 为 NA、0、1、2。把两次读取都放在加一之后，结果就相同。未经改写的行情字段 `C[1]` 与 `REF(C,1)` 也相同。见[可运行的计数器示例](CUSTOM_FORMULA_AI_GUIDE.md#reading-a-persistent-scalar-before-an-update)。

### 迁移后的常见编译报错

| 编译器提示 | 先检查哪里 |
| --- | --- |
| `Expected a quoted INPUT string` | 把参数标题、group、inline 和 tooltip 引用的常量展开成双引号文本，如 `group:="Bands"` |
| `Expected a constant INPUT color` | 把 input.color 默认值中的颜色运算折算成字面量，如 `#2563eb80`。动态透明度在参数声明后计算 |
| `LINEWIDTH expects a positive INT` | 正常线宽用正整数。仅为填充提供锚点的零宽线可改成 `anchor:OHLC4,NODRAW;` |
| `'COLOR' is a keyword or namespace` | 先检查冒号输出是否混用了 PLOT 的命名参数。命名输出写 `upper:H,COLORBY(ink),LABEL("Upper");`。也要检查变量名和形参名是否占用 color、fn、type 等关键字 |
| `ARRAY expects 1 to 32 argument(s)` | 空集合改用有容量的 LIST，如 `q:=LIST(FLOAT,64); PUSH(q,C);`。需要跨柱保存时用 VAR，核对容量和清空时点 |

### 技术指标的预热与缺值

v0.4.0 在 `MODE PINE_V5` 和 `MODE PINE_V6` 下按函数区分预热与缺值。下表来自 TradingView 的 Pine v6 固定数列日志，取前 14 根，周期为 3，柱号从 0 开始，保留 10 位有效数字。

| 柱 | 输入 | EMA | RMA | SMA | 总体标准差 | 样本标准差 | WMA |
| --- | --- | --- | --- | --- | --- | --- | --- |
| 0 | na | na | na | na | na | na | na |
| 1 | 10 | na | na | na | na | na | na |
| 2 | 12 | na | na | na | na | na | na |
| 3 | na | na | na | na | na | na | na |
| 4 | 10 | 10.66666667 | 10.66666667 | 10.66666667 | 0.9428090416 | 1.154700538 | 11 |
| 5 | 13 | 11.83333333 | 11.44444444 | 11.66666667 | 1.247219129 | 1.527525232 | 11.83333333 |
| 6 | 16 | 13.91666667 | 12.96296296 | 13 | 2.449489743 | 3 | 14 |
| 7 | 19 | 16.45833333 | 14.97530864 | 16 | 2.449489743 | 3 | 17 |
| 8 | na | na | na | 16 | 2.449489743 | 3 | na |
| 9 | na | na | na | 16 | 2.449489743 | 3 | na |
| 10 | 11 | 13.72916667 | 13.65020576 | 15.33333333 | 3.299831645 | 4.041451884 | 15 |
| 11 | 11 | 12.36458333 | 12.76680384 | 13.66666667 | 3.771236166 | 4.618802153 | 12.33333333 |
| 12 | 11 | 11.68229167 | 12.17786923 | 11 | 0 | 0 | 11 |
| 13 | 11 | 11.34114583 | 11.78524615 | 11 | 0 | 0 | 11 |

- `ta.ema` 和 `ta.rma` 在柱 4 收齐 10、12、10，以均值 10.66666667 起算。柱 8 和柱 9 缺值，两者都留空，柱 10 接着柱 7 的状态计算。旧版 `EMA` 仍按首个有效值启动。
- `ta.sma` 和标准差取最近三个有效样本。`ta.wma` 收齐三个有效样本后按最近三根柱加权，当根缺值留空，窗口内部的缺值沿用前值。柱 10 的三个加权输入为 19、19、11，结果为 15。
- `ta.macd` 的信号线等 MACD 线有足够的有效结果后才启动。原始输入缺失时三列都留空。跨周期请求按目标周期预热。
- `ta.highest`、`ta.lowest` 和相应的 `bars` 函数先等到第 N 根柱，再看最近至多 N 个有效值。全空时留空，并列时取最近一根。`ta.highestbars` 和 `ta.lowestbars` 按实际柱数给出非正偏移，缺口也计入距离。第二组日志中柱 13 的三期最低点仍在柱 6，偏移为 −7。
- 要让窗口每根都更新，应把计算放在信号条件外。把首个结果存入长期状态之前，先检查它是否有效。需要按现有历史确定图形的宽度时，可显式使用 `MIN(n,bar_index+1)`。

参见实测范围与复现步骤、独立参考计算及 Rust 日志回归。这两组固定数列没有覆盖所有内置函数和图形。

## 执行方式和常用上限

在「技术指标 → 内置」搜索「中枢」，点击「源码」可以查看缠论结构公式。比较信号时要先对齐历史起点。

简短表达式与带函数、状态的公式使用同一套 Rust 编译器。编译时检查类型、分析依赖和预热长度，再优化中间指令。相同源码和参数可以复用编译结果，各实例保留独立的运行状态。历史计算可按依赖批量执行，实时更新由流式运行时试算和提交。图表端根据输出列维护图形对象。

以下按单份公式统计。遇到容量报错时，先看展开后的指令数、绘图占用的列数和集合预留容量。

| 资源 | 当前限制 |
| --- | --- |
| 源码与编译 | 256 KiB、4,096 条语句、优化前 32,768 条中间指令、表达式深度 48 |
| 参数与输出 | 256 个 `INPUT`，64 个普通输出槽位（含 ALERTCONDITION、NODRAW、部分着色规则和颜色索引），含绘图指令和坐标共 128 列 |
| 历史和窗口 | [历史偏移](#long-history) 0 至 10,000，未指定且无法推算的动态标量默认 2,000。常用滚动周期上限 2,000，`AVEDEV` 上限 500 |
| 集合与记录 | `ARRAY` 最长 32，单个 `LIST` 最多 100,000 项，`TYPE` 最多 32 个字段。单个矩阵最多 1,024 格。列表、映射、矩阵、记录和集合历史的内容合计最多规划 8 MiB，另受应用内存预算限制 |
| 运行时循环 | 同一根 K 线的所有 `RUNTIME` 循环共享 100 万条解释执行指令。耗尽后该循环结果失效，并撤销本段对集合的修改。可以用 `strict_loop_budget:=true` 报错 |
| 图形对象 | 16 个对象池、64 处对象指令。[运行时绘图](#runtime-drawing-levels)每根 K 线最多 10,000 次有效编辑，事件合计最多 800,000 字节。线、框、标签、关联填充每类最多 500 个。折线共 100 条，每条最多 10,000 点，所有构造位置合计最多预留 100,000 点。长折线按实际点数传输，每个稀疏列最多 8 MiB |
| 表格 | [大表格与热图](#large-table-heatmap)最多 9 张表，合计预留 100,000 格。内容按写入分配 |
