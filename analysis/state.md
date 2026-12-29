# 同一个对象，两次读取为何可能来自不同文件

本附录补核类型关系和属性访问的 8 个源码段，共 24 行。它与[格式和校验附录](structure.md)中的构造函数、静态输入及序列号读取合并解释。此处只考察同一进程、同一份已加载类型、同一线程内先后构造两个对象的情形。没有启动原作者的图形程序。

## 一、先确认状态属于谁

### [Spd.cs 第 23 行](https://github.com/1a2m3/SPD-Reader-Writer/blob/cf9bc8ee08962096db8c5727c0f0d339ccabc662/src/SpdReaderWriterCore/Spd.cs#L23)

| 行 | 说明 |
|---:|---|
| 23 | 外层 Spd 类允许分散在多个文件中定义。同一命名空间中的其余分部声明与它共同组成一个类型。 |

### [DDR4.cs 第 19 行](https://github.com/1a2m3/SPD-Reader-Writer/blob/cf9bc8ee08962096db8c5727c0f0d339ccabc662/src/SpdReaderWriterCore/SPD/DDR4.cs#L19)

| 行 | 说明 |
|---:|---|
| 19 | 这里再次打开外层 Spd，它与前面定义的类型同名且同命名空间。 |

### [DDR4.cs 第 24 行](https://github.com/1a2m3/SPD-Reader-Writer/blob/cf9bc8ee08962096db8c5727c0f0d339ccabc662/src/SpdReaderWriterCore/SPD/DDR4.cs#L24)

| 行 | 说明 |
|---:|---|
| 24 | DDR4 是该类内部的值类型，实现 ISpd。值类型保证自身字段有值语义，无法让外层类型的静态属性自动成为每个实例的字段。 |

### [DDR4.cs 第 75–77 行](https://github.com/1a2m3/SPD-Reader-Writer/blob/cf9bc8ee08962096db8c5727c0f0d339ccabc662/src/SpdReaderWriterCore/SPD/DDR4.cs#L75-L77)

| 行 | 说明 |
|---:|---|
| 75 | 声明按需计算的 DRAM 类型属性。 |
| 76 | 每次访问时，都从当前 RawData 获取类型并进行枚举转换。此处没有保存构造时的枚举结果。 |
| 77 | 结束这个属性。 |

### [DDR5.cs 第 17 行](https://github.com/1a2m3/SPD-Reader-Writer/blob/cf9bc8ee08962096db8c5727c0f0d339ccabc662/src/SpdReaderWriterCore/SPD/DDR5.cs#L17)

| 行 | 说明 |
|---:|---|
| 17 | DDR5 文件也属于外层 Spd 的分部定义。文件分开不意味着静态状态分开。 |

### [DDR5.cs 第 22 行](https://github.com/1a2m3/SPD-Reader-Writer/blob/cf9bc8ee08962096db8c5727c0f0d339ccabc662/src/SpdReaderWriterCore/SPD/DDR5.cs#L22)

| 行 | 说明 |
|---:|---|
| 22 | 声明另一个实现 ISpd 的嵌套值类型。 |

### [DDR5.cs 第 72–74 行](https://github.com/1a2m3/SPD-Reader-Writer/blob/cf9bc8ee08962096db8c5727c0f0d339ccabc662/src/SpdReaderWriterCore/SPD/DDR5.cs#L72-L74)

| 行 | 说明 |
|---:|---|
| 72 | 同样提供 DRAM 类型属性。 |
| 73 | 也在访问时从当前 RawData 获取类型。两个读取器因而依赖相同的外层属性。 |
| 74 | 结束属性定义。 |

### [ISpd.cs 第 17–29 行](https://github.com/1a2m3/SPD-Reader-Writer/blob/cf9bc8ee08962096db8c5727c0f0d339ccabc662/src/SpdReaderWriterCore/ISpd.cs#L17-L29)

| 行 | 说明 |
|---:|---|
| 17 | 定义各代解析类型共同遵守的接口。 |
| 18 | 空行。 |
| 19 | 要求报告完整长度。 |
| 20 | 报告已用字节量，这与完整长度是不同的量。 |
| 21 | 提供 DRAM 类型。由实现选择如何取得数值。 |
| 22 | 提供模组制造商代码。 |
| 23 | 提供部件型号文本。 |
| 24 | 提供制造日期信息。 |
| 25 | 注释中的颗粒密度声明不参与接口约束。 |
| 26 | 提供总容量。 |
| 27 | 提供汇总 CRC 状态。 |
| 28 | 声明校验修正能力，未约定任何设备通信或持久化语义。 |
| 29 | 接口结束。没有在这里要求每个实例拥有独立的输入快照，也没有在此声明序列号设置器。 |

## 二、最小反例与对照

[Spd.cs 第 300 行](https://github.com/1a2m3/SPD-Reader-Writer/blob/cf9bc8ee08962096db8c5727c0f0d339ccabc662/src/SpdReaderWriterCore/Spd.cs#L300)把 RawData 声明为静态属性。[DDR4 构造函数](https://github.com/1a2m3/SPD-Reader-Writer/blob/cf9bc8ee08962096db8c5727c0f0d339ccabc662/src/SpdReaderWriterCore/SPD/DDR4.cs#L30-L37)与 [DDR5 构造函数](https://github.com/1a2m3/SPD-Reader-Writer/blob/cf9bc8ee08962096db8c5727c0f0d339ccabc662/src/SpdReaderWriterCore/SPD/DDR5.cs#L28-L35)在长度符合时把传入数组交给该属性。于是第一次构造后立刻读取与第二次构造后再访问旧对象，可能读取到两份不同输入。这里的“后一次”限于同一份静态存储，并假设中途没有再次赋值或恢复原数组。

[独立语义模型](../tools/StateModel.cs)把原始字节数组缩减为只含一个样本标签的数组。两个嵌套值类型分别记为 A、B。每次构造都保留私有引用作为对照，并更新外层共享引用。两份输入标签固定为 11 和 22，没有任何器件地址或模组字段含义。模型没有读写硬件，也不调用上游程序。

| 构造顺序 | 第一个对象的首次观察 | 第二个对象 | 第一个对象再次访问共享值 | 第一个对象访问独立引用 |
|---|---:|---:|---:|---:|
| AA | 11 | 22 | 22 | 11 |
| AB | 11 | 22 | 22 | 11 |
| BA | 11 | 22 | 22 | 11 |
| BB | 11 | 22 | 22 | 11 |

[机器输出](../data/state.csv)覆盖两种类型有序选择的全部四种组合。此处输入数组在构造后从未修改。独立引用只隔离了第二次构造造成的重新绑定，若其他代码修改同一数组的内容，则单独保留引用仍不等于深复制。

**解释边界**　模型实际执行了 C# 语言中的共享存储行为。它不保证发行版某个窗口一定保存多个对象、使用相同调用顺序或缺少上层快照。若上层每次都在打开下一个样本之前物化所有结果，或者分别使用独立上下文，用户未必能看到此差异。验证界面是否受影响，需要明确其数据生命周期。

语言规则见微软的[分部类说明](https://learn.microsoft.com/en-us/dotnet/csharp/programming-guide/classes-and-structs/partial-classes-and-methods)和[静态成员说明](https://learn.microsoft.com/en-us/dotnet/csharp/programming-guide/classes-and-structs/static-classes-and-static-class-members)。
