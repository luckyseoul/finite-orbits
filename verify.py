"""Run the exact finite checks. Add --full to include the C++17 product test."""
import argparse
import os
from pathlib import Path
import subprocess
import sys
import tempfile

CHECKS = ("check_kites", "check_gutkin", "check_kg", "check_polytopes",
          "check_links", "check_factors", "stress_checks", "check_galois")


def main():
    if sys.version_info < (3, 9):
        raise SystemExit("Please use Python 3.9 or later.")
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--full", action="store_true", help="compile and run the product test")
    args = parser.parse_args()
    directory = Path(__file__).resolve().parent / "checks"
    for check in CHECKS:
        path = directory / (check + ".py")
        print(f"\n[{path.name}]", flush=True)
        subprocess.run([sys.executable, "-I", "-B", "-O", str(path)], check=True)
    if args.full:
        path = directory / "check_gutkin_1000.cpp"
        print(f"\n[{path.name}]", flush=True)
        with tempfile.TemporaryDirectory() as tmp:
            binary = Path(tmp) / ("gutkin.exe" if os.name == "nt" else "gutkin")
            subprocess.run([os.environ.get("CXX", "c++"), "-std=c++17", "-O3",
                            str(path), "-o", str(binary)], check=True)
            subprocess.run([str(binary)], check=True)
    print(f"\nPASS all {len(CHECKS)+int(args.full)} selected programs.")


if __name__ == "__main__":
    main()
