"""Match equivalent markets across sources and compute price deviations."""

from dataclasses import dataclass
from itertools import combinations
import re

from rapidfuzz import fuzz

from sources.common import Quote


STOPWORDS = {
    "the", "a", "an", "of", "to", "and", "or", "by", "in", "on", "at",
    "for", "with", "will", "be", "is", "are", "vs", "vs.", "v",
}


def _normalize(s: str) -> str:
    s = s.lower()
    s = re.sub(r"[^a-z0-9\s]", " ", s)
    tokens = [t for t in s.split() if t and t not in STOPWORDS]
    return " ".join(tokens)


@dataclass
class MatchPair:
    a: Quote
    b: Quote
    similarity: float
    deviation: float  # absolute |p_a - p_b| in probability points

    def to_dict(self) -> dict:
        return {
            "similarity": round(self.similarity, 1),
            "deviation": round(self.deviation, 4),
            "deviation_pct": round(self.deviation * 100, 2),
            "a": {
                "source": self.a.source,
                "title": self.a.title,
                "yes_price": round(self.a.yes_price, 4),
                "url": self.a.url,
                "volume": self.a.volume,
            },
            "b": {
                "source": self.b.source,
                "title": self.b.title,
                "yes_price": round(self.b.yes_price, 4),
                "url": self.b.url,
                "volume": self.b.volume,
            },
        }


def find_deviations(
    quotes: list[Quote],
    similarity_threshold: float = 80.0,
    min_deviation: float = 0.05,
    max_pairs: int = 500,
) -> list[MatchPair]:
    """Return cross-source pairs with high title similarity and big price gaps.

    similarity_threshold: rapidfuzz token_set_ratio cutoff (0-100).
    min_deviation: minimum absolute probability difference to surface.
    """
    by_source: dict[str, list[tuple[Quote, str]]] = {}
    for q in quotes:
        norm = _normalize(q.title)
        if not norm:
            continue
        by_source.setdefault(q.source, []).append((q, norm))

    sources = list(by_source.keys())
    pairs: list[MatchPair] = []

    for src_a, src_b in combinations(sources, 2):
        for qa, na in by_source[src_a]:
            for qb, nb in by_source[src_b]:
                sim = fuzz.token_set_ratio(na, nb)
                if sim < similarity_threshold:
                    continue
                dev = abs(qa.yes_price - qb.yes_price)
                if dev < min_deviation:
                    continue
                pairs.append(MatchPair(a=qa, b=qb, similarity=sim, deviation=dev))

    pairs.sort(key=lambda p: (p.deviation, p.similarity), reverse=True)
    return pairs[:max_pairs]
