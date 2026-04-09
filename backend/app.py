"""
Valorant Data Analytics – Flask backend entry point.
"""
import os
from flask import Flask
from flask_cors import CORS
from dotenv import load_dotenv

from routes.health import health_bp
from routes.players import players_bp
from routes.matches import matches_bp

load_dotenv()

app = Flask(__name__)
app.secret_key = os.getenv("FLASK_SECRET_KEY", "dev-secret-key")
CORS(app)

# Register blueprints
app.register_blueprint(health_bp)
app.register_blueprint(players_bp, url_prefix="/api/players")
app.register_blueprint(matches_bp, url_prefix="/api/matches")

if __name__ == "__main__":
    app.run(host="0.0.0.0", port=5000, debug=os.getenv("FLASK_ENV") == "development")
