"""Verify distributed QE archive files and numerical checks."""

import csv
import gzip
import hashlib
import re
from pathlib import Path

ROOT = Path(__file__).resolve().parent
RY_TO_EV = 13.605693123
ETOT = re.compile(r"^\s*!\s+total energy\s*=\s*([-+\d.]+)\s+Ry", re.M)
NATIVE_ZERO_STEPS = re.compile(r"bfgs converged.*\b0 bfgs steps", re.I)


def rows(path):
    with (ROOT / path).open(encoding="utf-8-sig", newline="") as stream:
        return list(csv.DictReader(stream))


def read_log(path):
    path = ROOT / path
    data = path.read_bytes()
    return (gzip.decompress(data) if path.suffix == ".gz" else data).decode()


def verify():
    sums = (ROOT / "SHA256SUMS").read_text().splitlines()
    for row in sums:
        sha, path = row.split("  ", 1)
        if hashlib.sha256((ROOT / path).read_bytes()).hexdigest() != sha:
            raise ValueError(f"Checksum mismatch: {path}")

    source_paths = set()
    sources = rows("source_files.csv")
    for record in sources:
        path = record["path"]
        if path in source_paths:
            raise ValueError(f"Duplicate provenance record: {path}")
        source_paths.add(path)
        if hashlib.sha256((ROOT / path).read_bytes()).hexdigest() != record["published_sha256"]:
            raise ValueError(f"Provenance checksum mismatch: {path}")
    for name in ("input_settings.csv", "output_markers.csv"):
        if any(entry["path"] not in source_paths for entry in rows(name)):
            raise ValueError(f"Index refers to an untracked file: {name}")

    values = rows("adsorption/summary.csv")
    for row in values:
        energy = (float(row["e_complex_Ry"]) - float(row["e_bare_Ry"]) - float(row["e_free_Ry"])) * RY_TO_EV
        if abs(energy - float(row["e_ads_eV"])) > 1e-8:
            raise ValueError(f"Adsorption energy mismatch: {row['source']}")
        if row["source"] not in source_paths:
            raise ValueError(f"Adsorption energy source missing: {row['source']}")

    bulk = read_log("bulk/ordered-52-atom-d3bj/results/final_scf.out")
    thick = read_log("slabs/three-repeat/2x1-expanded-single-point/scf.out")
    thin = read_log("slabs/two-repeat/2x1-relaxation/provenance/final_relax.out")
    for log, expected in ((bulk, -2231.67124940), (thick, -13389.345348833360), (thin, -8925.558374619708)):
        if "JOB DONE" not in log or abs(float(ETOT.findall(log)[-1]) - expected) > 5e-8:
            raise ValueError(f"Canonical QE reference differs from documented {expected} Ry")
    if not NATIVE_ZERO_STEPS.search(thin):
        raise ValueError("Missing two-repeat 2x1 initial-geometry acceptance record")

    print(f"Verified {len(sums)} files, {len(sources)} provenance records and {len(values)} adsorption energies.")


if __name__ == "__main__":
    verify()
