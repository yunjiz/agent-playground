"""List the movies released in the last N days (default: 30), newest first.

Data comes from The Movie Database (https://www.themoviedb.org), which
requires a free API key. For offline use or debugging, movies can also be
loaded from a local JSON file with --input.
"""
import argparse
import json
import os
import sys
from datetime import date, timedelta

import requests

DEFAULT_DAYS = 30
API_BASE = "https://api.themoviedb.org/3"


def parse_date(value):
    """Return a date from an ISO 'YYYY-MM-DD' string, or None if invalid."""
    if not isinstance(value, str):
        return None
    try:
        return date.fromisoformat(value)
    except ValueError:
        return None


def recent_movies(movies, today=None, days=DEFAULT_DAYS):
    """Return movies released within `days` days before `today`, newest first.

    Movies without a usable release date are skipped. Equal dates keep their
    original order.
    """
    if days <= 0:
        raise ValueError(f"days must be a positive integer, got {days!r}")
    today = today if today is not None else date.today()
    cutoff = today - timedelta(days=days)
    dated = []
    for movie in movies:
        released = parse_date(movie.get("release_date"))
        if released is not None and cutoff <= released <= today:
            dated.append((released, movie))
    dated.sort(key=lambda item: item[0], reverse=True)
    return [movie for _, movie in dated]


def format_movies(movies):
    """Format movies as 'YYYY-MM-DD  Title' lines, newest first."""
    return [
        "{}  {}".format(m.get("release_date", "????-??-??"),
                        m.get("title") or "Unknown title")
        for m in movies
    ]


def load_movies(path):
    """Load movie records from a JSON file.

    Accepts either a bare list of movies or a TMDB-style {"results": [...]}
    object. Raises ValueError when the file cannot be read, is not valid
    JSON, or does not contain a list of movies.
    """
    try:
        with open(path, encoding="utf-8") as handle:
            data = json.load(handle)
    except OSError as exc:
        raise ValueError(f"cannot read {path}: {exc}") from exc
    except json.JSONDecodeError as exc:
        raise ValueError(f"invalid JSON in {path}: {exc}") from exc
    if isinstance(data, dict):
        data = data.get("results", [])
    if not isinstance(data, list):
        raise ValueError(f"expected a list of movies in {path}, got {type(data).__name__}")
    return data


def fetch_movies(api_key, get=None):
    """Fetch now-playing and upcoming movies from TMDB.

    Results from both sections are combined and de-duplicated by id.
    `get` is an optional callable used to perform HTTP requests.
    """
    if not api_key:
        raise ValueError("a TMDB API key is required")
    get = get or requests.get
    movies = []
    seen = set()
    for section in ("now_playing", "upcoming"):
        response = get(f"{API_BASE}/movie/{section}",
                       params={"api_key": api_key})
        if response.status_code != 200:
            raise ValueError(
                f"TMDB request for '{section}' failed with HTTP {response.status_code}")
        try:
            payload = response.json()
        except ValueError as exc:
            raise ValueError(f"TMDB returned invalid JSON: {exc}") from exc
        for movie in payload.get("results", []):
            movie_id = movie.get("id")
            if movie_id is None:
                movies.append(movie)
            elif movie_id not in seen:
                seen.add(movie_id)
                movies.append(movie)
    return movies


def main(argv=None):
    parser = argparse.ArgumentParser(
        description="List movies released in the last N days (default 30).")
    parser.add_argument("--days", type=int, default=DEFAULT_DAYS,
                        help="look-back window in days (default: %(default)s)")
    parser.add_argument("--input", metavar="FILE",
                        help="read movies from a JSON file instead of TMDB")
    parser.add_argument("--api-key", metavar="KEY",
                        help="TMDB API key (default: $TMDB_API_KEY)")
    args = parser.parse_args(argv)

    if args.days <= 0:
        parser.error("--days must be a positive integer")

    if args.input:
        try:
            movies = load_movies(args.input)
        except ValueError as exc:
            print(f"error: {exc}", file=sys.stderr)
            return 1
    else:
        api_key = args.api_key or os.environ.get("TMDB_API_KEY", "")
        if not api_key:
            parser.error("provide --input FILE or set TMDB_API_KEY / --api-key")
        try:
            movies = fetch_movies(api_key)
        except ValueError as exc:
            print(f"error: {exc}", file=sys.stderr)
            return 1

    recent = recent_movies(movies, days=args.days)
    if not recent:
        print(f"No movies released in the last {args.days} days.")
        return 0
    for line in format_movies(recent):
        print(line)
    return 0


if __name__ == "__main__":
    sys.exit(main())