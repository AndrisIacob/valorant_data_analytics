# ◆ Valorant Data Analytics

> An analytics web app for Tier 2 Valorant teams — track players, match results, and performance stats through a clean dashboard backed by Python (Flask) and PostgreSQL.

---

## Tech Stack

| Layer     | Technology                  |
|-----------|-----------------------------|
| Frontend  | HTML · CSS · Vanilla JS     |
| Backend   | Python 3.12 · Flask         |
| Database  | PostgreSQL 15               |
| Dev ops   | Docker · Docker Compose     |
| Future    | Power BI / Grafana (planned)|

---

## Quick Start

### Prerequisites
- [Docker Desktop](https://www.docker.com/products/docker-desktop/) (includes Compose)

### 1 – Clone & configure
```bash
git clone https://github.com/AndrisIacob/valorant_data_analytics.git
cd valorant_data_analytics
cp .env.example .env          # edit passwords / secrets as needed
```

### 2 – Start everything
```bash
docker compose up --build
```

| Service  | URL                         |
|----------|-----------------------------|
| Frontend | http://localhost:3000       |
| API      | http://localhost:5000       |
| Database | localhost:5432              |

### 3 – Stop
```bash
docker compose down           # keep data
docker compose down -v        # also remove database volume
```

---

## Project Structure

```
valorant_data_analytics/
├── backend/
│   ├── app.py              # Flask application + blueprint registration
│   ├── Dockerfile
│   ├── requirements.txt
│   ├── db/
│   │   └── init.sql        # Schema + seed data (runs on first startup)
│   ├── models/
│   │   └── db.py           # PostgreSQL connection helpers
│   └── routes/
│       ├── health.py       # GET /health
│       ├── players.py      # GET|POST /api/players/
│       └── matches.py      # GET|POST /api/matches/
├── frontend/
│   ├── index.html          # Single-page dashboard
│   └── static/
│       ├── css/styles.css
│       └── js/app.js
├── .env.example
├── docker-compose.yml
└── README.md
```

---

## API Reference

### Health
| Method | Endpoint   | Description        |
|--------|------------|--------------------|
| GET    | `/health`  | Service liveness   |

### Players
| Method | Endpoint            | Description            |
|--------|---------------------|------------------------|
| GET    | `/api/players/`     | List all players       |
| GET    | `/api/players/<id>` | Get single player      |
| POST   | `/api/players/`     | Create player          |

**POST body example:**
```json
{ "username": "TenZ", "team": "Sentinels", "role": "Duelist" }
```

### Matches
| Method | Endpoint            | Description           |
|--------|---------------------|-----------------------|
| GET    | `/api/matches/`     | List recent matches   |
| GET    | `/api/matches/<id>` | Get single match      |
| POST   | `/api/matches/`     | Record a match        |

**POST body example:**
```json
{ "map": "Ascent", "team_a": "Sentinels", "team_b": "Cloud9", "score_a": 13, "score_b": 7, "played_at": "2024-06-01T18:00:00Z" }
```

---

## Database Schema

```
players        – id, username, team, role, created_at
matches        – id, map, team_a, team_b, score_a, score_b, played_at
player_stats   – id, match_id→, player_id→, agent, kills, deaths, assists, acs
```

`backend/db/init.sql` runs automatically on first `docker compose up` and seeds a few example players.

---

## Development (without Docker)

```bash
# Database — requires a local PostgreSQL instance
# Then set the POSTGRES_* vars in .env

cd backend
python -m venv .venv && source .venv/bin/activate
pip install -r requirements.txt
flask --app app run --debug

# Frontend — open frontend/index.html directly in a browser
# (update API const in app.js to http://localhost:5000 if needed)
```

---

## Roadmap

- [ ] Player stats ingestion (Tracker.gg API / manual CSV upload)
- [ ] Per-match stat breakdown view
- [ ] Agent win-rate & pick-rate charts
- [ ] Power BI / Grafana integration
- [ ] Authentication for team-admin panel
- [ ] Automated CI/CD pipeline

---

## Contributing

1. Fork the repo and create a feature branch
2. Follow the existing code style
3. Open a pull request with a clear description

---

## License

MIT

