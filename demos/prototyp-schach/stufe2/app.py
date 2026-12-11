"""Stufe 2 des Schach-Puzzle-Duells: Flask-App mit SQLite-Klassenrangliste.

Bewusst kompakt gehalten, damit Erstsemester aus PROG1 jede Zeile nachvollziehen
koennen. Architektur-Entscheidungen und Invarianten stehen in ARCHITEKTUR.md.
"""

from __future__ import annotations

import json
import sqlite3
from datetime import datetime, timezone
from pathlib import Path

from flask import Flask, jsonify, render_template, request

HERE = Path(__file__).resolve().parent
PUZZLES_PATH = HERE.parent / "stufe1" / "puzzles.json"
DEFAULT_DB_PATH = HERE / "rangliste.db"

MIN_NAME_LEN = 2
MAX_NAME_LEN = 24
MIN_ELAPSED_MS = 100
MAX_ELAPSED_MS = 600_000


def load_puzzles(path: Path = PUZZLES_PATH) -> list[dict]:
    return json.loads(path.read_text(encoding="utf-8"))


def init_db(db_path: Path) -> None:
    db_path.parent.mkdir(parents=True, exist_ok=True)
    with sqlite3.connect(db_path) as conn:
        conn.execute(
            """
            CREATE TABLE IF NOT EXISTS scores (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                player_name TEXT NOT NULL,
                puzzle_id TEXT NOT NULL,
                elapsed_ms INTEGER NOT NULL,
                created_at TEXT NOT NULL
            )
            """
        )
        conn.commit()


def fetch_leaderboard(db_path: Path, limit: int = 20) -> list[dict]:
    """Zaehlt pro Person unterschiedliche geloeste Puzzles und beste Zeit pro Puzzle."""
    query = """
        WITH best_per_puzzle AS (
            SELECT player_name, puzzle_id, MIN(elapsed_ms) AS best_ms
            FROM scores
            GROUP BY player_name, puzzle_id
        )
        SELECT
            player_name,
            COUNT(*) AS solved_count,
            CAST(ROUND(AVG(best_ms)) AS INTEGER) AS avg_ms,
            MIN(best_ms) AS fastest_ms
        FROM best_per_puzzle
        GROUP BY player_name
        ORDER BY solved_count DESC, avg_ms ASC, player_name ASC
        LIMIT ?
    """
    with sqlite3.connect(db_path) as conn:
        conn.row_factory = sqlite3.Row
        rows = conn.execute(query, (limit,)).fetchall()
    return [dict(row) for row in rows]


def validate_score_payload_bilingual(
    payload: object, valid_puzzle_ids: set[str]
) -> tuple[dict | None, dict[str, str] | None]:
    if not isinstance(payload, dict):
        return None, {
            "de": "JSON-Objekt erwartet",
            "en": "Expected a JSON object",
        }

    raw_name = payload.get("player_name")
    if not isinstance(raw_name, str):
        return None, {
            "de": "player_name muss Text sein",
            "en": "player_name must be text",
        }
    name = " ".join(raw_name.split())
    if not (MIN_NAME_LEN <= len(name) <= MAX_NAME_LEN):
        return None, {
            "de": f"player_name muss zwischen {MIN_NAME_LEN} und {MAX_NAME_LEN} Zeichen lang sein",
            "en": f"player_name must be between {MIN_NAME_LEN} and {MAX_NAME_LEN} characters long",
        }

    puzzle_id = payload.get("puzzle_id")
    if not isinstance(puzzle_id, str) or puzzle_id not in valid_puzzle_ids:
        return None, {
            "de": "Unbekannte puzzle_id",
            "en": "Unknown puzzle_id",
        }

    elapsed = payload.get("elapsed_ms")
    if isinstance(elapsed, bool) or not isinstance(elapsed, int):
        return None, {
            "de": "elapsed_ms muss eine ganze Zahl sein",
            "en": "elapsed_ms must be an integer",
        }
    if not (MIN_ELAPSED_MS <= elapsed <= MAX_ELAPSED_MS):
        return None, {
            "de": f"elapsed_ms muss zwischen {MIN_ELAPSED_MS} und {MAX_ELAPSED_MS} liegen",
            "en": f"elapsed_ms must be between {MIN_ELAPSED_MS} and {MAX_ELAPSED_MS}",
        }

    return {"player_name": name, "puzzle_id": puzzle_id, "elapsed_ms": elapsed}, None


def validate_score_payload(payload: object, valid_puzzle_ids: set[str]) -> tuple[dict | None, str | None]:
    clean, err = validate_score_payload_bilingual(payload, valid_puzzle_ids)
    return clean, (err["de"] if err is not None else None)


def create_app(db_path: str | Path | None = None, puzzles_path: Path = PUZZLES_PATH) -> Flask:
    app = Flask(__name__, template_folder=str(HERE / "templates"))
    resolved_db = Path(db_path) if db_path is not None else DEFAULT_DB_PATH
    puzzles = load_puzzles(puzzles_path)
    valid_ids = {p["id"] for p in puzzles}
    init_db(resolved_db)

    @app.get("/")
    def index():
        return render_template("index.html", puzzles=puzzles, leaderboard=fetch_leaderboard(resolved_db))

    @app.get("/api/puzzles")
    def api_puzzles():
        return jsonify(puzzles)

    @app.get("/api/leaderboard")
    def api_leaderboard():
        return jsonify(fetch_leaderboard(resolved_db))

    @app.post("/api/scores")
    def api_scores():
        payload = request.get_json(silent=True)
        clean, err = validate_score_payload_bilingual(payload, valid_ids)
        if err is not None or clean is None:
            return jsonify({"error": err["de"], "error_en": err["en"]}), 400

        now_iso = datetime.now(timezone.utc).isoformat(timespec="seconds")
        with sqlite3.connect(resolved_db) as conn:
            conn.execute(
                "INSERT INTO scores (player_name, puzzle_id, elapsed_ms, created_at) VALUES (?, ?, ?, ?)",
                (clean["player_name"], clean["puzzle_id"], clean["elapsed_ms"], now_iso),
            )
            conn.commit()
        return jsonify(
            {
                "saved": clean,
                "message": f"Gespeichert für {clean['player_name']}.",
                "message_en": f"Saved for {clean['player_name']}.",
                "leaderboard": fetch_leaderboard(resolved_db),
            }
        ), 201

    return app


if __name__ == "__main__":
    create_app().run(host="127.0.0.1", port=5000, debug=False)
