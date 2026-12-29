# 附录　从原始 SPD 文件到核对结果的逐行解读

**格式识别通过、序列号显示正常和所选区块 CRC 通过，是三个不同的观察结果。** 第一个结果说明输入符合文件分类条件，第二个说明某个字段可以被表示成文本，第三个说明指定范围内的内容与存储的校验值一致。三者即便同时成立，也无法据此证明模组来源、写保护状态或物理设备是否发生变化。

核读对象为 [1a2m3 的 SPD-Reader-Writer，固定提交 `cf9bc8ee08962096db8c5727c0f0d339ccabc662`](https://github.com/1a2m3/SPD-Reader-Writer/tree/cf9bc8ee08962096db8c5727c0f0d339ccabc662/src/SpdReaderWriterCore)。本附录对该提交中的四份 C# 源文件进行静态解读。每一段按源文件顺序列行，段落之间按数据流整理。未执行上游二进制，未通过总线访问实际内存条。

[ST M34E04 的规格书](https://www.st.com/resource/en/datasheet/m34e04.pdf)和[瑞萨 SPD5118 的器件说明](https://www.renesas.com/en/products/spd5118?page=2&tab=documentation)分别给出了 512 字节和 1,024 字节非易失存储的实例。这只能说明相应文件长度具有常见的器件背景，不能凭文件大小推断某一根内存实际使用这两款芯片。

## 选行清单

按固定版本的物理行号计数，行号从 1 开始，区间包含两个端点。本附录选取 30 个不重叠区间，共 312 行，含 52 个空行，另 260 行包括语句、注释和结构符号。选行依据是能否解释格式判断、共享输入、显示字段与校验结果之间的关系。表中链接可跳到对应源码段。

| 源文件 | 文件行数 | 所选区间 | 核读行数 |
| --- | ---: | --- | ---: |
| `Spd.cs` | 721 | [L63-L67](https://github.com/1a2m3/SPD-Reader-Writer/blob/cf9bc8ee08962096db8c5727c0f0d339ccabc662/src/SpdReaderWriterCore/Spd.cs#L63-L67)、[L100-L118](https://github.com/1a2m3/SPD-Reader-Writer/blob/cf9bc8ee08962096db8c5727c0f0d339ccabc662/src/SpdReaderWriterCore/Spd.cs#L100-L118)、[L273-L278](https://github.com/1a2m3/SPD-Reader-Writer/blob/cf9bc8ee08962096db8c5727c0f0d339ccabc662/src/SpdReaderWriterCore/Spd.cs#L273-L278)、[L291-L295](https://github.com/1a2m3/SPD-Reader-Writer/blob/cf9bc8ee08962096db8c5727c0f0d339ccabc662/src/SpdReaderWriterCore/Spd.cs#L291-L295)、[L300](https://github.com/1a2m3/SPD-Reader-Writer/blob/cf9bc8ee08962096db8c5727c0f0d339ccabc662/src/SpdReaderWriterCore/Spd.cs#L300)、[L517-L530](https://github.com/1a2m3/SPD-Reader-Writer/blob/cf9bc8ee08962096db8c5727c0f0d339ccabc662/src/SpdReaderWriterCore/Spd.cs#L517-L530)、[L535-L543](https://github.com/1a2m3/SPD-Reader-Writer/blob/cf9bc8ee08962096db8c5727c0f0d339ccabc662/src/SpdReaderWriterCore/Spd.cs#L535-L543)、[L708](https://github.com/1a2m3/SPD-Reader-Writer/blob/cf9bc8ee08962096db8c5727c0f0d339ccabc662/src/SpdReaderWriterCore/Spd.cs#L708)、[L718](https://github.com/1a2m3/SPD-Reader-Writer/blob/cf9bc8ee08962096db8c5727c0f0d339ccabc662/src/SpdReaderWriterCore/Spd.cs#L718) | 61 |
| `SPD/DDR4.cs` | 1026 | [L30-L37](https://github.com/1a2m3/SPD-Reader-Writer/blob/cf9bc8ee08962096db8c5727c0f0d339ccabc662/src/SpdReaderWriterCore/SPD/DDR4.cs#L30-L37)、[L42](https://github.com/1a2m3/SPD-Reader-Writer/blob/cf9bc8ee08962096db8c5727c0f0d339ccabc662/src/SpdReaderWriterCore/SPD/DDR4.cs#L42)、[L632-L652](https://github.com/1a2m3/SPD-Reader-Writer/blob/cf9bc8ee08962096db8c5727c0f0d339ccabc662/src/SpdReaderWriterCore/SPD/DDR4.cs#L632-L652)、[L657-L667](https://github.com/1a2m3/SPD-Reader-Writer/blob/cf9bc8ee08962096db8c5727c0f0d339ccabc662/src/SpdReaderWriterCore/SPD/DDR4.cs#L657-L667)、[L807-L823](https://github.com/1a2m3/SPD-Reader-Writer/blob/cf9bc8ee08962096db8c5727c0f0d339ccabc662/src/SpdReaderWriterCore/SPD/DDR4.cs#L807-L823) | 58 |
| `SPD/DDR5.cs` | 552 | [L28-L35](https://github.com/1a2m3/SPD-Reader-Writer/blob/cf9bc8ee08962096db8c5727c0f0d339ccabc662/src/SpdReaderWriterCore/SPD/DDR5.cs#L28-L35)、[L40](https://github.com/1a2m3/SPD-Reader-Writer/blob/cf9bc8ee08962096db8c5727c0f0d339ccabc662/src/SpdReaderWriterCore/SPD/DDR5.cs#L40)、[L306-L330](https://github.com/1a2m3/SPD-Reader-Writer/blob/cf9bc8ee08962096db8c5727c0f0d339ccabc662/src/SpdReaderWriterCore/SPD/DDR5.cs#L306-L330)、[L332-L350](https://github.com/1a2m3/SPD-Reader-Writer/blob/cf9bc8ee08962096db8c5727c0f0d339ccabc662/src/SpdReaderWriterCore/SPD/DDR5.cs#L332-L350)、[L351-L376](https://github.com/1a2m3/SPD-Reader-Writer/blob/cf9bc8ee08962096db8c5727c0f0d339ccabc662/src/SpdReaderWriterCore/SPD/DDR5.cs#L351-L376)、[L381-L391](https://github.com/1a2m3/SPD-Reader-Writer/blob/cf9bc8ee08962096db8c5727c0f0d339ccabc662/src/SpdReaderWriterCore/SPD/DDR5.cs#L381-L391)、[L469-L485](https://github.com/1a2m3/SPD-Reader-Writer/blob/cf9bc8ee08962096db8c5727c0f0d339ccabc662/src/SpdReaderWriterCore/SPD/DDR5.cs#L469-L485)、[L510-L512](https://github.com/1a2m3/SPD-Reader-Writer/blob/cf9bc8ee08962096db8c5727c0f0d339ccabc662/src/SpdReaderWriterCore/SPD/DDR5.cs#L510-L512)、[L529-L530](https://github.com/1a2m3/SPD-Reader-Writer/blob/cf9bc8ee08962096db8c5727c0f0d339ccabc662/src/SpdReaderWriterCore/SPD/DDR5.cs#L529-L530)、[L539-L541](https://github.com/1a2m3/SPD-Reader-Writer/blob/cf9bc8ee08962096db8c5727c0f0d339ccabc662/src/SpdReaderWriterCore/SPD/DDR5.cs#L539-L541)、[L547-L548](https://github.com/1a2m3/SPD-Reader-Writer/blob/cf9bc8ee08962096db8c5727c0f0d339ccabc662/src/SpdReaderWriterCore/SPD/DDR5.cs#L547-L548) | 117 |
| `Data.cs` | 1170 | [L36-L48](https://github.com/1a2m3/SPD-Reader-Writer/blob/cf9bc8ee08962096db8c5727c0f0d339ccabc662/src/SpdReaderWriterCore/Data.cs#L36-L48)、[L100-L109](https://github.com/1a2m3/SPD-Reader-Writer/blob/cf9bc8ee08962096db8c5727c0f0d339ccabc662/src/SpdReaderWriterCore/Data.cs#L100-L109)、[L886-L914](https://github.com/1a2m3/SPD-Reader-Writer/blob/cf9bc8ee08962096db8c5727c0f0d339ccabc662/src/SpdReaderWriterCore/Data.cs#L886-L914)、[L960-L981](https://github.com/1a2m3/SPD-Reader-Writer/blob/cf9bc8ee08962096db8c5727c0f0d339ccabc662/src/SpdReaderWriterCore/Data.cs#L960-L981)、[L991-L992](https://github.com/1a2m3/SPD-Reader-Writer/blob/cf9bc8ee08962096db8c5727c0f0d339ccabc662/src/SpdReaderWriterCore/Data.cs#L991-L992) | 76 |

## 一、文件长度和内存代际

下文跟踪接受字节数组的重载。它拿到的是已经读取的内容，不负责识别主板或建立硬件连接。

### 从字节数组识别代际

[Spd.cs L63-L67](https://github.com/1a2m3/SPD-Reader-Writer/blob/cf9bc8ee08962096db8c5727c0f0d339ccabc662/src/SpdReaderWriterCore/Spd.cs#L63-L67)

| 行号 | 作用与适用边界 |
| ---: | --- |
| 63 | 声明接收内存中数组的重载，不触碰总线。 |
| 64 | 空行，仅排版，无执行效果。 |
| 65 | 注释把类型识别指向头部的类型字段。 |
| 66 | 先判断至少有三个字节，再做枚举成员检查。未知代码退回 UNKNOWN。直接传入空引用仍会在取长度时出错。 |
| 67 | 结束此重载。返回枚举不意味着已验证整份文件。 |

### 普通 DDR 与低功耗类型

[Spd.cs L273-L278](https://github.com/1a2m3/SPD-Reader-Writer/blob/cf9bc8ee08962096db8c5727c0f0d339ccabc662/src/SpdReaderWriterCore/Spd.cs#L273-L278)

| 行号 | 作用与适用边界 |
| ---: | --- |
| 273 | 登记 DDR4 类型。 |
| 274 | DDR4E 是独立枚举。 |
| 275 | LPDDR4 是独立枚举。 |
| 276 | LPDDR4X 同样独立。 |
| 277 | 登记 DDR5 类型。 |
| 278 | LPDDR5 单列。不能仅凭命名接近套用普通 DDR5 分支。 |

### 长度常量

[Spd.cs L291-L295](https://github.com/1a2m3/SPD-Reader-Writer/blob/cf9bc8ee08962096db8c5727c0f0d339ccabc662/src/SpdReaderWriterCore/Spd.cs#L291-L295)

| 行号 | 作用与适用边界 |
| ---: | --- |
| 291 | 未知类型的长度占位为零。 |
| 292 | 早期格式最小长度为 256 字节。 |
| 293 | DDR4 长度常量为 512 字节。相同长度也可能对应别的代际。 |
| 294 | DDR5 长度常量为 1,024 字节。 |
| 295 | 结束长度常量结构。 |

### ValidateSpd 的实际判据

[Spd.cs L100-L118](https://github.com/1a2m3/SPD-Reader-Writer/blob/cf9bc8ee08962096db8c5727c0f0d339ccabc662/src/SpdReaderWriterCore/Spd.cs#L100-L118)

| 行号 | 作用与适用边界 |
| ---: | --- |
| 100 | 布尔函数只接收一份数组。 |
| 101 | 空行，仅排版，无执行效果。 |
| 102 | 空引用或长度低于最小值时进入拒绝分支。 |
| 103 | 拒绝过短或不存在的输入。 |
| 104 | 结束最小长度检查。 |
| 105 | 空行，仅排版，无执行效果。 |
| 106 | 按实际数组长度精确分派。 |
| 107 | DDR5 长度还必须与 DDR5 枚举同现。 |
| 108 | DDR4 长度还必须与 DDR4 枚举同现。 |
| 109 | 前两条任一成立即返回真，仍未计算 CRC。 |
| 110 | 另设早期格式长度分支。 |
| 111 | 先比较 DDR3。 |
| 112 | 不符则比较 DDR2。 |
| 113 | 再比较 DDR。 |
| 114 | 最后比较 SDRAM，按短路或的结果返回。 |
| 115 | 其余长度或类型组合落入默认分支。 |
| 116 | 拒绝未匹配组合。 |
| 117 | 结束分派。 |
| 118 | 结束函数。这里并未检查型号、校验区、设备来源或文件真实性。 |

## 二、对象构造与原始数据的生命周期

[微软对静态成员的说明](https://learn.microsoft.com/en-us/dotnet/csharp/language-reference/keywords/static)可帮助理解此处的共享状态。在同一运行上下文中先构造 A、后构造 B，再经 A 的属性取数，存在取到 B 所绑定数组的可能。因此，比较两个样本时，应先为每份输入保留独立快照。此项是源码层面的条件性推断，没有证据表明某次实际界面操作触发了它。

### 原始数组的共享性

[Spd.cs L300](https://github.com/1a2m3/SPD-Reader-Writer/blob/cf9bc8ee08962096db8c5727c0f0d339ccabc662/src/SpdReaderWriterCore/Spd.cs#L300)

| 行号 | 作用与适用边界 |
| ---: | --- |
| 300 | 静态属性 RawData 归属类型。重新绑定会影响仍通过此属性取值的其他对象，引用赋值不会建立字节快照。 |

### DDR4 构造检查

[SPD/DDR4.cs L30-L37](https://github.com/1a2m3/SPD-Reader-Writer/blob/cf9bc8ee08962096db8c5727c0f0d339ccabc662/src/SpdReaderWriterCore/SPD/DDR4.cs#L30-L37)

| 行号 | 作用与适用边界 |
| ---: | --- |
| 30 | 构造 DDR4 解析对象。 |
| 31 | 比较输入长度与该类型的 Length。这里没有调用 ValidateSpd。 |
| 32 | 符合长度时把传入数组引用交给共享属性，不深拷贝。 |
| 33 | 结束成功分支。 |
| 34 | 长度不合则进入另一分支。 |
| 35 | 抛出数据异常。若原本就是空引用，取长度时会先失败。 |
| 36 | 结束失败分支。 |
| 37 | 构造结束，未自行验算 CRC。 |

### DDR4 长度来源

[SPD/DDR4.cs L42](https://github.com/1a2m3/SPD-Reader-Writer/blob/cf9bc8ee08962096db8c5727c0f0d339ccabc662/src/SpdReaderWriterCore/SPD/DDR4.cs#L42)

| 行号 | 作用与适用边界 |
| ---: | --- |
| 42 | 属性转发至 DDR4 对应的常量，不读取设备实际容量。 |

### DDR5 构造检查

[SPD/DDR5.cs L28-L35](https://github.com/1a2m3/SPD-Reader-Writer/blob/cf9bc8ee08962096db8c5727c0f0d339ccabc662/src/SpdReaderWriterCore/SPD/DDR5.cs#L28-L35)

| 行号 | 作用与适用边界 |
| ---: | --- |
| 28 | 构造 DDR5 解析对象。 |
| 29 | 比较输入长度与该类型的 Length。这里没有调用 ValidateSpd。 |
| 30 | 符合长度时把传入数组引用交给共享属性，不深拷贝。 |
| 31 | 结束成功分支。 |
| 32 | 长度不合则进入另一分支。 |
| 33 | 抛出数据异常。若原本就是空引用，取长度时会先失败。 |
| 34 | 结束失败分支。 |
| 35 | 构造结束，未自行验算 CRC。 |

### DDR5 长度来源

[SPD/DDR5.cs L40](https://github.com/1a2m3/SPD-Reader-Writer/blob/cf9bc8ee08962096db8c5727c0f0d339ccabc662/src/SpdReaderWriterCore/SPD/DDR5.cs#L40)

| 行号 | 作用与适用边界 |
| ---: | --- |
| 40 | 属性转发至 DDR5 对应的常量，不读取设备实际容量。 |

## 三、序列号读取和显示

两代结构都将字段复制到临时数组，再由共同的格式化方法呈现。下面只解释数据流，不列设备身份字段的位置表。参见 [Array.Copy 方法契约](https://learn.microsoft.com/en-us/dotnet/api/system.array.copy)和 [.NET 十六进制格式规则](https://learn.microsoft.com/en-us/dotnet/standard/base-types/standard-numeric-format-strings#hexadecimal-format-specifier-x)。

### DDR4 序列号读取属性

[SPD/DDR4.cs L807-L823](https://github.com/1a2m3/SPD-Reader-Writer/blob/cf9bc8ee08962096db8c5727c0f0d339ccabc662/src/SpdReaderWriterCore/SPD/DDR4.cs#L807-L823)

| 行号 | 作用与适用边界 |
| ---: | --- |
| 807 | 声明返回 SerialNumberData 的只读属性。 |
| 808 | 空行，仅排版，无执行效果。 |
| 809 | 每次访问时执行读取逻辑。 |
| 810 | 分配四字节临时数组，每次调用独立。 |
| 811 | 空行，仅排版，无执行效果。 |
| 812 | 调用标准库的数组复制操作。 |
| 813 | 来源是读取当下的共享 RawData。 |
| 814 | 选择 DDR4 制造信息区内的相应字段，解释依赖先前代际判定。 |
| 815 | 目标是本次创建的缓冲区。 |
| 816 | 从目标缓冲区开头填入。 |
| 817 | 复制长度取目标数组长度，结束复制。无值域或厂商真实性检查。 |
| 818 | 空行，仅排版，无执行效果。 |
| 819 | 构建并准备返回数据结构。 |
| 820 | 把临时数组的引用放入返回对象。 |
| 821 | 结束对象初始化。 |
| 822 | 结束读取器。已复制的值不随原数组重新绑定而改变。 |
| 823 | 结束属性。以上语句均未发出设备请求。 |

### DDR5 序列号读取属性

[SPD/DDR5.cs L469-L485](https://github.com/1a2m3/SPD-Reader-Writer/blob/cf9bc8ee08962096db8c5727c0f0d339ccabc662/src/SpdReaderWriterCore/SPD/DDR5.cs#L469-L485)

| 行号 | 作用与适用边界 |
| ---: | --- |
| 469 | 声明返回 SerialNumberData 的只读属性。 |
| 470 | 空行，仅排版，无执行效果。 |
| 471 | 每次访问时执行读取逻辑。 |
| 472 | 分配四字节临时数组，每次调用独立。 |
| 473 | 空行，仅排版，无执行效果。 |
| 474 | 调用标准库的数组复制操作。 |
| 475 | 来源是读取当下的共享 RawData。 |
| 476 | 选择 DDR5 制造信息区内的相应字段，解释依赖先前代际判定。 |
| 477 | 目标是本次创建的缓冲区。 |
| 478 | 从目标缓冲区开头填入。 |
| 479 | 复制长度取目标数组长度，结束复制。无值域或厂商真实性检查。 |
| 480 | 空行，仅排版，无执行效果。 |
| 481 | 构建并准备返回数据结构。 |
| 482 | 把临时数组的引用放入返回对象。 |
| 483 | 结束对象初始化。 |
| 484 | 结束读取器。已复制的值不随原数组重新绑定而改变。 |
| 485 | 结束属性。以上语句均未发出设备请求。 |

### 返回结构如何转为显示文本

[Spd.cs L517-L530](https://github.com/1a2m3/SPD-Reader-Writer/blob/cf9bc8ee08962096db8c5727c0f0d339ccabc662/src/SpdReaderWriterCore/Spd.cs#L517-L530)

| 行号 | 作用与适用边界 |
| ---: | --- |
| 517 | 定义承载序列号读数的值类型。 |
| 518 | 内部成员是数组引用，复制结构不等于复制数组。 |
| 519 | 空行，仅排版，无执行效果。 |
| 520 | 重载字符串呈现方法。 |
| 521 | 空行，仅排版，无执行效果。 |
| 522 | 新建字符串构造器。 |
| 523 | 空行，仅排版，无执行效果。 |
| 524 | 按原有数组顺序逐项访问，不颠倒字节。 |
| 525 | 以大写十六进制显示每个字节，至少两位，保留前导零。 |
| 526 | 结束遍历。 |
| 527 | 空行，仅排版，无执行效果。 |
| 528 | 返回拼合文本。正常四字节得到八个字符。全零与全 FF 仍然能格式化。 |
| 529 | 结束格式化方法。 |
| 530 | 结束结构。格式化成功并不能说明标识唯一。 |

## 四、DDR4 选择了哪些校验区

独立对照可见 [TianoCore EDK II 的 DDR4 结构定义](https://github.com/tianocore/edk2/blob/7835e5802a2a70984333c054002e449bfd1f0a0d/MdePkg/Include/IndustryStandard/SdramSpdDdr4.h#L827-L859)。它把基础参数区和模组专属区的校验字段分开定义。下面的区间划分依据本次核读的程序实现。

### DDR4 分成两个校验区

[SPD/DDR4.cs L632-L652](https://github.com/1a2m3/SPD-Reader-Writer/blob/cf9bc8ee08962096db8c5727c0f0d339ccabc662/src/SpdReaderWriterCore/SPD/DDR4.cs#L632-L652)

| 行号 | 作用与适用边界 |
| ---: | --- |
| 632 | 声明返回多个 CRC 区的属性。 |
| 633 | 进入读取器，每次访问重新组装分区。 |
| 634 | 设置分区数为二。 |
| 635 | 每个分区长 128 字节，含本区校验字。 |
| 636 | 空行，仅排版，无执行效果。 |
| 637 | 分配两个结构的结果数组。 |
| 638 | 空行，仅排版，无执行效果。 |
| 639 | 按序枚举两个区。 |
| 640 | 单独分配本区字节缓冲区。 |
| 641 | 空行，仅排版，无执行效果。 |
| 642 | 开始数组复制。 |
| 643 | 取当前原始数组。 |
| 644 | 区起点按区长与序号的乘积得到，两段相邻。 |
| 645 | 复制到本区 Contents。 |
| 646 | 目标从头开始。 |
| 647 | 复制整段，包括校验字。 |
| 648 | 结束循环体。 |
| 649 | 空行，仅排版，无执行效果。 |
| 650 | 返回两段内容，此处尚未判断校验是否通过。 |
| 651 | 结束读取器。 |
| 652 | 结束属性。两段合计只占整份转储的一半。 |

### DDR4 的聚合判定

[SPD/DDR4.cs L657-L667](https://github.com/1a2m3/SPD-Reader-Writer/blob/cf9bc8ee08962096db8c5727c0f0d339ccabc662/src/SpdReaderWriterCore/SPD/DDR4.cs#L657-L667)

| 行号 | 作用与适用边界 |
| ---: | --- |
| 657 | 声明总校验状态。 |
| 658 | 访问时即时计算。 |
| 659 | 遍历 Crc 属性实际返回的分区。 |
| 660 | 逐区执行 Validate，检查是否失败。 |
| 661 | 首个失败立即返回假，后续区尚未验证。 |
| 662 | 结束失败分支。 |
| 663 | 结束循环。 |
| 664 | 空行，仅排版，无执行效果。 |
| 665 | 只有所列区均未失败才给出真。未被识别的区不会改变结果。 |
| 666 | 结束读取器。 |
| 667 | 结束属性。单一布尔值无法说明失败发生在哪个区。 |

## 五、DDR5 如何识别与收录扩展

基础配置区与可选扩展区采用不同判据。先核对存在性属性，再看第一遍区数估算和第二遍复制过程。区块大小来自解码器的布局约定，不能当作每个物理设备的访问粒度。

### DDR5 的 XMP 存在性检查

[SPD/DDR5.cs L510-L512](https://github.com/1a2m3/SPD-Reader-Writer/blob/cf9bc8ee08962096db8c5727c0f0d339ccabc662/src/SpdReaderWriterCore/SPD/DDR5.cs#L510-L512)

| 行号 | 作用与适用边界 |
| ---: | --- |
| 510 | 声明 XMP 存在性属性。 |
| 511 | 比较预期位置与 XMP 标识。标识符合不等于版本、长度与 CRC 均已通过。 |
| 512 | 结束属性。 |

### XMP 分区元数据

[SPD/DDR5.cs L529-L530](https://github.com/1a2m3/SPD-Reader-Writer/blob/cf9bc8ee08962096db8c5727c0f0d339ccabc662/src/SpdReaderWriterCore/SPD/DDR5.cs#L529-L530)

| 行号 | 作用与适用边界 |
| ---: | --- |
| 529 | 设置候选区长度为 64 字节。 |
| 530 | 给出该扩展的固定起点，未从模组动态协商。 |

### DDR5 的 EXPO 存在性检查

[SPD/DDR5.cs L539-L541](https://github.com/1a2m3/SPD-Reader-Writer/blob/cf9bc8ee08962096db8c5727c0f0d339ccabc662/src/SpdReaderWriterCore/SPD/DDR5.cs#L539-L541)

| 行号 | 作用与适用边界 |
| ---: | --- |
| 539 | 声明 EXPO 存在性属性。 |
| 540 | 比较固定位置与预期 EXPO 标识，尚未验证内容。 |
| 541 | 结束属性。 |

### EXPO 分区元数据

[SPD/DDR5.cs L547-L548](https://github.com/1a2m3/SPD-Reader-Writer/blob/cf9bc8ee08962096db8c5727c0f0d339ccabc662/src/SpdReaderWriterCore/SPD/DDR5.cs#L547-L548)

| 行号 | 作用与适用边界 |
| ---: | --- |
| 547 | 设置扩展区长度为 128 字节。 |
| 548 | 给出扩展起点。该位置与 XMP 候选扫描的范围存在重叠。 |

### XMP 标记类型

[Spd.cs L708](https://github.com/1a2m3/SPD-Reader-Writer/blob/cf9bc8ee08962096db8c5727c0f0d339ccabc662/src/SpdReaderWriterCore/Spd.cs#L708)

| 行号 | 作用与适用边界 |
| ---: | --- |
| 708 | XMP 使用固定的字节对。前缀相符只可充当候选识别条件。 |

### EXPO 标记类型

[Spd.cs L718](https://github.com/1a2m3/SPD-Reader-Writer/blob/cf9bc8ee08962096db8c5727c0f0d339ccabc662/src/SpdReaderWriterCore/Spd.cs#L718)

| 行号 | 作用与适用边界 |
| ---: | --- |
| 718 | EXPO 采用 ASCII 名称标记，比较通过也不代表记录完整。 |

### 识别扩展的数组匹配方法

[Data.cs L886-L914](https://github.com/1a2m3/SPD-Reader-Writer/blob/cf9bc8ee08962096db8c5727c0f0d339ccabc662/src/SpdReaderWriterCore/Data.cs#L886-L914)

| 行号 | 作用与适用边界 |
| ---: | --- |
| 886 | 泛型匹配函数接收来源、模式及指定位置。 |
| 887 | 空行，仅排版，无执行效果。 |
| 888 | 检查来源是否为 null。 |
| 889 | 缺失时抛异常。 |
| 890 | 结束来源检查。 |
| 891 | 空行，仅排版，无执行效果。 |
| 892 | 检查模式是否为 null。 |
| 893 | 缺失时抛异常。 |
| 894 | 结束模式检查。 |
| 895 | 空行，仅排版，无执行效果。 |
| 896 | 检查模式是否长于整份来源。 |
| 897 | 拒绝尺寸超过来源的模式。 |
| 898 | 结束总长检查。 |
| 899 | 空行，仅排版，无执行效果。 |
| 900 | 检查指定位置之后是否剩有完整模式长度。这里使用的固定位置均为非负且足够小。 |
| 901 | 不足则抛越界异常。 |
| 902 | 结束剩余空间检查。 |
| 903 | 空行，仅排版，无执行效果。 |
| 904 | 创建与模式等长的临时片段。 |
| 905 | 空行，仅排版，无执行效果。 |
| 906 | 调用区间复制。 |
| 907 | 指定来源数组。 |
| 908 | 指定本次比较的起点。 |
| 909 | 选择临时片段作为目标。 |
| 910 | 从临时片段开头放置。 |
| 911 | 复制模式长度的内容。 |
| 912 | 空行，仅排版，无执行效果。 |
| 913 | 把小片段和模式交给 CompareArray。不会验证标记之外的扩展内容。 |
| 914 | 结束匹配函数。 |

### DDR5 先估算返回区数

[SPD/DDR5.cs L306-L330](https://github.com/1a2m3/SPD-Reader-Writer/blob/cf9bc8ee08962096db8c5727c0f0d339ccabc662/src/SpdReaderWriterCore/SPD/DDR5.cs#L306-L330)

| 行号 | 作用与适用边界 |
| ---: | --- |
| 306 | 声明返回 CRC 区数组的属性。 |
| 307 | 进入读取器。 |
| 308 | 注释标出基础配置、颗粒及模组参数。 |
| 309 | 初始只计一个基础区。 |
| 310 | 空行，仅排版，无执行效果。 |
| 311 | 注释说明按条件计入 EXPO。 |
| 312 | 检查 EXPO 标识。 |
| 313 | 标识匹配则额外计一区。 |
| 314 | 结束 EXPO 统计。 |
| 315 | 空行，仅排版，无执行效果。 |
| 316 | 注释说明 XMP 还可能有一个头与至多五个配置。 |
| 317 | 检查 XMP 标识。 |
| 318 | 空行，仅排版，无执行效果。 |
| 319 | 注释提示以下计入头部。 |
| 320 | 为头部增加一个名额。 |
| 321 | 空行，仅排版，无执行效果。 |
| 322 | 注释提示以下枚举配置。 |
| 323 | 从零至五共检查六个候选位置，包含头部。 |
| 324 | 按固定步长抽查各候选首字节是否符合预期标记。 |
| 325 | 符合则计入一个候选区，未检查完整载荷。 |
| 326 | 结束候选条件。 |
| 327 | 结束候选遍历。 |
| 328 | 结束 XMP 统计。 |
| 329 | 空行，仅排版，无执行效果。 |
| 330 | 根据预估数量分配数组。此时只确定了数量。 |

### DDR5 复制基础区和准备扩展扫描

[SPD/DDR5.cs L332-L350](https://github.com/1a2m3/SPD-Reader-Writer/blob/cf9bc8ee08962096db8c5727c0f0d339ccabc662/src/SpdReaderWriterCore/SPD/DDR5.cs#L332-L350)

| 行号 | 作用与适用边界 |
| ---: | --- |
| 332 | 注释说明先处理基础校验。 |
| 333 | 基础区长 512 字节，包含末尾校验字。 |
| 334 | 分配结果首项的内容缓冲。 |
| 335 | 空行，仅排版，无执行效果。 |
| 336 | 使用从起始处复制的重载。 |
| 337 | 取当前共享输入。 |
| 338 | 目标为基础区缓冲。 |
| 339 | 复制整段，长度取目标大小。 |
| 340 | 空行，仅排版，无执行效果。 |
| 341 | 存在额外名额时才搜索扩展。 |
| 342 | 空行，仅排版，无执行效果。 |
| 343 | 结果编号从第二个元素开始。 |
| 344 | 候选扫描计数单独记录。 |
| 345 | 空行，仅排版，无执行效果。 |
| 346 | 按已收录结果数判断结束，不能将该计数等同扫描次数。 |
| 347 | 空行，仅排版，无执行效果。 |
| 348 | 以固定步长计算本轮候选位置。 |
| 349 | 先推进扫描计数，因此被跳过的候选也消耗一个位置。 |
| 350 | 空行，仅排版，无执行效果。 |

### DDR5 按候选标记收录分区

[SPD/DDR5.cs L351-L376](https://github.com/1a2m3/SPD-Reader-Writer/blob/cf9bc8ee08962096db8c5727c0f0d339ccabc662/src/SpdReaderWriterCore/SPD/DDR5.cs#L351-L376)

| 行号 | 作用与适用边界 |
| ---: | --- |
| 351 | 注释标出 XMP 条件。 |
| 352 | 先判定 XMP 标识，再接受有配置标志的候选或头部位置。 |
| 353 | 分配一个 XMP 长度的内容区。 |
| 354 | 结束 XMP 分支。 |
| 355 | 注释标出 EXPO 条件。 |
| 356 | 仅在上一分支未选中且 EXPO 标识与预期位置相符时进入。 |
| 357 | 分配一个 EXPO 长度的内容区。 |
| 358 | 结束 EXPO 分支。 |
| 359 | 两项条件均未命中。 |
| 360 | 跳过此候选，不增加已收录数。 |
| 361 | 结束未命中分支。 |
| 362 | 空行，仅排版，无执行效果。 |
| 363 | 开始复制命中的候选。 |
| 364 | 读取当前原始数组。 |
| 365 | 从刚计算的候选起点读取。 |
| 366 | 复制到当前结果项。 |
| 367 | 目标写到缓冲区首部。 |
| 368 | 长度取所选格式的缓冲大小。 |
| 369 | 空行，仅排版，无执行效果。 |
| 370 | 完成复制后才推进已收录数。 |
| 371 | 结束本轮扫描。 |
| 372 | 结束扩展处理。 |
| 373 | 空行，仅排版，无执行效果。 |
| 374 | 返回基础区和识别出的扩展区。 |
| 375 | 结束读取器。 |
| 376 | 结束属性。未对所有用户自定义区作覆盖保证。 |

### DDR5 的聚合判定

[SPD/DDR5.cs L381-L391](https://github.com/1a2m3/SPD-Reader-Writer/blob/cf9bc8ee08962096db8c5727c0f0d339ccabc662/src/SpdReaderWriterCore/SPD/DDR5.cs#L381-L391)

| 行号 | 作用与适用边界 |
| ---: | --- |
| 381 | 声明总校验状态。 |
| 382 | 访问时即时计算。 |
| 383 | 遍历 Crc 属性实际返回的分区。 |
| 384 | 逐区执行 Validate，检查是否失败。 |
| 385 | 首个失败立即返回假，后续区尚未验证。 |
| 386 | 结束失败分支。 |
| 387 | 结束循环。 |
| 388 | 空行，仅排版，无执行效果。 |
| 389 | 只有所列区均未失败才给出真。未被识别的区不会改变结果。 |
| 390 | 结束读取器。 |
| 391 | 结束属性。单一布尔值无法说明失败发生在哪个区。 |

## 六、分区校验值的计算与比较

一个 CRC 区含待校验的正文和末尾两个存储字节。程序先重算正文的 CRC，再与原值比较。这里核对的是传输或存储差错检测逻辑，不能据此认证数据的来源。

### 公共校验结构与 Validate

[Spd.cs L535-L543](https://github.com/1a2m3/SPD-Reader-Writer/blob/cf9bc8ee08962096db8c5727c0f0d339ccabc662/src/SpdReaderWriterCore/Spd.cs#L535-L543)

| 行号 | 作用与适用边界 |
| ---: | --- |
| 535 | 定义一个包含校验数据的结构。 |
| 536 | Contents 同时保存正文与尾部校验字。 |
| 537 | 从末尾排除两个字节后，以 0x1021 为多项式参数计算 CRC。调用时会重新计算，输入须至少两个字节。 |
| 538 | 空行，仅排版，无执行效果。 |
| 539 | 开始文档注释。 |
| 540 | 文档说明用途为核对校验值。 |
| 541 | 结束摘要。 |
| 542 | 文档描述布尔返回值，适用范围限于本区内容。 |
| 543 | 把最后一个字节作为高八位，倒数第二个作为低八位，合成小端存储值，与重算值比较。没有独立的真实性检验。 |

### 截取校验数据的辅助方法与本次分支

[Data.cs L960-L981](https://github.com/1a2m3/SPD-Reader-Writer/blob/cf9bc8ee08962096db8c5727c0f0d339ccabc662/src/SpdReaderWriterCore/Data.cs#L960-L981)

| 行号 | 作用与适用边界 |
| ---: | --- |
| 960 | 声明按目标长度截取数组的泛型函数。 |
| 961 | 空行，仅排版，无执行效果。 |
| 962 | 检查数组引用是否为空。 |
| 963 | 空引用抛出参数异常。 |
| 964 | 结束空值分支。 |
| 965 | 空行，仅排版，无执行效果。 |
| 966 | 判断是否保持长度。 |
| 967 | 等长时复用原数组。此处调用缩短两字节，不走该分支。 |
| 968 | 结束等长分支。 |
| 969 | 空行，仅排版，无执行效果。 |
| 970 | 检查目标长度是否过大。 |
| 971 | 拒绝比原数组更长的请求。 |
| 972 | 结束过长分支。 |
| 973 | 空行，仅排版，无执行效果。 |
| 974 | 分配新数组，调用方须保证长度非负。 |
| 975 | 空行，仅排版，无执行效果。 |
| 976 | 判断本次是否从末尾截短。 |
| 977 | 从源数组开头复制。 |
| 978 | 指定源为输入数组。 |
| 979 | 目标为新数组。 |
| 980 | 保留指定长度的前缀，尾部不进入计算。 |
| 981 | 结束本次命中的分支。未选的另一分支不属于本次调用。 |

### 返回供 CRC 使用的前缀

[Data.cs L991-L992](https://github.com/1a2m3/SPD-Reader-Writer/blob/cf9bc8ee08962096db8c5727c0f0d339ccabc662/src/SpdReaderWriterCore/Data.cs#L991-L992)

| 行号 | 作用与适用边界 |
| ---: | --- |
| 991 | 返回新数组。 |
| 992 | 结束辅助函数。 |

### 逐比特计算循环冗余校验

[Data.cs L36-L48](https://github.com/1a2m3/SPD-Reader-Writer/blob/cf9bc8ee08962096db8c5727c0f0d339ccabc662/src/SpdReaderWriterCore/Data.cs#L36-L48)

| 行号 | 作用与适用边界 |
| ---: | --- |
| 36 | 声明输入为字节数组和多项式参数，返回 16 位无符号数。 |
| 37 | 空行，仅排版，无执行效果。 |
| 38 | 初始余数为零。 |
| 39 | 空行，仅排版，无执行效果。 |
| 40 | 逐字节顺序处理。 |
| 41 | 将当前字节左移八位，再与余数异或。 |
| 42 | 每个字节处理八轮。 |
| 43 | 依据移位前最高位决定是否异或多项式，结果转换回 16 位。在默认未检查溢出的整型上下文保留低 16 位。 |
| 44 | 结束单字节内的轮次。 |
| 45 | 结束数组遍历。 |
| 46 | 空行，仅排版，无执行效果。 |
| 47 | 直接返回余数，无额外末次异或。 |
| 48 | 结束方法。不能仅凭多项式名称判断与别的库兼容。 |

### 读取最高位的辅助方法

[Data.cs L100-L109](https://github.com/1a2m3/SPD-Reader-Writer/blob/cf9bc8ee08962096db8c5727c0f0d339ccabc662/src/SpdReaderWriterCore/Data.cs#L100-L109)

| 行号 | 作用与适用边界 |
| ---: | --- |
| 100 | 声明数值对象和位序参数。 |
| 101 | 空行，仅排版，无执行效果。 |
| 102 | 检查输入属于数值类型。 |
| 103 | 类型不符时抛异常。 |
| 104 | 结束类型检查。 |
| 105 | 空行，仅排版，无执行效果。 |
| 106 | 将数值转换为宽整数，按原类型位宽保留相应位。 |
| 107 | 空行，仅排版，无执行效果。 |
| 108 | 右移后取最低位并做布尔比较。此处调用者选择第 15 位，编号从零开始。 |
| 109 | 结束方法。 |

## 七、独立复算和解释边界

对照 [Python 标准库 `binascii.crc_hqx` 的说明](https://docs.python.org/3/library/binascii.html#binascii.crc_hqx)，使用初值零，对以下纯合成字节序列分别执行标准库计算和从上游控制流独立转述的逐位计算。表内长度只计参与计算的正文，没有附加校验字。此试验未启动 C# 程序，检验的是复述的算法参数及运算方向。

| 合成输入 | 长度（字节） | 逐位计算 | 标准库 |
| --- | ---: | --- | --- |
| ASCII 文本 `123456789` | 9 | `31C3` | `31C3` |
| 全零 | 126 | `0000` | `0000` |
| 全零 | 510 | `0000` | `0000` |
| 首字节取 1，其余为零 | 126 | `407E` | `407E` |
| 首字节取 1，其余为零 | 510 | `5B41` | `5B41` |

这五个例子在两种计算中一致。两个全零样本说明了一个容易误读的情形。若正文和存储值都为零，区块可以在算术上通过 CRC 检查。上层仍需独立判断数据是否缺失。这里讨论的是单个区块，不能将全零整份文件视为通过了代际识别。

DDR4 读取器固定检查两个区，DDR5 读取器检查基础区并尝试识别特定扩展。上面核读的两个序列号属性取得的制造信息均不属于这些校验区。只显示一个绿色状态，读者就难以区分文件一致性、区块完整性和来源可信度。适合研究复核的记录应分别保留数据来源、格式判定、实际参与校验的区名、每区结果和读取异常。若两次读取均失败，则结论为缺少可比证据。

本附录未核读物理设备访问层、扩展格式的全部标准条款或特定平台的驱动路径。仅凭这四个文件，不能解释某台机器上的 Windows 与 WinPE 差异，也不能将平台差异归因于操作系统日志。
