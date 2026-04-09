-- Valorant Analytics – initial schema
-- Runs automatically on first `docker compose up`

CREATE TABLE IF NOT EXISTS players (
    id          SERIAL PRIMARY KEY,
    username    VARCHAR(64)  NOT NULL UNIQUE,
    team        VARCHAR(64),
    role        VARCHAR(32),
    created_at  TIMESTAMPTZ  NOT NULL DEFAULT NOW()
);

CREATE TABLE IF NOT EXISTS matches (
    id          SERIAL PRIMARY KEY,
    map         VARCHAR(64)  NOT NULL,
    team_a      VARCHAR(64)  NOT NULL,
    team_b      VARCHAR(64)  NOT NULL,
    score_a     SMALLINT     NOT NULL DEFAULT 0,
    score_b     SMALLINT     NOT NULL DEFAULT 0,
    played_at   TIMESTAMPTZ  NOT NULL DEFAULT NOW()
);

CREATE TABLE IF NOT EXISTS player_stats (
    id          SERIAL PRIMARY KEY,
    match_id    INT          NOT NULL REFERENCES matches(id) ON DELETE CASCADE,
    player_id   INT          NOT NULL REFERENCES players(id) ON DELETE CASCADE,
    agent       VARCHAR(32),
    kills       SMALLINT     NOT NULL DEFAULT 0,
    deaths      SMALLINT     NOT NULL DEFAULT 0,
    assists     SMALLINT     NOT NULL DEFAULT 0,
    acs         NUMERIC(6,2) NOT NULL DEFAULT 0,
    UNIQUE (match_id, player_id)
);

-- Seed data for quick testing
INSERT INTO players (username, team, role) VALUES
    ('TenZ',     'Sentinels',    'Duelist'),
    ('yay',      'Cloud9',       'Operator'),
    ('Aspas',    'LOUD',         'Duelist'),
    ('nAts',     'Team Liquid',  'Sentinel')
ON CONFLICT DO NOTHING;
