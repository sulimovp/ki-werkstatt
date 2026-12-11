"""Tests fuer die fertige Option-B-Fallback-Erweiterung (Themenfilter und Statistik)."""

from __future__ import annotations

from app_mit_filter import create_extended_app


def test_theme_filter_returns_matching_puzzles(tmp_path):
    app = create_extended_app(db_path=tmp_path / "ext.db")
    client = app.test_client()

    all_p = client.get("/api/puzzles/filter").get_json()
    assert len(all_p) == 8

    matt = client.get("/api/puzzles/filter?theme=Grundreihen").get_json()
    assert [p["id"] for p in matt] == ["p01", "p06"]

    gabel = client.get("/api/puzzles/filter?theme=gabel").get_json()
    assert [p["id"] for p in gabel] == ["p08"]

    none_match = client.get("/api/puzzles/filter?theme=Endspiel").get_json()
    assert none_match == []


def test_stats_endpoint_reflects_saved_scores(tmp_path):
    app = create_extended_app(db_path=tmp_path / "ext.db")
    client = app.test_client()

    assert client.get("/api/stats").get_json() == {
        "total_submissions": 0,
        "unique_players": 0,
        "fastest_ms": None,
    }
    assert client.post("/api/scores", json={"player_name": "Lea", "puzzle_id": "p01", "elapsed_ms": 2400}).status_code == 201
    assert client.post("/api/scores", json={"player_name": "Noah", "puzzle_id": "p02", "elapsed_ms": 1900}).status_code == 201
    assert client.post("/api/scores", json={"player_name": "Lea", "puzzle_id": "p02", "elapsed_ms": 3100}).status_code == 201

    assert client.get("/api/stats").get_json() == {
        "total_submissions": 3,
        "unique_players": 2,
        "fastest_ms": 1900,
    }
