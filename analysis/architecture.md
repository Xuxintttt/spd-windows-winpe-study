# 补充材料｜SPD-RW 的 Windows 主机端读取路径

**研究问题**　上游命令行程序在读取 SPD 时，是否要求主机必须启动到 Windows PE？

**静态证据支持的结论**　所查 C# 代码使用 Windows 身份、.NET Framework 和串口等机制。程序先按设备类别分流。主板 SMBus 分支显式检查当前身份的管理员角色，外接设备分支检查连接、固件版本和应答。所选读取路径未见必须进入 WinPE 的条件。普通 Windows 因而是合理的候选运行环境。仅靠这些代码，无法确认某一主板可读、任意 WinPE 镜像都能运行，或两种环境的审计记录等同。

## 1　材料及可复核范围

本文固定 [1a2m3/SPD-Reader-Writer 提交 cf9bc8ee08962096db8c5727c0f0d339ccabc662](https://github.com/1a2m3/SPD-Reader-Writer/commit/cf9bc8ee08962096db8c5727c0f0d339ccabc662)。[递归文件树](https://api.github.com/repos/1a2m3/SPD-Reader-Writer/git/trees/cf9bc8ee08962096db8c5727c0f0d339ccabc662?recursive=1) 返回的未截断结果含 65 个文件对象。[源代码目录](https://github.com/1a2m3/SPD-Reader-Writer/tree/cf9bc8ee08962096db8c5727c0f0d339ccabc662/src) 含 24 个 C# 文件和一份构建脚本。逐份取回这 25 个文件，按原始字节核对 Git blob 标识，均与树中对应项相符。

该快照没有提供可据以完整重建图形界面的源文件集合。[README 第 5、9 行](https://github.com/1a2m3/SPD-Reader-Writer/blob/cf9bc8ee08962096db8c5727c0f0d339ccabc662/README.md#L5-L9)是界面截图引用。树中未见独立 GUI 项目、窗体源文件或 GUI 构建目标。脚本中还有一个在文件树中找不到的源文件目录。因此，本文只追踪公开 CLI 和核心库，不能据此说明某一发行包的 GUI 事件如何处理，更不能把其他软件或本文独立的 C++ 观测程序当成这份 CLI 的运行证据。

对上述 25 个文件进行不区分大小写的字面检索，未发现 `WinPE`、`Windows PE` 或 `MiniNT`。这只是补充性的阴性证据，不能排除底层组件存在其他环境限制。下文按固定提交的物理行号注释所选片段，行号从 1 开始，空行也计入。各小节链接均可直接打开对应代码范围。

## 2　语言、构建目标和运行时

### 构建脚本　[make.cmd · 3–4](https://github.com/1a2m3/SPD-Reader-Writer/blob/cf9bc8ee08962096db8c5727c0f0d339ccabc662/src/make.cmd#L3-L4)

| 行 | 说明 |
|---:|---|
| 3 | 第一个编译目标使用 C# 编译器生成面向 x86 的核心库。输入包括核心代码、SPD 解析代码以及一个名为 Driver 的目录通配符。当前树中未见最后这个子目录。 |
| 4 | 第二个编译目标同样面向 x86，输出命令行程序并引用前一行的核心库。该行没有定义 GUI 目标。 |

### 核心库目标框架　[AssemblyAttributes.cs · 1–3](https://github.com/1a2m3/SPD-Reader-Writer/blob/cf9bc8ee08962096db8c5727c0f0d339ccabc662/src/SpdReaderWriterCore/AssemblyAttributes.cs#L1-L3)

| 行 | 说明 |
|---:|---|
| 1 | 导入基础类型所在的命名空间。 |
| 2 | 导入反射相关类型所在的命名空间。 |
| 3 | 以程序集属性声明 .NET Framework 4.0。这是框架目标，不能据此推知编译器版本或某次发行构建是否成功。 |

### 入口依赖　[Program.cs · 12–16](https://github.com/1a2m3/SPD-Reader-Writer/blob/cf9bc8ee08962096db8c5727c0f0d339ccabc662/src/SpdReaderWriter/Program.cs#L12-L16)

| 行 | 说明 |
|---:|---|
| 12 | 导入控制台与基础类型。 |
| 13 | 导入调试和进程诊断相关类型。 |
| 14 | 导入文件与流类型。 |
| 15 | 导入项目的核心库类型。 |
| 16 | 导入项目属性与资源所在的命名空间。 |

此处的 x86 指主机程序的构建目标。微软的 [WinPE 概述与限制](https://learn.microsoft.com/zh-cn/windows-hardware/manufacture/desktop/winpe-intro?view=windows-11)说明原生 WinPE 不支持跨体系结构运行应用。[WinPE-NetFx](https://learn.microsoft.com/en-us/windows-hardware/manufacture/desktop/winpe-add-packages--optional-components-reference?view=windows-11) 也只提供一部分框架功能。不能根据另一份 x64 原生程序的成功，推断该 x86 托管程序可以在同一镜像运行。

## 3　启动默认行为与读请求分派

### 入口与默认显示　[Program.cs · 64–74](https://github.com/1a2m3/SPD-Reader-Writer/blob/cf9bc8ee08962096db8c5727c0f0d339ccabc662/src/SpdReaderWriter/Program.cs#L64-L74)

| 行 | 说明 |
|---:|---|
| 64 | 进入 CLI 的 Main，接收参数数组。 |
| 65 | 空行，分隔入口与状态初始化。 |
| 66 | 将原始参数保存在类字段中。 |
| 67 | 空行。 |
| 68 | 从参数集合求静默显示标志，未指定时为假。 |
| 69 | 从参数集合求彩色显示标志，未指定时为真。 |
| 70 | 只有存在第四项且其形式满足判断时，才把它当作候选文件路径。否则保留空字符串。 |
| 71 | 空行。 |
| 72 | 打印程序标题及版本信息。 |
| 73 | 空行。 |
| 74 | 检查是否有参数。有参数时才进入命令分派路径。 |

### 无参数时显示帮助　[Program.cs · 84–94](https://github.com/1a2m3/SPD-Reader-Writer/blob/cf9bc8ee08962096db8c5727c0f0d339ccabc662/src/SpdReaderWriter/Program.cs#L84-L94)

| 行 | 说明 |
|---:|---|
| 84 | 带参数分支调用命令解析器。 |
| 85 | 结束带参数分支。 |
| 86 | 进入无参数分支。 |
| 87 | 打印帮助。该分支没有调用读取函数。 |
| 88 | 结束分支。 |
| 89 | 空行。 |
| 90 | 注释说明等待输入的目的。 |
| 91 | 带参数且未附加调试器时直接返回。 |
| 92 | 其余情况显示等待提示。 |
| 93 | 等待控制台输入。无参数时停留在帮助页，不能据此判定硬件访问阻塞。 |
| 94 | 结束 Main。 |

### 读取分支　[Program.cs · 180–182](https://github.com/1a2m3/SPD-Reader-Writer/blob/cf9bc8ee08962096db8c5727c0f0d339ccabc662/src/SpdReaderWriter/Program.cs#L180-L182)

| 行 | 说明 |
|---:|---|
| 180 | 命令分派器匹配读取请求。 |
| 181 | 调用 ReadEeprom。 |
| 182 | 退出这一分支。 |

### 外接设备与主板分流　[Program.cs · 351–367](https://github.com/1a2m3/SPD-Reader-Writer/blob/cf9bc8ee08962096db8c5727c0f0d339ccabc662/src/SpdReaderWriter/Program.cs#L351-L367)

| 行 | 说明 |
|---:|---|
| 351 | 检查设备描述是否以串口名称前缀开头。这里的分类依据是设备参数。 |
| 352 | 空行。 |
| 353 | 调用外接设备连接检查。 |
| 354 | 空行。 |
| 355 | 获取显示用设备名称。 |
| 356 | 在设备对象中选择本次读取的目标。 |
| 357 | 空行。 |
| 358 | 以对象报告的最大长度为上界，按固定块长迭代。 |
| 359 | 调用外接设备对应的读取重载，将结果拼接到本次缓冲区。 |
| 360 | 结束循环。 |
| 361 | 空行。 |
| 362 | 断开外接设备。 |
| 363 | 结束外接设备分支。 |
| 364 | 进入主板 SMBus 分支。 |
| 365 | 检查当前 Windows 身份是否具有管理员角色。 |
| 366 | 未满足条件时以访问异常终止这一读取分支。 |
| 367 | 结束身份检查。 |

### 主板读取前提　[Program.cs · 369–384](https://github.com/1a2m3/SPD-Reader-Writer/blob/cf9bc8ee08962096db8c5727c0f0d339ccabc662/src/SpdReaderWriter/Program.cs#L369-L384)

| 行 | 说明 |
|---:|---|
| 369 | 构造 SMBus 对象，构造函数触发初始化。 |
| 370 | 空行。 |
| 371 | 解析并选择调用者指定的总线。 |
| 372 | 检查目标设备是否应答。 |
| 373 | 应答后在对象上选中目标。 |
| 374 | 结束应答成功分支。 |
| 375 | 进入未应答分支。 |
| 376 | 目标未找到时抛出访问异常。与第 366 行同属访问异常，失败原因不同。 |
| 377 | 结束应答判断。 |
| 378 | 空行。 |
| 379 | 生成设备和总线显示名称。 |
| 380 | 空行。 |
| 381 | 根据该对象的最大长度，按固定块长迭代。 |
| 382 | 调用主板对应的读取重载，并拼接返回数据。 |
| 383 | 结束循环。 |
| 384 | 结束主板分支。 |

### Windows 身份判定　[Core.cs · 63–74](https://github.com/1a2m3/SPD-Reader-Writer/blob/cf9bc8ee08962096db8c5727c0f0d339ccabc662/src/SpdReaderWriterCore/Core.cs#L63-L74)

| 行 | 说明 |
|---:|---|
| 63 | 定义返回布尔值的角色检查方法。 |
| 64 | 空行。 |
| 65 | 进入可能发生异常的查询块。 |
| 66 | 获取当前 Windows 身份并限定其使用范围。 |
| 67 | 从身份构造 Windows 主体对象。 |
| 68 | 查询主体是否属于管理员角色。这一行没有检查启动介质或安装阶段。 |
| 69 | 结束身份对象的使用范围。 |
| 70 | 结束正常查询路径。 |
| 71 | 捕获身份查询中的异常。 |
| 72 | 查询失败也返回假。上层看到假时，无法区分角色不满足与身份查询失败。 |
| 73 | 结束异常处理。 |
| 74 | 结束判断方法。 |


## 4　设备接口只规定状态契约

### 共享设备接口　[IDevice.cs · 17–32](https://github.com/1a2m3/SPD-Reader-Writer/blob/cf9bc8ee08962096db8c5727c0f0d339ccabc662/src/SpdReaderWriterCore/IDevice.cs#L17-L32)

| 行 | 说明 |
|---:|---|
| 17 | 声明 IDevice 公共接口。 |
| 18 | 空行。 |
| 19 | 对外提供当前设备地址属性。该属性描述选择的通信目标。 |
| 20 | 暴露只读连接状态，具体含义由后端实现。 |
| 21 | 暴露后端认定的 SPD 最大长度。这个上界不能证明实际读取的字节数。 |
| 22 | 空行。 |
| 23 | 暴露可见地址集合，接口本身没有规定是否缓存。 |
| 24 | 空行。 |
| 25 | 定义连接返回值。 |
| 26 | 定义断开返回值。 |
| 27 | 空行。 |
| 28 | 定义枚举结果为字节数组。 |
| 29 | 空行。 |
| 30 | 声明对设备离线模式的查询。名称中的离线不表示主机处于 WinPE。 |
| 31 | 声明对目标应答状态的查询。 |
| 32 | 结束接口。接口没有定义通用块读取函数，具体读取由 Eeprom 类的不同重载承接。 |


## 5　SMBus 后端的状态和返回值

### 后端声明　[Smbus.cs · 25](https://github.com/1a2m3/SPD-Reader-Writer/blob/cf9bc8ee08962096db8c5727c0f0d339ccabc662/src/SpdReaderWriterCore/Smbus.cs#L25)

| 行 | 说明 |
|---:|---|
| 25 | Smbus 同时实现 IDevice 和 IDisposable，分别承担设备契约和资源释放职责。 |

### 构造与连接　[Smbus.cs · 115–121](https://github.com/1a2m3/SPD-Reader-Writer/blob/cf9bc8ee08962096db8c5727c0f0d339ccabc662/src/SpdReaderWriterCore/Smbus.cs#L115-L121)

| 行 | 说明 |
|---:|---|
| 115 | 默认构造函数直接调用 Connect，没有保存其布尔返回值。 |
| 116 | 空行。 |
| 117 | 打开 XML 文档摘要。 |
| 118 | 描述连接用途。 |
| 119 | 结束摘要。 |
| 120 | 文档以初始化是否成功解释布尔值。 |
| 121 | Connect 原样返回 Initialize 的结果。构造出对象本身不能代替这个结果。 |

### 公开状态　[Smbus.cs · 169–179](https://github.com/1a2m3/SPD-Reader-Writer/blob/cf9bc8ee08962096db8c5727c0f0d339ccabc662/src/SpdReaderWriterCore/Smbus.cs#L169-L179)

| 行 | 说明 |
|---:|---|
| 169 | 连接状态对外只读，由该类负责更新。 |
| 170 | 空行。 |
| 171 | 打开属性文档摘要。 |
| 172 | 说明属性代表可用总线集合。 |
| 173 | 结束摘要。 |
| 174 | 公开总线集合，属性只能由类内部重新赋值。 |
| 175 | 空行。 |
| 176 | 打开属性文档摘要。 |
| 177 | 说明下一个集合只针对选中的总线。 |
| 178 | 结束摘要。 |
| 179 | 公开该总线的设备地址集合。枚举到总线和枚举到设备是两项不同结果。 |

### 主板端的块读取　[Eeprom.cs · 43–56](https://github.com/1a2m3/SPD-Reader-Writer/blob/cf9bc8ee08962096db8c5727c0f0d339ccabc662/src/SpdReaderWriterCore/Eeprom.cs#L43-L56)

| 行 | 说明 |
|---:|---|
| 43 | 主板重载接收设备、起点和请求长度，返回字节数组。 |
| 44 | 空行。 |
| 45 | 显式判断请求长度是否为零。 |
| 46 | 零长度导致参数异常。 |
| 47 | 结束条件。 |
| 48 | 空行。 |
| 49 | 按请求长度分配结果数组。 |
| 50 | 空行。 |
| 51 | 按字节循环。 |
| 52 | 通过单字节重载取得当前值并存入数组。 |
| 53 | 结束循环。 |
| 54 | 空行。 |
| 55 | 返回收集到的数组。这里没有执行 SPD 数据结构的完整性校验。 |
| 56 | 结束块读取。 |

### 单字节调用点　[Eeprom.cs · 33](https://github.com/1a2m3/SPD-Reader-Writer/blob/cf9bc8ee08962096db8c5727c0f0d339ccabc662/src/SpdReaderWriterCore/Eeprom.cs#L33)

| 行 | 说明 |
|---:|---|
| 33 | 单字节重载将选中的目标和已处理的位置传给 Smbus.ReadByte，返回所得字节。 |

### 字节结果与异常路径　[Smbus.cs · 709–716](https://github.com/1a2m3/SPD-Reader-Writer/blob/cf9bc8ee08962096db8c5727c0f0d339ccabc662/src/SpdReaderWriterCore/Smbus.cs#L709-L716)

| 行 | 说明 |
|---:|---|
| 709 | 开始捕获本次读取异常。 |
| 710 | 调用内部执行方法，传入可被更新的请求对象。此处没有接收其布尔返回值。 |
| 711 | 直接返回对象中的输出字段。 |
| 712 | 结束正常路径。 |
| 713 | 捕获抛出的异常。 |
| 714 | 将异常转换为带读取位置上下文的 I/O 错误。 |
| 715 | 结束异常处理。 |
| 716 | 结束单字节方法。 |

### 与调用处相对照的返回契约　[Smbus.cs · 774–780](https://github.com/1a2m3/SPD-Reader-Writer/blob/cf9bc8ee08962096db8c5727c0f0d339ccabc662/src/SpdReaderWriterCore/Smbus.cs#L774-L780)

| 行 | 说明 |
|---:|---|
| 774 | 内部执行方法声明返回布尔值。 |
| 775 | 空行。 |
| 776 | 将相应执行区段置于互斥保护下。 |
| 777 | 空行。 |
| 778 | 判断平台是否未识别。 |
| 779 | 该分支返回假，无须抛出异常。 |
| 780 | 结束这一条件判断。 |

第 710 行的调用点只凭是否抛出异常区分正常返回与错误。第 779 行说明下层存在返回假的路径。**拿到一个字节不能单独证明一次总线事务成功。** 这里没有证明某一特定主机一定会进入该失败分支，更不能直接用它解释某张截图中的 CRC 告警。

## 6　Arduino 后端的连接与应答

### 串口依赖　[Arduino.cs · 16](https://github.com/1a2m3/SPD-Reader-Writer/blob/cf9bc8ee08962096db8c5727c0f0d339ccabc662/src/SpdReaderWriterCore/Arduino.cs#L16)

| 行 | 说明 |
|---:|---|
| 16 | 导入 .NET 的串口命名空间。此文件是 C# 主机侧实现，外接板的固件另列在仓库的 [firmware 目录](https://github.com/1a2m3/SPD-Reader-Writer/tree/cf9bc8ee08962096db8c5727c0f0d339ccabc662/firmware)。 |

### 后端声明　[Arduino.cs · 29](https://github.com/1a2m3/SPD-Reader-Writer/blob/cf9bc8ee08962096db8c5727c0f0d339ccabc662/src/SpdReaderWriterCore/Arduino.cs#L29)

| 行 | 说明 |
|---:|---|
| 29 | Arduino 同样实现 IDevice 与 IDisposable，允许上层使用共享的设备状态契约。 |

### 默认外接设备对象　[Program.cs · 42](https://github.com/1a2m3/SPD-Reader-Writer/blob/cf9bc8ee08962096db8c5727c0f0d339ccabc662/src/SpdReaderWriter/Program.cs#L42)

| 行 | 说明 |
|---:|---|
| 42 | 类字段以预设串口配置构造 Arduino 对象。这个构造动作和建立设备会话需要分别判断。 |

### 上述构造函数　[Arduino.cs · 51–53](https://github.com/1a2m3/SPD-Reader-Writer/blob/cf9bc8ee08962096db8c5727c0f0d339ccabc662/src/SpdReaderWriterCore/Arduino.cs#L51-L53)

| 行 | 说明 |
|---:|---|
| 51 | 选择只接收串口设置的构造函数。 |
| 52 | 保存配置。 |
| 53 | 结束构造函数，函数体没有打开串口。 |

### 连接状态的实际含义　[Arduino.cs · 722–731](https://github.com/1a2m3/SPD-Reader-Writer/blob/cf9bc8ee08962096db8c5727c0f0d339ccabc662/src/SpdReaderWriterCore/Arduino.cs#L722-L731)

| 行 | 说明 |
|---:|---|
| 722 | 声明只读连接状态属性。 |
| 723 | 进入取值函数。 |
| 724 | 开始异常保护。 |
| 725 | 要求串口对象存在，且其打开状态为真。该检查没有验证 SPD 数据。 |
| 726 | 结束正常取值路径。 |
| 727 | 捕获取值异常。 |
| 728 | 异常也报告未连接。 |
| 729 | 结束异常路径。 |
| 730 | 结束取值函数。 |
| 731 | 结束属性。 |

### 外接设备可用性　[Program.cs · 560–571](https://github.com/1a2m3/SPD-Reader-Writer/blob/cf9bc8ee08962096db8c5727c0f0d339ccabc662/src/SpdReaderWriter/Program.cs#L560-L571)

| 行 | 说明 |
|---:|---|
| 560 | 检查连接调用是否失败。 |
| 561 | 若失败则报告设备连接异常。 |
| 562 | 结束连接检查。 |
| 563 | 空行。 |
| 564 | 注释说明下一步核对固件版本。 |
| 565 | 比较设备报告版本和主机端要求的最低版本。 |
| 566 | 低于门槛时报告版本不满足。 |
| 567 | 结束版本检查。 |
| 568 | 空行。 |
| 569 | 检查设备是否通过独立应答测试。 |
| 570 | 应答失败时报告设备没有响应。 |
| 571 | 结束应答检查。 |

### 对接收数据的判定　[Arduino.cs · 1153–1177](https://github.com/1a2m3/SPD-Reader-Writer/blob/cf9bc8ee08962096db8c5727c0f0d339ccabc662/src/SpdReaderWriterCore/Arduino.cs#L1153-L1177)

| 行 | 说明 |
|---:|---|
| 1153 | 注释说明进入等待阶段。 |
| 1154 | 在配置的时间预算内等待数据就绪。 |
| 1155 | 等待失败则抛出超时异常。 |
| 1156 | 结束等待判断。 |
| 1157 | 空行。 |
| 1158 | 注释说明检查返回类型。 |
| 1159 | 判断收到的消息是否属于预期响应类型。 |
| 1160 | 类型不匹配则抛出数据格式异常。 |
| 1161 | 结束类型检查。 |
| 1162 | 空行。 |
| 1163 | 注释说明核验应答校验值。 |
| 1164 | 读取本次响应的完整性判定。 |
| 1165 | 校验不通过时抛出数据异常。 |
| 1166 | 结束校验分支。 |
| 1167 | 空行。 |
| 1168 | 注释说明返回内容。 |
| 1169 | 返回响应正文。 |
| 1170 | 结束正常路径。 |
| 1171 | 捕获上述异常。 |
| 1172 | 包装为 I/O 异常并带入原始消息。上层不能仅凭异常类别区分三类失败。 |
| 1173 | 结束异常路径。 |
| 1174 | 进入无论成败都执行的收尾段。 |
| 1175 | 替换本次响应缓存。 |
| 1176 | 重置数据就绪状态。 |
| 1177 | 结束收尾段。 |

### 校验范围　[Arduino.cs · 1441](https://github.com/1a2m3/SPD-Reader-Writer/blob/cf9bc8ee08962096db8c5727c0f0d339ccabc662/src/SpdReaderWriterCore/Arduino.cs#L1441)

| 行 | 说明 |
|---:|---|
| 1441 | 用本次响应正文计算校验值并与报文附带值比较。这里核验的是一份传输报文，不能代替完整 SPD 的分区 CRC 检查。 |


## 7　实验判读边界

研究记录应分开标明程序能否启动、设备能否连接、一次读取是否明确成功、返回长度是否完整、重复结果是否一致，以及各数据区的校验状态。任一项通过都不能替代其余项目。不同后端对连接状态和失败的表达也不相同。

仅从此快照可以得出启动环境并非所选逻辑的显式分流条件。要判断普通 Windows 和 WinPE 的效果是否相同，还需要可比的运行时、相同的硬件和同一测量任务。Windows 提供的固件清单与直接读取的 SPD 是不同数据来源。事件通道不可读取、读取成功但计数为零、事件无法归因到本程序也应分别报告。本文没有运行上游程序，没有测量硬件总线，没有依据源码推断具体系统的事件留存。
