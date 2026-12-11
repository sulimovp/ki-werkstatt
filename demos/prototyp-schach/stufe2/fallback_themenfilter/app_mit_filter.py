"""Fertiger Fallback fuer Block 8, Option B: Stufe 2 mit Themenfilter und Bestzeiten-Endpunkt."""

from __future__ import annotations

import sqlite3
import sys
from pathlib import Path

from flask import jsonify, request

STUFE2_DIR = Path(__file__).resolve().parent.parent
if str(STUFE2_DIR) not in sys.path:
    sys.path.insert(0, str(STUFE2_DIR))

from app import PUZZLES_PATH, create_app, load_puzzles  # noqa: E402


def create_extended_app(db_path: str | Path | None = None, puzzles_path: Path = PUZZLES_PATH):
    """Erweitert Stufe 2 um einen Themenfilter (/api/puzzles/filter?theme=...) und /api/stats."""
    app = create_app(db_path=db_path, puzzles_path=puzzles_path)
    puzzles = load_puzzles(puzzles_path)
    resolved_db = Path(db_path) if db_path is not None else (STUFE2_DIR / "rangliste.db")

    @app.get("/api/puzzles/filter")
    def api_puzzles_filter():
        query = (request.args.get("theme") or "").strip().lower()
        if not query:
            return jsonify(puzzles)
        filtered = [p for p in puzzles if query in p["theme"].lower()]
        return jsonify(filtered)

    @app.get("/api/stats")
    def api_stats():
        with sqlite3.connect(resolved_db) as conn:
            row = conn.execute(
                "SELECT COUNT(*), COUNT(DISTINCT player_name), MIN(elapsed_ms) FROM scores"
            ).fetchone()
        return jsonify(
            {
                "total_submissions": int(row[0] or 0),
                "unique_players": int(row[1] or 0),
                "fastest_ms": row[2],
            }
        )

    return app
