"""Flask app: pulls Kalshi + Polymarket (+ optional sportsbooks via The Odds API)
and surfaces the biggest cross-venue price deviations."""

import os
import time
from threading import Lock

from dotenv import load_dotenv
from flask import Flask, jsonify, render_template, request

from matcher import find_deviations
from sources import kalshi, polymarket, odds_api

load_dotenv()

app = Flask(__name__)

CACHE_TTL_SECONDS = int(os.environ.get("CACHE_TTL_SECONDS", "120"))

_cache: dict = {"ts": 0.0, "quotes": [], "errors": {}}
_cache_lock = Lock()


def _refresh_quotes(force: bool = False) -> tuple[list, dict]:
    with _cache_lock:
        now = time.time()
        if not force and _cache["quotes"] and now - _cache["ts"] < CACHE_TTL_SECONDS:
            return _cache["quotes"], _cache["errors"]

        errors: dict[str, str] = {}
        quotes = []

        for name, fn in (
            ("kalshi", kalshi.fetch_markets),
            ("polymarket", polymarket.fetch_markets),
            ("odds_api", odds_api.fetch_markets),
        ):
            try:
                quotes.extend(fn())
            except Exception as e:
                errors[name] = f"{type(e).__name__}: {e}"

        _cache.update(ts=now, quotes=quotes, errors=errors)
        return quotes, errors


@app.route("/")
def index():
    return render_template("index.html")


@app.route("/api/deviations")
def deviations():
    force = request.args.get("refresh") == "1"
    try:
        sim = float(request.args.get("similarity", "80"))
        min_dev = float(request.args.get("min_deviation", "0.05"))
    except ValueError:
        return jsonify({"error": "invalid query params"}), 400

    quotes, errors = _refresh_quotes(force=force)
    pairs = find_deviations(
        quotes, similarity_threshold=sim, min_deviation=min_dev
    )

    source_counts: dict[str, int] = {}
    for q in quotes:
        source_counts[q.source] = source_counts.get(q.source, 0) + 1

    return jsonify(
        {
            "fetched_at": _cache["ts"],
            "source_counts": source_counts,
            "errors": errors,
            "pairs": [p.to_dict() for p in pairs],
            "filters": {"similarity": sim, "min_deviation": min_dev},
        }
    )


if __name__ == "__main__":
    port = int(os.environ.get("PORT", "5000"))
    app.run(host="0.0.0.0", port=port, debug=True)
