# Quantum ESPRESSO archive for Li₆PS₅Cl

Periodic QE inputs, retained outputs, structures, and reference energies for the LPSCl (001) interface studies. Thickness counts the number of conventional bulk cells stacked along the slab normal. The 1×1 and 2×1 labels describe the in-plane supercell.

## Bulk and bare surfaces

| Dataset | Model | Recorded outcome |
| --- | --- | --- |
| [Bulk variable-cell relaxation](bulk/ordered-52-atom-d3bj/) | Ordered 52-atom Li₆PS₅Cl, PBE-D3(BJ), 4×4×4 | Native BFGS convergence at step 73. Independent final SCF at −2231.67124940 Ry and maximum force 0.004975 eV/Å. [Original relaxation output](bulk/ordered-52-atom-d3bj/optimization/original-run/output.out) |
| [Earlier bulk PBE records](bulk/earlier-pbe-no-dispersion/) | No-dispersion bulk workflow | Initial, continuation and final-SCF preparation inputs with the retained clean-stop output. The D3(BJ) geometry above is the slab parent. |
| [Three-repeat 1×1 relaxation](slabs/three-repeat/1x1-relaxation/) | 156 atoms, all movable | The archived accepted geometry is BFGS step 234. Its independent SCF gave −6694.672670487420 Ry and a maximum force of 0.024197 eV/Å. [Full relaxation log (gzip)](slabs/three-repeat/1x1-relaxation/recovered-bfgs234/raw/relax_output.out.gz) |
| [Three-repeat 2×1 bare reference](slabs/three-repeat/2x1-expanded-single-point/) | 312 atoms, expanded from the 1×1 geometry | Independent SCF at −13389.345348833360 Ry. Energies here refer to the expanded structure with its own k-point mesh. |
| [Two-repeat 1×1 relaxation](slabs/two-repeat/1x1-relaxation/) | 104 atoms, lower 50 atoms fixed | Step 16 met the revised project criterion. Maximum movable-atom force was 0.045889 eV/Å. The archive distinguishes the accepted step from the later stopped frame and records that the independent SCF input was prepared only. |
| [Two-repeat 2×1 relaxation](slabs/two-repeat/2x1-relaxation/) | 208 atoms, lower 100 atoms fixed | QE accepted the initial expanded geometry in a relaxation job with **zero BFGS steps**. Maximum movable-atom force was 0.045794 eV/Å. [Original relaxation log](slabs/two-repeat/2x1-relaxation/provenance/final_relax.out) |

[Earlier D3(BJ) template](bulk/earlier-d3bj-template/) and [parallel-layout and threshold preparation](bulk/d3bj-layout-and-threshold-preparation/) complement the completed bulk run. [Three-repeat slab history](slabs/three-repeat/history/) includes early calculation stages and parameter or hardware trials. [Two-repeat acceptance summary](slabs/two-repeat/source-acceptance-summary.json) gives the thresholds, actual evaluation counts and geometry provenance. Convergence at fixed 1×1 translational symmetry does not establish convergence against symmetry-breaking 2×1 reconstruction.

## Adsorption and free monomer references

| Thickness | In-plane cell and adsorbate | Archived status |
| --- | --- | --- |
| Three repeats | [2×1 AA, HS144](adsorption/three-repeat/2x1-aa-hs144/) | Historical relaxation and continuation inputs. An [earlier per-step snapshot](adsorption/three-repeat/local-candidates-and-traces/2026-11-25_HS144逐步结合能/) includes AA, nBA and tBA. |
| Three repeats | [2×1 nBA, HS144](adsorption/three-repeat/2x1-nba-hs144/accepted-reference/) | Independent SCF on the archived relaxed geometry. Electronic adsorption energy −0.545788 eV. |
| Three repeats | [2×1 tBA, HS144](adsorption/three-repeat/2x1-tba-hs144/bfgs17/) | Provisional BFGS step 17. Electronic adsorption energy −0.492909 eV and maximum force 0.087217 eV/Å. The tighter-SCF continuation was stopped. |
| Two repeats | [1×1 AA](adsorption/two-repeat/1x1-aa/archived-result/) | Independent electronic single point and same-cell reference. The source reports −1.882706 eV with a geometry acceptance flag of false and maximum movable force 0.054456 eV/Å. |
| Two repeats | [2×1 nBA, HS92](adsorption/two-repeat/2x1-nba/archived-result/) | The source labels the binding energy accepted. The same-cell reference calculation gives −0.472918 eV for this local pose. |
| Two repeats | [2×1 AA, HS92](adsorption/two-repeat/2x1-aa-hs92/) | Historical candidate calculation, inputs and retained run output. |
| Two repeats | [Continuation inputs](adsorption/two-repeat/continuation-inputs/) | Prepared QE files for the 208-atom substrate workflows. These inputs document planned runs and are not evidence of completed geometries. |

[Adsorption energy summary](adsorption/summary.csv) recomputes selected values from the archived reference energies using `(E_complex - E_bare - E_free) × 13.605693123` eV/Ry. Each row identifies its particular geometry and status. Differences between the two thicknesses also reflect differences in constraints, coverage or configuration in some comparisons.

[Earlier three-repeat adsorption tests](adsorption/three-repeat/historical-rescue/) retain the pilot runs, seven-pose screen, and subsequent AA, nBA and tBA continuations. The [fixed-depth and parallelization trials](adsorption/two-repeat-and-deep-layer-tests/) are separate from accepted geometries. [Free AA, nBA and tBA references](references/free-monomers/) contain the original vacuum-box geometry optimizations and the later 2×1 matched-cell single points.

## File index and reproduction

- [Source-file index](source_files.csv) maps each published scientific file to its external-drive or project archive and records original and published hashes. Environment-specific paths were generalized in some files. Large relaxation logs are supplied in gzip form. Some original stdout files contain NUL padding from the retained record.
- [Input settings](input_settings.csv) lists QE namelist files and extracts the main parameters. The individual input files contain the full geometry, constraints and settings.
- [Output markers](output_markers.csv) records markers present in retained QE stdout. The last printed energy, a `JOB DONE` line, or an earlier converged SCF can also appear in stopped jobs. Consult the geometry acceptance records above before treating a result as final.
- [Pseudopotentials](pseudopotentials/) contains the seven PSLibrary UPF files and their upstream attribution and checksums.
- Portable inputs provided by the original archive are retained where available. When using a historical input, set `pseudo_dir` and `outdir` for the local machine. Inputs with `restart_mode='restart'` or a file-based electronic start require the matching QE scratch state. Electronic checkpoints, cloud deployment files and the original source-database CIF are outside this public archive. The computed and QE input geometries preserve the model coordinates.

From this directory, run `python3 verify.py` to check the public files and the adsorption-energy arithmetic.
