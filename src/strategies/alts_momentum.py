"""Alts momentum strategy (v254)."""

from typing import Any, Dict
from src.strategies.base import BaseStrategy


class AltsMomentumStrategy(BaseStrategy):
    def generate_signal(self, market_snapshot: Dict[str, Any]) -> Dict[str, Any]:
        rel = market_snapshot.get("relative_strength_btc", 1.0)
        vol_ratio = market_snapshot.get("volume_ratio", 1.0)
        cmf = market_snapshot.get("cmf", 0)
        action = "buy" if rel > 1.05 and vol_ratio > 1.2 and cmf > 0.05 else "hold"
        return {
            "action": action,
            "confidence": 0.50,
            "size_hint": 0.015,
            "rationale": "Relative strength + volume + CMF filter.",
            "metadata": {"version": "v254"},
        }
