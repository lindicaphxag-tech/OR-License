#!/usr/bin/env python3
from __future__ import annotations

import argparse
import json
import sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
INPUT = HERE.parent / "problem/input"
sys.path.insert(0, str(HERE))
sys.path.insert(0, str(INPUT / "program"))

from evaluator import evaluate
from verifier import verify
from solver import solve


def main() -> None:
    parser = argparse.ArgumentParser()
    parser.add_argument("case", nargs="?", default="all")
    parser.add_argument("--output-dir", type=Path, required=True)
    args = parser.parse_args()
    args.output_dir.mkdir(parents=True, exist_ok=True)
    testdata = INPUT / "testdata"
    sources = sorted(testdata.glob("*.json")) if args.case == "all" else [testdata / f"{args.case}.json"]
    for source in sources:
        out = args.output_dir / source.name
        out.write_text(json.dumps(solve(json.loads(source.read_text())), indent=2) + "\n")
        valid, msg = verify(str(source), str(out))
        if not valid:
            raise RuntimeError(f"{source.name}: {msg}")
        print(json.dumps({"case": source.stem, "valid": valid, "objective": evaluate(str(source), str(out))}))


if __name__ == "__main__":
    main()
