# Prediction Market Deviation Detector

Finds large price gaps for equivalent markets across **Kalshi**, **Polymarket**,
and (optionally) US sportsbooks via The Odds API.

For each pair of venues it fuzzy-matches market titles, normalizes prices to
implied probability, and ranks the pairs by absolute price gap. Useful for
spotting mispriced contracts or arbitrage candidates.

## How it works

1. **Fetch** open markets from each source:
   - Kalshi: `GET /trade-api/v2/markets?status=open` — uses yes_bid/yes_ask midpoint.
   - Polymarket: `GET gamma-api.polymarket.com/markets?active=true` — uses outcomePrices[0].
   - Sportsbooks (optional): The Odds API h2h markets, de-vigged per book.
2. **Normalize** every quote to a `Quote(source, title, yes_price ∈ [0,1], …)`.
3. **Match** titles across sources with `rapidfuzz.token_set_ratio` after
   stripping stopwords/punctuation.
4. **Surface** pairs whose probability gap exceeds the threshold (default 5¢),
   sorted by gap size.

## Quick start

```bash
pip install -r requirements.txt
cp .env.example .env   # add ODDS_API_KEY if you want sportsbooks
python app.py
# open http://localhost:5000
```

Use the controls at the top to change the minimum deviation (5¢ default) and
the title-similarity cutoff (80 default; lower = more matches, more noise).
Click *Force re-fetch* to bypass the 2-minute cache.

## Adding more sportsbooks / venues

Drop a new module into `sources/` that exposes `fetch_markets() -> list[Quote]`
and register it in `app.py`'s `_refresh_quotes`. Anything that resolves to a
binary yes/no probability slots in.

## Caveats

- Kalshi prices here are midpoints, not executable bids/asks — so a "5¢ gap"
  isn't necessarily a 5¢ arb after spread, fees, and transfer time.
- Title matching is fuzzy. A high similarity score doesn't always mean the
  resolution criteria match — eyeball the pair before trading anything.
- The Odds API h2h is for sports moneylines (binary). Spreads/totals aren't
  pulled.
