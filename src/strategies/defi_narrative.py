"""DeFi narrative + technical strategy (v254)."""

from typing import Any, Dict
from src.strategies.base import BaseStrategy


class DeFiNarrativeStrategy(BaseStrategy):
    def generate_signal(self, market_snapshot: Dict[str, Any]) -> Dict[str, Any]:
        tvl = market_snapshot.get("tvl_change", 0)
        cmf = market_snapshot.get("cmf", 0)
        action = "buy" if tvl > 0.02 and cmf > 0 else "hold"
        return {
            "action": action,
            "confidence": 0.48,
            "size_hint": 0.01,  # smaller due to smart-contract risk
            "rationale": "TVL growth + CMF confirmation (smaller size).",
            "metadata": {"version": "v254"},
        }
