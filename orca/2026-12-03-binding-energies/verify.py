"""Verify the archived ORCA inputs, outputs and plotted binding energies."""

import csv
import hashlib
import re
from collections import Counter
from pathlib import Path

DATASET = Path(__file__).resolve().parent
HARTREE_TO_KCAL = 627.5094740631
FINAL_ENERGY = re.compile(r"^FINAL SINGLE POINT ENERGY\s+(-?\d+\.\d+)", re.MULTILINE)
FRAGMENTS = ("complex", "substrate", "monomer")


def rows(filename):
    with (DATASET / filename).open(newline="", encoding="utf-8") as stream:
        return list(csv.DictReader(stream))


def verify():
    checksums = (DATASET / "SHA256SUMS").read_text().splitlines()
    for line in checksums:
        expected, relative_path = line.split("  ", 1)
        actual = hashlib.sha256((DATASET / relative_path).read_bytes()).hexdigest()
        if actual != expected:
            raise ValueError(f"Checksum mismatch: {relative_path}")

    jobs = rows("job_index.csv")
    single_points = {}
    for job in jobs:
        deck = (DATASET / job["input_deck"]).read_text()
        log = (DATASET / job["output_log"]).read_text()
        xyz = (DATASET / job["input_xyz"]).read_text()
        if Path(job["input_xyz"]).name not in deck or xyz.splitlines()[0] != job["atoms"]:
            raise ValueError(f"Geometry does not match input index: {job['input_deck']}")
        energies = FINAL_ENERGY.findall(log)
        if "ORCA TERMINATED NORMALLY" not in log or not energies or energies[-1] != job["final_energy_Eh"]:
            raise ValueError(f"Job output does not match index: {job['output_log']}")
        if job["stage"] == "wb97xd3":
            single_points[job["output_log"]] = float(energies[-1])

    binding = rows("binding_energies.csv")
    for row in binding:
        complex_e, substrate_e, monomer_e = [
            single_points[row[f"{fragment}_output"]] for fragment in FRAGMENTS
        ]
        computed = (complex_e - substrate_e - monomer_e) * HARTREE_TO_KCAL
        if f"{computed:.2f}" != row["E_bind_kcal_mol"]:
            raise ValueError(f"Binding energy mismatch: {row['system']} ({row['medium']})")

    counts = Counter(row["medium"] for row in binding)
    if counts != {"vacuum": 11, "CPCM epsilon=10": 14} or len(jobs) != 164 or len(single_points) != 55:
        raise ValueError("Dataset coverage does not match the two panels")
    for medium in counts:
        magnitudes = [abs(float(row["E_bind_kcal_mol"])) for row in binding if row["medium"] == medium]
        if any(left >= right for left, right in zip(magnitudes, magnitudes[1:])):
            raise ValueError(f"Values are not sorted by magnitude: {medium}")

    print(f"Verified {len(checksums)} files, {len(jobs)} ORCA jobs and {len(binding)} binding energies.")


if __name__ == "__main__":
    verify()
