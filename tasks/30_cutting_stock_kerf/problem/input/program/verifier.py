from __future__ import annotations

import json
from typing import Tuple

from _cut_rules import check


def _load(path: str) -> object:
    with open(path, "r", encoding="utf-8") as handle:
        return json.load(handle)


def verify(input_file: str, output_file: str) -> Tuple[bool, str]:
    try:
        instance = _load(input_file)
        solution = _load(output_file)
    except (OSError, ValueError) as exc:
        return False, f"[H1] unable to read candidate: {exc}"
    violations = check(solution, instance)
    return not violations, "; ".join(f"[{rule}] {msg}" for rule, msg in violations)
