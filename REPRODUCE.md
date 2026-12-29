# 复核说明

本文的可重复部分是固定代码快照的统计、选段覆盖、公开发行包的元数据、C# 语义模型和已知 CRC 向量。没有硬件写入试验。无需管理员权限、主板驱动或真实模组。

## 1　最快的离线检查

在本仓库根目录使用 Python 3.10 或更新版本运行以下命令。复核环境为 CPython 3.12。

```text
python tools/check.py
```

程序验证索引行号连续、各段的原文链接与释义表行号相符、覆盖不重叠、相对链接有目标、元数据摘要与预期一致，并复算五个合成 CRC 向量。它会核对随附 C# 输出的内容，但不会重新执行 C#，也不会访问网络。结构化检查无法决定自然语言解释是否正确，请对照每段的上游行链接。

## 2　按固定提交重建索引

[标签 20231210](https://api.github.com/repos/1a2m3/SPD-Reader-Writer/git/ref/tags/20231210)直接指向 [cf9bc8ee08962096db8c5727c0f0d339ccabc662](https://github.com/1a2m3/SPD-Reader-Writer/commit/cf9bc8ee08962096db8c5727c0f0d339ccabc662)。以这个提交的原始内容为准。将保留原始换行的源码根目录记作 SOURCE_ROOT。脚本只读取清单列出的 27 份文件，**不要运行上游的构建批处理**。Git 客户端自动进行换行转换会使散列不一致。

```text
python tools/check.py SOURCE_ROOT
python -m pip install -r tools/requirements.txt
python tools/line_index.py SOURCE_ROOT regenerated
git diff --no-index -- lines regenerated
```

示例中的 SOURCE_ROOT 是实际目录的占位符。生成目录应使用空目录。Git blob 校验用于对照公开文件树的标识，另以 SHA-256 核对原始文件。首次清单基于[固定版本递归树](https://api.github.com/repos/1a2m3/SPD-Reader-Writer/git/trees/cf9bc8ee08962096db8c5727c0f0d339ccabc662?recursive=1)，筛选 src 及 firmware 中的全部源码与构建文件。行数使用 Python bytes.splitlines()，末尾单独的行终止符不额外计一行。

## 3　发行文件的只读核对

样本为[官方发布页](https://github.com/1a2m3/SPD-Reader-Writer/releases/tag/20231210)的 20231210.zip，431,929 字节。完整包及每个成员的摘要见 [release.json](data/release.json)。复核脚本先检查大小与 SHA-256，再从内存中解析 PE 文件及托管元数据表，不调用上游代码。不要将其他版本或第三方重打包文件当作相同样本。

```text
python tools/release_inventory.py 20231210.zip observed.json
git diff --no-index -- data/release.json observed.json
```

32 位要求来自 [CorFlags 的 Requires32Bit 标志](https://learn.microsoft.com/en-us/dotnet/api/system.reflection.portableexecutable.corflags)，而非单看 PE 机器类型。托管程序集引用表和模块引用表只说明声明依赖。未核实何时装载、实际运行的驱动版本或调用次数。

## 4　输入状态的最小对照

[StateModel.cs](tools/StateModel.cs) 是独立编写的纯内存实验。它不导入 SPD-RW，不接受设备、文件或网络输入。使用 Windows .NET Framework 的 C# 编译器在独立目录编译这个源文件。复核用 csc.exe 的文件版本为 14.8.10001.0。以下示例假定编译器可从当前终端找到。

```text
csc /nologo /warnaserror /out:StateModel.exe tools/StateModel.cs
.\StateModel.exe
```

应得到与 [state.csv](data/state.csv) 一致的四行记录。这里验证的是状态存储位置造成的差异。没有把模型结果当成上游用户界面的实际复现。逐位 CRC 复算只检查[附录 B](analysis/structure.md)给出的五个固定输入，没有输出 SPD 数据文件。

## 5　版本差异

本次未把 [20231214](https://github.com/1a2m3/SPD-Reader-Writer/releases/tag/20231214) 的类型识别修复或 [20231217](https://github.com/1a2m3/SPD-Reader-Writer/releases/tag/20231217) 的多实例修复并入基础版本。多实例进程访问问题与同一进程中两个对象的静态存储问题不同，不能从后续发布说明推断本文模型已经在 GUI 中复现或修复。
