# LPSCl 体相主动保存与 8 MPI × 2 线程续算

用户于 2026-11-15 明确选择第一种方案：请求 QE 主动保存退出，并保留原 MPI 分布，通过 OpenMP 增加资源。

## 当前结果

- 原作业 **828744** 于北京时间 **2026-11-15 10:12:46** 响应 lpscl_bulk.EXIT，日志包含 Program stopped by user request、写盘和 JOB DONE.；其 pw.x 步骤正常结束、退出码 0。
- 外层原脚本仍要求 BFGS 已收敛，故主动停机后批作业显示 FAILED/1。它不是强杀或 QE 崩溃，也不能称为优化完成；原始日志已保留。
- 保存前已完成约 104 个 BFGS 步；在电子自洽循环中停止，恢复情况需要以新运行日志为准。
- 已复制 **6.5G 检查点**至本服务器 checkpoint_backup/data，并逐文件 SHA-256 校验。含 8 份分布式波函数、混合数据、BFGS 历史、晶胞更新、XML、PAW 和电荷密度等。原 XML 可完整解析，52 原子、8 MPI、2 pools。
- 新作业 **842638** 已于北京时间 **2026-11-15 10:18:15** 启动，RUNNING。日志确认 8 MPI×2 线程、-nk 2，使用文件中的原子位置/晶胞、读取保存密度和波函数，并从 **SCF 第6轮、第15个k点**继续。BFGS历史文件已保留且备份；下一次离子步对历史的读取仍需以后续输出核对。

## 续算设置

同一 QE 7.6 可执行程序与环境，同一 prefix=lpscl_bulk、同一 outdir、**8 个 MPI、-nk 2**。每进程从 1 线程改为 **2 线程**，总 **16 核、32 GiB**；cpu1 分区、单节点、最长 7 天。OpenMP/MKL 线程数均为 2，CPU 绑定为 cores。

restart_mode='restart'。仅修正路径为同一原目录的绝对路径，将 max_seconds 设为 590000 秒，为 Slurm 时限保留约 4 小时余量。PBE、无色散、PAW、80/640 Ry、4×4×4 k 点、52 原子、136 能带、收敛条件、零目标外压和 BFGS 设置均保持原样。与当前分子 PBE-D3(BJ) 工作分开，不在续算时暗中更换方法。

新作业在启动前检查：旧作业已退出，EXIT 标记已消费，实时检查点仍匹配保存时的 SHA-256，输入哈希一致。只在这些检查通过后启动 QE。保留备份用于回退；运行使用原始 outdir，不会改写备份副本。

如果几何优化正常收敛，自动提取完整最终晶胞与 52 个坐标，再做独立前缀的最终 SCF。若再次主动停止、达到步数限制或未收敛，保留检查点并报告不完整，不生成整个流程完成标记。

## 文件

- bulk.restart.in、restart.slurm：实际续算输入与资源配置。
- input_change_audit.json、INPUT_SHA256SUMS：变化范围和输入校验。
- CLEAN_CHECKPOINT_VERIFIED、checkpoint_files_before_restart.txt：停止与保存文件核验。
- checkpoint_schema_before_restart.xml：备份 XML 的本地副本；完整 6.5G 备份在 HPC，不宣称已全量下载。
- submission_metadata.json、submission_scontrol.txt：提交记录和状态快照。
- 服务器 checkpoint_backup/SHA256SUMS、verification.log：完整检查点校验；原输出和原脚本也存入服务器备份目录。

保持 MPI 分布并增加线程是本次优先尝试路径；本次已确认电子自洽与结构状态读回，BFGS历史文件保留供后续离子步使用，不保证逐位相同的浮点轨迹或线性加速。按用户偏好，提交和必要启动核对后不持续监控。
