# ORCA binding energies in vacuum and CPCM

25 electronic binding energies plotted from ORCA 6.1.1 calculations using `wB97X-D3/def2-TZVP` single points. The vacuum panel contains 10 coronene models and AA–Si. The CPCM panel contains those 11 systems and the three LPSCl Route B complexes.

| Figure | Data |
| --- | --- |
| [Vacuum](figures/binding_vacuum.png) | 11 binding energies |
| [Dielectric, CPCM ε = 10](figures/binding_cpcm10.png) | 14 binding energies |

[Binding energies and total-energy sources](binding_energies.csv) · [ORCA job index](job_index.csv) · [Calculation directories](jobs/)

## Models and geometries

- **Coronene** uses unmodified coronene and nine edge-functionalized models. The vacuum and CPCM panels use geometries optimized in the respective settings. The lactol CPCM value comes from the `r2` pose, which also seeded its vacuum optimization.
- **AA-Si** uses a 95-atom hydroxylated Si(111) cluster and AA. The silicon skeleton and link hydrogens at indices 0–88 were frozen in the substrate and complex optimizations. The vacuum runs started from the corresponding CPCM-optimized geometries.
- **LPSCl Route B** uses the same neutral 78-atom cluster carved from the QE-relaxed slab for all three binding energies. The cluster is fixed in the bare and complex calculations. The complex optimizations also lock the X and Y coordinates of monomer backbone C4. The plotted configurations are `cplx_AA_pose2_trench`, `cplx_nBA_pose3_clean` and `cplx_tBA_pose2_diag`.

| Code | Coronene substrate | Code | Coronene substrate |
| --- | --- | --- | --- |
| COR | Unmodified coronene | KET | Ketone |
| COOH | Carboxyl | ANH | Anhydride |
| PhOH | Phenolic OH | LTN | Lactone |
| LTL | Lactol (hemiacetal) | PER | Cyclic peroxide |
| oQ | Ortho-quinone | ETH | Cyclic ether (furan type) |

## Energy convention

Each result is `E(complex) - E(bare substrate) - E(free monomer)`, with all three energies from the same method and medium. The conversion factor is 627.5094740631 kcal/mol per hartree. The values use total electronic energies and include dispersion at the chosen functional level. The archive reports neither a counterpoise correction nor thermal and entropic terms. The figures retain the signed values and position the bars on a logarithmic magnitude scale.

## Inspect or reproduce a job

Each of the 55 species/settings has a directory with the ORCA input decks, corresponding XYZ geometry and complete output for each applicable stage. The 164 jobs cover PBE-D3(BJ)/def2-SVP geometry optimization, PBE-D3(BJ)/def2-TZVP single points and wB97X-D3/def2-TZVP single points. The fixed LPSCl reference has two single points and no geometry optimization.

The original standalone input files were not retained with the selected archives. The published decks were recovered from each output's input echo. Each XYZ was checked against the first coordinate block in its output. Coronene optimization decks refer to `initial.xyz` to distinguish the starting geometry from the optimized `geom.xyz` used by the single points. Other decks retain the corresponding original XYZ filename. The archived `.out` files are byte-for-byte copies.

To rerun a job with a separately installed ORCA 6.1.1, copy that job directory to a scratch location and run its `opt.inp` if present, then `pbe.inp` and `wb97xd3.inp`. The archived optimized XYZ is already present for a single-point rerun. For decks with `MORead`, running `pbe.inp` first regenerates the required `pbe.gbw`. Original wavefunction files are unavailable in this archive. The input decks retain the original memory and process settings.

Run `python3 verify.py` from this dataset directory to verify file checksums and reproduce all 25 binding energies from the three logged total energies. The verification script uses the Python standard library.
