"""Byte-for-byte comparison of all stage 01–03 CSV results (main vs branch)."""
from pathlib import Path
import hashlib
import sys

ROOT = Path(__file__).resolve().parents[1]


def digest(path: Path) -> str:
    return hashlib.sha256(path.read_bytes()).hexdigest()


def mapped_files(baseline: Path, candidate: Path):
    files = [(baseline / "assets" / "dataset.csv", candidate / "outputs" / "dataset.csv"),
             (baseline / "assets" / "cluster_analysis_dataset.csv",
              candidate / "outputs" / "clustered_dataset.csv")]
    for f in sorted((baseline / "assets" / "tables_eda").glob("*.csv")):
        files.append((f, candidate / "outputs" / "eda" / "tables" / f.name))
    for f in sorted((baseline / "assets" / "tables_thesis").glob("*.csv")):
        if f.name in {"clustered_dataset.csv", "historical_cluster_crosswalk.csv"}:
            continue  # duplicates and frozen historical crosswalk are not generated
        files.append((f, candidate / "outputs" / "clustering" / "tables" / f.name))
    return files


def main():
    if len(sys.argv) < 3:
        raise SystemExit("Usage: python tests/check_reproduction.py BASELINE_ROOT CANDIDATE_ROOT")
    baseline, candidate = map(Path, sys.argv[1:3])
    pairs = mapped_files(baseline, candidate)
    lines = []
    bad = []
    for before, after in pairs:
        if not before.is_file() or not after.is_file():
            bad.append(f"MISSING: {before} -> {after}")
            continue
        x, y = digest(before), digest(after)
        key = after.relative_to(candidate)
        lines.append(f"{x}  {key}")
        if x != y:
            bad.append(f"DIFF: {key}: {x} != {y}")
    (ROOT / "tests" / "expected_checksums.txt").write_text("\n".join(lines) + "\n", encoding="utf-8")
    print(f"Compared {len(pairs)} regenerated CSV files, {len(bad)} failures")
    if bad:
        raise SystemExit("\n".join(bad))
    print("PASS: all stage 01–03 output SHA-256 checksums equal baseline")


if __name__ == "__main__":
    main()
