from __future__ import annotations

from collections import Counter
from typing import Any, Dict, List, Tuple


def _as_number(value: Any, field: str, errors: List[Tuple[str, str]]) -> float:
    if isinstance(value, bool) or not isinstance(value, (int, float)):
        errors.append(("H1", f"{field} must be a number"))
        return 0.0
    if value <= 0:
        errors.append(("H1", f"{field} must be positive"))
    return float(value)


def check(solution: Any, instance: Dict[str, Any]) -> List[Tuple[str, str]]:
    errors: List[Tuple[str, str]] = []
    if not isinstance(solution, dict) or set(solution) != {"bars"}:
        return [("H1", "output must be an object with exactly the field 'bars'")]
    bars = solution["bars"]
    if not isinstance(bars, list):
        return [("H1", "'bars' must be a list")]

    stock = {s["stock_id"]: s for s in instance["stock"]}
    demand = {p["piece_id"]: p["demand"] for p in instance["pieces"]}
    lengths = {p["piece_id"]: float(p["length_mm"]) for p in instance["pieces"]}
    kerf = float(instance["kerf_mm"])

    counts: Counter = Counter()
    used: Counter = Counter()
    for bar in bars:
        if not isinstance(bar, dict) or set(bar) != {"stock_id", "pieces"}:
            errors.append(("H2", "each bar must have exactly 'stock_id' and 'pieces'"))
            continue
        sid = bar["stock_id"]
        if sid not in stock:
            errors.append(("H2", f"unknown stock_id {sid!r}"))
            continue
        items = bar["pieces"]
        if not isinstance(items, list) or not items:
            errors.append(("H2", f"bar of {sid} must hold at least one piece"))
            continue
        used[sid] += 1
        total = 0.0
        for pid in items:
            if pid not in demand:
                errors.append(("H3", f"unknown piece_id {pid!r}"))
                continue
            counts[pid] += 1
            total += lengths[pid]
        total += (len(items) - 1) * kerf
        if total > float(stock[sid]["length_mm"]) + 1e-9:
            errors.append(("H4", f"bar of {sid} over length: {total:.3f} > {stock[sid]['length_mm']}"))

    for pid, need in demand.items():
        if counts[pid] != need:
            errors.append(("H5", f"piece {pid} count {counts[pid]} != demand {need}"))
    for sid, s in stock.items():
        if used[sid] > int(s["available"]):
            errors.append(("H6", f"stock {sid} used {used[sid]} > available {s['available']}"))
    return errors


def cost(solution: Dict[str, Any], instance: Dict[str, Any]) -> float:
    stock = {s["stock_id"]: float(s["cost"]) for s in instance["stock"]}
    return round(sum(stock[bar["stock_id"]] for bar in solution["bars"]), 4)
