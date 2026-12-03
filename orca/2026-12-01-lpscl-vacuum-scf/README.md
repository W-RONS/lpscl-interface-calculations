# Vacuum SCF diagnostic for a 52-atom LPSCl cluster

A vacuum ORCA single point on a rigid 52-atom Li₆PS₅Cl cluster showed large SCF residuals and repeated TRAH warnings before the run was stopped. This case predates the [78-atom Route B binding-energy dataset](../2026-12-03-binding-energies/).

## Calculation record

The model is a neutral singlet, (Li₆PS₅Cl)₄, cut from a QE-relaxed (001) slab containing 104 atoms. The archived [XYZ](inputs/cluster_bare.xyz) is the retained input for the rigid single points. It is byte-identical to the bare-cluster geometry in the retained calculation archive. All trials use PBE-D3(BJ) in ORCA.

| Trial | Archived input | Observed result |
| --- | --- | --- |
| Vacuum `def2-SVP` local relaxation | [Input](inputs/vacuum-svp-constrained-opt.inp) | With indices 5–51 fixed, the maximum displacement from the starting XYZ was 1.5201 Å among the five movable atoms of the central PS₄ tetrahedron. The corresponding maximum among the fixed atoms was 0.000524 Å. [Constraint output](logs/vacuum-opt-constraint.txt) · [Displacement calculation](logs/vacuum-opt-drift.txt) |
| Vacuum `def2-TZVP` single point | [Input](inputs/vacuum-tzvp.inp) | All nuclear coordinates were held at the starting XYZ by running a single point. At TRAH macroiteration 13, ORCA warned of 15,645 negative diagonal electronic Hessian elements and printed a negative HOMO–LUMO gap diagnostic of −2.311018. The saved tail still shows unconverged iterations at macroiteration 15. The run was then stopped. [ORCA output tail](logs/vacuum-tzvp-trah-tail.txt) |
| CPCM (ε = 10) `def2-SVP` single point | [Input](inputs/cpcm-svp.inp) | The rigid cluster converged in 26 SCF cycles and terminated normally in 2 min 39.457 s. [ORCA output excerpt](logs/cpcm-svp-convergence.txt) |
| CPCM (ε = 10) `def2-TZVP` single point and orbital-seeded vacuum retry | [CPCM input](inputs/sp_tzvp_cpcm.inp) · [Vacuum MORead input](inputs/vacuum-tzvp-moread.inp) | The CPCM stage finished normally. The runner was configured to start the vacuum single point from the CPCM orbitals. The workflow was stopped before a successful vacuum completion was recorded. [Runner output excerpt](logs/cpcm-tzvp-before-vacuum-retry.txt) |

The fixed-geometry single point still optimizes the electronic density. The TRAH warning describes curvature with respect to orbital rotations. The gap values in the excerpt are diagnostics during unconverged SCF iterations. Establishing a physical gap or metallicity would require a converged electronic state. The 26-cycle CPCM test also changes the basis set and SCF controls relative to the first vacuum single point, so the timing cannot isolate a CPCM-only effect.

## Provenance and reproduction

The output excerpts preserve selected lines captured by the contemporaneous terminal transcript. The remote calculation sandbox was deleted before the complete failed vacuum output or the original orbital files were retrieved. The transcript records the constraint settings and displacement at lines 217–220, the vacuum output tail and stop request at lines 250–252, the short CPCM input and completion at lines 256–259, and the orbital-seeded workflow at lines 260–268.

The input decks were reconstructed from the recorded commands and runner settings. XYZ references were made relative to the input directory. To recreate the orbital-seeded trial, run `sp_tzvp_cpcm.inp` first to generate `sp_tzvp_cpcm.gbw`, then use `vacuum-tzvp-moread.inp` from the same working directory.

No converged vacuum binding energy is available from this diagnostic. The plotted LPSCl binding energies use the separate 78-atom Route B calculations in CPCM.
