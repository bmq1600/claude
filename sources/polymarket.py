import json
import requests
from typing import Optional

from .common import Quote

API_BASE = "https://gamma-api.polymarket.com"


def fetch_markets(limit: int = 1000, timeout: int = 20) -> list[Quote]:
    """Fetch active Polymarket markets and return as normalized Quotes.

    The gamma API returns markets with `outcomePrices` as a JSON-encoded
    string like '["0.62", "0.38"]'. We treat the first outcome as "yes".
    """
    quotes: list[Quote] = []
    offset = 0
    page = 500

    while offset < limit:
        params = {
            "active": "true",
            "closed": "false",
            "limit": min(page, limit - offset),
            "offset": offset,
        }
        resp = requests.get(f"{API_BASE}/markets", params=params, timeout=timeout)
        resp.raise_for_status()
        markets = resp.json()
        if not isinstance(markets, list) or not markets:
            break
        for m in markets:
            q = _to_quote(m)
            if q is not None:
                quotes.append(q)
        if len(markets) < params["limit"]:
            break
        offset += len(markets)

    return quotes


def _parse_prices(raw) -> Optional[list[float]]:
    if raw is None:
        return None
    if isinstance(raw, str):
        try:
            raw = json.loads(raw)
        except json.JSONDecodeError:
            return None
    if isinstance(raw, list):
        out = []
        for v in raw:
            try:
                out.append(float(v))
            except (TypeError, ValueError):
                return None
        return out
    return None


def _to_quote(m: dict) -> Quote | None:
    prices = _parse_prices(m.get("outcomePrices"))
    if not prices or len(prices) < 2:
        return None

    yes_price, no_price = prices[0], prices[1]
    title = (m.get("question") or m.get("title") or m.get("slug") or "").strip()
    if not title:
        return None

    slug = m.get("slug")
    url = f"https://polymarket.com/event/{slug}" if slug else None

    volume = m.get("volume") or m.get("volumeNum")
    try:
        volume = float(volume) if volume is not None else None
    except (TypeError, ValueError):
        volume = None

    return Quote(
        source="polymarket",
        market_id=str(m.get("id") or m.get("conditionId") or slug or title),
        title=title,
        yes_price=yes_price,
        no_price=no_price,
        url=url,
        volume=volume,
        category=m.get("category"),
    )
