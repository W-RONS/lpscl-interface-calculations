# LPSCl Route A binding energies

Route A evaluates ORCA single points on geometries taken from periodic QE calculations of the Li₆PS₅Cl (001) interface. The three adsorbates are AA, nBA and tBA. The ORCA single points use PBE-D3(BJ)/def2-TZVP and wB97X-D3/def2-TZVP, each with CPCM (ε = 10).

| Adsorbate | Cluster atoms | PBE-D3(BJ) (kcal/mol) | wB97X-D3 (kcal/mol) |
| --- | ---: | ---: | ---: |
| AA | 52 | −30.19 | −28.48 |
| nBA | 78 | −11.11 | −10.18 |
| tBA | 78 | −9.83 | −9.92 |

[Binding-energy table](binding_energies.csv) · [Original benchmark figure](figures/route-a-benchmark.png) · [Job index](job_index.csv) · [Energy and electronic audit](energy_and_electronic_audit.json)

## Geometry and references

- AA uses a cluster extracted from a 1×1 two-repeat periodic slab. The corresponding complex contains 69 atoms.
- nBA uses a cluster extracted from a 2×1 two-repeat periodic slab. The corresponding complex contains 107 atoms.
- tBA uses the BFGS step 17 configuration from a 2×1 three-repeat slab, an intermediate QE geometry. Its 78-atom cluster is taken from the top unit-cell layer, giving a 107-atom complex.

For each adsorbate, the ORCA jobs evaluate the complex, both fragments at the complex geometry, the corresponding bare substrate cut from its periodic reference slab, and the free monomer at its QE geometry. The [QE atom-index maps](qe_atom_index_maps.json) record which substrate atoms were used. The historical periodic QE comparison values are included in the CSV and figure. The periodic QE archives are tracked separately from these ORCA single points.

The [Route B results](../2026-12-03-binding-energies/) use a common rigid 78-atom cluster and constrained ORCA geometry optimization. Route A preserves the QE coordinates, so its input structures and reference geometries differ.

## Energy definitions

The interaction energy is `E(complex) - E(substrate in complex geometry) - E(monomer in complex geometry)`. Each deformation term subtracts the corresponding reference energy from the fragment's energy at the complex geometry. Adding both deformation terms to the interaction energy gives the reported adsorption energy, `E(complex) - E(bare substrate) - E(free monomer)`.

The deformation terms are signed differences between energies evaluated on the selected QE geometries. The reference geometries were not ORCA minima for these finite models. The calculations use electronic energies without counterpoise correction or thermal terms.

## Archived files and verification

The 15 job directories contain each retained XYZ, both recovered input decks, and both complete ORCA 6.1.1 output files. The input decks were recovered from the original outputs' input echoes. The `.out` files are byte-identical to the archived originals. Each XYZ was checked against the coordinates echoed in both outputs.

To reproduce the single points, copy a job directory into a scratch location and run `pbe.inp` followed by `wb97xd3.inp` with ORCA 6.1.1. The PBE calculation regenerates the `pbe.gbw` orbital seed used in the hybrid input. The archived files retain the original process and memory settings.

Run `python3 verify.py` to validate file hashes and recompute the six ORCA adsorption energies and their interaction and deformation components from the original output logs.
