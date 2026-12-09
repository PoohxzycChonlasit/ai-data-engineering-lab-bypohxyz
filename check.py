"""Minimal transparent checker; supports Core (L01-L10), Advanced (A01-A10), Diagnostic (D01), and Mock Exams (M01-M02)."""
import argparse
import importlib.util
import sys
import traceback
from pathlib import Path

ROOT = Path(__file__).resolve().parent

VALID_TARGETS = (
    [f"L{i:02}" for i in range(1, 11)]
    + [f"A{i:02}" for i in range(1, 11)]
    + ["D01", "M01", "M02"]
)


def resolve_dir(target: str) -> Path:
    if target.startswith("L"):
        return ROOT / "levels" / target
    if target.startswith("A"):
        return ROOT / "advanced" / target
    return ROOT / "assessments" / target


def load(path: Path, name: str):
    spec = importlib.util.spec_from_file_location(name, path)
    module = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(module)
    return module


def main():
    p = argparse.ArgumentParser(description="Run deterministic checks for a lesson or assessment.")
    p.add_argument("target", choices=VALID_TARGETS)
    p.add_argument("--reference", action="store_true", help="Verify reference solution.py instead of exercise.py")
    args = p.parse_args()
    base = resolve_dir(args.target)
    try:
        m = load(base / ("solution.py" if args.reference else "exercise.py"), "submission")
        load(base / "test.py", "verifier").verify(m)
    except ModuleNotFoundError as e:
        if e.name == "pyspark":
            print("BLOCKED: PySpark not available; read docs/ENVIRONMENT.md")
            return 2
        traceback.print_exc()
        return 1
    except Exception:
        traceback.print_exc()
        print("FAIL — inspect the error; do not edit tests")
        return 1
    print(
        "PASS — reference only"
        if args.reference
        else "PASS — automated checks only; explain and transfer before marking independent"
    )
    return 0


if __name__ == "__main__":
    sys.exit(main())
