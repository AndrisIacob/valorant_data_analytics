"""Matches blueprint – endpoints for match data."""
from flask import Blueprint, jsonify, request
from models.db import query, execute

matches_bp = Blueprint("matches", __name__)


@matches_bp.get("/")
def list_matches():
    rows = query("SELECT * FROM matches ORDER BY played_at DESC LIMIT 50")
    return jsonify(list(rows))


@matches_bp.get("/<int:match_id>")
def get_match(match_id):
    rows = query("SELECT * FROM matches WHERE id = %s", (match_id,))
    if not rows:
        return jsonify({"error": "Match not found"}), 404
    return jsonify(dict(rows[0]))


@matches_bp.post("/")
def create_match():
    data = request.get_json(force=True) or {}
    required = {"map", "team_a", "team_b"}
    missing = [f for f in required if not str(data.get(f, "")).strip()]
    if missing:
        return jsonify({"error": f"Missing required fields: {', '.join(missing)}"}), 400
    execute(
        """
        INSERT INTO matches (map, team_a, team_b, score_a, score_b, played_at)
        VALUES (%s, %s, %s, %s, %s, %s)
        """,
        (
            data["map"],
            data["team_a"],
            data["team_b"],
            data.get("score_a", 0),
            data.get("score_b", 0),
            data.get("played_at"),
        ),
    )
    return jsonify({"message": "Match created"}), 201
