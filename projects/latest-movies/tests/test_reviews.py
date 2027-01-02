import json
import os
import sys
from datetime import date, timedelta

sys.path.insert(0, os.path.dirname(os.path.dirname(__file__)))

import pytest

import latest_movies
from latest_movies import fetch_reviews, format_movie, format_reviews, movie_reviews


class FakeResponse:
    def __init__(self, status_code=200, payload=None, bad_json=False):
        self.status_code = status_code
        self._payload = payload if payload is not None else {"results": []}
        self._bad_json = bad_json

    def json(self):
        if self._bad_json:
            raise ValueError("invalid JSON")
        return self._payload


def make_get(responses):
    def get(url, params=None):
        assert params is not None
        return responses.pop(0)
    return get


# --- format_movie / format_reviews -------------------------------------------

def test_format_movie():
    assert format_movie({"title": "Film", "release_date": "2026-12-30"}) == "2026-12-30  Film"
    assert format_movie({}) == "????-??-??  Unknown title"


def test_format_reviews():
    reviews = [
        {"author": "Ann", "content": "Loved it.", "created_at": "2026-12-30T18:22:11.000Z"},
        {"author": "Ben", "content": "Meh.", "created_at": "2026-12-29T08:00:00.000Z"},
    ]
    assert format_reviews(reviews) == ["Ann (2026-12-30): Loved it.",
                                       "Ben (2026-12-29): Meh."]


def test_format_reviews_missing_author_uses_anonymous():
    assert format_reviews([{"content": "Hi", "created_at": "2026-12-30T10:00:00.000Z"}]) \
        == ["Anonymous (2026-12-30): Hi"]


def test_format_reviews_without_date_omits_it():
    assert format_reviews([{"author": "Ann", "content": "Hi"}]) == ["Ann: Hi"]


def test_format_reviews_invalid_date_omits_it():
    assert format_reviews([{"author": "Ann", "content": "Hi", "created_at": "yesterday"}]) \
        == ["Ann: Hi"]


def test_format_reviews_skips_empty_content():
    assert format_reviews([{"author": "Ann", "content": ""},
                           {"author": "Ben", "content": "Hi"}]) == ["Ben: Hi"]


def test_format_reviews_empty():
    assert format_reviews([]) == []


# --- fetch_reviews -------------------------------------------------------------

def test_fetch_reviews_requires_movie_id():
    with pytest.raises(ValueError):
        fetch_reviews(None, "key")


def test_fetch_reviews_requires_key():
    with pytest.raises(ValueError):
        fetch_reviews(1, "")


def test_fetch_reviews_returns_results():
    response = FakeResponse(payload={"results": [{"author": "Ann", "content": "Hi"}]})
    assert fetch_reviews(42, "key", get=make_get([response])) \
        == [{"author": "Ann", "content": "Hi"}]


def test_fetch_reviews_empty_results():
    assert fetch_reviews(42, "key", get=make_get([FakeResponse(payload={})])) == []


def test_fetch_reviews_http_error():
    get = make_get([FakeResponse(status_code=404)])
    with pytest.raises(ValueError, match="404"):
        fetch_reviews(42, "key", get=get)


def test_fetch_reviews_invalid_json():
    get = make_get([FakeResponse(bad_json=True)])
    with pytest.raises(ValueError, match="invalid JSON"):
        fetch_reviews(42, "key", get=get)


# --- movie_reviews ---------------------------------------------------------------

def test_movie_reviews_prefers_embedded_reviews():
    movie = {"id": 1, "reviews": [{"author": "Ann", "content": "Hi"}]}
    assert movie_reviews(movie) == [{"author": "Ann", "content": "Hi"}]


def test_movie_reviews_without_key_returns_empty():
    assert movie_reviews({"id": 1}) == []


def test_movie_reviews_without_id_returns_empty():
    assert movie_reviews({"title": "No id"}) == []


def test_movie_reviews_fetches_when_possible():
    response = FakeResponse(payload={"results": [{"author": "Ann", "content": "Hi"}]})
    assert movie_reviews({"id": 7}, "key", get=make_get([response])) \
        == [{"author": "Ann", "content": "Hi"}]


def test_movie_reviews_propagates_fetch_errors():
    with pytest.raises(ValueError):
        movie_reviews({"id": 7}, "key", get=make_get([FakeResponse(status_code=500)]))


# --- main ------------------------------------------------------------------------

def write_json(tmp_path, payload, name="movies.json"):
    path = tmp_path / name
    path.write_text(json.dumps(payload))
    return str(path)


def test_main_prints_reviews_from_input_file(tmp_path, capsys):
    today = date.today().isoformat()
    path = write_json(tmp_path, {"results": [
        {"title": "Reviewed", "release_date": today,
         "reviews": [{"author": "Ann", "content": "Great film.",
                      "created_at": "2026-12-30T10:00:00.000Z"}]},
    ]})
    code = latest_movies.main(["--input", path])
    captured = capsys.readouterr()
    assert code == 0
    assert "Reviewed" in captured.out
    assert "Ann (2026-12-30): Great film." in captured.out


def test_main_no_reviews_flag_suppresses_reviews(tmp_path, capsys):
    today = date.today().isoformat()
    path = write_json(tmp_path, {"results": [
        {"title": "Reviewed", "release_date": today,
         "reviews": [{"author": "Ann", "content": "Great film."}]},
    ]})
    code = latest_movies.main(["--input", path, "--no-reviews"])
    captured = capsys.readouterr()
    assert code == 0
    assert "Reviewed" in captured.out
    assert "Great film." not in captured.out


def test_main_fetches_reviews_from_tmdb(monkeypatch, capsys):
    recent = (date.today() - timedelta(days=5)).isoformat()

    def fake_get(url, params=None):
        if "/reviews" in url:
            assert "movie/1/reviews" in url
            return FakeResponse(payload={"results": [
                {"author": "Ann", "content": "Hi",
                 "created_at": "2026-12-30T10:00:00.000Z"}]})
        return FakeResponse(payload={"results": [
            {"id": 1, "title": "Film", "release_date": recent}]})

    monkeypatch.setattr(latest_movies.requests, "get", fake_get)
    monkeypatch.setenv("TMDB_API_KEY", "test-key")
    code = latest_movies.main([])
    captured = capsys.readouterr()
    assert code == 0
    assert "Film" in captured.out
    assert "Ann (2026-12-30): Hi" in captured.out


def test_main_warns_and_continues_when_reviews_fail(monkeypatch, capsys):
    recent = (date.today() - timedelta(days=5)).isoformat()

    def fake_get(url, params=None):
        if "/reviews" in url:
            return FakeResponse(status_code=500)
        return FakeResponse(payload={"results": [
            {"id": 1, "title": "Film", "release_date": recent}]})

    monkeypatch.setattr(latest_movies.requests, "get", fake_get)
    monkeypatch.setenv("TMDB_API_KEY", "test-key")
    code = latest_movies.main([])
    captured = capsys.readouterr()
    assert code == 0
    assert "Film" in captured.out
    assert "warning" in captured.err
