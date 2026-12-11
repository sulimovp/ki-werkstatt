"""Tests fuer Stufe 2 (Flask + SQLite Klassen-Rangliste) gemaess ARCHITEKTUR.md."""

from __future__ import annotations

from app import create_app


def test_index_and_puzzles_endpoint(tmp_path):
    app = create_app(db_path=tmp_path / "test.db")
    client = app.test_client()

    resp_home = client.get("/")
    assert resp_home.status_code == 200
    assert "Klassen-Rangliste" in resp_home.get_data(as_text=True)

    resp_puzzles = client.get("/api/puzzles")
    assert resp_puzzles.status_code == 200
    puzzles = resp_puzzles.get_json()
    assert len(puzzles) == 8
    assert puzzles[0]["id"] == "p01"


def test_submit_and_leaderboard_ordering(tmp_path):
    app = create_app(db_path=tmp_path / "test.db")
    client = app.test_client()

    # Lea loest zwei Puzzles, Noah eins schneller, Mia zwei langsamer
    assert client.post("/api/scores", json={"player_name": "Lea", "puzzle_id": "p01", "elapsed_ms": 3000}).status_code == 201
    assert client.post("/api/scores", json={"player_name": "Lea", "puzzle_id": "p02", "elapsed_ms": 5000}).status_code == 201
    assert client.post("/api/scores", json={"player_name": "Mia", "puzzle_id": "p01", "elapsed_ms": 6000}).status_code == 201
    assert client.post("/api/scores", json={"player_name": "Mia", "puzzle_id": "p02", "elapsed_ms": 8000}).status_code == 201
    assert client.post("/api/scores", json={"player_name": "Noah", "puzzle_id": "p01", "elapsed_ms": 1200}).status_code == 201

    board = client.get("/api/leaderboard").get_json()
    assert [r["player_name"] for r in board] == ["Lea", "Mia", "Noah"]
    assert board[0]["solved_count"] == 2
    assert board[0]["avg_ms"] == 4000
    assert board[1]["avg_ms"] == 7000
    assert board[2]["solved_count"] == 1


def test_duplicate_puzzle_counts_once_and_keeps_fastest(tmp_path):
    app = create_app(db_path=tmp_path / "test.db")
    client = app.test_client()

    client.post("/api/scores", json={"player_name": "Luca", "puzzle_id": "p01", "elapsed_ms": 9000})
    client.post("/api/scores", json={"player_name": "Luca", "puzzle_id": "p01", "elapsed_ms": 2500})

    board = client.get("/api/leaderboard").get_json()
    assert len(board) == 1
    assert board[0]["solved_count"] == 1
    assert board[0]["avg_ms"] == 2500


def test_invalid_inputs_rejected_without_db_mutation(tmp_path):
    app = create_app(db_path=tmp_path / "test.db")
    client = app.test_client()

    bad_payloads = [
        {"player_name": "A", "puzzle_id": "p01", "elapsed_ms": 2000},           # zu kurz
        {"player_name": "X" * 30, "puzzle_id": "p01", "elapsed_ms": 2000},      # zu lang
        {"player_name": "Lea", "puzzle_id": "gibt_es_nicht", "elapsed_ms": 2000},
        {"player_name": "Lea", "puzzle_id": "p01", "elapsed_ms": -50},          # negativ
        {"player_name": "Lea", "puzzle_id": "p01", "elapsed_ms": True},         # bool statt int
        {"player_name": "Lea", "puzzle_id": "p01", "elapsed_ms": 9999999},      # zu gross
    ]
    for payload in bad_payloads:
        resp = client.post("/api/scores", json=payload)
        assert resp.status_code == 400

    assert client.get("/api/leaderboard").get_json() == []


def test_persistence_across_app_restart(tmp_path):
    db = tmp_path / "persist.db"
    app1 = create_app(db_path=db)
    assert app1.test_client().post(
        "/api/scores",
        json={"player_name": "Sara", "puzzle_id": "p03", "elapsed_ms": 3400},
    ).status_code == 201

    # Neue App-Instanz auf derselben SQLite-Datei sieht den Eintrag sofort:
    app2 = create_app(db_path=db)
    board = app2.test_client().get("/api/leaderboard").get_json()
    assert len(board) == 1
    assert board[0]["player_name"] == "Sara"
    assert board[0]["solved_count"] == 1


def test_sql_injection_payload_stored_safely_as_text(tmp_path):
    app = create_app(db_path=tmp_path / "sqli.db")
    client = app.test_client()

    evil = "'); DROP TABLE scores;--"
    assert len(evil) <= 24
    resp = client.post("/api/scores", json={"player_name": evil, "puzzle_id": "p01", "elapsed_ms": 2000})
    assert resp.status_code == 201
    board = client.get("/api/leaderboard").get_json()
    assert len(board) == 1
    assert board[0]["player_name"] == evil


def test_bilingual_page_controls_and_api_messages(tmp_path):
    app = create_app(db_path=tmp_path / "bilingual.db")
    client = app.test_client()

    html = client.get("/").get_data(as_text=True)
    for token in ('id="btn-de"', 'id="btn-en"', 'id="btn-light"', 'id="btn-dark"', "Class Leaderboard"):
        assert token in html

    bad_resp = client.post("/api/scores", json={"player_name": "A", "puzzle_id": "p01", "elapsed_ms": 2000})
    assert bad_resp.status_code == 400
    bad_data = bad_resp.get_json()
    assert "error" in bad_data and "error_en" in bad_data
    assert bad_data["error"] != bad_data["error_en"]

    ok_resp = client.post("/api/scores", json={"player_name": "Lea", "puzzle_id": "p01", "elapsed_ms": 2500})
    assert ok_resp.status_code == 201
    ok_data = ok_resp.get_json()
    assert "Gespeichert" in ok_data["message"]
    assert "Saved" in ok_data["message_en"]
