# latest-movies

Lists the movies released in the last 30 days (or any window you choose),
newest first.

Data comes from [The Movie Database (TMDB)](https://www.themoviedb.org/),
which gives out free API keys: sign up, then open *Settings → API* and copy
your key.

## Run

```sh
pip install -r requirements.txt

# live data from TMDB (last 30 days by default)
TMDB_API_KEY=your-key python latest_movies.py

# a different window, e.g. the last 7 days
TMDB_API_KEY=your-key python latest_movies.py --days 7
```

Offline: movies can also be read from a local JSON file instead of TMDB,
either a bare list of movies or a `{"results": [...]}` object (as saved
straight from a TMDB response):

```sh
python latest_movies.py --input sample.json
```

`sample.json` contains made-up example movies (dates around late December
2026) so you can try the tool without a key or a network connection.

## Reviews

Each movie is followed by its top reviews from TMDB, indented underneath.
To skip reviews (e.g. when you only need the release list):

```sh
python latest_movies.py --no-reviews
```

Offline input files can include reviews per movie, shown in the same way:

```json
{"results": [{"id": 1, "title": "Example", "release_date": "2026-12-30",
              "reviews": [{"author": "Ann", "content": "Loved it.",
                           "created_at": "2026-12-30T18:22:11.000Z"}]}]}
```

Movies loaded from `--input` never trigger network requests: only the
embedded `reviews` lists are shown. If fetching reviews for one movie
fails, a warning is printed and the remaining movies are still listed.

## Tests

```sh
python -m pytest tests
```
