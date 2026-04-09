const API = "http://localhost:5000";

// ── Navigation ────────────────────────────────────────
document.querySelectorAll(".nav-btn").forEach((btn) => {
  btn.addEventListener("click", () => {
    document.querySelectorAll(".nav-btn").forEach((b) => b.classList.remove("active"));
    document.querySelectorAll(".view").forEach((v) => v.classList.remove("active"));
    btn.classList.add("active");
    document.getElementById(`view-${btn.dataset.view}`).classList.add("active");
  });
});

// ── Health check ─────────────────────────────────────
async function checkHealth() {
  const el = document.getElementById("api-status");
  try {
    const res = await fetch(`${API}/health`);
    if (res.ok) {
      el.textContent = "online";
      el.className = "badge ok";
    } else {
      throw new Error("non-200");
    }
  } catch {
    el.textContent = "offline";
    el.className = "badge err";
  }
}

// ── Players ───────────────────────────────────────────
async function loadPlayers() {
  const tbody = document.getElementById("players-body");
  try {
    const res = await fetch(`${API}/api/players/`);
    const players = await res.json();
    if (!players.length) {
      tbody.innerHTML = `<tr><td colspan="4" class="loading">No players found.</td></tr>`;
      return;
    }
    tbody.innerHTML = players
      .map(
        (p, i) =>
          `<tr>
            <td>${i + 1}</td>
            <td>${p.username}</td>
            <td>${p.team ?? "—"}</td>
            <td>${p.role ?? "—"}</td>
          </tr>`
      )
      .join("");
  } catch {
    tbody.innerHTML = `<tr><td colspan="4" class="loading">Could not reach API.</td></tr>`;
  }
}

// ── Matches ───────────────────────────────────────────
async function loadMatches() {
  const tbody = document.getElementById("matches-body");
  try {
    const res = await fetch(`${API}/api/matches/`);
    const matches = await res.json();
    if (!matches.length) {
      tbody.innerHTML = `<tr><td colspan="6" class="loading">No matches found.</td></tr>`;
      return;
    }
    tbody.innerHTML = matches
      .map(
        (m, i) =>
          `<tr>
            <td>${i + 1}</td>
            <td>${m.map}</td>
            <td>${m.team_a}</td>
            <td class="score">${m.score_a} – ${m.score_b}</td>
            <td>${m.team_b}</td>
            <td>${new Date(m.played_at).toLocaleDateString()}</td>
          </tr>`
      )
      .join("");
  } catch {
    tbody.innerHTML = `<tr><td colspan="6" class="loading">Could not reach API.</td></tr>`;
  }
}

// ── Init ──────────────────────────────────────────────
checkHealth();
loadPlayers();
loadMatches();
