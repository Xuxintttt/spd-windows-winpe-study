# 附录　同一块 SSD 在 Windows 和 WinPE 中为何可能表现不同

**一块 SSD 是否承载当前系统，与驱动是否支持某项维护功能，是两个独立问题。** 即使观察到普通 Windows 下失败、WinPE 下成功，单凭这两个结果也无法区分原因。本研究没有取得对应实盘的确切型号、固件版本、写入失败返回码或同机对照日志，也没有对实体 SSD 做写入实验。以下讨论可检验的机制。

## 运行环境与磁盘角色

这里用“系统盘”指承载当前运行系统的物理盘。一个物理盘可以有多个卷。普通 Windows 可以运行在另一块盘上。从外部介质启动的 [WinPE 可以完全在内存中运行](https://learn.microsoft.com/zh-cn/windows-hardware/manufacture/desktop/winpe-intro?view=windows-11)，此时内置 SSD 可以作为数据盘。两个环境都可能挂载目标卷并打开文件。

若维护软件要求独占某个卷，卷的用途就很重要。微软说明，系统卷、包含分页文件的卷，或仍有文件打开的卷，均会使[标准卷锁定请求失败](https://learn.microsoft.com/en-us/windows/win32/api/winioctl/ni-winioctl-fsctl_lock_volume)。这一约束仅能解释确实依赖该请求的操作。看到系统盘正在使用，不能推断控制器拒绝了所有维护请求。

## 能看到设备，能否完成维护

普通文件读写通常经过文件系统、存储类驱动、端口驱动和适配具体控制器的驱动。设备管理请求可能从这条链的不同位置进入。若安装环境缺少适配的控制器驱动，甚至可能看不到盘。反过来，能读取型号也只证明查询成功。参见[微软存储驱动架构](https://learn.microsoft.com/en-us/windows-hardware/drivers/storage/storage-driver-architecture)和 [Intel 的设备识别案例](https://www.intel.com/content/www/us/en/support/articles/000091139/technologies/intel-rapid-storage-technology-intel-rst.html)。

微软的 [StorNVMe 支持矩阵](https://learn.microsoft.com/en-us/windows-hardware/drivers/storage/stornvme-command-set-support)将部分请求标为仅支持 WinPE，有些限制还与系统版本、调用接口有关。因此，即便目标盘在两边都是数据盘，驱动提供的功能仍可能不同。该矩阵仅适用于相应驱动和接口，不能据此断言某款第三方工具触发了这些限制。

## 设备复位与证据边界

微软以[受支持的固件更新](https://learn.microsoft.com/en-us/windows-server/storage/update-firmware)为例说明，设备暂存固件期间通常仍可处理读写，激活时的内部复位则可能短暂中断输入输出。此时同一设备上的其他卷也可能受影响。如果运行中的系统依赖该设备，潜在影响更大。这解释了维护人员为什么关心目标盘的角色，却不能证明某次失败发生在复位阶段。

[慧荣的产品资料](https://www.siliconmotion.com/download/3H8/a/SM2263ENXT_PB_EN.pdf)说明 SM2263XT 是一款 PCIe NVMe 主控。主控型号不足以确定成品盘固件的行为。静态检查中出现的复位提示也只能说明软件包含相关文本，无法证明程序执行了相应分支。

后续只读对照应同时记录设备与固件版本、当前系统依赖哪些卷、控制器与驱动版本，以及首次出现差异的环节和原始错误信息。若两次观察同时更换了操作系统、驱动和系统盘角色，应保留多种解释。事件数量不能代替设备的返回状态，虚拟机中的日志结果也不能验证实体主控的行为。
