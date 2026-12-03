"""Verify Route A outputs and recompute the published ORCA energy terms."""

import csv
import hashlib
import re
from pathlib import Path

DATASET = Path(__file__).resolve().parent
HARTREE_TO_EV = 27.211386245988
HARTREE_TO_KCAL = 627.5094740631
FINAL_ENERGY = re.compile(r"^FINAL SINGLE POINT ENERGY\s+(-?\d+\.\d+)", re.MULTILINE)
CYCLES = re.compile(r"SCF CONVERGED AFTER\s+(\d+)\s+CYCLES")
SPECIES = ("cplx", "sub_in_cplx", "sub_bare", "mon_in_cplx", "mon_free")


def rows(name):
    with (DATASET / name).open(newline="", encoding="utf-8") as stream:
        return list(csv.DictReader(stream))


def verify():
    checksums = (DATASET / "SHA256SUMS").read_text().splitlines()
    for line in checksums:
        expected, path = line.split("  ", 1)
        if hashlib.sha256((DATASET / path).read_bytes()).hexdigest() != expected:
            raise ValueError(f"Checksum mismatch: {path}")

    energies = {}
    jobs = rows("job_index.csv")
    for job in jobs:
        path = job["output_log"]
        log = (DATASET / path).read_text()
        xyz_count = (DATASET / job["input_xyz"]).read_text().splitlines()[0]
        deck = (DATASET / job["input_deck"]).read_text()
        if not deck.endswith(f"* xyzfile 0 1 {Path(job['input_xyz']).name}\n") or xyz_count != job["atoms"]:
            raise ValueError(f"Input geometry mismatch: {path}")
        if "ORCA TERMINATED NORMALLY" not in log or CYCLES.findall(log) != [job["scf_cycles"]]:
            raise ValueError(f"Missing SCF convergence: {path}")
        if FINAL_ENERGY.findall(log) != [job["final_energy_Eh"]]:
            raise ValueError(f"Total energy mismatch: {path}")
        energies[(job["species_id"], job["method"])] = float(job["final_energy_Eh"])

    table = rows("binding_energies.csv")
    for row in table:
        monomer, method = row["monomer"], row["method"]
        complex_e, sub_in_e, sub_bare_e, mon_in_e, mon_free_e = [
            energies[(f"{monomer}_{name}", method)] for name in SPECIES
        ]
        terms = {
            "E_int": complex_e - sub_in_e - mon_in_e,
            "E_def_sub": sub_in_e - sub_bare_e,
            "E_def_mon": mon_in_e - mon_free_e,
            "E_ads": complex_e - sub_bare_e - mon_free_e,
        }
        for key, value in terms.items():
            for unit, factor, digits in (("eV", HARTREE_TO_EV, 4), ("kcal", HARTREE_TO_KCAL, 2)):
                if round(value * factor, digits) != float(row[f"{key}_{unit}"]):
                    raise ValueError(f"Mismatch in {key} ({unit}) for {monomer}, {method}")

    if len(jobs) != 30 or len(energies) != 30 or len(table) != 6:
        raise ValueError("Incomplete Route A job or adsorption-energy table")
    print(f"Verified {len(checksums)} files, {len(jobs)} ORCA jobs and {len(table)} energy decompositions.")


if __name__ == "__main__":
    verify()
