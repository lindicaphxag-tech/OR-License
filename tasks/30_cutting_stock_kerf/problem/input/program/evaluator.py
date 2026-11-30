from __future__ import annotations

import json

from _cut_rules import cost


def _load(path: str) -> object:
    with open(path, "r", encoding="utf-8") as handle:
        return json.load(handle)


def evaluate(input_file: str, output_file: str) -> float:
    return cost(_load(output_file), _load(input_file))
