# LPSCl 体相 PBE-D3(BJ)：56 核、64 GiB

按 2026-11-16 用户要求新增独立体相优化。原无色散作业 **842638 保持运行**。新项目不写入原计算目录，不改写原检查点或 BFGS 历史。

## 初始结构和计算方法

从 842638 输出中只读提取第 **150** 个 BFGS 步对应的最后完整晶胞与 52 原子坐标块。快照为 `source_geometry.cards`，原子顺序及周期结构经本地核对。初始体积约 **1029.188 Å³**，最近周期原子距离约 **2.052 Å**。这只是新计算的初始猜测，不声明旧计算已完成优化。

- QE 7.6，PBE、PSLibrary 1.0.0 标量相对论 PAW，原 Li/P/S/Cl 赝势哈希全部一致。
- 加入 **D3(BJ)，三体项开启**：`vdw_corr='grimme-d3'`、`dftd3_version=4`、`dftd3_threebody=.true.`，与当前分子计算的色散设置一致。
- 标准倒空间 PAW 增广，`tqr=.false.`、`real_space=.false.`；80/640 Ry、4×4×4 k 点、中性闭壳层、固定占据、136 能带、Davidson。
- `vc-relax` 同时优化原子和晶胞；`cell_dofree='all'`，零目标外压。重新建立 BFGS 历史，不跨泛函设置续用旧检查点。
- 电子阈值 1e-8 Ry、几何能量阈值 1e-6 Ry、QE 力分量停止阈值 1.1668e-3 Ry/bohr，最终最大原子力范数 ≤0.03 eV/Å、压力阈值 0.5 kbar，最多 250 个新几何步。

## 资源和性能策略

单节点 **56 个物理核心、64 GiB、最长 7 天，cpu 分区**。cpu1 节点只有 40 核，不用于这个申请。一次只运行一个 QE 计算。

先在同一结构、同一方法上完成三个冷启动 SCF 的小规模性能比较，候选均使用全部 56 核：

| 候选 | MPI | 每进程线程 | k 点 pools |
|---|---:|---:|---:|
| mpi56_omp1_pool4 | 56 | 1 | 4 |
| mpi28_omp2_pool4 | 28 | 2 | 4 |
| mpi56_omp1_pool7 | 56 | 1 | 7 |

预计实际为 36 个 k 点；7 pools 的分组不能完全均分这些 k 点，因此是否值得采用以完整 SCF 实测为准。使用 `-ndiag 1` 保持小规模子空间矩阵串行求解，不改变电子结构方法。每个候选先做 nstep=0 初始化，内存估计上限 58 GiB；正式候选最长 2 小时，失败候选排除。

至少两个候选完整自洽并通过检查，才选择其中完整 SCF 墙钟耗时最短者。比较能量差 ≤1e-5 Ry、最大力分量差 ≤2e-4 Ry/bohr、应力分量差 ≤0.02 kbar。这是本轮并行一致性的工程门槛，不代表截断能/k 点已收敛。不同分组的波函数保留在各自目录；选中候选的密度和波函数仅作为同布局正式优化的初始电子猜测，正式优化仍为 `restart_mode='from_scratch'`。

所有布局在 **MPI 初始化后**验证 56 个线程运行在 56 个不同物理核心。采用显式逐 rank 绑定，关闭 MPI 自动重新绑核和 OpenMP/MKL 动态线程。运行中每 30 秒检查现存线程的允许 CPU 集合；若超出该进程的预期核心组，自动恢复并记录。每 5 秒采样原 QE 计算步骤的 CPU 时间和内存，不把监测进程计入 QE 占用；以全部 56 核为分母记录至少 60 秒窗口利用率，连续三次低于 80% 时标记待检查。高占用并不自动意味着更快，最终按完整 SCF 耗时选布局。

计费内存含缓存，超过 60 GiB 请求保存退出，超过 62 GiB 或长时间不能正常退出则停止当前计算步骤；保护仅作用于本项目，不触及 842638。所有检查点保留。接近总时限时请求保存，不将未收敛的正常保存退出算作成功。

## 完成判据与输出

只有真实 SCF 正常收敛、完整 52 原子力和应力、XML 能量及几何匹配才接受性能比较。周期等价平移允许，元素顺序或实际几何变动拒绝。已开始项目拒绝重复覆盖或自动重提。

正式优化必须明确 BFGS 收敛、完整最终坐标、力与应力满足门槛。随后在固定最终晶胞上用独立目录、独立前缀再做一次 SCF；同样检查正常结束、几何一致、最终力及应力，再写 `BULK_D3_OPTIMIZATION_AND_FINAL_SCF_COMPLETE_PENDING_LOCAL_AUDIT`。参数收敛及最终本地科学审核仍需另行完成。

- `manifest.json`：来源、方法、资源和边界。
- `benchmark_comparison.tsv`、`SELECTED_LAYOUT`：实际选型证据。
- `affinity/*/probe.out`、`gate.txt`：MPI 初始化后的核心证据。
- `benchmarks/*/performance/*/`：各阶段实际 CPU、内存及线程绑定；`summary.env` 是该阶段采样总结。
- `benchmarks/<所选布局>/vc-relax.out`、`relax_result/`：正式优化及解析结果。
- `final_geometry.cards`、`final/`：最终晶胞、坐标和独立 SCF。
- `CURRENT_DIRECTORY`、`CURRENT_STAGE`、`JOB_EXIT`：进行阶段与退出状态。
- `workflow_tests.log`：隔离合成流程检查，不是真实 DFT 或性能测量。

服务器目录：`/archived-hpc/calculations/QE/2026-11-16_LPSCl_bulk_PBE_D3BJ_56c64g`。

当前是一个有序 Li₆PS₅Cl 代表晶胞，不覆盖真实无序分布。80/640 Ry 与 4×4×4 k 网格仍为待收敛验证的起始设置。

参考：[QE 7.6 输入定义](https://github.com/QEF/q-e/blob/qe-7.6/PW/Doc/INPUT_PW.def)、[QE 并行性能说明](https://www.quantum-espresso.org/Doc/pw_user_guide/node18.html)。本地 Python 仅使用 `/archived-local/.micromamba/envs/Agent/bin/python`；服务器工作流不调用 Python。

## 本次提交

新作业 **848011** 已于 2026-11-16 提交，核对为 `PENDING (Priority)`，申请单节点 56 核、64 GiB、7 天，无旧作业依赖。原 **842638 为 RUNNING**，原输入和提交脚本哈希未变化。新项目输入及运行脚本在服务器校验通过；真实性能比较、56 核启动探针及 DFT 优化均待分配资源后执行。`scheduler_preview.txt` 仅为 test-only 的假设排期，里面的虚拟作业号不表示另一个实际提交。

## 2026-11-16 阈值更新

保留作业848011。仅放宽力停止阈值；电子1e-8 Ry、几何能量1e-6 Ry、压力0.5 kbar不变。优化和最终SCF均用完整三维原子力范数验收≤0.03 eV/Å，分量通过而范数未通过时保留检查点并报待续接，不能写完成标志。原文件保存在threshold_update_20261116。已提交batch脚本不修改，更新其运行时读取的外部工作流、模板和哈希。
