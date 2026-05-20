"""Sportsbook quotes via The Odds API (https://the-odds-api.com).

Requires an API key set in the ODDS_API_KEY env var. Free tier covers
~500 requests/month. Each book becomes its own "source" so deviation
detection treats DraftKings, FanDuel, etc. as separate venues.
"""

import os
import requests

from .common import Quote, american_to_prob, devig_two_way

API_BASE = "https://api.the-odds-api.com/v4"

# Sport keys we'll pull h2h (moneyline) markets for. Edit to taste.
DEFAULT_SPORTS = [
    "americanfootball_nfl",
    "basketball_nba",
    "baseball_mlb",
    "icehockey_nhl",
    "soccer_epl",
    "soccer_usa_mls",
]


def fetch_markets(
    sports: list[str] | None = None,
    regions: str = "us",
    markets: str = "h2h",
    timeout: int = 20,
) -> list[Quote]:
    api_key = os.environ.get("ODDS_API_KEY")
    if not api_key:
        return []

    sports = sports or DEFAULT_SPORTS
    quotes: list[Quote] = []

    for sport in sports:
        try:
            resp = requests.get(
                f"{API_BASE}/sports/{sport}/odds",
                params={
                    "apiKey": api_key,
                    "regions": regions,
                    "markets": markets,
                    "oddsFormat": "american",
                },
                timeout=timeout,
            )
            resp.raise_for_status()
            events = resp.json()
        except requests.RequestException:
            continue

        for event in events or []:
            quotes.extend(_event_to_quotes(event, sport))

    return quotes


def _event_to_quotes(event: dict, sport: str) -> list[Quote]:
    home = event.get("home_team")
    away = event.get("away_team")
    event_id = event.get("id", "")
    if not home or not away:
        return []

    title_yes = f"{home} to beat {away}"
    out: list[Quote] = []

    for book in event.get("bookmakers", []) or []:
        book_key = book.get("key") or "unknown"
        book_title = book.get("title") or book_key
        h2h = next(
            (m for m in book.get("markets", []) if m.get("key") == "h2h"),
            None,
        )
        if not h2h:
            continue

        prices = {o.get("name"): o.get("price") for o in h2h.get("outcomes", [])}
        home_odds = prices.get(home)
        away_odds = prices.get(away)
        if home_odds is None or away_odds is None:
            continue

        try:
            p_home = american_to_prob(int(home_odds))
            p_away = american_to_prob(int(away_odds))
        except (TypeError, ValueError):
            continue

        fair_home = devig_two_way(p_home, p_away)
        out.append(
            Quote(
                source=f"odds:{book_key}",
                market_id=f"{event_id}:{book_key}",
                title=title_yes,
                yes_price=fair_home,
                no_price=1.0 - fair_home,
                url=None,
                volume=None,
                category=sport,
            )
        )
    return out
