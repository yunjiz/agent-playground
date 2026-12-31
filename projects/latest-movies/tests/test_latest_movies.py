import json
import os
import sys
from datetime import date, timedelta

sys.path.insert(0, os.path.dirname(os.path.dirname(__file__)))

import pytest

import latest_movies
from latest_movies import fetch_movies, format_movies, load_movies, parse_date, recent_movies

TODAY = date(2026, 12, 31)


# --- parse_date -------------------------------------------------------------

@pytest.mark.parametrize("text,expected", [
    ("2026-12-31", date(2026, 12, 31)),
    ("2024-02-29", date(2024, 2, 29)),  # leap year
])
def test_parse_date_valid(text, expected):
    assert parse_date(text) == expected


@pytest.mark.parametrize("bad", ["", "abc", "2026-13-01", "2026-02-30", "31-12-2026", None, 42])
def test_parse_date_invalid_returns_none(bad):
    assert parse_date(bad) is None


# --- recent_movies ----------------------------------------------------------

def test_recent_movies_filters_and_sorts():
    movies = [
        {"title": "Too old", "release_date": "2026-11-25"},    # 36 days ago
        {"title": "Edge", "release_date": "2026-12-01"},       # exactly 30 days: included
        {"title": "Newest", "release_date": "2026-12-30"},
        {"title": "Today", "release_date": "2026-12-31"},      # released today: included
        {"title": "Future", "release_date": "2027-01-15"},     # not released yet
        {"title": "NoDate"},                                    # invalid: skipped
        {"title": "BadDate", "release_date": "yesterday"},     # invalid: skipped
    ]
    titles = [m["title"] for m in recent_movies(movies, today=TODAY)]
    assert titles == ["Today", "Newest", "Edge"]


def test_recent_movies_empty_input():
    assert recent_movies([], today=TODAY) == []


def test_recent_movies_custom_window():
    movies = [{"title": "Mid", "release_date": "2026-12-20"}]
    assert recent_movies(movies, today=TODAY, days=7) == []
    assert [m["title"] for m in recent_movies(movies, today=TODAY, days=15)] == ["Mid"]


@pytest.mark.parametrize("bad_days", [0, -5])
def test_recent_movies_rejects_non_positive_window(bad_days):
    with pytest.raises(ValueError):
        recent_movies([], today=TODAY, days=bad_days)


def test_recent_movies_keeps_input_order_for_equal_dates():
    movies = [{"title": "A", "release_date": "2026-12-20"},
              {"title": "B", "release_date": "2026-12-20"}]
    assert [m["title"] for m in recent_movies(movies, today=TODAY)] == ["A", "B"]


# --- format_movies ----------------------------------------------------------

def test_format_movies():
    movies = [{"title": "Newest", "release_date": "2026-12-30"},
              {"title": "Edge", "release_date": "2026-12-01"}]
    assert format_movies(movies) == ["2026-12-30  Newest", "2026-12-01  Edge"]


def test_format_movies_missing_or_empty_title():
    assert format_movies([{"release_date": "2026-12-30"}]) == ["2026-12-30  Unknown title"]
    assert format_movies([{"title": "", "release_date": "2026-12-30"}]) == ["2026-12-30  Unknown title"]


def test_format_movies_empty():
    assert format_movies([]) == []


# --- load_movies ------------------------------------------------------------

def write_json(tmp_path, payload, name="movies.json"):
    path = tmp_path / name
    path.write_text(json.dumps(payload))
    return str(path)


def test_load_movies_plain_list(tmp_path):
    movies = [{"title": "A", "release_date": "2026-12-01"}]
    assert load_movies(write_json(tmp_path, movies)) == movies


def test_load_movies_wrapped_results(tmp_path):
    assert load_movies(write_json(tmp_path, {"results": [{"title": "A"}]})) == [{"title": "A"}]


def test_load_movies_object_without_results_key(tmp_path):
    assert load_movies(write_json(tmp_path, {"page": 1})) == []


def test_load_movies_missing_file(tmp_path):
    with pytest.raises(ValueError):
        load_movies(str(tmp_path / "nope.json"))


def test_load_movies_invalid_json(tmp_path):
    path = tmp_path / "movies.json"
    path.write_text("{not json")
    with pytest.raises(ValueError):
        load_movies(str(path))


def test_load_movies_unexpected_shape(tmp_path):
    with pytest.raises(ValueError):
        load_movies(write_json(tmp_path, 42))


# --- fetch_movies -----------------------------------------------------------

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


def test_fetch_movies_requires_key():
    with pytest.raises(ValueError):
        fetch_movies("")


def test_fetch_movies_merges_sections_and_dedupes_by_id():
    first = FakeResponse(payload={"results": [
        {"id": 1, "title": "Shared"},
        {"id": 2, "title": "Only now playing"},
    ]})
    second = FakeResponse(payload={"results": [
        {"id": 2, "title": "Only now playing"},
        {"id": 3, "title": "Upcoming"},
    ]})
    movies = fetch_movies("key", get=make_get([first, second]))
    assert [m["title"] for m in movies] == ["Shared", "Only now playing", "Upcoming"]


def test_fetch_movies_keeps_entries_without_id():
    responses = [
        FakeResponse(payload={"results": [{"title": "No id"}, {"title": "No id"}]}),
        FakeResponse(payload={"results": []}),
    ]
    assert len(fetch_movies("key", get=make_get(responses))) == 2


def test_fetch_movies_http_error():
    get = make_get([FakeResponse(status_code=401)])
    with pytest.raises(ValueError, match="401"):
        fetch_movies("key", get=get)


def test_fetch_movies_invalid_json():
    get = make_get([FakeResponse(bad_json=True)])
    with pytest.raises(ValueError, match="invalid JSON"):
        fetch_movies("key", get=get)


# --- main -------------------------------------------------------------------

def test_main_prints_recent_movies(tmp_path, capsys):
    today = date.today()
    recent = (today - timedelta(days=5)).isoformat()
    old = (today - timedelta(days=100)).isoformat()
    path = write_json(tmp_path, {"results": [
        {"title": "Recent One", "release_date": recent},
        {"title": "Ancient One", "release_date": old},
    ]})
    code = latest_movies.main(["--input", path, "--days", "30"])
    captured = capsys.readouterr()
    assert code == 0
    assert "Recent One" in captured.out
    assert "Ancient One" not in captured.out


def test_main_reports_when_no_recent_movies(tmp_path, capsys):
    path = write_json(tmp_path, {"results": [{"title": "Old", "release_date": "2000-01-01"}]})
    code = latest_movies.main(["--input", path])
    captured = capsys.readouterr()
    assert code == 0
    assert "No movies released" in captured.out


def test_main_requires_key_or_input(monkeypatch):
    monkeypatch.delenv("TMDB_API_KEY", raising=False)
    with pytest.raises(SystemExit) as info:
        latest_movies.main([])
    assert info.value.code == 2


def test_main_rejects_non_positive_days():
    with pytest.raises(SystemExit) as info:
        latest_movies.main(["--days", "0"])
    assert info.value.code == 2


def test_main_bad_input_file(tmp_path, capsys):
    path = tmp_path / "movies.json"
    path.write_text("not json")
    code = latest_movies.main(["--input", str(path)])
    captured = capsys.readouterr()
    assert code == 1
    assert "error" in captured.err