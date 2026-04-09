"""Players blueprint – CRUD endpoints for player records."""
from flask import Blueprint, jsonify, request
from models.db import query, execute

players_bp = Blueprint("players", __name__)


@players_bp.get("/")
def list_players():
    rows = query("SELECT * FROM players ORDER BY created_at DESC")
    return jsonify(list(rows))


@players_bp.get("/<int:player_id>")
def get_player(player_id):
    rows = query("SELECT * FROM players WHERE id = %s", (player_id,))
    if not rows:
        return jsonify({"error": "Player not found"}), 404
    return jsonify(dict(rows[0]))


@players_bp.post("/")
def create_player():
    data = request.get_json(force=True) or {}
    username = data.get("username", "").strip()
    if not username:
        return jsonify({"error": "username is required"}), 400
    execute(
        """
        INSERT INTO players (username, team, role)
        VALUES (%s, %s, %s)
        """,
        (username, data.get("team"), data.get("role")),
    )
    return jsonify({"message": "Player created"}), 201
