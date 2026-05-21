from dataclasses import dataclass, asdict
from typing import Optional


@dataclass
class Quote:
    """A single yes/no binary market quote, normalized to implied probability [0, 1]."""

    source: str
    market_id: str
    title: str
    yes_price: float
    no_price: Optional[float]
    url: Optional[str] = None
    volume: Optional[float] = None
    category: Optional[str] = None

    def to_dict(self) -> dict:
        return asdict(self)


def american_to_prob(odds: int) -> float:
    """Convert American moneyline odds to implied probability (no vig removal)."""
    if odds < 0:
        return -odds / (-odds + 100)
    return 100 / (odds + 100)


def decimal_to_prob(odds: float) -> float:
    return 1.0 / odds if odds > 0 else 0.0


def devig_two_way(p_yes: float, p_no: float) -> float:
    """Remove vig from a two-way market and return the fair yes probability."""
    total = p_yes + p_no
    if total <= 0:
        return p_yes
    return p_yes / total
