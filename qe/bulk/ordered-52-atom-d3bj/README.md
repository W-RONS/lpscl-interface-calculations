# LPSCl 当前体相结果

这是当前 LPSCl (001) 及后续 2×1 表面计算所沿用的体相父结构。模型为 ICSD 418490 衍生的有序 Li₆PS₅Cl 代表构型，含 52 个原子（Li₂₄P₄S₂₀Cl₄，4 个化学式单元）。

## 计算和验收

| 项目 | 结果 |
| --- | --- |
| 程序及方法 | Quantum ESPRESSO 7.6，PBE、PSLibrary PAW、D3(BJ) 含三体项 |
| 电子设置 | 截断能 80/640 Ry，4×4×4 无偏移 k 点，固定占据，无自旋极化 |
| 晶胞与离子优化 | BFGS 可变晶胞优化，73 个 BFGS 步后收敛 |
| 独立最终单点总能 | −2231.67124940 Ry（−30363.434171 eV）/ 52 原子晶胞 |
| 独立单点最大原子力模 | 0.00497531 eV/Å |
| 独立单点最大应力分量绝对值 | 0.05 kbar |
| 晶胞边长 | 9.72471591、9.72551474、9.76096111 Å |
| 晶胞角 | 90.00029727°、89.99728652°、90.05829279° |
| 晶胞体积 | 923.17041 Å³ |

最终单点报告电子收敛和 `JOB DONE`。其结果 JSON 中的 `bfgs_converged` 字段来自纯单点输出。优化收敛由 `results/vc_relax_convergence_excerpt.txt` 和优化结果 JSON 记录。

## 复用文件

- 切面和建模使用 `structure/final_structure_P1.cif`。QE 可读的优化后晶胞矢量及坐标见 `structure/final_geometry.cards`。保留弛豫后的实际晶胞参数。
- 在本目录建 `scratch` 后，可让 `pw.x` 读取 `inputs/final_scf_reuse.in` 复算体相单点。该输入仅替换原始赝势目录和临时输出目录，所需的四个 UPF 文件已放在 `pseudo/`。两份 `*_original.in` 保留原始输入以供审查。
- `results/final_result.json` 包含最终总能、逐原子力、应力矩阵及几何。独立单点的原始输出和 XML 同存于 `results/`。
- `provenance/` 保存原始晶体 CIF、Li 占位建模记录、计算设置和赝势来源。原始晶体 CIF 用于回溯建模，切面使用优化后的 52 原子结构。
- `SHA256SUMS` 用于在本目录执行 `shasum -a 256 -c SHA256SUMS` 校验文件完整性。

## 来源与归档范围

波尔原始目录为 `/data/qe-calcs/ICSD418490/LPSCl_ICSD418490_QE/`。归档数据取自 2026-11-17 已校验的波尔下载件 `results_inputs_logs.tar.gz`，SHA-256 为 `1bef858cef32d7f98cd09ecf0e4c670a210668758151d06574bbebab2566cd56`。

本备份保留从优化后几何建模或新起算所需文件。优化逐步轨迹、波函数、电子密度、检查点及运行监控文件留在原位置。此结果表征所选有序构型。截断能与 k 点的参数收敛、其他可能的 Li 排布和声子稳定性仍待独立检验。
