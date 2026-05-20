import requests
from typing import Iterable

from .common import Quote

API_BASE = "https://api.elections.kalshi.com/trade-api/v2"


def fetch_markets(limit: int = 1000, timeout: int = 20) -> list[Quote]:
    """Fetch open Kalshi markets and return as normalized Quotes.

    Kalshi prices are in cents (0-100). yes_bid/yes_ask are the best bid/ask
    on the yes side; we use the midpoint as the implied probability.
    """
    quotes: list[Quote] = []
    cursor: str | None = None
    fetched = 0

    while fetched < limit:
        params = {"status": "open", "limit": min(200, limit - fetched)}
        if cursor:
            params["cursor"] = cursor
        resp = requests.get(f"{API_BASE}/markets", params=params, timeout=timeout)
        resp.raise_for_status()
        data = resp.json()
        markets = data.get("markets", []) or []
        if not markets:
            break

        for m in markets:
            q = _to_quote(m)
            if q is not None:
                quotes.append(q)
        fetched += len(markets)

        cursor = data.get("cursor")
        if not cursor:
            break

    return quotes


def _to_quote(m: dict) -> Quote | None:
    yes_bid = m.get("yes_bid")
    yes_ask = m.get("yes_ask")
    no_bid = m.get("no_bid")
    no_ask = m.get("no_ask")

    if yes_bid is None or yes_ask is None:
        return None
    yes_mid = (yes_bid + yes_ask) / 2.0 / 100.0
    no_mid = None
    if no_bid is not None and no_ask is not None:
        no_mid = (no_bid + no_ask) / 2.0 / 100.0

    title = m.get("title") or m.get("yes_sub_title") or m.get("ticker") or ""
    ticker = m.get("ticker", "")
    return Quote(
        source="kalshi",
        market_id=ticker,
        title=title.strip(),
        yes_price=yes_mid,
        no_price=no_mid,
        url=f"https://kalshi.com/markets/{ticker}" if ticker else None,
        volume=m.get("volume"),
        category=m.get("category"),
    )
