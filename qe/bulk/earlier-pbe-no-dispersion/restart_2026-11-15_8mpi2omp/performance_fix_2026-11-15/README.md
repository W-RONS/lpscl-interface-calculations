# 842638 运行中核心绑定修复

2026-11-15 约 17:58–18:00，作业仍在 cpu034 运行，原配额 16 CPU / 32 GiB，8 MPI × 2 OpenMP。没有重新排队、停止或重启 QE。

## 发现和处理

修改前，8 个 MPI 主线程均限制在 CPU 0，主要 OpenMP 工作线程限制在 CPU 1。作业分配的 cpuset 实际为 `0-7,16-23`，对应 16 个不同物理核心。

使用 `taskset -apc`，将各 MPI 进程现存线程分别放入互不重叠的两核组：`0,1`、`2,3`、`4,5`、`6,7`、`16,17`、`18,19`、`20,21`、`22,23`。变更前的每个线程掩码和变更日志均已保留。没有改变 MPI 数、线程数、输入参数或检查点。

## 实测

CPU 使用率通过原计算 step_0 的 cgroup CPU 时间增量 / 墙钟时间 / 16 计算，排除了诊断 step。

| 采样 | 实际核当量 | 占 16 核比例 |
| --- | ---: | ---: |
| 修改前 5 秒 | 2.1647 | 13.529% |
| 修改后 30 秒 | 15.4752 | 96.720% |
| 第二次 30 秒复核 | 15.0967 | 94.354% |

第二次检查所有原线程仍保持各自两核组，PID 未变。日志已推进到当前离子步的 SCF iteration 3，作业为 RUNNING、Restarts=0。首次修改后采样时，计算 step 内存计费约 6.13 GiB；内存使用量随阶段变化，不以占满内存为目标。

`bulk.restart.in` 和 `restart.slurm` 的 SHA256 核验均通过。CPU 利用率提升不等同于相同比例的总耗时缩短，也不代表几何优化已经收敛。

## 适用范围和证据

本次只修改当前存活 QE 进程的 Linux CPU affinity。未修改 Slurm 配额及原提交脚本。后续阶段若重新启动 QE 进程，需在启动时设置正确绑定，不能依赖当前进程的手工修复自动传播。

- `resources.tsv`：修改前后资源采样。
- `verification_second.txt`：第二次采样、调度状态、线程掩码和计算日志。
- `thread_affinity_before.tsv`、`thread_affinity_after_30s.tsv`：逐线程记录。
- `rank_mapping.tsv`、`taskset_changes.log`：实际变更。
- `scientific_inputs_before.sha256`、`scientific_inputs_unchanged.txt`：输入未变证据。
- `apply_live_affinity.sh`：一次性执行脚本；有 APPLIED 标记后拒绝重复执行。

远程证据目录：`/archived-hpc/calculations/QE/2026-11-11_LPSCl_bulk_PBE_v1/restart_2026-11-15_8mpi2omp/performance_fix_2026-11-15`。
