# 在 Locus 导入 Pine 库

在[自编公式编辑器](pine-input.md)里直接粘贴带 `import` 的 Pine v5 或 v6 指标。导入在本机完成，不登录 TradingView，也不会自动下载源码。用下面的脚本可以试用内置库。

```pine
//@version=6
indicator("动态均线", overlay=true)
import TradingView/ta/7 as tvta
plot(tvta.ema2(close, 12))
```

路径按大小写、作者、库名和发布版本精确匹配。`/7` 指库的第 7 个发布版本，`//@version=6` 指这份指标使用 Pine v6。省略 `as` 时默认用库名访问导出项。Locus 接受顶层的导入声明，放在 `indicator(...)` 前后均可。语法背景见 TradingView 的[库与导入说明](https://www.tradingview.com/pine-script-docs/concepts/libraries/)。

## 从编辑器管理库

- 点击编辑器标题打开 **脚本菜单 → Pine 库 → 可用库**。按作者、库名或导出名搜索。展开一个版本即可查看它的依赖、导出名和适配依据。**插入 import** 会避开已有标识符。**查看源码** 展示本机实际执行的库源码及其 SHA-256。
- 遇到 `Missing Pine import` 时，点击 **安装缺失的 Pine 库** 自动填入路径。也可以进入 **安装源码**，手填路径并粘贴对应的完整库源码，或选择 UTF-8 的 `.pine` 或 `.txt` 文件。安装后会重新检查当前指标。如果该库还有缺失的依赖，按提示继续补齐。
- 内置版本只读。重复安装同一路径、相同内容的本地库不会增加副本。要更换该路径的内容，先卸载旧版本，或改用新发布号并修改导入路径。请自行核实库来源和发布号，摘要只用于校验内容。
- 保存指标时会一并保存它直接和间接引用的本地库源码。重开、卸载原库或恢复工作区备份后，已保存的指标仍可使用这些副本。工作区备份不自动复制整个本机库目录。分享带依赖的指标前，请确认这些源码可以一同分享。若需改用本机新装的副本，在 **可用库** 中点击 **重新关联本机库**，验证后保存。内置库随应用提供，不随指标复制。

例如，在 **安装源码** 中把以下内容安装到 `Desk/Study/2`。

```pine
//@version=5
library("Study")
export twice(float x) => x * 2
```

然后回到指标正文，下面的示例应画出收盘价的两倍。库里的语言版本可以和指标不同。

```pine
//@version=6
indicator("Test")
import Desk/Study/2 as d
plot(d.twice(close))
```

## 内置范围

当前有 **45 个库、70 个发布版本路径**。按每个版本内去重的导出名累计为 **1,041 项**，包括方法和类型，跨版本会重复计数。以下为常用入口。

| 用途 | 库 | 可用发布版本 |
| --- | --- | --- |
| 技术分析与动态周期 | `TradingView/ta` | 1、2、4、5、6、7、8、9、10、12、14 |
| 技术评分、相对值 | `TradingView/TechnicalRating`、`TradingView/RelativeValue` | 分别为 1、3 和 2、3 |
| 波段与枢轴 | `TradingView/ZigZag`、`DevLucem/ZigLib` | 分别为 6、7 和 1 |
| 时间与可见区间 | `PineCoders/Time`、`PineCoders/VisibleChart` | 分别为 2、3、4、5 和 1、3、4、5 |
| 低周期与条件均值 | `PineCoders/lower_tf`、`PineCoders/ConditionalAverages` | 分别为 4、5 和 2 |
| 核回归与特征变换 | `jdehorty/KernelFunctions`、`jdehorty/MLExtensions` | 均为 2 |
| 主周期 | `lastguru/DominantCycle` | 2，提供 RSI Primed 使用的 `mamaPeriod` |
| 数组和技术指标辅助 | `HeWhoMustNotBeNamed/arrayutils`、`HeWhoMustNotBeNamed/enhanced_ta` | 分别为 10、17、21 和 10、14 |

### 来源与兼容程度

内置实现保留作者与 MPL-2.0 标记。清单中 `GH/` 后面是[固定版本的公开源码归档](https://github.com/theonetrade/pynecore-strategies/tree/13f6388d7d95144bb828f8881bede77cf2008ea7/assets/lib)内的相对路径，参见[归档索引](https://github.com/theonetrade/pynecore-strategies/blob/13f6388d7d95144bb828f8881bede77cf2008ea7/assets/lib/index.tsv)。`HF/` 后面是[固定版本的公开快照集](https://huggingface.co/datasets/mrmegatelo/PineScripts-Permissive/tree/c09ff7ff07bef7c9509a47c9ce4f2e15362954ea)中的页面 ID。`source_sha256` 与来源顺序对应，`bundled_sha256` 校验 Locus 组装完成的库文本。

| 清单标记 | 路径数 | 依据 |
| --- | ---: | --- |
| `versioned` | 36 | 有同发布号的公开归档，部分实现复用其他版本的兼容函数 |
| `snapshot` | 26 | 公开快照有脚本语言版本，未标明库发布号 |
| `compat` | 8 | 根据其他发布版本适配选定接口，包括早期的 `TradingView/ta`、`LucF/ta`、`PineCoders/Time` 与 `VisibleChart` |

三类均以库详情列出的接口为准。未列出的版本不会自动落到较新或较旧的版本。现有测试没有逐一对照 TradingView 托管版本的全部数值、参数和绘图。使用下列功能时尤其要注意数据和版本差异。

- `TradingView/ta/12` 和 `/14` 中的成交量辅助函数复用 `/10` 的时间周期实现。需提供相应低周期数据，未覆盖逐笔及买卖报价判断。参见[成交量差的计算方法](https://www.tradingview.com/support/solutions/43000725057-volume-delta/)。`TradingView/LibraryCOT/2` 支持代码转换和标识符生成，行情源仍需另行提供数据。
- `TradingView/ZigZag/6` 和 `/7` 使用不同的点字段，分别保留 `tm/barIndex` 和 `time/index/price`。`LonesomeTheBlue/CreateAndShowZigzag/1` 按历史调用方提供标量方向接口。`HeWhoMustNotBeNamed` 的技术指标库仅含清单列出的函数。
- 编译器解析库的嵌套依赖，按调用关系转译需要的函数和私有辅助函数。支持部分重载、方法、自定义类型、枚举、类型化数组和 v6 的 `export const` 字面量。库文件内的图表示例不会成为指标输出。成功安装只表明库声明通过检查，具体函数体和其依赖还需在调用时通过校验。v4 及更早版本和策略下单不在当前支持范围。
- 本机最多安装 128 个版本。每个文件最多 16 条直接导入，一个指标的全部依赖最多 16 个不同路径。发布号为 1 至 65535 的十进制整数，不带前导零。单份源码、入口加依赖、携带本地库副本的序列化文本均受 256 KiB 限制。循环导入、导出名不存在、版本缺失和超出限制都会报错。
