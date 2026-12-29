# 源码逐行结构索引

索引逐行记录所属声明、主语法角色和中文解释。选段的语义审读见[主机层](../analysis/architecture.md)、[比较与返回值](../analysis/comparison.md)和[字段与校验](../analysis/structure.md)。

C# 和固件主文件由 Tree-sitter 分析，以每行首个非空字符所在结构分类。一行有多个操作时只给一个主类。头文件按注释、宏划分，构建脚本按四行的作用标记。注释、空白与资源常量占用的行也计入。所属声明截取最内三层，不给空白行强行归属。结构标签用来定位原文，不能当作运行记录或人工审读结论。

| 上游原文 | 物理行 | 逐行注释 |
|---|---:|---|
| [firmware/SpdReaderWriter.ino](https://github.com/1a2m3/SPD-Reader-Writer/blob/cf9bc8ee08962096db8c5727c0f0d339ccabc662/firmware/SpdReaderWriter.ino) | 1445 | [TSV](SpdReaderWriter.ino.tsv) |
| [firmware/SpdReaderWriterSettings.h](https://github.com/1a2m3/SPD-Reader-Writer/blob/cf9bc8ee08962096db8c5727c0f0d339ccabc662/firmware/SpdReaderWriterSettings.h) | 21 | [TSV](SpdReaderWriterSettings.h.tsv) |
| [src/SpdReaderWriter/Example.cs](https://github.com/1a2m3/SPD-Reader-Writer/blob/cf9bc8ee08962096db8c5727c0f0d339ccabc662/src/SpdReaderWriter/Example.cs) | 180 | [TSV](Example.cs.tsv) |
| [src/SpdReaderWriter/Program.cs](https://github.com/1a2m3/SPD-Reader-Writer/blob/cf9bc8ee08962096db8c5727c0f0d339ccabc662/src/SpdReaderWriter/Program.cs) | 699 | [TSV](Program.cs.tsv) |
| [src/SpdReaderWriterCore/Arduino.cs](https://github.com/1a2m3/SPD-Reader-Writer/blob/cf9bc8ee08962096db8c5727c0f0d339ccabc662/src/SpdReaderWriterCore/Arduino.cs) | 1543 | [TSV](Arduino.cs.tsv) |
| [src/SpdReaderWriterCore/AssemblyAttributes.cs](https://github.com/1a2m3/SPD-Reader-Writer/blob/cf9bc8ee08962096db8c5727c0f0d339ccabc662/src/SpdReaderWriterCore/AssemblyAttributes.cs) | 3 | [TSV](AssemblyAttributes.cs.tsv) |
| [src/SpdReaderWriterCore/Core.cs](https://github.com/1a2m3/SPD-Reader-Writer/blob/cf9bc8ee08962096db8c5727c0f0d339ccabc662/src/SpdReaderWriterCore/Core.cs) | 76 | [TSV](Core.cs.tsv) |
| [src/SpdReaderWriterCore/Data.cs](https://github.com/1a2m3/SPD-Reader-Writer/blob/cf9bc8ee08962096db8c5727c0f0d339ccabc662/src/SpdReaderWriterCore/Data.cs) | 1170 | [TSV](Data.cs.tsv) |
| [src/SpdReaderWriterCore/DeviceId.cs](https://github.com/1a2m3/SPD-Reader-Writer/blob/cf9bc8ee08962096db8c5727c0f0d339ccabc662/src/SpdReaderWriterCore/DeviceId.cs) | 230 | [TSV](DeviceId.cs.tsv) |
| [src/SpdReaderWriterCore/Eeprom.cs](https://github.com/1a2m3/SPD-Reader-Writer/blob/cf9bc8ee08962096db8c5727c0f0d339ccabc662/src/SpdReaderWriterCore/Eeprom.cs) | 734 | [TSV](Eeprom.cs.tsv) |
| [src/SpdReaderWriterCore/IDevice.cs](https://github.com/1a2m3/SPD-Reader-Writer/blob/cf9bc8ee08962096db8c5727c0f0d339ccabc662/src/SpdReaderWriterCore/IDevice.cs) | 33 | [TSV](IDevice.cs.tsv) |
| [src/SpdReaderWriterCore/ISpd.cs](https://github.com/1a2m3/SPD-Reader-Writer/blob/cf9bc8ee08962096db8c5727c0f0d339ccabc662/src/SpdReaderWriterCore/ISpd.cs) | 30 | [TSV](ISpd.cs.tsv) |
| [src/SpdReaderWriterCore/IoPort.cs](https://github.com/1a2m3/SPD-Reader-Writer/blob/cf9bc8ee08962096db8c5727c0f0d339ccabc662/src/SpdReaderWriterCore/IoPort.cs) | 85 | [TSV](IoPort.cs.tsv) |
| [src/SpdReaderWriterCore/KernelDriver.cs](https://github.com/1a2m3/SPD-Reader-Writer/blob/cf9bc8ee08962096db8c5727c0f0d339ccabc662/src/SpdReaderWriterCore/KernelDriver.cs) | 1017 | [TSV](KernelDriver.cs.tsv) |
| [src/SpdReaderWriterCore/NativeFunctions.cs](https://github.com/1a2m3/SPD-Reader-Writer/blob/cf9bc8ee08962096db8c5727c0f0d339ccabc662/src/SpdReaderWriterCore/NativeFunctions.cs) | 685 | [TSV](NativeFunctions.cs.tsv) |
| [src/SpdReaderWriterCore/PciDevice.cs](https://github.com/1a2m3/SPD-Reader-Writer/blob/cf9bc8ee08962096db8c5727c0f0d339ccabc662/src/SpdReaderWriterCore/PciDevice.cs) | 451 | [TSV](PciDevice.cs.tsv) |
| [src/SpdReaderWriterCore/Resources.cs](https://github.com/1a2m3/SPD-Reader-Writer/blob/cf9bc8ee08962096db8c5727c0f0d339ccabc662/src/SpdReaderWriterCore/Resources.cs) | 1686 | [TSV](Resources.cs.tsv) |
| [src/SpdReaderWriterCore/SPD/DDR.cs](https://github.com/1a2m3/SPD-Reader-Writer/blob/cf9bc8ee08962096db8c5727c0f0d339ccabc662/src/SpdReaderWriterCore/SPD/DDR.cs) | 751 | [TSV](DDR.cs.tsv) |
| [src/SpdReaderWriterCore/SPD/DDR2.cs](https://github.com/1a2m3/SPD-Reader-Writer/blob/cf9bc8ee08962096db8c5727c0f0d339ccabc662/src/SpdReaderWriterCore/SPD/DDR2.cs) | 1380 | [TSV](DDR2.cs.tsv) |
| [src/SpdReaderWriterCore/SPD/DDR3.cs](https://github.com/1a2m3/SPD-Reader-Writer/blob/cf9bc8ee08962096db8c5727c0f0d339ccabc662/src/SpdReaderWriterCore/SPD/DDR3.cs) | 1039 | [TSV](DDR3.cs.tsv) |
| [src/SpdReaderWriterCore/SPD/DDR4.cs](https://github.com/1a2m3/SPD-Reader-Writer/blob/cf9bc8ee08962096db8c5727c0f0d339ccabc662/src/SpdReaderWriterCore/SPD/DDR4.cs) | 1026 | [TSV](DDR4.cs.tsv) |
| [src/SpdReaderWriterCore/SPD/DDR5.cs](https://github.com/1a2m3/SPD-Reader-Writer/blob/cf9bc8ee08962096db8c5727c0f0d339ccabc662/src/SpdReaderWriterCore/SPD/DDR5.cs) | 552 | [TSV](DDR5.cs.tsv) |
| [src/SpdReaderWriterCore/SPD/SDRAM.cs](https://github.com/1a2m3/SPD-Reader-Writer/blob/cf9bc8ee08962096db8c5727c0f0d339ccabc662/src/SpdReaderWriterCore/SPD/SDRAM.cs) | 673 | [TSV](SDRAM.cs.tsv) |
| [src/SpdReaderWriterCore/Smbus.cs](https://github.com/1a2m3/SPD-Reader-Writer/blob/cf9bc8ee08962096db8c5727c0f0d339ccabc662/src/SpdReaderWriterCore/Smbus.cs) | 1306 | [TSV](Smbus.cs.tsv) |
| [src/SpdReaderWriterCore/Spd.cs](https://github.com/1a2m3/SPD-Reader-Writer/blob/cf9bc8ee08962096db8c5727c0f0d339ccabc662/src/SpdReaderWriterCore/Spd.cs) | 721 | [TSV](Spd.cs.tsv) |
| [src/SpdReaderWriterCore/VendorId.cs](https://github.com/1a2m3/SPD-Reader-Writer/blob/cf9bc8ee08962096db8c5727c0f0d339ccabc662/src/SpdReaderWriterCore/VendorId.cs) | 24 | [TSV](VendorId.cs.tsv) |
| [src/make.cmd](https://github.com/1a2m3/SPD-Reader-Writer/blob/cf9bc8ee08962096db8c5727c0f0d339ccabc662/src/make.cmd) | 4 | [TSV](make.cmd.tsv) |

合计 27 个文件，17,564 个物理行。含 2,522 个空白行。
