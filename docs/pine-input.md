# 在 Locus 中粘贴 Pine 指标

从 v0.4.4 起，自编公式编辑器支持部分 Pine v5 和 v6 指标。在 **技术指标 → 自定义 → 新建自编公式** 中粘贴完整源码，或者选 **从示例开始 → Pine v6 均线通道**。本机 Rust 编译器会自动识别版本并转译，使用已有公式引擎计算和绘图。

```pine
//@version=6
indicator("双均线", overlay = true)
fast = ta.ema(close, input.int(9, "快线"))
slow = ta.ema(close, input.int(21, "慢线"))
plot(fast, "快线", color.teal)
plot(slow, "慢线", color.orange)
```

保留开头的 `//@version=5` 或 `//@version=6`，前面可以有空行和 `//` 注释。没有版本声明时编辑器沿用 Locus 语法。Pine 源码不需要增加 `MODE` 声明或语句分号。

- 编译通过后可预览并选择 **添加到图表**。展开 **编译通过 → 查看 Locus 译文** 可以查看转换后的代码。保存、重新打开和修改参数都保留 Pine 原文。
- 编译出错时，点击底部提示可跳到原文位置。先处理第一处错误，再看下一次校验结果。
- 通过编译后还需要核对数据可用性。跨周期和跨标的请求沿用当前图表的数据、时段和权限。比较数值时要对齐参数、时间范围、复权和预热历史。

## 导入库

从 v0.4.5 起，编辑器可以导入内置库和手动安装的本地库。可在脚本菜单中打开 [Pine 库](pine-libraries.md) 查看路径、版本和依赖。

## 支持范围

| 写法 | 当前可用范围 |
| --- | --- |
| 输入与计算 | 全局参数声明、具名参数、历史引用、条件表达式、常用 `ta.*` 与 `math.*` 调用。部分函数可展开为已有公式，例如布林带和 Hull 均线 |
| 变量与控制流 | `=` 声明、`:=` 改写、`var`、`varip`、缩进分支、循环、元组、自定义函数、部分方法及数组写法。保留引擎的嵌套、循环与集合限制 |
| 图表与信号 | 主副图、曲线、水平线、填充、标记、K 线着色、部分绘图对象、`alertcondition` 和日志。各参数仍需图表引擎支持 |
| 暂不覆盖 | v4 及更早版本、`strategy.*`、将 `library` 直接作为指标运行、自动下载外部源码、部分自定义类型、图表主题属性及不受支持的函数或绘图参数 |

自动转译不保证任意脚本都与 TradingView 一致。特殊写法可参考[手动迁移和核对方法](formula-engine-capabilities.md#从-pine-迁移时先检查什么)。绘图参数的对应关系参见 TradingView 的 [plot](https://www.tradingview.com/pine-script-docs/visuals/plots/) 和 [fill](https://www.tradingview.com/pine-script-docs/visuals/fills/)，版本差异参见 [v6 迁移指南](https://www.tradingview.com/pine-script-docs/migration-guides/to-pine-version-6/)。
