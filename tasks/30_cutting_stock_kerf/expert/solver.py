from __future__ import annotations

from typing import Any, Dict, List

EPS = 1e-9


def solve(instance: Dict[str, Any]) -> Dict[str, Any]:
    kerf = float(instance["kerf_mm"])
    lengths = {p["piece_id"]: float(p["length_mm"]) for p in instance["pieces"]}
    stock = sorted(instance["stock"], key=lambda s: float(s["cost"]) / float(s["length_mm"]))
    pieces: List[str] = []
    for p in sorted(instance["pieces"], key=lambda p: -float(p["length_mm"])):
        pieces.extend([p["piece_id"]] * int(p["demand"]))

    bars: List[Dict[str, Any]] = []
    used = {s["stock_id"]: 0 for s in instance["stock"]}
    for pid in pieces:
        placed = False
        for bar in bars:
            s = bar["_stock"]
            extra = kerf if bar["pieces"] else 0.0
            if bar["_used"] + extra + lengths[pid] <= float(s["length_mm"]) + EPS:
                bar["pieces"].append(pid)
                bar["_used"] += extra + lengths[pid]
                placed = True
                break
        if placed:
            continue
        for s in stock:
            if used[s["stock_id"]] >= int(s["available"]):
                continue
            if lengths[pid] <= float(s["length_mm"]) + EPS:
                used[s["stock_id"]] += 1
                bars.append({"stock_id": s["stock_id"], "pieces": [pid], "_used": lengths[pid], "_stock": s})
                placed = True
                break
        if not placed:
            raise RuntimeError(f"infeasible piece {pid}")
    return {"bars": [{"stock_id": b["stock_id"], "pieces": b["pieces"]} for b in bars]}
